# XiajieGuo/vyutpatti-tangut-docvlm-7b-v3

## Resumen

Vyutpatti-Tangut-DocVLM-7B-v3 es un adaptador LoRA publicado por XiajieGuo sobre el modelo base Qwen/Qwen2.5-VL-7B-Instruct, especializado en OCR de documentos academicos en chino tangut (xixia), incluyendo texto en prosa, tablas interlineales y glosas filologicas. El adaptador anade a la vision-language model de 7B parametros la capacidad de transcribir paginas completas de PDF academicos con escritura tangut, transcripciones IPA/IAST y glosas interlineales en formato Leipzig, algo que el modelo base no resuelve (CER superior al 100% en zero-shot).

El modelo es relevante en filologia y humanidades digitales: proporciona una via reproducible para digitalizar corpus tangut reales (monografias, diccionarios a dos columnas, tablillas verticales y tablas de dharani budicos) manteniendo diacriticos combinantes, con un CER global del 6,07% en 36 paginas PDF degradadas no vistas durante el entrenamiento. Se distribuye como un adaptador PEFT de 0,8 GB que requiere cargar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer con ViT vision encoder sobre Qwen2.5-VL-7B-Instruct, adaptado con LoRA (vision encoder + LLM) |
| Parametros totales | 7B en el modelo base (no disponible el total combinado exacto) |
| Parametros activos | No aplica (no es MoE) |
| Parametros entrenables | 206,2M (LoRA `r=64`, `alpha=128`) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base admite cuantizaciones de Qwen2.5-VL (no especificadas en la card) |
| Idiomas soportados | No disponibles como lista oficial; cubre tangut, chino han, sánscrito en IAST, IPA y transcripciones filologicas |
| Licencia | MIT para el adaptador y el codigo; Apache-2.0 para el modelo base Qwen2.5-VL-7B-Instruct |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA; repo de 0,8 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica conjuntamente al vision encoder ViT y al LLM de Qwen2.5-VL-7B-Instruct mediante LoRA con rango 64 y alpha 128, resultando en 206,2 millones de parametros entrenables. El entrenamiento se realizo sobre un corpus sintetico "clean-room" generado con WeasyPrint (Pango + HarfBuzz + Cairo) a partir de 69 fuentes OpenType de codigo abierto: 4 fuentes tangut (BabelStoneTangutWenhai, NotoSerifTangut, Tangut N4694, TangutYinchuan), 16 fuentes han y 49 fuentes IPA/IAST en regular e italica (Charis SIL, Doulos SIL, Gentium Plus, Andika, Linux Libertine, EB Garamond, Noto, DejaVu, Liberation, entre otras). Sobre ese corpus renderizado se aplicaron degradaciones que emulan escaneos fisicos de biblioteca, formando un dataset de nivel documento orientado a round-trip PDF real.

La innovacion principal es el diseno del formato de salida por modo: el modelo puede emitir Markdown para prosa de monografia y diccionario a dos columnas, o bloques `gloss` para tablas interlineales CASS de 4 lineas y tablas de dharani budico de 3 lineas, ademas de un modo `vertical` para xilografias de lectura vertical derecha-izquierda. No se detalla en la informacion disponible si hubo etapas de RLHF o DPO; el entrenamiento descrito es supervisado sobre pares renderizado-transcripcion.

## Capacidades

- OCR de paginas completas de PDF academico en tangut con salida en Markdown.
- Transcripcion de IPA, sánscrito en IAST y anotaciones de rima preservando diacriticos combinantes (`̱`, `̣`, `̃`, superindices `¹` y `²`).
- Reconocimiento de tablas interlineales CASS de 4 lineas y dharani budicos de 3 lineas, con salida en bloque `gloss` de formato Leipzig.
- Reconocimiento de diccionarios academicos a dos columnas.
- Lectura de xilografias verticales de derecha a izquierda.
- Modos de operacion explicitos: `auto`, `cass4`, `dharani3`, `monograph`, `dictionary` y `vertical`.
- Integracion en pipeline mediante la clase `VyutpattiDocVLMv3` del paquete `vyutpatti_tangut_ocr.vlm_tier2`.
- Soporte multilingue dentro de la pagina: tangut, caracteres han, sánscrito IAST e IPA.
- No se mencionan en la informacion disponible capacidades de tool calling ni de agentes multi-paso.

## Casos de uso

- Digitalizacion masiva de monografias academicas tangut: el modo `monograph` convierte cada pagina escaneada en Markdown con CER medido del 1,97% en 5 paginas de prueba, adecuado para construir corpus de investigacion a gran escala.
- Extraccion de glosas interlineales para ediciones criticas: el modo `cass4` devuelve bloques `gloss` estructurados con CER global del 1,97% y 86,55% de precision en caracteres tangut, util para alimentar bases de datos filologicas.
- Transcripcion de dharani budicos: el modo `dharani3` alcanza CER del 1,32% en tablas de 3 lineas, permitiendo recuperar textos liturgicos con notacion fonetica preservada.
- OCR de diccionarios academicos a dos columnas: el modo `dictionary` (CER 5,82% en 4 paginas) permite convertir repertorios impresos en formato consultable y cruzado con indices Unicode tangut.
- Tratamiento de xilografias historicas verticales: el modo `vertical` (CER 18,31% en 6 paginas) sirve para digitalizar ediciones tradicionales con orden de lectura derecha-izquierda.
- Preservacion de notacion fonologica: al mantener diacriticos combinantes con un 0,86% de CER en IPA/IAST, el modelo es util para reconstruir indices de rima y transcripciones filologicas sin perdida de marcas.
- Revision asistida por filologo: la salida en Markdown y `gloss` es directamente comparable con transcripciones de referencia y se puede revisar en editores de texto o diffs versionados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 36 paginas PDF academicas degradadas no vistas (zero-shot frente a `Qwen2.5-VL-7B-Instruct`):

| Benchmark / Layout | Qwen2.5-VL-7B zero-shot | Vyutpatti-Tangut-DocVLM-7B-v3 |
|---|---:|---:|
| CER global pagina completa (36 PDFs) | 105,35% | 6,07% |
| CER IPA / IAST sánscrito / rima | No disponible | 0,86% (99,14% de precision) |
| Tablas interlineales CASS 4 lineas (`cass4`, 9 paginas → bloque `gloss`) | ~100%+ | 1,97% CER global (86,55% precisión tangut) |
| Tablas de dharani budico 3 lineas (`dharani3`, 7 paginas → bloque `gloss`) | ~100%+ | 1,32% CER global (87,50% precisión tangut) |
| Prosa de monografia academica (`monograph`, 5 paginas → Markdown) | ~100%+ | 1,97% CER global (79,18% precisión tangut) |
| Diccionario a dos columnas (`dictionary`, 4 paginas → Markdown) | ~100%+ | 5,82% CER global |
| Xilografia vertical derecha-izquierda (`vertical`, 6 paginas) | ~100%+ | 18,31% CER global (79,79% precisión tangut) |

Adicionalmente, la card cita un componente companion CPU-only en ONNX INT8 (suite de ~64,5 MB, con `Vyutpatti-Line-v3.2` a 1,31% CER en PDF real) publicado en el repositorio `XiajieGuo/vyutpatti-tangut-ocr`. No hay benchmark de MMLU, HumanEval ni GSM8K porque el caso de uso no es de razonamiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: al cargar Qwen2.5-VL-7B-Instruct en fp16 se necesitan aproximadamente 16-18 GB; cuantizado a 8 bits, alrededor de 9-10 GB; a 4 bits, unos 6-7 GB. El adaptador LoRA anade unos 0,8 GB de fichero y carga adicional minima (no confirmado en la informacion proporcionada).
- GPU recomendadas para inferencia en produccion: A100 40GB, H100 80GB, L40S o L4 si se cuantiza. Para prototipado en consumer: RTX 4090 24GB en fp16 sin problemas; RTX 3090 24GB similar; RTX 4080 16GB en 8 bits.
- Cabe en consumer GPU: si, en RTX 4090, 3090 y 4080 con cuantizacion adecuada; en GPUs de 8 GB solo con cuantizacion agresiva a 4 bits y margen muy reducido.
- Opciones de despliegue: al ser un adaptador PEFT/LoRA sobre Qwen2.5-VL-7B-Instruct, puede servirse con vLLM (adapter loading), TGI o el runtime de Transformers + PEFT. Para despliegues sin GPU, la suite companion CPU INT8 (`vyutpatti-tangut-ocr`) cubre la linea sin requerir VRAM.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Ahorro de recursos: el componente companion CPU ONNX ocupa ~64,5 MB en INT8, por lo que puede ejecutarse en portatiles sin GPU para tareas de linea, dejando al modelo 7B las paginas completas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento tangut | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vyutpatti-Tangut-DocVLM-7B-v3 | 7B base + 206,2M LoRA | No disponible | CER global 6,07% en 36 PDFs degradados | MIT (adaptador); Apache-2.0 (base) | Hugging Face (`XiajieGuo/vyutpatti-tangut-docvlm-7b-v3`) |
| Qwen/Qwen2.5-VL-7B-Instruct (zero-shot) | 7B | No disponible | CER global 105,35% | Apache-2.0 | Hugging Face |
| Vyutpatti-Line-v3.2 (companion CPU) | No disponible (ONNX INT8 dentro de ~64,5 MB) | No disponible | CER 1,31% en PDF real (a nivel de linea) | MIT | Hugging Face (`XiajieGuo/vyutpatti-tangut-ocr`) |
| Otros OCR de tangut open source | No disponibles | No disponibles | No disponibles | No disponibles | No disponibles en la informacion proporcionada |

La comparativa se limita a los modelos referenciados en la propia model card; no se dispone de datos verificados de alternativas externas equivalentes.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en OCR filologico de tangut y documentos academicos relacionados; no es un VLM de proposito general y su rendimiento en otras tareas no esta caracterizado.
- El layout vertical de xilografia es el peor caso con un CER del 18,31%, notablemente superior al 1,32-5,82% de los layouts horizontales; los resultados en manuscritos reales no renderizados no estan verificados.
- El entrenamiento es 100% sintetico (renderizado con WeasyPrint y fuentes puras) mas degradacion simulada; escaneos reales con tinta, manchas, encuadernaciones o tipografias no representadas en las 69 fuentes pueden degradar el rendimiento.
- Riesgo de alucinacion en caracteres tangut y diacriticos: el modelo puede emitir glifos plausibles pero incorrectos; se recomienda revision por filologo antes de publicar transcripciones.
- La evaluacion se realizo sobre 36 paginas held-out; el tamano reducido implica intervalos de confianza amplios por layout (algunos modos tienen entre 4 y 9 paginas).
- No se especifican los idiomas oficiales del modelo; su cobertura se limita a los repertorios tangut, han, sánscrito IAST e IPA empleados en el entrenamiento.
- La licencia MIT del adaptador convive con la Apache-2.0 del base Qwen2.5-VL-7B-Instruct; al distribuir el modelo combinado deben cumplirse ambas, incluida la atribucion al modelo base.
- El repo ocupa 0,8 GB y depende del modelo base; sin cargar Qwen/Qwen2.5-VL-7B-Instruct el adaptador no es autosuficiente.
- Requiere el paquete `vyutpatti_tangut_ocr` (vlm_tier2) o carga manual con PEFT; la API no esta estandarizada en librerias genericas de OCR y puede sufrir cambios entre versiones.
- No se describe ningun mecanismo de filtrado de contenido ni evaluacion de sesgos; el caso de uso es estrictamente academico.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/XiajieGuo/vyutpatti-tangut-docvlm-7b-v3
- Repositorio companion CPU: https://huggingface.co/XiajieGuo/vyutpatti-tangut-ocr
- Codigo fuente: https://github.com/LeonieGUO/vyutpatti-tangut-ocr
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
