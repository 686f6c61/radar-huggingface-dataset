# Uzhi-AI/Uzhi-OCR-Luma-3.2.3

## Resumen

Uzhi-OCR-Luma-3.2.3 es un modelo de vision-lenguaje (VLM) ultracompacto de 0,85B parametros especializado en parsing de documentos, desarrollado por Uzhi-AI (KingdomAI / 优智科技). Su proposito es convertir imagenes de documentos y PDF en Markdown estructurado y JSON con regiones ordenadas por orden de lectura, bounding boxes en el rango [0, 1000), estructura de tablas, graficos, formularios y alineamiento tipografico (negrita, cursiva, subrayado y tachado). Se distribuye como un unico checkpoint BF16 en safetensors de 1,6 GB, sin adaptadores LoRA y sin enrutamiento por subconjuntos.

El modelo se construye sobre la clase `Qwen3_5ForConditionalGeneration` de la libreria transformers y se sirve con vLLM estandar; la model card documenta `--max-model-len 32768` como configuracion de despliegue, por lo que la ventana de contexto operativa es de 32.768 tokens. Su relevancia radica en que logra un 81,15% global en ParseBench-2 con solo 852.985.920 parametros y licencia Apache-2.0, lo que permite ejecutar pipelines de OCR y extraccion documental completos en hardware modesto y sin dependencias copyleft.

La evaluacion publicada es end-to-end desde arranque en frio sobre las 4.317 entradas de ParseBench-2, con 0 errores y 0 elementos omitidos, y el SDK de parsing asociado (v3.2.3) se apoya solo en pypdfium2, Pillow y numpy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (vision-lenguaje, transformer denso) |
| Parametros totales | 852.985.920 (0,85B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | en, zh, de, fr, es, it, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, `model.safetensors`, 1,6 GB) |

## Arquitectura y entrenamiento

La arquitectura es un modelo vision-lenguaje de la familia Qwen3_5, implementado mediante `Qwen3_5ForConditionalGeneration` y compatible con transformers y vLLM. Un unico peso BF16 de 0,85B resuelve tanto el parsing estructurado de pagina completa en JSON (regiones en orden de lectura con bounding boxes normalizadas en [0, 1000)) como el refinamiento por recortes de alta resolucion activado por contenido cuando se detectan graficos o tablas densas. No hay LoRA ni enrutado por subconjuntos: es un checkpoint autonomo.

En modo dual para PDF digitales con capa de texto o vectorial, el motor CPU `pypdfium2` (paquete `uzhi_ocr_luma.pb2_apache2`) aporta contexto ISO-32000 de texto, ejes y rejillas durante las pasadas de recorte de tablas y graficos, y aplica la alineacion tipografica `ow_v4` (marcas de fuente negrita/cursiva y segmentos vectoriales de subrayado y tachado). Esta capa eleva la puntuacion de Formatting del 80,32% al 87,60% sin regresion en las demas dimensiones. Las imagenes escaneadas y los PDF solo de imagen degradan automaticamente a modo puramente visual.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card indica que el entrenamiento se realizo exclusivamente con datos clean-room disjuntos de cuatro benchmarks, verificados frente a ParseBench-2, OmniDocBench, Real5-OmniDocBench y olmOCR-Bench, con el objetivo declarado de evitar fuga de benchmark.

## Capacidades

- Parsing de documentos a Markdown y a JSON estructurado con regiones ordenadas por orden de lectura y bounding boxes en [0, 1000).
- Reconocimiento optico de caracteres multilingue en siete idiomas: ingles, chino, aleman, frances, espanol, italiano y japones.
- Extraccion de estructura de tablas, incluidas tablas densas mediante recortes de alta resolucion activados por contenido.
- Interpretacion de graficos y de formularios, con etiquetas de campo y valores.
- Grounding de layout: deteccion de regiones de pagina y su geometria.
- Alineacion tipografica en modo dual sobre PDF digitales: negrita, cursiva, subrayado y tachado mediante marcas de fuente y segmentos vectoriales.
- Conversion de PDF a Markdown mediante el SDK Apache-2.0 basado en pypdfium2 (sin PyMuPDF/fitz).
- Modo dual PDF: uso de la capa de texto/vector del PDF cuando existe y degradacion a vision pura en escaneos.
- Conversacional segun el pipeline declarado (`image-text-to-text`, tag `conversational`).
- Compatible con endpoints (tag `endpoints_compatible`) y servible con vLLM estandar.
- Tool calling, function calling, modo thinking, audio o video: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion masiva de archivo administrativo: el modelo convierte lotes de PDF escaneados en Markdown con orden de lectura y bounding boxes, de modo que cada bloque extraido conserva su geometria para auditoria posterior; su tamano de 0,85B permite procesar miles de paginas por GPU sin cuello de botella de memoria.
- Extraccion de tablas financieras: gracias al refinamiento por recortes de alta resolucion activado por contenido, las tablas densas de balances e informes se reconstruyen como tablas Markdown o JSON, lo que reduce el trabajo manual de transcripcion en pipelines contables.
- Procesamiento de formularios: el modelo extrae etiquetas y valores de formularios (puntuacion Forms de 83,29% en ParseBench-2), utilizable en la ingestion de solicitudes, partes medicos o expedientes para alimentar un sistema de gestion documental.
- Conversion de informes con graficos a texto estructurado: la dimension Charts alcanza 66,44%, por lo que el modelo sirve para poblar indices de figuras y descripciones de graficos en repositorios de conocimiento, admitiendo revision humana en los casos mas complejos.
- Pipeline RAG sobre documentacion corporativa: el SDK entrega Markdown limpio con estructura de encabezados y tablas, listo para trocear e indexar en un almacen vectorial; el modo dual para PDF digitales preserva negritas y cursivas que mejoran la semantica de los fragmentos.
- Servicio de OCR como API interna: el despliegue con `vllm serve` y `--limit-mm-per-prompt '{"image": 1, "video": 0}'` expone un endpoint OpenAI-compatible que varias aplicaciones pueden consumir simultaneamente para extraer texto de facturas, contratos y albaranes.
- Revision de contratos en espanol: al soportar espanol junto con ingles, frances, aleman, italiano, chino y japones, es adecuado para equipos juridicos que gestionan documentacion multilingue y necesitan localizar clausulas con sus coordenadas en la pagina.
- Preservacion de formato en publicaciones tecnicas: la alineacion tipografica `ow_v4` sobre PDF vectoriales recupera enfasis y subrayados, util para convertir manuales tecnicos a Markdown sin perder jerarquia visual.

## Benchmarks y rendimiento

Resultados verificados en ParseBench-2 sobre 4.317 entradas, 0 errores y 0 omitidos, con el peso BF16 servido por vLLM y el cliente `pypdfium2` en modo Apache-2.0:

| Configuracion | Scorer / revision GT | Overall | Text | Formatting | Tables | Charts | Layout | Forms |
|---|---|---|---|---|---|---|---|---|
| Uzhi-OCR-Luma-3.2.3 (`ow_v4`, enviado) | ParseBench@1a16818 / 03aebcbb (v2.17) | 81,15% | 82,00% | 87,60% | 82,62% | 66,44% | 84,94% | 83,29% |
| Uzhi-OCR-Luma-3.2.3 (`ow_v4`) | v2.19 (cf973ecc) | 81,15% | 82,00% | 87,60% | 82,62% | 66,44% | 84,94% | 83,29% |
| Uzhi-OCR-Luma-3.2.3 (`ow_v4`) | legacy pre-#403/#406 / 03aebcbb (v2.17) | 80,97% | 82,00% | 87,60% | 82,62% | 66,44% | 84,94% | 82,21% |
| Ablacion: VLM dual-mode bruto (sin tipografia `ow_v4`) | 03aebcbb (v2.17) / cf973ecc (v2.19) | 79,78% / 79,96% | 82,02% | 80,32% | 82,62% | 66,44% | 85,06% | 82,20% / 83,27% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales de lenguaje; los unicos datos son los de ParseBench-2 recogidos arriba.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 ocupa 1,6 GB en disco y aproximadamente 1,7 GB en memoria; sumando cache KV y overhead de vLLM, una instancia de una sola peticion cabe con holgura en 4-6 GB de VRAM a 32.768 tokens de contexto, y en torno a 2-3 GB con contexto corto.
- GPU recomendadas para produccion: A100, H100 o L40S si se agregan muchas peticiones concurrentes; para volumen bajo o medio, cualquier GPU con al menos 8 GB de VRAM.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090), pues el peso completo en BF16 ocupa menos de 2 GB y el factor limitante es la cache KV y el procesamiento de imagenes de alta resolucion.
- Opciones de despliegue: vLLM es la via documentada por el autor (`vllm serve`, `--dtype bfloat16`, `--max-model-len 32768`, `--limit-mm-per-prompt '{"image": 1, "video": 0}'`). No se documentan en la informacion disponible recetas para llama.cpp, Ollama o TGI; el SDK de parsing se instala con `pip install "git+https://github.com/Uzhi-AI/uzhi-ocr-luma.git@v3.2.3"` y solo requiere CPU para la parte pypdfium2.
- Latencia y throughput estimados: no disponible; la model card no publica cifras de latencia por pagina ni de paginas por segundo.
- Requisitos de CPU: el preprocesado de PDF digitales (pypdfium2), la capa de contexto ISO-32000 y la alineacion tipografica se ejecutan en CPU, por lo que se recomienda disponer de varios nucleos para pipelines en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uzhi-OCR-Luma-3.2.3 | 0,85B | 32.768 tokens | 81,15% en ParseBench-2 (Overall) | Apache-2.0 | Hugging Face + SDK en GitHub (v3.2.3) |
| Uzhi-OCR-Luma-3.2 (release Dual-Crown Real5 / OmniDocBench v3.2.2) | no disponible | no disponible | no publicado en la informacion disponible | no disponible | Hugging Face (Uzhi-AI/Uzhi-OCR-Luma-3.2) |
| ParseBench-2 como benchmark (run-llama/ParseBench) | no aplica (es el evaluador) | no aplica | no aplica | no disponible | GitHub |
| Otros VLM de OCR y parsing documental (olmOCR, Qwen-VL, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo menciona como referencias los benchmarks frente a los que se valido el entrenamiento (ParseBench-2, OmniDocBench, Real5-OmniDocBench y olmOCR-Bench) y la release anterior Uzhi-OCR-Luma-3.2; no se ofrecen tablas comparativas con modelos de terceros en la informacion disponible.

## Limitaciones y advertencias

- La dimension Charts obtiene el resultado mas bajo (66,44%), de modo que la extraccion de graficos es el punto debil relativo del modelo y conviene validarla humanamente en produccion.
- El rendimiento en modo dual depende de que el PDF digital incluya capa de texto y vector; los escaneos y PDF solo de imagen degradan a vision pura, con menos informacion tipografica disponible.
- La ventana de contexto es de 32.768 tokens: paginas muy densas o documentos de muchas paginas deben trocearse; la configuracion de vLLM documentada limita a una imagen por prompt (`"image": 1, "video": 0`), lo que condiciona el batching multimodal.
- Solo se declaran siete idiomas; el resto no esta cubierto y no hay datos de caida de calidad fuera de esos idiomas.
- La model card no publica datos de entrenamiento (tokens, composicion, RLHF o DPO) ni estudios de sesgos; el riesgo de alucinacion en regiones de baja resolucion o documentos degradados no se cuantifica.
- El modelo esta disenado para parsing documental, no para generacion abierta, razonamiento general ni codigo; no se han publicado resultados de benchmarks generales de lenguaje que permitan extrapolar esas capacidades.
- Aunque la licencia es Apache-2.0 tanto para pesos como para el SDK, conviene verificar la procedencia y licencia del dataset/documentos subidos al pipeline en produccion, ya que el modelo procesa contenido de terceros.
- Al ser un release muy reciente (creado el 30 de diciembre de 2026) con 0 descargas y 0 likes registrados en el momento de redactar, no existe aun evidencia independiente de terceros sobre el desempeno declarado.
- La puntuacion de ParseBench-2 depende de la revision del scorer y del GT: la propia tabla muestra variacion entre v2.17, v2.19 y legacy, de modo que cualquier comparacion debe fijar versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Uzhi-AI/Uzhi-OCR-Luma-3.2.3
- Release anterior Uzhi-OCR-Luma-3.2: https://huggingface.co/Uzhi-AI/Uzhi-OCR-Luma-3.2
- SDK y motor Apache-2.0 (release v3.2.3): https://github.com/Uzhi-AI/uzhi-ocr-luma/releases/tag/v3.2.3
- Organizacion GitHub de Uzhi-AI: https://github.com/Uzhi-AI
- Repositorio del SDK: https://github.com/Uzhi-AI/uzhi-ocr-luma
- Evaluador ParseBench: https://github.com/run-llama/ParseBench
- Herramientas de empaquetado y validacion de resultados ParseBench-2: https://huggingface.co/llamaindex/ParseBench-2-results/tools/pack.py
- Papers, blogs y demos adicionales: no disponible en la informacion proporcionada.
