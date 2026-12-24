# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r2

## Resumen

`gsm8k-id-s01c_language_medium-llama32-3b-sft-r2` es un checkpoint de ajuste fino (LoRA SFT) del modelo `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de *preference tuning* sobre datos nativos en indonesio (`id`). El objetivo concreto del modelo es mejorar el rendimiento en razonamiento matemático de primaria en indonesio, tomando como referencia el conjunto de evaluación `gsm8k-id` derivado de GSM8K.

El modelo parte de una arquitectura Llama 3.2 Instruct de 3.000 millones de parámetros con ventana de contexto de 128.000 tokens (característica estándar de la familia Llama 3.2), y añade un adaptador LoRA entrenado sobre 807 filas del dataset `sanggusti/gsm8k-id-rft` durante 3 épocas con rango 16 y `all-linear` como módulos entrenables. Se trata de un artefacto de investigación con licencia MIT, creado en diciembre de 2026 y con 113 descargas en el momento de la consulta.

Su relevancia actual reside en que documenta un protocolo reproducible de ajuste en un idioma de bajos recursos (indonesio) con métricas de evaluación explícitas (exactitud de 0,6566 con intervalo de confianza de Wilson al 95 % sobre 1319 ejemplos). No obstante, el propio autor lo etiqueta como "research artifact", por lo que no debe tratarse como un modelo de producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA fusionado o aplicado sobre el modelo base |
| Parametros totales | No disponible (la model card no indica el recuento; el alcance del recuento de parámetros no está verificado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Llama 3.2 3B Instruct soporta hasta 128.000 tokens, según la documentación oficial de Meta) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Indonesio (`id`) de forma explícita en la model card; el resto de idiomas del modelo base no se documentan para este checkpoint |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Dataset de entrenamiento | sanggusti/gsm8k-id-rft (807 filas, revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`) |
| Tamaño del repositorio | 6,5 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2 con atención estándar (no se documentan innovaciones adicionales como decodificación especulativa o atención lineal en este ajuste). El entrenamiento consiste en un ajuste fino supervisado con LoRA sobre todas las capas lineales (`down_proj`, `v_proj`, `up_proj`, `o_proj`, `q_proj`, `k_proj`, `gate_proj`), con rango `lora_r=16`, `lora_alpha=32` y `lora_dropout=0.05`. Se emplearon 3 épocas, tasa de aprendizaje 2e-4, programador coseno con `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0` y `train_on_inputs=True`.

Los datos proceden del conjunto `sanggusti/gsm8k-id-rft`, con 807 filas y una cobertura indicada de 0,807 sobre el idioma `id`. El método se etiqueta como "RFT-SFT" (Rejection Fine-Tuning seguido de SFT) y forma parte de un estudio más amplio identificado como `s01c_language_medium`, con semilla 22. La model card menciona un scorer `numeric_match_locale` como métrica primaria, con temperatura de decodificación 0,0 y `max_tokens=2048`, lo que confirma que la evaluación se centra en la coincidencia numérica de respuestas en tareas de matemáticas de primaria. No se documenta uso de RLHF, DPO ni datos adicionales fuera del conjunto citado.

## Capacidades

- Generación de texto conversacional en indonesio, heredada del ajuste sobre Llama 3.2 Instruct.
- Razonamiento matemático de primaria en indonesio (problemas aritméticos tipo GSM8K).
- Producción de respuestas con razonamiento paso a paso, dado el formato habitual de los datos RFT.
- Se espera soporte de *tool calling* y *function calling* por herencia del modelo base Llama 3.2 Instruct, aunque no está documentado explícitamente para este checkpoint.
- Capacidades multilingües limitadas: la model card declara únicamente `id` como idioma; el comportamiento en castellano u otros idiomas no está evaluado.
- No se documenta modo de razonamiento extendido (*thinking mode*), visión, audio ni capacidades multimodales.

## Casos de uso

- Evaluación comparativa de métodos de ajuste en idiomas de bajos recursos: el checkpoint sirve como referencia reproducible para investigadores que comparan RFT-SFT frente a otros esquemas (DPO, ORPO) en indonesio.
- Resolución de problemas aritméticos escolares en indonesio: el modelo puede integrarse en tutores educativos digitales que plantean enunciados de primaria y necesitan una respuesta numérica razonada, aprovechando la exactitud documentada de 0,6566 sobre `gsm8k-id`.
- Generación de datos sintéticos para aumentar el corpus `gsm8k-id-rft`: las respuestas del modelo pueden filtrarse por coincidencia numérica y usarse como ejemplos adicionales de entrenamiento.
- Investigación sobre alineación con preferencias en baja disponibilidad de datos: con solo 807 filas de entrenamiento, el checkpoint permite estudiar el efecto del rango LoRA, la tasa de aprendizaje y el número de épocas sobre el rendimiento final.
- Prototipado educativo offline con hardware consumer: al tratarse de un modelo de 3B con pesos safetensors, puede desplegarse en tarjetas como RTX 4090 o RTX 3090 mediante `transformers` o `text-generation-inference` para pruebas locales.
- Benchmarking de herramientas de evaluación regionalizadas: el scorer `numeric_match_locale` y el conjunto `gsm8k-id@4123fdb5` permiten validar pipelines de evaluación multilingüe antes de aplicarlos a modelos mayores.

## Benchmarks y rendimiento

El único resultado publicado en la model card es la evaluación sobre el conjunto `sanggusti/gsm8k-id` (revisión `4123fdb5`), con scorer `numeric_match_locale`.

| Evaluación | Condición | Exactitud | n | Base | Delta | Datos |
|---|---|---|---|---|---|---|
| id | native, contrast base | 0,6566 [0,631 - 0,682] (Wilson 95 %) | 1319 | No disponible | No disponible | sanggusti/gsm8k-id@4123fdb5 |

La model card no proporciona resultados de MMLU, HumanEval, GSM8K en inglés ni otras pruebas estándar. Tampoco se ofrece una referencia del modelo base, por lo que no es posible cuantificar la mejora atribuible al ajuste.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia orientativa para un modelo de 3B en `transformers` con pesos en fp16/bf16 se suele requerir entre 6 y 8 GB de VRAM, pero este dato no está confirmado por el autor.
- GPU recomendadas: no especificadas. Para inferencia en bf16, tarjetas como A10G, L4 o RTX 4090 son adecuadas por tamaño de pesos; para entrenamiento LoRA, una RTX 3090 o superior suele ser suficiente.
- Cabe en GPU consumer: previsiblemente sí (por el tamaño de 3B y el repositorio de 6,5 GB), pero no está verificado por el autor.
- Opciones de despliegue: `transformers` (librería declarada) y `text-generation-inference` (etiqueta `endpoints_compatible`). No se documenta conversión a GGUF, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r2 | No disponible (base Llama 3.2 3B) | No disponible | 0,6566 en gsm8k-id (n=1319) | MIT | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128.000 tokens | No disponible en esta ficha | Llama 3.2 Community License | Hugging Face, bibliotecas oficiales |
| Otros checkpoints del estudio s01c_language_medium | No disponible | No disponible | No disponible | MIT | No verificado |
| Alternativas multilingües de 3B orientadas a matemáticas en indonesio | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada otros modelos comparables específicamente ajustados para GSM8K en indonesio. El propio autor indica que no existe referencia base en la matriz de evaluación, lo que impide presentar una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo describe explícitamente como "research artifact" y remite a los informes del estudio para delimitar su alcance; no está pensado para uso en producción.
- Sesgos: no documentados, pero el ajuste sobre 807 filas de GSM8K en indonesio puede heredar sesgos de traducción y de la distribución del dataset.
- Riesgo de alucinación: al ser un modelo de 3B ajustado sobre datos sintéticos o filtrados por coincidencia numérica, puede producir razonamientos plausibles con resultados incorrectos fuera de la distribución de entrenamiento.
- Limitaciones de idioma: la model card declara solo `id`; el rendimiento en castellano u otros idiomas no está evaluado y puede degradarse respecto al modelo base.
- Limitaciones de contexto: no se documenta el contexto efectivo tras el ajuste; la ventana de 128.000 tokens corresponde al modelo base, pero el ajuste podría no preservarla en la práctica.
- Licencia: el checkpoint se publica bajo MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License, que impone restricciones adicionales de uso comercial y de atribución; es necesario revisar ambas licencias antes de cualquier despliegue comercial.
- Reproducibilidad: la model card proporciona hiperparámetros y revisión del dataset, pero no menciona el código de entrenamiento ni el script de evaluación; la reproducibilidad completa no está garantizada.
- Recuento de parámetros: el alcance del recuento de parámetros en Hugging Face no está verificado según la propia plataforma, por lo que no debe inferirse tamaño de pesos ni VRAM a partir de ese dato.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-id
