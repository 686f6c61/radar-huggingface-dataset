# Project-Ikusei/Tane-Heretic-Gemma-4-E2B

## Resumen

Tane-Heretic-Gemma-4-E2B es un checkpoint intermedio desarrollado por Project Ikusei, derivado de google/gemma-4-E2B-it mediante una tecnica de ablacion de la direccion de rechazo (refusal-direction ablation) ortogonalizada, aplicada con la herramienta Heretic. No es un modelo pensado para uso final, sino un "rootstock" (portainjerto) de la etapa 1 del pipeline Tane: una base con baja tasa de rechazos y divergencia KL controlada sobre la que se construyen despues las variantes especializadas del proyecto.

El modelo conserva la naturaleza multimodal del Gemma 4 original (texto, imagen y audio) y sus aproximadamente 5.100 millones de parametros, empaquetados en un repositorio de 10,2 GB con pesos en safetensors. Su proposito es servir de inicializacion para el upcycling a Mixture-of-Experts disperso y las cabezas de Multi-Token Prediction de las tres ramas downstream: MAIA, Archivist y Playwright, que alcanzan 9,07B parametros totales y 2,67B activos.

Es relevante ahora porque documenta de forma cuantificada el compromiso entre supresion de rechazos y preservacion del comportamiento del modelo base, un aspecto critico para quienes construyen fine-tunes sobre Gemma 4 y necesitan entender el coste real de las tecnicas de abliteration antes de integrarlas en su propio pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 4 (texto, imagen y audio); detalles internos no disponibles |
| Parametros totales | 5.104.297.539 (~5,1B) |
| Parametros activos | no disponible (no es MoE en esta etapa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 10,2 GB |
| Modelo base | google/gemma-4-E2B-it |
| Metodo de modificacion | Ablacion de direccion de rechazo ortogonalizada (Heretic) |
| Perfil de rechazo | 14/100 rechazos con divergencia KL de 0,1731 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El checkpoint parte de google/gemma-4-E2B-it, un modelo multimodal de la familia Gemma 4 que procesa texto, imagen y audio. Sobre esa base no se realiza un entrenamiento supervisado adicional con datos nuevos, sino una intervencion en el espacio de activaciones: la ablacion de la direccion de rechazo ortogonalizada implementada por Heretic. Esta tecnica identifica la direccion latente asociada a las respuestas de rechazo y la proyecta fuera de las activaciones, reduciendo la probabilidad de que el modelo decline peticiones sin reentrenar los pesos desde cero.

El autor reporta un perfil de 14 rechazos por cada 100 peticiones con una divergencia KL de 0,1731 respecto al modelo base. La divergencia KL mide cuanto se desvia la distribucion de salida del modelo modificado respecto a la original, de modo que un valor bajo indica que la ablacion preserva en buena medida el comportamiento general. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que la intervencion no requiere un corpus de entrenamiento convencional. La innovacion tecnica destacable es precisamente el uso de ablacion ortogonalizada en lugar de un simple borrado de direccion, que reduce el dano colateral sobre capacidades no relacionadas con el rechazo.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de la base instruct de Gemma 4.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text); la base declara capacidad de audio.
- Razonamiento y respuesta a instrucciones con una tasa de rechazo reducida (14/100) respecto al modelo original.
- Capacidad de inicializacion para upcycling a MoE: el checkpoint esta disenado para alimentar las ramas MAIA, Archivist y Playwright con 32 expertos enrutados y cabezas MTP.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo de pensamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre abliteration y seguridad: el modelo sirve como caso de estudio reproducible para medir el efecto de la ablacion de direccion de rechazo con una metrica concreta (14/100 rechazos, KL 0,1731), permitiendo comparar tecnicas de supresion de rechazos en modelos Gemma 4.
- Punto de partida para upcycling a MoE: equipos que quieran replicar el pipeline Tane pueden usar este checkpoint como inicializacion de la etapa 1 antes de convertir la arquitectura densa en un MoE disperso con 32 expertos.
- Base para fine-tunes especializados: al tener una tasa de rechazo baja y una divergencia KL moderada, es adecuado como semilla para tareas de dominio concreto (asistencia tecnica, extraccion de informacion) donde los rechazos del modelo instruct original resultan un obstaculo.
- Evaluacion de preservacion de capacidades: investigadores pueden comparar las salidas del modelo frente a google/gemma-4-E2B-it en tareas de vision y texto para cuantificar el dano colateral de la ablacion.
- Desarrollo de asistentes multimodales de bajo rechazo: en entornos controlados donde se necesita un modelo que responda a consultas de imagen y texto sin declinar peticiones legitimas pero sensibles.
- Docencia y divulgacion sobre seguridad en IA: el checkpoint y su model card documentan de forma transparente el compromiso entre supresion de rechazos y fidelidad al modelo base, util para explicar tecnicas de intervencion en activaciones.
- Prototipado rapido en pipelines de investigacion: con 5,1B parametros y pesos safetensors, se puede cargar con transformers para experimentos de laboratorio sin infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es el perfil de rechazo (14/100) y la divergencia KL (0,1731) respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 5,1B parametros en safetensors (fp16/bf16) el peso ocupa aproximadamente 10,2 GB, por lo que se necesitan al menos 12-16 GB de VRAM para cargarlo sin cuantizar.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 (24 GB) o una A100 (40/80 GB) son opciones razonables para fp16; una RTX 3090 (24 GB) tambien seria suficiente.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en fp16; con cuantizacion a 8 bits o 4 bits cabria en GPUs de 12 GB o incluso 8 GB, aunque no se publican ficheros GGUF en el repositorio.
- Opciones de despliegue: transformers (libreria declarada), con posibilidad de usar vLLM o TGI si se generan los artefactos correspondientes; llama.cpp y Ollama requeririan conversion a GGUF, no incluida en el repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Modificacion |
|---|---|---|---|---|---|
| Tane-Heretic-Gemma-4-E2B | ~5,1B | no disponible | Si (texto, imagen, audio) | Apache 2.0 | Ablacion de rechazo (Heretic) |
| google/gemma-4-E2B-it | ~5,1B (base) | no disponible | Si | Gemma license (segun upstream) | Ninguna |
| Tane-MAIA-Gemma-4-9B-A3B-PLE-QAT | 9,07B total / 2,67B activos | no disponible | no disponible | Apache 2.0 | MoE upcycling + MTP + QAT |
| Tane-Archivist-Gemma-4-9B-A3B-PLE-QAT | 9,07B total / 2,67B activos | no disponible | no disponible | Apache 2.0 | MoE upcycling + MTP + QAT |

La comparativa directa con otros modelos abliterated de la misma categoria (por ejemplo variantes de Llama o Qwen) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de etapa intermedia: el autor indica explicitamente que no es un release para usuario final, sino un rootstock para las etapas 2 y 3 del pipeline Tane.
- Ablacion de rechazo: la reduccion de rechazos a 14/100 implica que el modelo puede responder a peticiones que el modelo base declinaria, con el consiguiente riesgo de contenido inapropiado o danino en produccion.
- Divergencia KL de 0,1731: aunque moderada, indica que el comportamiento no es identico al original; pueden aparecer degradaciones sutiles en tareas no relacionadas con el rechazo.
- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Alucinacion: no se publican evaluaciones de veracidad; al ser un fine-tune por intervencion en activaciones, el riesgo de alucinacion es el heredado de la base, sin datos especificos.
- Licencia: Apache 2.0, pero al derivar de Google Gemma 4 conviene revisar los terminos de uso de Gemma para asegurar el cumplimiento en uso comercial.
- Sesgos: no se documentan evaluaciones de sesgo en la model card.
- Contexto: la longitud de contexto no se especifica, lo que impide planificar despliegues con ventanas largas sin verificacion previa.
- Disponibilidad de cuantizaciones: el repositorio solo contiene safetensors; no hay GGUF ni versiones cuantizadas oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Project-Ikusei/Tane-Heretic-Gemma-4-E2B
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Hub de Project Ikusei: https://huggingface.co/Project-Ikusei
- Downstream Tane-Playwright: https://huggingface.co/Project-Ikusei/Tane-Playwright-Gemma-4-9B-A3B-PLE-QAT
- Downstream Tane-MAIA: https://huggingface.co/Project-Ikusei/Tane-MAIA-Gemma-4-9B-A3B-PLE-QAT
- Downstream Tane-Archivist: https://huggingface.co/Project-Ikusei/Tane-Archivist-Gemma-4-9B-A3B-PLE-QAT
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
