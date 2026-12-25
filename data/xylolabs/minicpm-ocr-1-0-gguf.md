# Xylolabs/MiniCPM-OCR-1.0-GGUF

## Resumen

MiniCPM-OCR-1.0-GGUF es la distribucion en formato GGUF, cuantizada con imatrix por Xylolabs, del modelo openbmb/MiniCPM-OCR-1.0, un modelo multimodal de tipo image-text-to-text especializado en OCR y comprension de documentos. El modelo original lo desarrolla OpenBMB dentro de la familia MiniCPM-V/o y esta orientado al analisis de documentos centrados en texto: texto plano, tablas, formulas, graficos, sellos y extraccion de informacion estructurada.

El paquete incluye pesos cuantizados en multiples niveles (desde Q3_K_M hasta Q8_0), con ficheros entre 0.46 GB y 0.82 GB, mas un proyector de vision separado `mmproj-MiniCPM-OCR-1.0-Q8_0.gguf` de 0.62 GB. La arquitectura exacta, la longitud de contexto y los idiomas no se detallan en la informacion disponible; los metadatos del Hub indican 752.167.744 parametros para los pesos completos, mientras que la model card del modelo base menciona "1.3B" y lo situa en la familia MiniCPM-V/o.

Su relevancia practica radica en que permite ejecutar un modelo de documento-parsing en hardware modesto mediante llama.cpp, con metricas publicadas de divergencia KL frente al modelo BF16 por cada cuantizacion, lo que facilita elegir el compromiso tamano/precision. El repo tiene 1.732 descargas y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal image-text-to-text de la familia MiniCPM-V/o; detalle de capas y atencion no disponible) |
| Parametros totales | 752.167.744 (metadatos del Hub sobre los pesos convertidos); la model card del modelo base indica "1.3B" |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M (cuantizacion imatrix); proyector de vision mmproj en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye mmproj-MiniCPM-OCR-1.0-Q8_0.gguf, 0.62 GB) |

## Arquitectura y entrenamiento

Los datos disponibles no especifican la arquitectura interna del modelo (numero de capas, tipo de atencion, mecanismo de fusion de vision). Si se indica que es un modelo multimodal image-text-to-text de la familia MiniCPM-V/o de OpenBMB, especializado en OCR y comprension de documentos, y que el repositorio contiene pesos GGUF convertidos y cuantizados a partir de openbmb/MiniCPM-OCR-1.0 (commit `883ca368d1`).

La conversion emplea cuantizacion imatrix, con un fichero de proyector de vision independiente en Q8_0. La model card de Xylolabs documenta la precision de cada nivel de cuantizacion midiendo divergencia KL frente al modelo BF16 sobre WikiText-2, chat y texto reservado (held-out), en NVIDIA H200 con llama.cpp (b13270, `-ngl 99`). No se detallan datos de entrenamiento (numero de tokens, composicion del dataset) ni si el modelo base utilizo RLHF o DPO.

## Capacidades

- Comprension de imagenes y documentos con salida de texto (pipeline image-text-to-text).
- Parsing de documentos centrados en texto: texto, tablas, formulas, graficos y sellos, segun la descripcion del modelo base.
- Extraccion de informacion estructurada a partir de capturas reales de documentos.
- Conversacion multimodal multi-turno (el repositorio incluye el tag `conversational`).
- Uso mediante llama.cpp con la herramienta `llama-mtmd-cli` y fichero mmproj separado.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades de razonamiento, codigo, tool calling, agentes, audio o modo de pensamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion de facturas y tickets: el modelo se usaria cargando una imagen con `llama-mtmd-cli --mmproj ... --image` y pidiendo una salida estructurada de campos (fecha, importes, NIF); es adecuado porque el modelo base esta especializado en extraccion de informacion de documentos reales.
- Parsing de tablas en PDFs escaneados: se convertiria la pagina a imagen y se solicitaria la tabla en Markdown o CSV; el modelo base declara capacidad sobre tablas dentro de su enfoque documental.
- Procesamiento de formularios administrativos en lotes: con cuantizaciones Q4_K_M (0.56 GB) o IQ4_XS (0.49 GB) se puede desplegar en servidores sin GPU dedicada mediante llama.cpp y procesar imagenes secuencialmente.
- Extraccion de formulas matematicas de articulos cientificos escaneados: el modelo base declara soporte de formulas, y la imagen se pasa directamente al proyector de vision.
- Digitalizacion de documentos con sellos y anotaciones: el modelo base menciona sellos entre los elementos que procesa, util en archivos historicos o documentos oficiales.
- OCR en entorno privado sin salida de datos: los pesos Apache 2.0 y el despliegue con llama.cpp o el contenedor Docker oficial permiten ejecutar el reconocimiento dentro de la red local sin enviar imagenes a APIs externas.
- Integracion en aplicaciones iOS offline: la documentacion del modelo base referencia un demo iOS de parsing de documentos, lo que abre el uso en captura de documentos en dispositivo.
- Preprocesado para RAG documental: el texto extraido por el modelo puede alimentar un indice vectorial; la cuantizacion Q8_0 (0.82 GB, Top-1 del 97.55 %) reduce la perdida frente a BF16 cuando la fidelidad del texto extraido es critica.

## Benchmarks y rendimiento

La model card de Xylolabs publica divergencia KL y acuerdo Top-1 frente a BF16, medidos en NVIDIA H200 con llama.cpp (b13270, `-ngl 99`) sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Fichero | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | MiniCPM-OCR-1.0-Q8_0.gguf | 0.82 GB | 0.00193 | 0.00210 | 0.00280 | 0.00227 | 97.55 % |
| Q6_K | MiniCPM-OCR-1.0-Q6_K.gguf | 0.75 GB | 0.00370 | 0.00391 | 0.00457 | 0.00406 | 96.85 % |
| Q5_K_M | MiniCPM-OCR-1.0-Q5_K_M.gguf | 0.62 GB | 0.01112 | 0.01138 | 0.01358 | 0.01202 | 94.44 % |
| Q5_K_S | MiniCPM-OCR-1.0-Q5_K_S.gguf | 0.59 GB | 0.01551 | 0.01716 | 0.02078 | 0.01781 | 93.49 % |
| Q4_K_M | MiniCPM-OCR-1.0-Q4_K_M.gguf | 0.56 GB | 0.03054 | 0.03524 | 0.03816 | 0.03465 | 91.03 % |
| Q4_K_S | MiniCPM-OCR-1.0-Q4_K_S.gguf | 0.52 GB | 0.03956 | 0.04878 | 0.05114 | 0.04649 | 89.40 % |
| IQ4_XS | MiniCPM-OCR-1.0-IQ4_XS.gguf | 0.49 GB | 0.05877 | 0.06873 | 0.07296 | 0.06682 | 87.61 % |
| Q3_K_M | MiniCPM-OCR-1.0-Q3_K_M.gguf | 0.46 GB | 0.10252 | 0.13136 | 0.12371 | 0.11920 | 84.15 % |

Respecto al modelo base, la model card afirma una puntuacion de **93.68 en Real5-OmniDocBench**, benchmark de parsing de documentos reales, y lo describe como estado del arte en esa tarea; la puntuacion aparece truncada en el extracto disponible. No se publican en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar para este modelo.

## Requisitos de hardware

- VRAM estimada: los pesos van de 0.46 GB (Q3_K_M) a 0.82 GB (Q8_0); sumando el proyector de vision Q8_0 (0.62 GB), el conjunto ocupa aproximadamente entre 1.1 GB y 1.5 GB, mas la memoria de contexto y las activaciones.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 4090) usando cuantizaciones de Q4_K_M a Q8_0.
- Tambien es viable en CPU pura con llama.cpp por el tamano reducido de los ficheros.
- Despliegue: llama.cpp (`llama-mtmd-cli` con `--mmproj`), Ollama, vLLM, SGLang y una imagen Docker oficial segun la documentacion del modelo base; el repo es compatible con endpoints.
- Latencia y throughput: no disponibles; la medicion de precision se hizo en H200 con `-ngl 99`, pero no se publican tiempos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables (contexto, rendimiento, licencia) en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencias de la misma familia, la model card enlaza openbmb/MiniCPM-OCR-1.0 (modelo base en BF16) y openbmb/MiniCPM-OCR-1.0-DSpark.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos clave |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM-OCR-1.0-GGUF | 752.167.744 (Hub) | No disponible | Apache 2.0 | GGUF (Q3_K_M a Q8_0) | KL media 0.00227 en Q8_0, Top-1 97.55 % |
| openbmb/MiniCPM-OCR-1.0 | 1.3B segun model card | No disponible | Apache 2.0 | No disponible | 93.68 en Real5-OmniDocBench segun model card |
| openbmb/MiniCPM-OCR-1.0-DSpark | No disponible | No disponible | No disponible | No disponible | Variante enlazada por el autor del modelo base |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos generativos de OCR; las cuantizaciones bajas (Q3_K_M, IQ4_XS) muestran una divergencia KL notablemente mayor (0.11920 y 0.06682 de media) y un Top-1 de 84.15 % y 87.61 %, por lo que en extraccion estructurada critica conviene Q5_K_M o superior.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no se indican en la informacion disponible; no se debe asumir cobertura multilingue sin verificarla.
- El aviso del propio autor recomienda usar cuantizaciones por debajo de 4.5 bits por peso (IQ4_XS, Q3_K_M) solo en entornos con memoria limitada.
- Requiere cargar el fichero mmproj separado (Q8_0, 0.62 GB) para obtener el comportamiento multimodal; sin el, la entrada de imagen no funcionaria.
- Licencia Apache 2.0 con fichero NOTICE que debe revisarse al redistribuir; los pesos derivan de openbmb/MiniCPM-OCR-1.0.
- El repositorio arrastra la documentacion del modelo base; conviene verificar que las instrucciones de despliegue (vLLM, SGLang, Docker) se refieren a los pesos BF16 originales y no directamente a estos GGUF.
- Algunas afirmaciones de la model card (por ejemplo, estado del arte en Real5-OmniDocBench) estan truncadas en la informacion disponible y deben consultarse en la fuente original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/MiniCPM-OCR-1.0-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Variante DSpark: https://huggingface.co/openbmb/MiniCPM-OCR-1.0-DSpark
- GitHub de MiniCPM-OCR: https://github.com/OpenBMB/MiniCPM-OCR
- GitHub de MiniCPM-V/o: https://github.com/OpenBMB/MiniCPM-V
- Logotipo y activos de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de despliegue: https://github.com/OpenBMB/MiniCPM-OCR/blob/main/docs/minicpm_ocr_tutorial_en.md
- Skill para agentes: https://github.com/OpenBMB/MiniCPM-OCR/blob/main/docs/SKILL_en.md
- Demo iOS: https://github.com/OpenBMB/MiniCPM-V-Apps/blob/main/README.md#11-ios-demo
- Playground (global): https://platform.modelbest.ai/console/playground/document-parse
- Playground (China): https://platform.modelbest.cn/console/playground/document-parse
- Documentacion de API (global): https://platform.modelbest.ai/console/docs/api/document-parse
- Documentacion de API (China): https://platform.modelbest.cn/console/docs/api/document-parse
- Discord: https://discord.gg/JE8KQqtdn
- Benchmark detallado del repo: https://huggingface.co/Xylolabs/MiniCPM-OCR-1.0-GGUF/blob/main/BENCHMARKS.md
- Datos brutos de precision: https://huggingface.co/Xylolabs/MiniCPM-OCR-1.0-GGUF/blob/main/accuracy-by-size.csv
