# thelamapi/next3-ocr

## Resumen

Next3-OCR es un modelo de vision-lenguaje especializado en transcripcion literal de documentos, desarrollado por Lamapi (thelamapi) como primera entrega de su serie Next 3. Se construye sobre el checkpoint `thelamapi/next-ocr`, que a su vez emplea la arquitectura `Qwen3VLForConditionalGeneration`, con aproximadamente 8.770 millones de parametros en BF16. Su proposito es resolver la digitalizacion fiable de documentos en turco e ingles, incluyendo facturas, recibos y escritura manuscrita, un nicho donde los motores OCR clasicos rinden de forma notablemente inferior.

El modelo se distribuye como un checkpoint completo de Transformers en safetensors, fusionado desde un adaptador LoRA mediante `merge_and_unload`, y esta afinado en dos etapas: una primera de separacion de identidad y tarea, y una segunda de ajuste fino sobre datos OCR reales. Frente a su baseline, mejora la precision de caracteres del 75,81% al 80,04% y reduce el CER estricto de 0,2419 a 0,1996 en el conjunto de prueba bloqueado del autor.

Su relevancia actual radica en la combinacion de licencia Apache 2.0, pesos abiertos y soporte nativo en la libreria Transformers, lo que permite desplegarlo en infraestructura propia sin dependencias de API externas. No obstante, el modelo es muy reciente (publicado en noviembre de 2026), con un volumen de descargas bajo y una validacion externa todavia limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parametros totales | 8.767.123.696 (~8,77B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | checkpoint publicado en BF16; el entrenamiento uso QLoRA 4-bit NF4 con computo BF16; no se documentan otros formatos publicados |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint Transformers fragmentado en shards) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-VL para generacion condicional, con un codificador visual congelado y un modelo de lenguaje ajustado mediante QLoRA de 4 bits (NF4 con computo en BF16) sobre las proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El checkpoint final se exporta fusionando el adaptador sobre el modelo base recargado en BF16 completo en la revision fijada `5790b6dd78f415cd7e7e73f6a5101fc07507e7f0`, mediante `merge_and_unload(safe_merge=True)`.

El entrenamiento se organiza en dos etapas. La primera, de identidad y separacion de tarea, emplea prompts de sistema neutros, plantillas de identidad disjuntas entre train, validacion y test, y contraejemplos de resistencia a premisas falsas y roleplay para evitar que la marca se filtre en las salidas OCR. La segunda etapa realiza ajuste fino OCR sobre datos reales: documentos turcos de `moganai/TurkishOCR-Bench`, recibos de `naver-clova-ix/cord-v2` y lineas manuscritas de `Teklia/IAM-line`, con seleccion de checkpoint por CER de validacion y repeticion de ejemplos de identidad. No se documenta el volumen total de tokens ni la composicion completa del dataset.

## Capacidades

- Transcripcion literal de texto en imagenes de documentos, respetando el orden de lectura.
- OCR sobre documentos impresos, recibos y escritura manuscrita en turco e ingles.
- Generacion de texto multimodal a partir de instrucciones conversacionales con imagen adjunta.
- Procesamiento mediante plantilla de chat (`apply_chat_template`) con soporte de prompts de sistema.
- Mantenimiento de identidad estable ante prompts neutros (100% de precision en las pruebas de identidad del autor).
- Resistencia a premisas falsas y a intentos de roleplay que pretendan alterar la salida OCR.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo transcribe de forma literal los campos de un ticket o factura escaneada, lo que permite alimentar sistemas de contabilidad y extraccion de datos estructurados sin OCR intermedio.
- Procesamiento de documentos administrativos turcos: gracias a su ajuste sobre `TurkishOCR-Bench`, resulta adecuado para digitalizar formularios, contratos y expedientes en turco en entornos de back office.
- Archivo de manuscritos: su entrenamiento con `IAM-line` lo hace util para transcribir lineas de escritura manual en proyectos de preservacion documental o investigacion historica.
- Automatizacion de entrada de datos en logistica: lectura de albaranes y etiquetas impresas en ingles y turco para poblar sistemas ERP o WMS.
- Verificacion documental en KYC: extraccion del texto de documentos de identidad o justificantes para revision humana posterior, con la advertencia de validar siempre campos numericos y legales.
- Pipelines de enriquecimiento documental: integracion en flujos batch que convierten PDF e imagenes en texto indexable para motores de busqueda o sistemas RAG.
- Procesamiento on-premise con requisitos de soberania de datos: al ser Apache 2.0 y ejecutable con Transformers, puede desplegarse en infraestructura propia sin enviar documentos a terceros.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de prueba bloqueado de 24 imagenes reales (10 documentos turcos, 7 recibos CORD-v2 y 7 lineas manuscritas IAM), mas 10 pruebas de identidad con prompt neutro:

| Modelo | Precision de caracteres | CER estricto | WER estricto | Precision de caracteres en turco | Precision de identidad |
|---|---|---|---|---|---|
| Next3-OCR (Lamapi) | 80,04% | 0,1996 | 0,3368 | 36,73% | 100,0% |
| Next-OCR (baseline) | 75,81% | 0,2419 | 0,4229 | 26,82% | 0,0% |
| EasyOCR (tr+en) | 50,65% | 0,4935 | 0,7805 | 27,51% | no aplica |
| Tesseract OCR (tur+eng) | 53,24% | 0,4676 | 0,662 | 33,29% | no aplica |

No se han publicado resultados en benchmarks estandar de la comunidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 17,5 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, justa en BF16 con `device_map="auto"` y lotes pequenos).
- En GPU de consumo: cabe en RTX 4090 y RTX 3090 en BF16 con una sola imagen por peticion; en GPUs de 16 GB seria necesario cuantizar, aunque no se publican pesos GGUF ni AWQ oficiales.
- Opciones de despliegue: Transformers con `Qwen3VLForConditionalGeneration` y `AutoProcessor`; compatible con endpoints de Hugging Face. No se documenta soporte oficial en vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Next3-OCR | ~8,77B | no disponible | VLM OCR turco/ingles | Apache 2.0 | Hugging Face, Transformers |
| Next-OCR (baseline) | no disponible | no disponible | VLM OCR turco/ingles | Apache 2.0 (README muestra badge MIT) | Hugging Face |
| EasyOCR | no aplica (pipeline CNN+RNN) | no aplica | OCR clasico multi-idioma | Apache 2.0 | pip, codigo abierto |
| Tesseract OCR | no aplica (motor LSTM) | no aplica | OCR clasico | Apache 2.0 | paquetes de sistema |

Frente a EasyOCR y Tesseract, Next3-OCR obtiene una precision de caracteres sustancialmente mayor (80,04% frente a 50,65% y 53,24%) en el conjunto del autor, a costa de un coste computacional muy superior al requerir una GPU moderna. La comparacion con otros VLM OCR de pesos abiertos (por ejemplo, variantes de Qwen2.5-VL o PaddleOCR-VL) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Escaneos muy densos, de baja resolucion o severamente degradados pueden seguir produciendo errores de caracteres.
- Los campos numericos y legales deben verificarse siempre en flujos de produccion; el autor lo advierte explicitamente.
- La precision de caracteres en turco es baja en terminos absolutos (36,73%), lo que limita su uso en documentos turcos complejos sin revision humana.
- El conjunto de evaluacion es muy reducido (24 imagenes), por lo que las cifras deben tomarse como indicativas y no como garantia de rendimiento general.
- Cobertura linguistica limitada a turco e ingles; no se documenta soporte de espanol ni de otros idiomas.
- No se documenta la longitud de contexto, lo que impide planificar documentos de muchas paginas sin pruebas previas.
- Ambiguedad de licencia en el checkpoint base: el YAML declara Apache 2.0 mientras el README muestra un badge MIT; conviene aclararlo antes de un uso comercial critico.
- Modelo muy reciente y con poca traccion (222 descargas, 2 likes), sin validacion independiente conocida.
- Riesgo de alucinacion inherente a los modelos generativos: puede inventar texto ausente en la imagen, especialmente en regiones ilegibles.
- No se documentan sesgos especificos, pero al entrenarse sobre un corpus limitado puede degradarse ante dominios, tipografias o idiomas no representados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelamapi/next3-ocr
- Checkpoint base: https://huggingface.co/thelamapi/next-ocr
- Perfil del autor: https://huggingface.co/thelamapi
- Dataset TurkishOCR-Bench: https://huggingface.co/datasets/moganai/TurkishOCR-Bench
- Dataset CORD-v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Dataset IAM-line: https://huggingface.co/datasets/Teklia/IAM-line
