# quan186/hoi-thi-ai-2026-vlm-v1-merged

## Resumen

Hoi-thi-ai-2026-vlm-v1-merged es un ajuste fino (fine-tuning) del modelo vision-lenguaje Qwen2-VL-2B-Instruct, desarrollado por el usuario quan186. Se trata de un checkpoint que fusiona (merge) un adaptador LoRA sobre el modelo base, orientado especificamente a la lectura de imagenes de documentos y a la devolucion de la informacion extraida en formato JSON estructurado. El modelo conserva la arquitectura Qwen2-VL original y esta pensado para tareas de extraccion de datos a partir de capturas o fotografias de documentos.

El modelo parte de Qwen2-VL-2B-Instruct, un transformer multimodal de aproximadamente 2.200 millones de parametros que procesa imagenes y texto de forma conjunta. El ajuste se ha realizado con el objetivo de que el modelo responda con salidas JSON, lo que lo hace util para pipelines de automatizacion documental donde se necesita una salida maquinamente parseable.

Por su tamano reducido (2,2 mil millones de parametros) y su licencia Apache 2.0, es un candidato adecuado para despliegues con recursos limitados, incluida la inferencia en GPU de consumo. La relevancia actual reside en la combinacion de un modelo base ampliamente adoptado con un ajuste orientado a un caso de uso muy concreto: la conversion de documentos en imagen a datos estructurados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2-VL), vision-lenguaje |
| Parametros totales | 2.208.985.600 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2-VL-2B-Instruct, un transformer multimodal que combina un codificador visual con un modelo de lenguaje para procesar entradas de imagen y texto. El checkpoint publicado es el resultado de fusionar un adaptador LoRA (V1) sobre el modelo base, de modo que los pesos resultantes son pesos completos cargables directamente mediante `Qwen2VLForConditionalGeneration` y `AutoProcessor`.

No se dispone de informacion sobre el volumen de datos de entrenamiento del ajuste, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card unicamente indica que el ajuste LoRA se realizo para leer imagenes de documentos y devolver JSON. No se documentan innovaciones tecnicas adicionales mas alla del propio pipeline de merge de LoRA.

## Capacidades

- Generacion de texto y comprension de imagenes (vision-lenguaje) heredadas de Qwen2-VL-2B-Instruct.
- Extraccion de informacion de imagenes de documentos con salida en formato JSON.
- Procesamiento conjunto de imagen y texto mediante `Qwen2VLForConditionalGeneration` y `AutoProcessor`.
- Soporte multilingue limitado a vietnamita e ingles segun la model card.
- Capacidades de razonamiento, codigo, matematicas o tool calling: no documentadas para este ajuste especifico.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (modo thinking, audio): no documentadas.

## Casos de uso

- Digitalizacion de documentos: el modelo recibe la imagen de un documento y devuelve la informacion extraida en JSON, lo que permite alimentar bases de datos o sistemas de gestion documental sin intervencion manual.
- Automatizacion de la entrada de datos (data entry): a partir de fotografias o capturas de formularios, el modelo genera una salida estructurada que puede insertarse directamente en un ERP o CRM.
- Procesamiento de facturas y recibos: al devolver JSON, la salida puede mapearse a esquemas de contabilidad o facturacion de forma automatizada.
- Extraccion de campos en pipelines de OCR inteligente: el modelo complementa al OCR tradicional al interpretar el contenido visual y estructurarlo, reduciendo la logica de post-procesado.
- Verificacion documental: la salida JSON permite comparar los datos extraidos de una imagen con los registros existentes en un sistema.
- Prototipado rapido en entornos con recursos limitados: con 2,2 mil millones de parametros y licencia Apache 2.0, es viable desplegarlo en una GPU de consumo para pruebas de concepto de lectura de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 2,2 mil millones de parametros en precision completa (fp16) se estiman en torno a 5-6 GB de VRAM, cantidad que se reduce con cuantizacion (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamano, es compatible con GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, y con GPU de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, por el tamano del modelo (2,2 mil millones de parametros).
- Opciones de despliegue: carga directa mediante `Qwen2VLForConditionalGeneration` y `AutoProcessor` de la libreria Transformers. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Hoi-thi-ai-2026-vlm-v1-merged | 2,2 B | no disponible | Apache 2.0 | Ajuste LoRA fusionado sobre Qwen2-VL-2B-Instruct, orientado a extraccion JSON de documentos |
| Qwen2-VL-2B-Instruct | 2,2 B | no disponible en la informacion | Apache 2.0 | Modelo base original, capacidades generales vision-lenguaje |
| Otros VLM de tamano similar | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo esta especializado en lectura de documentos y salida JSON; su rendimiento en tareas generales de vision-lenguaje puede diferir del modelo base.
- Idiomas limitados a vietnamita e ingles segun la model card; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion en la extraccion de datos: al generar JSON, puede inventar campos o valores si la imagen es ambigua o de baja calidad.
- La salida JSON no esta garantizada como estrictamente valida; conviene validar y parsear la respuesta en produccion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad para este ajuste.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base Qwen2-VL-2B-Instruct.
- Modelo con muy pocas descargas y sin likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/quan186/hoi-thi-ai-2026-vlm-v1-merged
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Paper de Qwen2-VL: no disponible en la informacion proporcionada
- Repositorio o demo adicional: no disponible en la informacion proporcionada
