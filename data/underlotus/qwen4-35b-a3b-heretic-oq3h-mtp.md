# underlotus/Qwen4-35B-A3B-Heretic-oQ3h-mtp

## Resumen

Qwen4-35B-A3B-Heretic-oQ3h-mtp es una cuantización de precisión mixta en formato MLX del modelo darrellbest/Qwen4-35B-A3B-Heretic, que a su vez deriva del Qwen4-35B-A3B oficial de Alibaba. El autor de esta conversión es el usuario underlotus, que emplea la herramienta oMLX (v0.8.6rc1) para generar pesos optimizados para Apple Silicon. El resultado es un modelo multimodal (image-text-to-text) de arquitectura MoE con 28.149 millones de parámetros almacenados, pensado para ejecutarse en hardware de Apple con memoria unificada.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una cuantización agresiva de 3 bits empaquetada (oQh) en el backbone, la preservación de la torre de visión y de la cabeza MTP (multi-token prediction), y una tabla de embeddings N-gram en 4 bits que por sí sola ocupa 11.92 GiB. El modelo conserva el modo de razonamiento configurable (reasoning_effort con valores xhigh, high, low y off) y las etiquetas think del Qwen4 original.

El modelo base incorpora el sufijo "Heretic", que en el ecosistema de modelos abiertos suele indicar un ajuste orientado a reducir rechazos o restricciones de contenido (uncensored). La licencia es Apache 2.0, heredada del modelo original. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una publicación muy reciente o de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision y cabeza MTP; pesos en formato MLX |
| Parametros totales | 28.149.086.867 (28.149B almacenados) |
| Parametros activos | No disponible (el nombre indica A3B, es decir, aproximadamente 3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precisión mixta oQ3h: affine 4/5/6/8 bits, BF16, U32 empaquetado (oQh 3-bit) y N-gram affine 4-bit grupo 32 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura qwen4_moe del Qwen4-35B-A3B original: un transformer con mezcla de expertos, torre de vision para entrada de imagenes y una cabeza MTP (multi-token prediction) que permite decodificacion especulativa interna. Esta conversión no reentrena el modelo, sino que aplica una cuantizacion de precision mixta calibrada con el dataset oqe_code_multilingual (1024 x 512 tokens adaptativos, 785 entradas de imatrix). La distribucion de bits asigna 4 bits a un 4.023% de los elementos, 5 bits al 1.226%, 6 bits al 2.286%, 8 bits al 5.469% combinado y BF16 al 1.781%, mientras que el 12.457% se empaqueta en U32 con pesos oQh de 3 bits y el 72.757% corresponde a la tabla N-gram en 4 bits.

La innovacion principal de esta version es la preservacion de componentes que suelen perderse en cuantizaciones agresivas: la torre de vision (0.447B parametros, 0.832 GiB), la cabeza MTP (0.859B, 0.458 GiB) y la tabla N-gram PLE en 4 bits (20.480B elementos, 11.921 GiB). Ademas, el autor restaura el valor por defecto de reasoning_effort a "high" (el upstream usaba "xhigh") en encoding_qwen4.py y en la plantilla de chat, manteniendo operativos los modos xhigh, high, low y off, asi como enable_thinking=False. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el proceso de RLHF o DPO del modelo original.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable mediante reasoning_effort (xhigh, high, low, off) y desactivacion explicita con enable_thinking=False.
- Procesamiento de imagenes y texto (pipeline image-text-to-text) gracias a la torre de vision preservada.
- Decodificacion multi-token mediante la cabeza MTP, orientada a acelerar la inferencia.
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- Ajuste "Heretic" orientado a reducir rechazos de contenido (uncensored), segun las etiquetas del repositorio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el peso total de 28.74 GiB permiten ejecutar el modelo en Macs con memoria unificada de 32 GB o superior, usando oMLX como runtime.
- Analisis de documentos con imagenes: la torre de vision preservada permite procesar capturas, diagramas o paginas escaneadas junto a instrucciones de texto en un mismo prompt.
- Razonamiento con control de esfuerzo: en tareas que requieren pocas respuestas, el modo low o enable_thinking=False reduce coste computacional; en tareas complejas, el modo high activa cadenas de razonamiento mas largas.
- Generacion de codigo y texto tecnico en ingles o chino: el calibrado con oqe_code_multilingual sugiere cierta especializacion en codigo multilingue, aunque no se publican benchmarks que lo confirmen.
- Prototipado de asistentes conversacionales sin censura: el ajuste Heretic resulta adecuado para entornos de investigacion que necesitan estudiar respuestas del modelo sin filtros adicionales, siempre con las advertencias de la seccion de limitaciones.
- Experimentacion con decodificacion especulativa: la cabeza MTP permite medir el impacto del multi-token prediction en latencia y throughput dentro de oMLX.
- Despliegue en entornos con requisito de codigo remoto: el modelo exige Trust Remote Code por su tokenizer y processor personalizados, lo que encaja en pipelines controlados de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 28.74 GiB (30.86 GB) en total, divididos en 16.82 GiB para backbone, vision y MTP, y 11.92 GiB para la tabla N-gram PLE en 4 bits.
- Hardware objetivo: Apple Silicon con memoria unificada; se recomienda un minimo de 32 GB para cargar el modelo completo con margen para el contexto y el runtime.
- GPU NVIDIA (A100, H100, RTX 4090): no disponible, ya que el formato es MLX y no se documenta conversion a CUDA en la informacion.
- Opciones de despliegue: oMLX (runtime indicado por el autor, version v0.8.6rc1 o superior) con Trust Remote Code activado. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.
- Variante alternativa: underlotus/Qwen4-35B-A3B-Heretic-oQ4e-mtp ocupa 32.80 GiB (35.22 GB) totales, con backbone de 20.88 GiB, para equipos con mas memoria.

## Comparativa con modelos similares

| Modelo | Parametros almacenados | Contexto | Licencia | Formato | Memoria total |
|---|---|---|---|---|
| underlotus/Qwen4-35B-A3B-Heretic-oQ3h-mtp | 28.149B | No disponible | Apache 2.0 | MLX safetensors | 28.74 GiB |
| underlotus/Qwen4-35B-A3B-Heretic-oQ4e-mtp | No disponible | No disponible | Apache 2.0 | MLX safetensors | 32.80 GiB |
| darrellbest/Qwen4-35B-A3B-Heretic | No disponible | No disponible | Apache 2.0 | No disponible | No disponible |

No se dispone de datos de rendimiento comparado con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste Heretic reduce los rechazos de contenido, lo que incrementa el riesgo de generar respuestas inapropiadas o daninas; no se recomienda su uso directo en produccion orientada al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad.
- Cobertura idiomatica limitada a ingles y chino; el rendimiento en castellano no esta validado.
- La cuantizacion de 3 bits en el backbone (U32 empaquetado) puede degradar la calidad respecto al modelo original; no se publican metricas de perdida por cuantizacion.
- Requiere Trust Remote Code por el tokenizer y processor personalizados, lo que implica ejecutar codigo del repositorio y aumenta la superficie de riesgo en entornos no controlados.
- El formato MLX limita el despliegue a Apple Silicon; no se documenta compatibilidad con CUDA, ROCm ni runtimes alternativos.
- El repositorio presenta 0 descargas y 0 likes, sin validacion comunitaria conocida.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del ajuste Heretic en dominios regulados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/underlotus/Qwen4-35B-A3B-Heretic-oQ3h-mtp
- Modelo base cuantizado: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ4e: https://huggingface.co/underlotus/Qwen4-35B-A3B-Heretic-oQ4e-mtp
- Herramienta de cuantizacion oMLX: https://github.com/jundot/omlx
