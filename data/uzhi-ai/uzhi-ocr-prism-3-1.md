# Uzhi-AI/Uzhi-OCR-Prism-3.1

## Resumen

Uzhi-OCR Prism 3.1 es un modelo vision-language compacto de 1.415 millones de parametros (1,2B en la nomenclatura del autor) especializado en parsing de documentos, desarrollado por Uzhi AI (优智科技). Se construye sobre la base abierta TeleOCR, combinando un ViT dinamico de Qwen2.5-VL con un decoder Qwen3-0.6B, y realiza parsing end-to-end en dos etapas: deteccion de layout y orden de lectura en la primera, y decodificacion de texto, tablas multinivel y formulas LaTeX en la segunda, sin detectores de layout externos ni adaptadores LoRA obligatorios.

Su relevancia actual radica en que ofrece un pipeline completo de document parsing (PDF a Markdown, tablas, graficos, diagramas Mermaid) en un unico checkpoint Apache-2.0 de solo 2,8 GB, ejecutable tanto en GPUs NVIDIA CUDA como en NPUs Huawei Ascend 910B sin conversion de pesos. Esto lo posiciona como una alternativa ligera y desplegable en entornos con hardware heterogeneo, donde modelos de mayor tamano resultan costosos.

El modelo esta pensado para escenarios de produccion con vLLM 0.11.2 y un preset opcional de alta precision (TTS) que activa MBR Best-of-4 para formulas y zoom por incertidumbre en texto, ademas de hooks Multi-LoRA para especialistas de graficos y diagramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language de dos etapas: ViT dinamico Qwen2.5-VL + decoder Qwen3-0.6B (base TeleOCR) |
| Parametros totales | 1.415.072.768 (1,2B segun el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el autor no detalla cuantizaciones) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 2.830.223.482 bytes) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de dos etapas sobre un backbone vision-language: un ViT dinamico de Qwen2.5-VL procesa la imagen y un decoder Qwen3-0.6B genera la salida. En la etapa 1 la pagina completa se redimensiona a 1036x1036 (BICUBIC) y se le pide al modelo que analice el layout con el prompt "Analyze the image layout.", produciendo deteccion de regiones y orden de lectura. En la etapa 2 cada region detectada se recorta de la pagina original en alta resolucion y se decodifica de forma independiente para obtener texto, tablas fusionadas multinivel, formulas LaTeX, codigo y diagramas Mermaid.

El entrenamiento se realiza sobre la base abierta Apache-2.0 TeleOCR (ecosistema Qwen2.5-VL / Qwen3) por parte de Uzhi AI. El autor declara explicitamente que no se incluyeron muestras de OmniDocBench en los datos de entrenamiento. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Como innovaciones tecnicas destacan el preset TTS de alta precision (Formula multi-scale MBR Best-of-4, zoom CJK de formulas y zoom de texto condicionado por logprob con umbrales -0.38 / 0.10) y el soporte Multi-LoRA opcional para especialistas de graficos y diagramas con adaptadores de +78 MB y rango 128.

## Capacidades

- Parsing de documentos end-to-end: deteccion de layout, orden de lectura y extraccion de contenido en una sola pasada sobre el checkpoint.
- Conversion de PDF a Markdown con estructura preservada.
- Extraccion de tablas multinivel fusionadas.
- Reconocimiento de formulas matematicas en LaTeX, con modo de alta precision opcional.
- Conversion de graficos a tablas (chart-to-table) mediante el especialista LoRA opcional.
- Generacion de diagramas en formato Mermaid, con especialista LoRA opcional.
- Reconocimiento de codigo dentro de documentos.
- Soporte bilingue ingles y chino (CJK).
- Modo de alta precision (TTS) activable con un unico interruptor para formulas y texto.
- Servido via vLLM en NVIDIA CUDA y Huawei Ascend 910B con los mismos pesos.
- Hooks Multi-LoRA para adaptadores PEFT personalizados o de empresa.

## Casos de uso

- Digitalizacion masiva de archivos PDF: el pipeline de dos etapas permite procesar lotes de documentos convirtiendolos a Markdown estructurado, con deteccion automatica de layout y orden de lectura sin necesidad de un detector externo.
- Extraccion de tablas financieras y tecnicas: la etapa 2 decodifica tablas multinivel fusionadas a partir de recortes en alta resolucion, adecuada para informes anuales, balances y documentacion tecnica con estructuras complejas.
- Conversion de articulos cientificos a Markdown con formulas: el preset TTS con MBR Best-of-4 para formulas LaTeX mejora la fidelidad en papers con notacion matematica densa.
- Generacion de documentacion a partir de diagramas: el especialista LoRA de diagramas convierte esquemas visuales a Mermaid, util para equipos que mantienen documentacion como codigo.
- Procesamiento en infraestructura Huawei Ascend: al ejecutarse sin conversion de pesos en NPUs Ascend 910B mediante vLLM-Ascend 0.23.0, encaja en despliegues empresariales con hardware no NVIDIA.
- Digitalizacion de documentos en chino e ingles: el soporte bilingue con zoom CJK especifico permite abordar corpus mixtos en ambos idiomas.
- Extraccion de datos de graficos: el especialista chart-to-table convierte graficos de barras, lineas y sectores en tablas estructuradas para su posterior analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las puntuaciones oficiales se publicaran una vez verificadas de forma independiente y listadas por los mantenedores del benchmark; los comandos de reproduccion estan documentados en docs/evaluation.md del repositorio de GitHub.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 ocupan aproximadamente 2,83 GB; con overhead de KV cache y activaciones, se estima un consumo en torno a 6-10 GB en BF16, aunque el autor no publica cifras oficiales.
- GPU recomendadas: NVIDIA con CUDA (entorno Linux soportado, vLLM 0.11.2) y Huawei Ascend 910B con vLLM-Ascend 0.23.0.
- Cabe en GPU consumer: si, por el tamano de pesos (2,8 GB en BF16) es viable en GPUs consumer con suficiente VRAM; el autor no especifica modelos concretos.
- Opciones de despliegue: vLLM 0.11.2 en CUDA, vLLM-Ascend 0.23.0 en Ascend 910B, y el paquete Python uzhi-ocr con scripts launch_vllm.sh y launch_vllm_ascend.sh; el servidor uzhi-ocr-serve usa por defecto single-pass rapido (enable_tts=false).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Uzhi-OCR Prism 3.1 | 1,2B (1.415.072.768) | no disponible | Apache-2.0 | Dos etapas, CUDA y Ascend, Multi-LoRA opcional |
| Uzhi-OCR Luma 3.1 | 0,85B | no disponible | no disponible en esta ficha | Modelo hermano single-pass del mismo autor |
| TeleOCR (base) | no disponible | no disponible | Apache-2.0 | Modelo base sobre el que se entrena Prism 3.1 |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse principalmente en ingles y chino, el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir texto, formulas o estructuras de tabla inexistentes en el documento original, especialmente en regiones de baja calidad o recortes ambiguos.
- Limitaciones de contexto: la longitud de contexto no se especifica; la etapa 1 usa max_tokens=6144, lo que acota la salida de layout.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los adaptadores LoRA especialistas (chart, diagram) no estan incluidos en el checkpoint y deben obtenerse por separado.
- Dependencias: el paquete uzhi-ocr declara dependencias permisivas sin GPL/AGPL, pero el despliegue en produccion requiere vLLM 0.11.2 o vLLM-Ascend 0.23.0 y un entorno Linux/CUDA o Ascend especifico.
- Caveat de produccion: el preset TTS de alta precision incrementa el coste computacional (Best-of-4 en formulas); el servidor de produccion usa por defecto single-pass, por lo que la calidad puede diferir de la evaluacion con TTS.
- Verificacion de pesos: el autor publica el SHA-256 del checkpoint v1.0.0 para comprobar integridad; conviene validarlo antes de desplegar.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, y los benchmarks oficiales aun no estan publicados, por lo que su rendimiento real no esta verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Uzhi-AI/Uzhi-OCR-Prism-3.1
- GitHub: https://github.com/Uzhi-AI/Uzhi-OCR-Prism-3.1
- Documentacion de evaluacion: https://github.com/Uzhi-AI/Uzhi-OCR-Prism-3.1/blob/main/docs/evaluation.md
- Licencias de terceros: https://github.com/Uzhi-AI/Uzhi-OCR-Prism-3.1/blob/main/THIRD_PARTY_LICENSES.md
- Modelo hermano Uzhi-OCR Luma 3.1: https://huggingface.co/Uzhi-AI/Uzhi-OCR-Luma-3.1
