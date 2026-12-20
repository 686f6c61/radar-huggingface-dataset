# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r2

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r2` es un checkpoint de ajuste fino (LoRA, método RFT-SFT) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sanggusti como parte de un estudio de "native preference tuning" orientado a lenguas de bajos recursos. El modelo está especializado en razonamiento aritmético en indonesio (`id`) sobre el conjunto de datos `sanggusti/gsm8k-id-rft` (807 filas, revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`), una adaptación del benchmark GSM8K al indonesio.

Su relevancia es fundamentalmente investigadora: se trata de un artefacto reproducible de un experimento controlado (configuración de serie `s01c_language_medium`, semilla 22) que evalúa cómo el ajuste fino con LoRA sobre datos de preferencia/razonamiento afecta al rendimiento en un idioma de bajos recursos. No es un modelo de propósito general, sino un punto de datos dentro de una matriz experimental más amplia.

El checkpoint se distribuye en formato `safetensors` con licencia MIT, ocupa 6,5 GB en el repositorio y declara compatibilidad con `text-generation-inference` y `endpoints_compatible`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) con adaptadores LoRA fusionados/adjuntos |
| Parametros totales | no disponible (el recuento de parametros del hub no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan GGUF ni otras) |
| Idiomas soportados | indonesio (`id`) como idioma de entrenamiento declarado; el modelo base es multilingue pero no se detalla la cobertura |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parametros de la familia Llama 3.2. Sobre esa base se aplica un ajuste fino con LoRA de rango 16 (`lora_r=16`), `lora_alpha=32`, `lora_dropout=0.05` y `lora_trainable_modules=all-linear`, con modulos objetivo `down_proj`, `v_proj`, `up_proj`, `o_proj`, `q_proj`, `k_proj` y `gate_proj`. El entrenamiento usa `batch_size=4`, `learning_rate=0.0002`, planificador coseno (`scheduler_num_cycles=0.5`), `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y 3 epocas, con `train_on_inputs=True`.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-id-rft` (807 filas, cobertura 0.807), un conjunto de razonamiento aritmetico en indonesio. El metodo se etiqueta como RFT-SFT (rejection fine-tuning seguido de supervised fine-tuning) dentro de un estudio de "native preference tuning". No se proporcionan detalles sobre el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas adicionales de RLHF o DPO mas alla del esquema RFT-SFT descrito.

## Capacidades

- Generacion de texto conversacional en indonesio, heredada del ajuste sobre Llama-3.2-3B-Instruct.
- Razonamiento aritmetico de tipo GSM8K (problemas verbales de matematicas de nivel escolar) en indonesio, que es el objetivo declarado del ajuste.
- Capacidad multilingue residual del modelo base, aunque el entrenamiento se restringe al idioma `id`.
- Soporte de formato conversacional (tag `conversational`), compatible con plantillas de chat de Llama 3.2.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Evaluacion de investigacion en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 22, configuracion `s01c_language_medium`) para medir el efecto de RFT-SFT con LoRA sobre GSM8K en indonesio frente a otras condiciones de la matriz experimental.
- Generacion de soluciones paso a paso a problemas aritmeticos en indonesio: util para construir o validar conjuntos de datos de razonamiento matematico en ese idioma, con la precision reportada de 0,6566 en el conjunto de evaluacion `sanggusti/gsm8k-id`.
- Prototipado de tutores educativos en indonesio: el modelo puede resolver problemas verbales de matematicas escolares y explicar el procedimiento, aunque requiere supervision humana por el riesgo de alucinacion en pasos intermedios.
- Reproduccion de experimentos de preference tuning: el repositorio documenta hiperparametros, revisiones de dataset y exportaciones de evaluacion, lo que permite replicar el entrenamiento y auditar la metodologia.
- Base para ajustes adicionales en indonesio: al estar bajo licencia MIT y en formato transformers, puede servir como punto de partida para nuevos fine-tunes con LoRA en tareas especificas del idioma.
- Analisis de degradacion multilingue: comparar el rendimiento en indonesio frente al modelo base Llama-3.2-3B-Instruct permite estudiar el olvido catastrofico y la transferencia entre idiomas en modelos pequenos.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| id | native, contrast base | 0.6566 [0.631, 0.682] (Wilson 95%) | 1319 | ? | ? | `sanggusti/gsm8k-id@4123fdb5` |

Scorer utilizado: `numeric_match_locale` (principal), decodificacion con temperatura 0.0 y max tokens 2048. No hay referencia del modelo base disponible en la matriz de evaluacion ("dev evals outside the matrix"), por lo que no se puede calcular el delta frente a `meta-llama/Llama-3.2-3B-Instruct`. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repositorio ocupa 6,5 GB en safetensors, lo que sugiere pesos en precision alta (el recuento de parametros del hub no esta verificado y no debe inferirse del tamano de pesos).
- GPU recomendadas: no se especifican en la informacion proporcionada. Por el modelo base (Llama-3.2-3B-Instruct) es razonable esperar ejecucion en GPUs consumer de gama alta, pero no hay datos confirmados en la ficha.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (tag `text-generation-inference`) y `endpoints_compatible`. No se listan GGUF, llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r2 | no disponible (base 3B) | no disponible | 0.6566 (n=1319) | MIT | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (modelo base) | 3B | no disponible en esta ficha | no disponible (fuera de la matriz) | Llama 3.2 Community License | Hugging Face |
| Otras condiciones de la serie `s01c_language_medium` | no disponible | no disponible | no disponible | MIT (presumible) | no disponible en la informacion |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, salvo el propio modelo base sin evaluacion en la matriz.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope", por lo que no esta pensado para produccion sin validacion adicional.
- Riesgo de alucinacion en razonamiento aritmetico: con una precision de 0,6566 en GSM8K-id, aproximadamente un tercio de las respuestas evaluadas son incorrectas; los pasos intermedios pueden contener errores aunque la respuesta final parezca plausible.
- Cobertura limitada a indonesio: el ajuste se realiza solo en `id`; el rendimiento en castellano u otros idiomas no esta documentado y puede degradarse respecto al modelo base.
- Sin referencia del modelo base en la evaluacion: no se puede cuantificar la mejora o el olvido catastrofico frente a Llama-3.2-3B-Instruct con los datos publicados.
- Licencia MIT en el checkpoint, pero el modelo base Llama-3.2-3B-Instruct tiene su propia licencia (Llama 3.2 Community License) con restricciones de uso comercial y de atribucion que deben respetarse al redistribuir o desplegar.
- Longitud de contexto no documentada en esta ficha: no se debe asumir la ventana del modelo base sin verificarla.
- Sin datos de sesgos, toxicidad ni evaluaciones de seguridad en la informacion proporcionada.
- El recuento de parametros del hub no esta verificado; no se debe inferir el tamano real de pesos ni la VRAM necesaria a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-id
