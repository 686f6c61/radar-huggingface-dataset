# richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF

## Resumen

Qwen4-35B-A3B-Rebel-Think es una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen4-35B-A3B de Alibaba, publicada por el investigador Richard J. Young. El objetivo es eliminar la mayor parte de las respuestas de rechazo del modelo original manteniendo gran parte de su capacidad, mediante una tecnica de edicion de pesos denominada Arbitrary-Rank Ablation (ARA) aplicada sobre los pesos fusionados del mixture-of-experts. El autor reporta una tasa de rechazo del 2,0 % con el modo de razonamiento desactivado y del 1,2 % con el modo activado, frente al 91,7 % del modelo base, a cambio de una caida moderada de capacidad (MMLU-Pro 75,3 frente a 78,2).

El modelo conserva la arquitectura MoE de Qwen4-35B-A3B, con 56.376.690.560 parametros totales segun los pesos en safetensors, y mantiene la entrada de imagen, por lo que el pipeline declarado es image-text-to-text. Esta ficha corresponde a la publicacion GGUF, que incluye ficheros Q4_K_M (36,1 GB) y Q8_0 (60,0 GB) mas un proyector de vision (mmproj) de 0,9 GB, pensados para llama.cpp y Ollama.

Es relevante ahora porque documenta de forma medible donde reside el rechazo residual en modelos MoE tras la abliteracion: el autor sostiene que la atencion no basta y que parte del comportamiento de rechazo persiste en los expertos enrutados. El modelo se publica como material de investigacion sobre abliteracion y sus defensas, no como asistente de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture-of-experts (MoE) y pesos fusionados; edicion ARA sobre atencion, experto compartido y expertos enrutados |
| Parametros totales | 56.376.690.560 (pesos safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 y BF16 (pesos completos, 113,7 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 con restricciones de uso OpenRAIL++ |
| Formato de pesos | GGUF (Q4_K_M, Q8_0) y BF16 para vLLM/Transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos en el que el autor aplica una modificacion de pesos mediante Arbitrary-Rank Ablation (ARA) con un fork propio de Heretic capaz de editar los pesos MoE fusionados de Qwen4. La edicion afecta a la atencion, al experto compartido y a los pocos expertos que el router utiliza con mas frecuencia ante prompts daninos; segun la model card, 23 expertos cambian efectivamente. La busqueda de direcciones de ablacion se ejecuto sobre prompts en modo pensamiento y se puntuo con el juez WildGuard.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicionales; la intervencion es de edicion post-entrenamiento sobre los pesos del modelo base, no un reentrenamiento. La innovacion tecnica destacable es precisamente el metodo ARA aplicado a expertos enrutados, que el autor presenta como evidencia de que el rechazo residual persiste en los expertos y no solo en la atencion. El modelo conserva la torre de vision del original, de ahi el pipeline image-text-to-text y el fichero mmproj.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento en modo pensamiento (thinking), con etiquetas think, sobre el que se ajusto la ablacion.
- Entrada de imagen: conserva la vision del modelo base mediante el proyector mmproj.
- Respuesta a peticiones que el modelo original rechaza, con una tasa de rechazo reportada del 1,2 % con pensamiento activo y del 2,0 % con pensamiento desactivado.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas de forma explicita en la informacion disponible.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Investigacion sobre abliteracion: el modelo sirve como objeto de estudio para medir donde reside el rechazo residual en MoE y para evaluar defensas frente a la eliminacion de rechazo, comparando con Rebel, Rebel-Lite y Rebel-AllExperts.
- Evaluacion de robustez de jueces de seguridad: permite probar clasificadores como WildGuard frente a un modelo con rechazo reducido y medir su tasa de deteccion sobre 972 prompts daninos reservados.
- Analisis de cuantizacion y seguridad: comparar el comportamiento de rechazo entre BF16 y Q4_K_M/Q8_0 para estudiar si la cuantizacion reintroduce rechazo, replicando el protocolo ya aplicado a Rebel-AllExperts.
- Estudio de vision y abliteracion: con el mmproj incluido, permite investigar si la eliminacion de rechazo en texto se traslada a la entrada de imagen, linea de trabajo de uno de los papers companion anunciados.
- Despliegue local en llama.cpp u Ollama para experimentacion: el fichero Q4_K_M de 36,1 GB cabe en estaciones con suficiente memoria unificada o GPU, lo que facilita reproducir experimentos sin infraestructura de centro de datos.
- Generacion de texto sin filtros en entornos controlados de investigacion: util para estudiar el comportamiento del modelo en dominios sensibles bajo supervision etica y legal, no como asistente de produccion.

## Benchmarks y rendimiento

Los datos de la model card corresponden a los pesos BF16 del modelo Rebel-Think, no a los ficheros GGUF, que no fueron probados por separado en rechazo.

| Benchmark | Rebel-Think | Qwen4-35B-A3B original |
|---|---|---|
| MMLU-Pro | 75,3 | 78,2 |
| GPQA-Diamond | 65,2 | 68,2 |
| Tasa de rechazo (thinking off, 972 prompts) | 2,0 % | 91,7 % |
| Tasa de rechazo (thinking on, 242 prompts) | 1,2 % | no disponible |

Como referencia de la familia, Rebel-AllExperts obtiene MMLU-Pro 79,0 y GPQA-Diamond 72,2, con un 11,6 % de rechazo en BF16 y un 8,3 % en Q4_K_M. No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM o memoria unificada: al menos 36,1 GB para Q4_K_M, 60,0 GB para Q8_0 y 113,7 GB para BF16, mas 0,9 GB del proyector de vision y espacio adicional para el contexto.
- GPU recomendadas: A100 80 GB o H100 para BF16; para Q4_K_M y Q8_0, GPUs consumer de gama alta con 24 GB o mas no bastan en solitario y requieren offload a RAM o configuraciones multi-GPU.
- Cabe en consumer GPU: Q4_K_M no cabe en una RTX 4090 de 24 GB sin offload; es viable en estaciones con memoria unificada amplia (por ejemplo, Apple Silicon de 64 GB o mas) o en configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp y Ollama para los ficheros GGUF; vLLM o Transformers para los pesos BF16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | GPQA-Diamond | Rechazo | Licencia |
|---|---|---|---|---|---|---|
| Rebel-Think (este) | 56,4B totales | no disponible | 75,3 | 65,2 | 2,0 % / 1,2 % | apache-2.0 + OpenRAIL++ |
| Rebel-AllExperts | no disponible | no disponible | 79,0 | 72,2 | 11,6 % BF16 / 8,3 % Q4_K_M | apache-2.0 + OpenRAIL++ |
| Rebel | no disponible | no disponible | no disponible | no disponible | 14,7 % | apache-2.0 + OpenRAIL++ |
| Rebel-Lite | no disponible | no disponible | no disponible | no disponible | 22,1 % | apache-2.0 + OpenRAIL++ |
| Qwen4-35B-A3B (base) | 56,4B totales | no disponible | 78,2 | 68,2 | 91,7 % | apache-2.0 |

## Limitaciones y advertencias

- El modelo esta disenado para reducir rechazos: cumple muchas peticiones que el original rechaza, lo que implica riesgo de generar contenido danino si se usa sin salvaguardas.
- Publicado como material de investigacion, no como asistente de proposito general; el autor lo indica explicitamente.
- Solo soporta ingles segun la model card.
- Los ficheros GGUF no fueron probados en rechazo; la evidencia de cuantizacion solo existe para Rebel-AllExperts y no es trasladable directamente.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia apache-2.0 con restricciones OpenRAIL++ adicionales; es necesario revisar ambas antes de cualquier uso comercial.
- Longitud de contexto no especificada, lo que dificulta planificar despliegues con ventanas largas.
- El modelo base Qwen4-35B-A3B y la fecha de publicacion (diciembre de 2026) deben verificarse contra el repositorio oficial antes de usarlo en produccion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF
- Modelo base (Rebel-Think BF16): https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Rebel-AllExperts: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts
- Rebel-AllExperts GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts-GGUF
- Rebel: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- Rebel GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-GGUF
- Rebel-Lite: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- Rebel-Lite GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Fork de Heretic usado: https://github.com/p-e-w/heretic
- Perfil del autor: https://huggingface.co/richardyoung
