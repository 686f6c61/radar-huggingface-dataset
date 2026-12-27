# Xylolabs/LingDT-Decision-Fast-1.1-NVFP4

## Resumen

LingDT-Decision-Fast-1.1-NVFP4 es una cuantización en NVFP4 del modelo antdigital-ai/LingDT-Decision-Fast-1.1, publicada por Xylolabs para su uso con vLLM. Se trata de un modelo especializado en tareas de decisión y extracción de información: elige entre opciones propuestas (tarea "single" o "multi") y extrae fragmentos con nombre de textos en inglés y chino (tarea "extract"). No dispone de modo conversacional: funciona con peticiones JSON de una línea por cada petición y una respuesta JSON por línea.

El modelo emplea la arquitectura bailing_moe_v3 (etiqueta de arquitectura presente en el repositorio) y se distribuye en formato safetensors con cuantización NVFP4 (pesos en 4 bits, activaciones en BF16), generada a partir de los pesos BF16 originales de antdigital-ai. El repositorio ocupa 5,7 GB. La relevancia actual radica en que antdigital-ai ha cerrado los repositorios de la versión 1.1, por lo que esta cuantización de terceros es una vía de acceso al modelo en un formato optimizado para vLLM.

La licencia es Apache 2.0, la misma que la del modelo original, y los idiomas soportados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3 (MoE, segun etiqueta de arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos 4 bits, activaciones BF16); tambien disponibles GGUF (Q8_0, Q5_K_M, Q4_K_M) y MLX 8-bit y 4-bit en repositorios separados |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (vLLM); GGUF y MLX en repositorios alternativos |

## Arquitectura y entrenamiento

La arquitectura declarada en las etiquetas del repositorio es bailing_moe_v3, lo que indica un transformer con mezcla de expertos (MoE). No se proporcionan en la información disponible datos sobre el número de parámetros totales o activos, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta publicación es la cuantización NVFP4 realizada con modelopt (etiqueta 8-bit/modelopt) a partir de los pesos BF16 GGUF de antdigital-ai, con el objetivo de ejecutar el modelo en vLLM con pesos en 4 bits y activaciones en BF16. El repositorio incluye un script `lingdt_request.py` que gestiona peticiones JSONL con tareas "single", "multi" y "extract", y especifica que las opciones se numeran desde 0 y que los spans extraídos son desplazamientos de caracteres sobre el campo `content` (fin no incluido).

## Capacidades

- Decisión entre opciones: tarea "single" para elegir una opción y tarea "multi" para seleccionar varias, con opciones indexadas desde 0.
- Extracción de información: tarea "extract" para obtener spans con nombre sobre un texto, con campos que pueden incluir una descripción.
- Soporte multilingüe limitado a inglés y chino.
- Procesamiento por lotes mediante peticiones JSONL (una petición por línea, una respuesta por línea).
- Sin modo chat: no es un modelo conversacional.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Clasificación de opciones en pipelines de decisión: el modelo recibe un estado y una lista de opciones y devuelve el índice seleccionado, lo que permite integrarlo como componente de enrutamiento en sistemas de procesamiento de documentos en inglés o chino.
- Selección múltiple en tareas de filtrado: la tarea "multi" permite marcar varios elementos válidos de una lista, útil para deduplicación o cribado de candidatos extraídos de forma previa.
- Extracción de entidades con nombre: la tarea "extract" devuelve offsets de caracteres sobre el texto de entrada, adecuada para alimentar pipelines de anonimización, indexación o extracción estructurada en inglés y chino.
- Procesamiento por lotes de alto volumen: el formato JSONL de una petición por línea facilita el procesamiento masivo de documentos en servidores vLLM, con `--max-tokens` configurable según la petición más larga.
- Integración en vLLM como servicio: el repositorio está etiquetado con library_name vllm y proporciona instrucciones de instalación (vllm==0.36.0), lo que permite desplegarlo como endpoint interno para tareas de decisión y extracción.
- Evaluación de cuantizaciones: los datos de precisión publicados (KL, acuerdo y F1) permiten comparar esta NVFP4 con las variantes GGUF Q8_0, Q5_K_M y Q4_K_M para elegir el equilibrio entre tamaño y fidelidad en un despliegue concreto.
- Uso en entornos Apple Silicon: el repositorio enlaza variantes MLX 8-bit y 4-bit para ejecución local en hardware de Apple, orientadas a las mismas tareas de decisión y extracción.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan la cuantización NVFP4 con las variantes GGUF de Xylolabs y de antdigital-ai sobre 1.200 peticiones (400 por tarea, mitad en inglés y mitad en chino), frente a las respuestas de los pesos BF16 de antdigital-ai en FP32. KL más bajo es mejor.

| Archivo | Tamano | Single KL | Multi KL | Single agreement | Multi agreement | Character F1 | Exact-span F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 8,64 GB | 0,0035 | 0,0016 | 99,00% | 93,50% | 97,95% | 84,83% |
| antdigital-ai Q8_0 | 8,64 GB | 0,0042 | 0,0019 | 99,00% | 94,75% | 97,66% | 83,96% |
| Xylolabs Q5_K_M | 5,96 GB | 0,0085 | 0,0032 | 97,75% | 92,00% | 97,06% | 79,59% |
| antdigital-ai Q5_K_M | 5,96 GB | 0,0130 | 0,0055 | 98,25% | 87,75% | 96,29% | 74,31% |
| Xylolabs 5,18 GB | 5,18 GB | 0,0148 | 0,0053 | 98,00% | 87,75% | 95,97% | 73,08% |
| antdigital-ai Q4_K_M | 5,18 GB | 0,0269 | 0,0108 | 96,00% | 83,00% | 94,80% | 67,65% |
| Xylolabs NVFP4 | 5,70 GB | 0,0245 | 0,0107 | 95,75% | 82,00% | 94,42% | 64,70% |

La NVFP4 obtiene un KL de 0,0245 en single y 0,0107 en multi, con un acuerdo del 95,75% y 82,00% respectivamente, y un Exact-span F1 de 64,70%. El repositorio enlaza además BENCHMARKS.md con la tasa de acierto de las respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 5,7 GB en disco; la VRAM necesaria para cargar los pesos NVFP4 es del orden de ese tamaño más la memoria de activaciones y del runtime de vLLM (no se publica una cifra exacta).
- GPU recomendadas: no se especifican modelos concretos; NVFP4 requiere GPUs con soporte para ese formato de cuantización (no disponible el listado exacto en la información proporcionada).
- Compatibilidad con GPU de consumo: no disponible; el formato NVFP4 no es ejecutable en todas las GPU de consumo, y el repositorio no indica cuáles lo soportan.
- Opciones de despliegue: vLLM 0.36.0 (backend principal documentado); variantes GGUF para llama.cpp u otros runtimes GGUF; variantes MLX para Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento (Exact-span F1) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Xylolabs LingDT-Decision-Fast-1.1-NVFP4 | 5,70 GB | no disponible | 64,70% | apache-2.0 | publico en HF |
| Xylolabs LingDT-Decision-Fast-1.1-GGUF (Q5_K_M) | 5,96 GB | no disponible | 79,59% | apache-2.0 | publico en HF |
| Xylolabs LingDT-Decision-Fast-1.1-GGUF (Q8_0) | 8,64 GB | no disponible | 84,83% | apache-2.0 | publico en HF |
| antdigital-ai LingDT-Decision-Fast-1.1 | no disponible | no disponible | no disponible | apache-2.0 | repositorios cerrados por antdigital-ai |

No se dispone de datos de modelos comparables de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado sin modo chat: solo responde a tareas "single", "multi" y "extract" con el protocolo JSONL documentado; no admite conversación libre.
- Idiomas limitados a inglés y chino.
- Riesgo de alucinación en la extracción de spans: el Exact-span F1 de la NVFP4 es 64,70%, inferior al de las variantes GGUF de mayor tamaño (hasta 84,83% en Q8_0), por lo que en tareas de extracción sensible conviene validar los offsets devueltos.
- La cuantización NVFP4 introduce degradación medible frente a BF16 (KL de 0,0245 en single y 0,0107 en multi) y frente a Q8_0 y Q5_K_M.
- Los repositorios de la versión 1.1 de antdigital-ai están cerrados, de modo que esta cuantización de terceros depende de los pesos BF16 GGUF obtenidos antes del cierre; no hay garantía de actualizaciones del modelo base.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y avisos correspondientes (ver LICENSE y NOTICE del repositorio).
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No hay datos publicados sobre sesgos, contexto máximo ni latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-NVFP4
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.1
- Variante GGUF: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-MLX-4bit
- Benchmarks: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-NVFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-NVFP4/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-NVFP4/blob/main/NOTICE
