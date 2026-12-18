# yuanhau/Qwen2.5-32B-Instruct-VortexQ

## Resumen

VortexQ es un formato de compresión de pesos de ultra bajo bit desarrollado por yuanhau (con el motor y compresor publicados en el repositorio `hpware/vortexq`). Esta ficha corresponde a la variante VortexQ v2 Turbo aplicada a Qwen2.5-32B-Instruct, el modelo de 32.500 millones de parámetros de Qwen (Alibaba). El resultado es un artefacto `.vxq` de 6,58 GiB que comprime los 65,5 GB del checkpoint BF16 original con una ratio de 9,95x.

La relevancia de esta publicación no está en el modelo base, sino en la técnica: VortexQ combina cuantización vectorial con transformadas de Walsh-Hadamard y una caché KV de 3 bits (TurboQuant), lo que permite ejecutar un modelo de 32B en una GPU de consumo de 12 GB como la RTX 3060 con un contexto de 16.384 tokens, ocupando 8,49 GiB de VRAM y alcanzando 30,87 tok/s en decodificación. Es un ejemplo de ingeniería de inferencia orientada a reducir la huella de memoria en hardware asequible.

El modelo es de generación de texto, con soporte declarado para inglés y chino, y se distribuye bajo licencia Apache 2.0. No es un modelo nuevo: hereda íntegramente las capacidades del Qwen2.5-32B-Instruct original, con la degradación de calidad implícita en una cuantización de muy pocos bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), pesos comprimidos con VortexQ v2 Turbo (cuantizacion vectorial + Walsh-Hadamard + KV cache TurboQuant de 3 bits) |
| Parametros totales | 32.500 millones (32B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens en el benchmark publicado (contexto nativo de Qwen2.5-32B-Instruct: 131.072 tokens; no confirmado en formato `.vxq`) |
| Tipos de cuantizacion | Ultra-low-bit VortexQ v2 Turbo (`.vxq`, 6,58 GiB, 9,95x sobre BF16); KV cache de 3 bits |
| Idiomas soportados | Ingles y chino (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.vxq` (formato propietario del motor VortexQ); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-32B-Instruct, un transformer decoder-only denso de 32B parámetros entrenado por Qwen con un pipeline que incluye preentrenamiento sobre datos multilingües (inglés y chino principalmente) y ajuste posterior con instrucciones y preferencias. La model card de esta publicación no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; esos datos pertenecen a la documentación del modelo base, no a esta ficha.

La innovación técnica reside en la capa de compresión. VortexQ v2 Turbo aplica cuantización vectorial sobre los pesos y una transformada de Walsh-Hadamard para redistribuir la energía de las activaciones antes de cuantizar, reduciendo el error de reconstrucción a muy bajo bit. El motor de inferencia es un binario C++17/CUDA de 1,3 MB escrito desde cero, que integra además TurboQuant para la caché KV a 3 bits, lo que explica que el contexto de 16.384 tokens solo consuma unos 1,9 GiB adicionales sobre los 6,58 GiB de pesos. La model card indica que el artefacto se construyó con "Gemini 4 Neon", sin más detalle sobre el proceso de compresión.

## Capacidades

- Generación de texto en inglés y chino, heredada de Qwen2.5-32B-Instruct.
- Razonamiento, matemáticas y generación de código, capacidades propias del modelo base.
- Soporte de tool calling y function calling (característica de la familia Qwen2.5-Instruct; no verificada específicamente en el artefacto `.vxq`).
- Razonamiento multi-paso y uso en agentes, sujeto a la degradación por cuantización.
- Instrucciones en formato chat, con la plantilla de Qwen2.5.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) en esta publicación.

## Casos de uso

- Inferencia local de un modelo de 32B en GPU de consumo: con 8,49 GiB de VRAM a contexto 16.384, cabe en una RTX 3060 12 GB, una RTX 4070 o una RTX 4060 Ti 16 GB, lo que permite ejecutar un modelo de clase 32B en equipos domésticos o estaciones de trabajo modestas.
- Prototipado de asistentes conversacionales en inglés o chino: la ventana de 16.384 tokens permite mantener conversaciones multi-turno con historial extenso sin salir de una GPU de 12 GB.
- Evaluación de técnicas de cuantización: el repositorio VortexQ y este artefacto sirven como caso de estudio reproducible para medir el impacto de la cuantización vectorial ultra-bajo-bit frente a formatos como GGUF Q4_K_M o AWQ.
- Generación de código en entornos con recursos limitados: el modelo base rinde bien en tareas de programación, y la compresión permite usarlo en portátiles con GPU dedicada para autocompletado o revisión de código sin depender de la nube.
- Educación e investigación sobre inferencia eficiente: el motor C++/CUDA de 1,3 MB y el formato `.vxq` son un ejemplo didáctico de cómo diseñar un runtime de inferencia con caché KV comprimida.
- Despliegue en edge o sistemas embebidos con GPU: la huella de 6,58 GiB de pesos abre la puerta a plataformas como Jetson Orin de 16 GB o 32 GB, aunque no hay benchmarks publicados en esas plataformas.

## Benchmarks y rendimiento

Los únicos datos publicados son de rendimiento de inferencia en una NVIDIA RTX 3060 12 GB (`sm_86`):

| Metrica | Valor |
|---|---|
| Tamano del archivo de modelo | 6,58 GiB (`Qwen2.5-32B-Instruct-vxq2-ultra.vxq`, 9,95x sobre BF16) |
| VRAM total en GPU (ctx=16384, KV de 3 bits) | 8,49 / 11,63 GiB |
| Velocidad de prefill | 33,5 tok/s |
| Velocidad de decode | 30,87 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. No hay datos que permitan cuantificar la pérdida de precisión respecto al Qwen2.5-32B-Instruct en BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,49 GiB con contexto de 16.384 tokens y caché KV de 3 bits (dato medido en RTX 3060 12 GB). Los pesos solos ocupan 6,58 GiB.
- GPU recomendadas: RTX 3060 12 GB (benchmark oficial), RTX 4070 / 4070 Ti (12 GB), RTX 4060 Ti 16 GB, RTX 4080 / 4090 (16-24 GB), A100, H100. Cualquier GPU con al menos 9-10 GB de VRAM libre y soporte CUDA `sm_86` o superior.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más. No cabe en GPU de 8 GB con contexto de 16.384 tokens.
- Opciones de despliegue: exclusivamente el motor VortexQ (`hpware/vortexq`), compilado con `make dense ARCH=sm_86`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.vxq` es propietario.
- Latencia y throughput: 33,5 tok/s de prefill y 30,87 tok/s de decode en RTX 3060 12 GB con contexto 16.384. No hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-32B-Instruct (BF16) | 32B | 131.072 tokens | safetensors, ~65,5 GB | Apache 2.0 | Hugging Face, amplio soporte (vLLM, TGI, llama.cpp) |
| Qwen2.5-32B-Instruct-VortexQ (este) | 32B | 16.384 tokens en benchmark | `.vxq`, 6,58 GiB | Apache 2.0 | Solo motor VortexQ |
| Qwen2.5-32B-Instruct GGUF Q4_K_M (referencia de la comunidad) | 32B | Hasta 131.072 tokens | GGUF, ~20 GB | Apache 2.0 | llama.cpp, Ollama, LM Studio |
| Qwen2.5-14B-Instruct (BF16) | 14B | 131.072 tokens | safetensors, ~28 GB | Apache 2.0 | Hugging Face, amplio soporte |

La ventaja de VortexQ es la huella de memoria: 6,58 GiB frente a ~20 GB de un GGUF Q4_K_M o 65,5 GB en BF16. La desventaja es el ecosistema: solo funciona con el motor VortexQ, mientras que GGUF y safetensors tienen soporte universal. No hay datos de calidad que permitan comparar la degradación de VortexQ frente a Q4_K_M.

## Limitaciones y advertencias

- La cuantización ultra-bajo-bit introduce degradación de calidad no cuantificada: no hay benchmarks de precisión publicados, por lo que el impacto en razonamiento, código y matemáticas es desconocido.
- El formato `.vxq` es propietario y solo lo soporta el motor VortexQ; no es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- El contexto verificado es de 16.384 tokens; no se confirma que el contexto nativo de 131.072 tokens de Qwen2.5-32B-Instruct esté disponible en este artefacto.
- Idiomas declarados: inglés y chino. El rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente al modelo base, potencialmente amplificado por la compresión.
- La model card no documenta sesgos conocidos ni evaluación de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card menciona que se construyó con "Gemini 4 Neon" sin detallar el procedimiento: la reproducibilidad de la compresión no está garantizada.
- Licencia Apache 2.0: permite uso comercial, pero el motor VortexQ debe revisarse por separado para confirmar sus términos.
- En producción, la ausencia de benchmarks de calidad y de soporte en frameworks estándar supone un riesgo operativo significativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuanhau/Qwen2.5-32B-Instruct-VortexQ
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Motor y compresor VortexQ: https://github.com/hpware/vortexq
