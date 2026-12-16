# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r4

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r4` es un checkpoint de ajuste fino mediante LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de ajuste por preferencias nativo (serie `s01c_language_medium`, semilla 44). El modelo está especializado en razonamiento matemático en indonesio (`id`) y se entrena con el método RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre el dataset `sanggusti/gsm8k-id-rft`.

El problema que aborda es el bajo rendimiento de los modelos pequeños en tareas aritméticas de varios pasos cuando el idioma de entrada es de bajos recursos, como el indonesio. Al partir de un modelo instruct de 3B parámetros y aplicar LoRA sobre todas las capas lineales, el autor busca mejorar la precisión en GSM8K traducido al indonesio sin reentrenar los pesos completos.

Es relevante ahora porque documenta de forma reproducible (revisión de dataset fijada, hiperparámetros completos y evaluación con intervalos de Wilson) una receta de bajo coste para adaptar modelos de 3B a un idioma concreto. El checkpoint alcanza una precisión de 0,6725 en la evaluación `id` con `numeric_match_locale` sobre 1319 ejemplos, aunque la referencia base aparece sin valor en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino con LoRA |
| Parametros totales | 3B (modelo base `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Llama 3.2 3B) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el repo ocupa 6,5 GB) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; el base soporta multilingue |
| Licencia | MIT (segun la model card) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parámetros con atención causal estándar. Sobre él se aplica un ajuste fino LoRA con rango `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` (todas las capas lineales). El entrenamiento usa `batch_size=4`, `learning_rate=0.0002`, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y 3 épocas, con `train_on_inputs=True`.

El dataset de entrenamiento es `sanggusti/gsm8k-id-rft` en la revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`, con 807 filas y cobertura 0,807. El método es RFT-SFT: primero se generan trayectorias de razonamiento y se filtran por corrección (rejection sampling), y después se hace SFT sobre las trayectorias aceptadas. La evaluación usa el scorer `numeric_match_locale` con temperatura 0,0 y `max_tokens=2048`, e intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generacion de texto y razonamiento matemático de varios pasos en indonesio (tarea GSM8K).
- Resolucion de problemas aritmeticos con respuesta numérica verificable mediante `numeric_match_locale`.
- Capacidad multilingue heredada del modelo base Llama 3.2 3B Instruct (el ajuste se centra en `id`).
- Instrucciones conversacionales basicas heredadas del base instruct.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Etiquetas think: no mencionadas en la model card.

## Casos de uso

- Evaluacion academica de ajuste por preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 44, revision de dataset fijada) frente a otros metodos de la serie `s01c_language_medium`.
- Resolucion de problemas matematicos escolares en indonesio: el modelo genera cadenas de razonamiento paso a paso y una respuesta numerica final, adecuado para prototipos de tutoria educativa en ese idioma.
- Generacion de datasets sinteticos de razonamiento: al producir trayectorias correctas sobre GSM8K-id, puede usarse para ampliar corpus de entrenamiento de modelos mayores.
- Investigacion sobre RFT-SFT con LoRA: los hiperparametros y la receta estan completamente documentados, lo que permite reproducir o extender el experimento con otros rangos o datasets.
- Baseline ligero para benchmarking en indonesio: con 3B parametros y pesos safetensors, es facil de cargar con `transformers` y ejecutar en una GPU consumer para obtener metricas rapidas.
- Filtrado de calidad de datos: la evaluacion con `numeric_match_locale` permite usar el modelo como juez aproximado para descartar soluciones aritmeticas incorrectas en pipelines de curacion de datos.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| id | native, contrast base | 0,6725 [0,647; 0,697] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 6,5 GB en safetensors, por lo que la carga en precisión completa requiere al menos ese orden de memoria.
- GPU recomendadas: no especificadas por el autor; por tamano del base (3B), cabria en GPUs consumer de gama alta con suficiente VRAM.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: libreria `transformers` (unica indicada en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r4` | 3B (base Llama 3.2 3B Instruct) | no disponible | 0,6725 en GSM8K-id | MIT | Hugging Face |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | no disponible | no disponible en esta ficha | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | 3B | no disponible | no disponible | MIT (segun la model card) | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de otros autores en la misma tarea.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como "research artifact" y remite a los informes del estudio para conocer su alcance.
- Riesgo de alucinacion en razonamiento aritmetico: el modelo puede generar cadenas de razonamiento plausibles pero incorrectas; la evaluacion con `numeric_match_locale` mitiga pero no elimina este riesgo.
- Limitacion de idioma: el ajuste se centra en indonesio; el rendimiento en castellano u otros idiomas no esta documentado.
- Licencia: la model card declara MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia comunitaria; conviene revisar ambas antes de uso comercial.
- El campo `license` de los metadatos de Hugging Face aparece como no disponible, en contradiccion con la model card; verificar antes de produccion.
- La referencia base en la tabla de evaluacion aparece sin valor, por lo que no se puede cuantificar la mejora frente al modelo original.
- No se documentan cuantizaciones ni formatos GGUF, lo que limita el despliegue en entornos sin GPUs.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r4
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
