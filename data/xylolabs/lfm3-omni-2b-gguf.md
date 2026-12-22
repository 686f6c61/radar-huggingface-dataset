# Xylolabs/LFM3-Omni-2B-GGUF

## Resumen

LFM3-Omni-2B-GGUF es la version cuantizada en formato GGUF del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por Xylolabs. El modelo base, desarrollado por Liquid AI, procesa entradas de texto, imagen, video y audio y genera salida de texto; esta release concreta empaqueta los pesos en cuantizaciones GGUF para su ejecucion con llama.cpp, incluyendo un proyector multimodal (`mmproj`) y una matriz de importancia (`imatrix`) para mejorar la precision de las cuantizaciones de baja resolucion.

El modelo tiene 1.728.801.600 parametros (aproximadamente 1,73 mil millones) y esta orientado a despliegue en hardware modesto: segun la model card, cabe en GPUs de 6 GB o superiores y en Macs con Apple Silicon con hasta 32K de contexto usando la cuantizacion Q8_0 (1,85 GB de pesos mas 0,51 GB del proyector multimodal). La relevancia actual radica en que permite ejecutar un modelo omni-modal (texto, imagen, audio y video) en local con llama.cpp, sin depender de APIs externas.

La cuantizacion cubre un rango amplio de niveles, desde IQ1_S (0,487 GB) hasta Q8_0 (1,846 GB), con metricas de divergencia KL y acuerdo top-1 frente a los pesos BF16 del modelo base, lo que facilita elegir el compromiso entre tamano y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.728.801.600 (aproximadamente 1,73B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | hasta 32K (segun la model card, en Q8_0 con 6 GB+ de VRAM) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, MIX-Q2_K, IQ3_S, IQ3_M, MIX-Q3_K_M, MIX-IQ4_XS, IQ4_NL, Q4_K_S, MIX-Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (mas sidecar `mmproj` para multimodal e `imatrix.gguf`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LiquidAI/LFM3-Omni-2B (tipo de transformer, mecanismos de atencion, composicion del dataset de entrenamiento, numero de tokens o tecnicas de alineacion como RLHF o DPO). La model card de esta release se centra en el proceso de cuantizacion y en las instrucciones de ejecucion con llama.cpp, no en la arquitectura del modelo original.

Lo que si se documenta es el proceso de cuantizacion: se generan multiples niveles GGUF, algunos con prefijo `MIX-` (cuantizacion mixta por capas) y otros con cuantizacion estandar, todos evaluados frente a los pesos BF16 mediante divergencia KL y acuerdo top-1 en tres conjuntos (WikiText-2, chat y texto held-out). Se incluye un fichero `imatrix.gguf` de 3,66 MB que actua como matriz de importancia para guiar la cuantizacion. El proyector multimodal `mmproj-LFM3-Omni-2B-Q8_0.gguf` (0,507 GB) habilita la entrada de imagen, audio y video a traves de llama-mtmd-cli.

## Capacidades

- Generacion de texto a partir de entrada de texto.
- Comprension de imagen: descripcion y analisis de imagenes mediante `llama-mtmd-cli` con el sidecar `mmproj`.
- Comprension de audio: transcripcion y analisis de audio (por ejemplo, ficheros WAV).
- Comprension de video: soporte de entrada de video con llama.cpp b11960 o superior.
- Conversacion multi-turno (etiqueta `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no estan documentados).
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local multimodal en escritorio: ejecutar el modelo con llama.cpp en un portatil con GPU de 6 GB o un Mac con Apple Silicon permite tener un asistente que responde a preguntas sobre imagenes y audio sin conexion a Internet, usando Q8_0 (1,85 GB) o cuantizaciones menores si la VRAM es limitada.
- Transcripcion y resumen de audio en local: con `llama-mtmd-cli --audio audio.wav` se puede transcribir una grabacion y, en la misma llamada, pedir un resumen o extraer acciones, lo que resulta util para actas de reuniones o notas de voz sin enviar datos a terceros.
- Analisis de imagenes en flujos de documentacion tecnica: describir capturas de pantalla, diagramas o fotos de componentes y generar texto asociado, integrable en scripts de procesamiento por lotes con llama.cpp.
- Procesamiento de video para indexacion o etiquetado: con llama.cpp b11960 o superior, el modelo puede analizar clips y generar descripciones textuales que alimenten un indice de busqueda o un catalogo.
- Prototipado rapido de aplicaciones omni-modales: al ser un modelo de 1,73B en GGUF, sirve para validar pipelines de entrada multimodal (texto, imagen, audio, video) en entornos de desarrollo con recursos reducidos antes de escalar a modelos mayores.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local con llama.cpp, encaja en escenarios donde no se permite enviar imagenes o audio a servicios en la nube, como entornos sanitarios o industriales.
- Evaluacion de cuantizaciones para investigacion: la tabla de divergencia KL y acuerdo top-1 por cuantizacion permite estudiar el impacto de la cuantizacion en un modelo multimodal pequeno, usando los datos publicados en la model card como referencia.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.). Lo que si publica es una tabla de fidelidad de cuantizacion frente a los pesos BF16 del modelo base, con divergencia KL y acuerdo top-1 en WikiText-2, chat y texto held-out:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ1_S | 0,487 GB | 2,051563 | 40,333% | 1,829930 | 49,196% | 2,498844 | 33,029% |
| IQ1_M | 0,519 GB | 1,554722 | 47,132% | 1,385596 | 54,951% | 1,870710 | 41,784% |
| IQ2_XXS | 0,572 GB | 1,119619 | 55,039% | 0,806592 | 66,500% | 1,116875 | 54,588% |
| IQ2_XS | 0,616 GB | 0,836131 | 60,299% | 0,610352 | 70,451% | 0,787551 | 61,275% |
| IQ2_S | 0,628 GB | 0,722354 | 63,471% | 0,520628 | 73,304% | 0,659169 | 64,098% |
| IQ2_M | 0,671 GB | 0,557730 | 67,515% | 0,416430 | 75,716% | 0,503604 | 67,892% |
| IQ3_XXS | 0,750 GB | 0,418847 | 71,515% | 0,269015 | 80,402% | 0,348792 | 72,755% |
| MIX-Q2_K | 0,750 GB | 0,416730 | 71,574% | 0,266619 | 79,157% | 0,348904 | 72,824% |
| IQ3_S | 0,855 GB | 0,271185 | 76,701% | 0,177828 | 83,588% | 0,221168 | 78,412% |
| IQ3_M | 0,869 GB | 0,239733 | 77,926% | 0,144214 | 85,255% | 0,195874 | 79,971% |
| MIX-Q3_K_M | 0,873 GB | 0,151519 | 81,779% | 0,091064 | 86,951% | 0,130535 | 82,961% |
| MIX-IQ4_XS | 0,972 GB | 0,075819 | 86,794% | 0,051856 | 90,324% | 0,066053 | 87,294% |
| IQ4_NL | 1,049 GB | 0,102971 | 85,132% | 0,061573 | 90,382% | 0,076592 | 86,814% |
| Q4_K_S | 1,056 GB | 0,072354 | 87,490% | 0,043615 | 91,225% | 0,060388 | 88,029% |
| MIX-Q4_K_M | 1,071 GB | 0,049280 | 89,750% | 0,031278 | 92,667% | 0,041281 | 90,333% |
| Q5_K_M | 1,259 GB | 0,021820 | 92,902% | 0,013519 | 95,235% | 0,015880 | 93,951% |
| Q6_K | 1,428 GB | 0,008062 | 95,863% | 0,005255 | 96,971% | 0,007575 | 95,941% |
| Q8_0 | 1,846 GB | 0,002278 | 97,799% | 0,001543 | 98,431% | 0,002056 | 97,833% |

No se han publicado resultados de benchmarks de tareas (conocimiento, codigo, matematicas) en la informacion disponible. La model card remite a un fichero `BENCHMARKS.md` del repositorio para mas datos y rivales, cuyo contenido no esta incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: desde menos de 1 GB con IQ1_S (0,487 GB de pesos) hasta 1,85 GB con Q8_0, mas 0,51 GB del proyector multimodal `mmproj` en Q8_0 y el espacio de la cache KV segun contexto.
- GPU recomendadas: la model card indica que cabe en GPUs de 6 GB o superiores y en Macs con Apple Silicon; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas de 6 GB o superiores (por ejemplo, RTX 2060 6 GB, RTX 3060 6 GB/12 GB, RTX 4060 8 GB) usando Q8_0 con hasta 32K de contexto segun la model card; cuantizaciones menores (Q4_K_M, IQ3_M) reducen aun mas el requisito.
- Opciones de despliegue: llama.cpp (requiere b11941 o superior para texto, imagen y audio; b11960 o superior para video), con los binarios `llama-cli` y `llama-mtmd-cli`. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints, aunque no se detallan servidores concretos (vLLM, Ollama, TGI: no disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card menciona que el fichero `BENCHMARKS.md` del repositorio incluye "rivales", pero su contenido no esta disponible en esta ficha.

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-GGUF (Xylolabs) | 1,73B | hasta 32K | texto, imagen, audio, video (entrada); texto (salida) | LFM Open License v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-Omni-2B (base) | 1,73B | no disponible | texto, imagen, audio, video (entrada); texto (salida) | LFM Open License v1.0 | pesos originales en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la informacion proporcionada no documenta sesgos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: no disponible; no se aportan evaluaciones de fiabilidad factual.
- Limitaciones de contexto o idioma: no se documentan los idiomas soportados; el contexto maximo citado (32K) esta asociado a la configuracion Q8_0 en hardware de 6 GB o superior, por lo que en cuantizaciones menores o hardware mas ajustado el contexto practico puede ser menor.
- Restricciones de licencia: la licencia es LFM Open License v1.0, no una licencia permisiva estandar (Apache 2.0, MIT); antes de uso comercial es necesario revisar los terminos del fichero LICENSE y las obligaciones de atribucion recogidas en NOTICE.
- Dependencia de version de llama.cpp: el soporte multimodal exige llama.cpp b11941 o superior (texto, imagen, audio) y b11960 o superior (video); versiones anteriores no funcionaran correctamente con las entradas multimodales.
- Fidelidad de cuantizacion: las cuantizaciones de muy baja resolucion (IQ1_S, IQ1_M, IQ2_XXS) muestran una divergencia KL alta y un acuerdo top-1 bajo (por ejemplo, IQ1_S: 40,333% en WikiText-2), por lo que no son adecuadas para tareas que requieran precision; para produccion conviene Q5_K_M o superior.
- Salida solo de texto: aunque el modelo acepta imagen, audio y video como entrada, la salida es exclusivamente textual segun la model card.
- Repositorio de 17,7 GB: el repositorio completo aloja todas las cuantizaciones, por lo que conviene descargar solo el fichero GGUF y el `mmproj` necesarios.
- Estado del modelo: los likes son 0 y no se documenta pipeline; la informacion sobre rendimiento en tareas reales es escasa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/LFM3-Omni-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Paper referenciado en los tags (arXiv 2612.00514): https://arxiv.org/abs/2612.00514
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp release b11941: https://github.com/ggml-org/llama.cpp/releases/tag/b11941
- llama.cpp release b11960: https://github.com/ggml-org/llama.cpp/releases/tag/b11960
- Documentacion de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Consola de Liquid AI: https://console.liquid.ai/dashboard
- Playground de Liquid AI: https://playground.liquid.ai/talk
- Ficheros de licencia y atribucion del repo: LICENSE y NOTICE en https://huggingface.co/Xylolabs/LFM3-Omni-2B-GGUF
