# RockTheBoat/DataDecide-300M-OPRD-D53-B-uncentered-50

## Resumen

DataDecide-300M-OPRD-D53-B-uncentered-50 es un checkpoint experimental de 371,5 millones de parametros publicado por el usuario RockTheBoat en Hugging Face. Se trata de un ajuste por destilacion de conocimiento (knowledge distillation, con la variante OPRD que da nombre al identificador) sobre el modelo base allenai/DataDecide-dolma1_7-300M, un transformer de arquitectura Llama entrenado dentro del ecosistema DataDecide de AI2 con el corpus Dolma 1.7.

El modelo forma parte de una ablacion (d53_ablation_uncentered) que compara el efecto de distintas configuraciones de destilacion partiendo del paso 42500 y usando como profesor un modelo del paso 45787. Los pesos se han convertido a la arquitectura Llama para facilitar su carga con las herramientas habituales del ecosistema (transformers, llama.cpp, vLLM). El entrenamiento se realizo con batch de 64 y un pico de learning rate de 2e-05.

Su relevancia es metodologica mas que de producto: es una pieza de investigacion reproducible (el codigo de entrenamiento esta enlazado en el repositorio OPRD-Link) que permite estudiar como afecta la variante "uncentered" de la destilacion a la perdida de lenguaje en un regimen de 300M de parametros. No es un modelo pensado para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (pesos convertidos a arquitectura Llama) |
| Parametros totales | 371.491.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 371,5 millones de parametros con arquitectura Llama, obtenido al convertir los pesos del checkpoint allenai/DataDecide-dolma1_7-300M, que pertenece a la familia DataDecide de AI2 entrenada sobre Dolma 1.7. El proceso consiste en una destilacion de conocimiento (knowledge distillation) en la variante etiquetada como OPRD, ejecutada como parte de una ablacion identificada como d53_ablation_uncentered.

El punto de partida es el paso 42500 (seed-default) y el profesor es un modelo del paso 45787 (seed-default), de modo que la destilacion se hace entre dos checkpoints de la misma familia. El ajuste uso batch de 64 y pico de learning rate de 2e-05. El resultado reportado es una NLL en held-out Dolma de 2,3592048 frente a 2,3606719 del modelo de partida, es decir, una mejora marginal de aproximadamente 0,0015 en NLL. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; el codigo de entrenamiento esta disponible en el repositorio OPRD-Link enlazado en la model card.

## Capacidades

- Generacion de texto autoregresiva y modelado de lenguaje en ingles (corpus Dolma 1.7), con calidad limitada por su tamano de 300M.
- Razonamiento basico y completado de secuencias; no hay informacion sobre capacidades de matematicas, codigo o vision.
- No hay informacion sobre soporte de tool calling o function calling.
- No hay informacion sobre capacidades de agentes o razonamiento multi-paso.
- Idiomas: no disponibles; el corpus de partida (Dolma 1.7) es predominantemente ingles.
- Capacidad especial: checkpoint experimental de destilacion de conocimiento con etiquetado uncentered, orientado a investigacion sobre metodologias OPRD.

## Casos de uso

- Estudio de ablaciones en destilacion de conocimiento: el modelo sirve como punto de comparacion frente a otras configuraciones de la ablacion d53 para medir el efecto de la variante uncentered sobre la NLL en held-out Dolma.
- Reproduccion de experimentos de investigacion: el codigo de entrenamiento enlazado permite replicar el ajuste con batch 64 y LR pico 2e-05 sobre el checkpoint del paso 42500.
- Benchmark de referencia en modelado de lenguaje a escala 300M: util para fijar una linea base de NLL (2,3592) en tareas de evaluacion comparativa de corpus.
- Pruebas de carga y conversion de pesos Llama: el modelo es un caso de prueba para validar pipelines de conversion de checkpoints DataDecide a arquitectura Llama con safetensors.
- Docencia e investigacion sobre tecnicas de destilacion: ejemplo concreto y reproducible de destilacion entre checkpoints de la misma familia con profesor de mayor paso.
- Evaluacion de degradacion por ajuste corto: permite medir si un ajuste de bajo LR y 50 pasos introducido en el nombre mejora o degrada tareas downstream respecto al modelo base.

## Benchmarks y rendimiento

La unica metrica reportada en la model card es la NLL en held-out Dolma:

| Metrica | Valor |
|---|---|
| NLL held-out Dolma (modelo destilado) | 2,3592048 |
| NLL held-out Dolma (modelo de partida, paso 42500) | 2,3606719 |
| Diferencia | -0,0014672 (mejora) |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,5 GB para pesos de 371,5M de parametros, mas overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,75 GB de pesos; en cuantizacion de 8 bits, alrededor de 0,4 GB; en 4 bits, alrededor de 0,2 GB.
- GPU recomendadas: cualquier GPU moderna; cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, asi como en A100, H100 o L4 para despliegue.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (pesos safetensors), llama.cpp, Ollama, vLLM y TGI son compatibles al estar en arquitectura Llama y formato safetensors.
- Latencia y throughput: no disponible; al ser un modelo de 300M, se espera baja latencia en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DataDecide-300M-OPRD-D53-B-uncentered-50 | 371,5M | no disponible | no disponible | Hugging Face (RockTheBoat) |
| allenai/DataDecide-dolma1_7-300M (base) | ~300M (familia DataDecide) | no disponible | no disponible | Hugging Face (AI2) |
| Otros checkpoints de la ablacion d53 OPRD | no disponible | no disponible | no disponible | Repositorio OPRD-Link |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada. El unico punto de comparacion cuantitativo es el modelo de partida de la misma familia, con una mejora marginal de NLL de 0,0015.

## Limitaciones y advertencias

- Modelo experimental: la model card lo etiqueta explicitamente como experimental y forma parte de una ablacion; no esta pensado para uso en produccion.
- Tamano reducido (371,5M): capacidad limitada de razonamiento, conocimiento factual y generacion de codigo; riesgo elevado de alucinacion y de respuestas incoherentes en tareas complejas.
- Sin informacion sobre licencia: no se puede asumir uso comercial permitido; hay que consultar la licencia del modelo base allenai/DataDecide-dolma1_7-300M antes de cualquier uso.
- Idiomas no especificados: el corpus Dolma 1.7 es predominantemente ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Sin datos de contexto: se desconoce la longitud maxima de contexto soportada.
- Sin benchmarks estandar: no hay resultados en MMLU, HumanEval o GSM8K que permitan validar capacidades fuera del modelado de lenguaje.
- Mejora muy marginal en NLL: la diferencia de 0,0015 frente al modelo de partida no permite afirmar una mejora funcional significativa en tareas downstream.
- Sin informacion sobre sesgos: al no haber evaluaciones de sesgo publicadas, no se puede descartar la presencia de sesgos del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D53-B-uncentered-50
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Codigo de entrenamiento (OPRD-Link): https://github.com/adamo1139/OPRD-Link/tree/dca9246/olmicro
