# XiajieGuo/vyutpatti-tangut-vlm-ocr-3b

## Resumen

Vyutpatti-Tangut-VLM-OCR-3B es un modelo de lenguaje y vision (VLM) de codigo abierto derivado mediante ajuste fino de Qwen/Qwen2.5-VL-3B-Instruct, desarrollado por Xiajie Guo (Universitat Hamburg) para el reconocimiento optico de caracteres (OCR) de manuscritos y xilografias en tangut (escritura xixia), incluyendo correccion multimodal de hipotesis OCR externas. Pertenece al ecosistema Vyutpatti-Tangut, orientado a humanidades digitales y filologia.

El modelo resuelve un problema muy especifico: la transcripcion de documentos historicos tangut degradados (papel envejecido, sangrado de tinta, inclinacion, lineas verticales de derecha a izquierda y lagunas por agujeros de gusano) a Unicode estandar (U+17000-U+187FF). Con 3.754.622.976 parametros y un repositorio de 7,5 GB en formato safetensors, ofrece dos tareas: `manuscript_ocr` (transcripcion directa) y `ocr_proofread` (correccion de una hipotesis OCR ruidosa comparandola con la evidencia visual).

Su relevancia actual radica en que demuestra que un ajuste fino LoRA de bajo coste (r=32, 3 epocas, 98 minutos en una sola A100-80GB) sobre un VLM de 3B puede reducir el CER de 2,1103 a 0,4012 en un conjunto de 80 imagenes degradadas, pasando de 0,00% de precision a 59,88% de precision por caracter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language Model basado en Qwen2.5-VL (transformer multimodal con encoder visual y LLM decoder) |
| Parametros totales | 3.754.622.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (entrenamiento e inferencia de referencia); 4-bit via MLX-VLM documentado |
| Idiomas soportados | txg (tangut), zh (chino), en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-VL-3B-Instruct, un VLM multimodal que combina un encoder de vision con un decoder de lenguaje tipo transformer. El ajuste fino se realizo con LoRA de rango 32 en precision BF16 sobre una unica GPU A100-80GB durante 98 minutos y 3 epocas.

Los datos de entrenamiento consisten en 2.760 renders degradados de xilografias y manuscritos de dominio publico, que cubren los 6.176 caracteres tangut Unicode atestiguados, con un sobremuestreo 5x de 280 glifos inciertos senalados por especialistas. Los renders incluyen lineas de pauta verticales de derecha a izquierda, grano de papel envejecido, sangrado de tinta, inclinacion y mascaras de lagunas por agujeros de gusano marcadas con `□`. El autor declara que el 100% de los datos es abierto y seguro, sin monografias modernas con derechos de autor ni escaneos comerciales. No se documenta el uso de RLHF o DPO.

La innovacion tecnica destacable es el modo `ocr_proofread`: el modelo recibe la imagen del manuscrito junto con una hipotesis OCR externa ruidosa (por ejemplo, FlagRain), compara glifo a glifo con la evidencia visual, corrige confusiones de radicales y trazos, restaura glifos omitidos, marca lagunas fisicamente ilegibles como `□` y enumera las ediciones explicitas.

## Capacidades

- Generacion de texto multimodal a partir de imagenes de documentos historicos.
- Transcripcion directa de manuscritos (`manuscript_ocr`) en columnas verticales de derecha a izquierda y tiras horizontales tangut a Unicode estandar (U+17000-U+187FF).
- Correccion multimodal de OCR (`ocr_proofread`) con hipotesis externa, incluyendo listado explicito de ediciones.
- Manejo de degradaciones visuales: papel envejecido, sangrado de tinta, inclinacion, lineas de pauta y lagunas por agujeros de gusano.
- Marcado de caracteres ilegibles mediante `□`.
- Capacidad conversacional (pipeline `image-text-to-text`, con plantilla de chat de Qwen2.5-VL).
- Soporte multilingue en tangut, chino e ingles.
- No se documentan capacidades de tool calling, agentes, modo de razonamiento explicito ni audio en la informacion disponible.

## Casos de uso

- Digitalizacion de fondos tangut en bibliotecas y archivos: el modelo transcribe directamente fragmentos de xilografias y manuscritos a Unicode, reduciendo el trabajo manual de catalogacion de colecciones como las procedentes de Khara-Khoto.
- Correccion de pipelines OCR existentes: integrado como etapa de posprocesado, recibe la salida ruidosa de un OCR externo (por ejemplo, FlagRain) junto con la imagen y devuelve la transcripcion corregida con lista de ediciones, lo que permite auditar cada cambio.
- Edicion critica filologica: el listado explicito de ediciones de `ocr_proofread` facilita que investigadores revisen y validen las correcciones glifo a glifo antes de publicar una edicion.
- Investigacion en humanidades digitales: permite generar corpus tangut etiquetados a partir de imagenes degradadas para estudios linguisticos y de frecuencia de caracteres.
- Preservacion de patrimonio documental: la marca de lagunas con `□` conserva informacion sobre el estado fisico del documento, util para catalogar danos por agujeros de gusano o perdida de soporte.
- Despliegue local en estaciones de trabajo de investigacion: al ser un modelo de 3B con cuantizacion 4-bit via MLX-VLM, puede ejecutarse en Apple Silicon sin infraestructura de servidor.
- Prototipado de asistentes de transcripcion para paleografos: la interfaz conversacional permite iterar sobre fragmentos concretos con instrucciones en chino o ingles.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 80 imagenes degradadas de manuscritos tangut reservadas para evaluacion:

| Tarea (80 imagenes) | Qwen2.5-VL-3B zero-shot | Vyutpatti-Tangut-VLM-OCR-3B | Mejora |
|---|---:|---:|---:|
| Correccion OCR multimodal (`ocr_proofread`, 40 imgs) | CER 1,2157 (0,00% acc) | CER 0,1097 (89,03% acc por caracter) | -110,60 puntos CER (Exact Match 7,5% -> 25,0%) |
| OCR directo de manuscrito (`manuscript_ocr`, 40 imgs) | CER 2,9584 (0,00% acc) | CER 0,6776 (32,24% acc por caracter) | -228,08 puntos CER |
| Global (80 imgs) | CER 2,1103 (0,00% acc) | CER 0,4012 (59,88% acc por caracter) | -170,91 puntos CER |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 7,5 GB de pesos, por lo que se recomienda al menos 8-10 GB de VRAM considerando activaciones y el encoder visual.
- GPU recomendadas: el entrenamiento se realizo en una A100-80GB; para inferencia son suficientes GPUs con 8-10 GB o mas (RTX 3060 12GB, RTX 4070, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en GPUs con 8-12 GB de VRAM en BF16; con cuantizacion 4-bit via MLX-VLM cabe en Apple Silicon con memoria unificada moderada.
- Opciones de despliegue: Transformers (`Qwen2_5_VLForConditionalGeneration` con `AutoProcessor`), MLX-VLM (conversion a 4-bit documentada). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tangut | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vyutpatti-Tangut-VLM-OCR-3B | 3.754.622.976 | no disponible | CER 0,4012 global (80 imgs) | Apache-2.0 | Hugging Face |
| Qwen2.5-VL-3B-Instruct (base) | ~3B | no disponible | CER 2,1103 global (80 imgs) | Apache-2.0 | Hugging Face |
| Otros modelos especializados en OCR tangut | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa disponible es con el modelo base: el ajuste fino reduce el CER global en 170,91 puntos y eleva la precision por caracter del 0,00% al 59,88%. No se conocen en la informacion proporcionada otros modelos comparables de OCR tangut.

## Limitaciones y advertencias

- La precision por caracter en transcripcion directa (`manuscript_ocr`) es del 32,24%, insuficiente para uso sin revision humana en produccion.
- El Exact Match en `ocr_proofread` es del 25,0%, lo que implica que la mayoria de las transcripciones completas requieren correccion adicional.
- El modelo esta especializado exclusivamente en tangut y no debe esperarse buen rendimiento en otros sistemas de escritura.
- Riesgo de alucinacion de glifos en imagenes muy degradadas: el modelo puede generar caracteres plausibles en lugar de marcar `□`.
- El conjunto de evaluacion es pequeno (80 imagenes) y generado por el propio autor, por lo que la generalizacion a colecciones reales no esta validada de forma independiente.
- La longitud de contexto no esta documentada, lo que dificulta planificar la transcripcion de documentos extensos.
- No se documentan sesgos especificos, pero el entrenamiento con renders sinteticos puede no cubrir todas las variantes paleograficas reales.
- La licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento son de dominio publico y el modelo no debe usarse para reclamar derechos sobre los textos historicos subyacentes.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/XiajieGuo/vyutpatti-tangut-vlm-ocr-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Ecosistema Vyutpatti-Tangut: https://github.com/LeonieGUO/vyutpatti-tangut
- Proyecto Vyutpatti: https://github.com/LeonieGUO/vyutpatti
