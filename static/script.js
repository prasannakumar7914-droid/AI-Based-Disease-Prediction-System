const checkboxes =
    document.querySelectorAll(
        '.symptom input'
    );

const predictBtn =
    document.getElementById(
        'predictBtn'
    );

const clearBtn =
    document.getElementById(
        'clearBtn'
    );

const selectedCount =
    document.getElementById(
        'selectedCount'
    );

const loading =
    document.getElementById(
        'loading'
    );

const errorBox =
    document.getElementById(
        'error'
    );

const result =
    document.getElementById(
        'result'
    );

const prediction =
    document.getElementById(
        'prediction'
    );

const confidence =
    document.getElementById(
        'confidence'
    );

const probabilityList =
    document.getElementById(
        'probabilityList'
    );


// ==========================================
// Update selected symptom count
// ==========================================

function updateSelectedCount() {

    const selected =
        document.querySelectorAll(
            '.symptom input:checked'
        );

    const count =
        selected.length;

    selectedCount.textContent =
        `${count} symptom${count !== 1 ? 's' : ''} selected`;
}


checkboxes.forEach(
    checkbox => {

        checkbox.addEventListener(
            'change',
            updateSelectedCount
        );

    }
);


// ==========================================
// Predict disease
// ==========================================

predictBtn.addEventListener(
    'click',
    async () => {

        const selected =
            Array.from(
                document.querySelectorAll(
                    '.symptom input:checked'
                )
            ).map(
                checkbox =>
                    checkbox.value
            );


        // Reset messages

        errorBox.classList.add(
            'hidden'
        );

        result.classList.add(
            'hidden'
        );


        // Minimum symptoms

        if (selected.length < 2) {

            errorBox.textContent =
                'Please select at least two symptoms before prediction.';

            errorBox.classList.remove(
                'hidden'
            );

            return;
        }


        // Show loading

        loading.classList.remove(
            'hidden'
        );

        predictBtn.disabled = true;


        try {

            const response =
                await fetch(
                    '/predict',
                    {
                        method: 'POST',

                        headers: {
                            'Content-Type':
                                'application/json'
                        },

                        body: JSON.stringify({
                            symptoms: selected
                        })
                    }
                );


            const data =
                await response.json();


            loading.classList.add(
                'hidden'
            );

            predictBtn.disabled = false;


            if (!data.success) {

                errorBox.textContent =
                    data.message;

                errorBox.classList.remove(
                    'hidden'
                );

                return;
            }


            // Display prediction

            prediction.textContent =
                data.prediction;


            // Display confidence

            if (
                data.prediction ===
                'Insufficient Information'
            ) {

                confidence.textContent =
                    'Not sufficient';

            } else {

                confidence.textContent =
                    `${data.confidence}%`;
            }


            // Display probability bars

            probabilityList.innerHTML =
                '';


            data.probabilities.forEach(
                item => {

                    const row =
                        document.createElement(
                            'div'
                        );

                    row.className =
                        'probability-row';


                    row.innerHTML = `

                        <div class="probability-top">

                            <span>
                                ${item.disease}
                            </span>

                            <span>
                                ${item.probability}%
                            </span>

                        </div>

                        <div class="bar">

                            <div
                                class="bar-fill"
                                style="width: ${item.probability}%"
                            >
                            </div>

                        </div>

                    `;


                    probabilityList.appendChild(
                        row
                    );

                }
            );


            // Show result

            result.classList.remove(
                'hidden'
            );


            // Scroll to result

            result.scrollIntoView({
                behavior: 'smooth',
                block: 'nearest'
            });

        }

        catch (error) {

            loading.classList.add(
                'hidden'
            );

            predictBtn.disabled = false;

            errorBox.textContent =
                'Unable to connect to the prediction server.';

            errorBox.classList.remove(
                'hidden'
            );

            console.error(error);
        }

    }
);


// ==========================================
// Clear button
// ==========================================

clearBtn.addEventListener(
    'click',
    () => {

        checkboxes.forEach(
            checkbox => {

                checkbox.checked = false;

            }
        );


        updateSelectedCount();


        result.classList.add(
            'hidden'
        );


        errorBox.classList.add(
            'hidden'
        );


        loading.classList.add(
            'hidden'
        );

    }
);


// ==========================================
// Initial state
// ==========================================

updateSelectedCount();