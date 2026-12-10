# quan186/hoi-thi-ai-2026-vlm-v3-merged

## Resumen

Hoi Thi AI 2026 VLM V3 es un ajuste fino (fine-tuning) del modelo Qwen2-VL-2B-Instruct, desarrollado por el usuario quan186 para el concurso "Hoi thi Ky thuat AI 2026". Se trata de un modelo de vision-lenguaje (VLM) especializado en la lectura de imagenes de documentos y en la devolucion de la informacion extraida en formato JSON estructurado. El modelo parte de la arquitectura Qwen2-VL, un transformer multimodal con 2.208.985.600 parametros totales.

El modelo se distribuye como un checkpoint fusionado (merged) que integra los pesos LoRA de la version V3 sobre el modelo base, de modo que puede cargarse directamente mediante las clases `Qwen2VLForConditionalGeneration` y `AutoProcessor` de la libreria Transformers, sin necesidad de aplicar adaptadores por separado. El repositorio ocupa 4,4 GB y los pesos estan en formato safetensors.

Su relevancia es limitada pero concreta: cubre un caso de uso muy especifico (extraccion de datos de documentos a JSON) en un contexto de competicion academica, con licencia Apache 2.0 y soporte declarado de vietnamita e ingles. No cuenta con descargas ni valoraciones en el momento de redactar esta ficha, y no se han publicado resultados de benchmarks ni detalles del proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen2-VL (vision-lenguaje) |
| Parametros totales | 2.208.985.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2-VL-2B-Instruct soporta contexto largo, pero el autor no lo declara) |
| Tipos de cuantizacion | no disponible (el repositorio solo incluye safetensors en el formato original) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2-VL-2B-Instruct: un transformer multimodal que combina un codificador visual con un modelo de lenguaje, capaz de procesar imagenes junto con instrucciones de texto y generar respuestas. El ajuste se realizo mediante LoRA (Low-Rank Adaptation) sobre el modelo base, y posteriormente los adaptadores se fusionaron en los pesos del checkpoint final (de ahi el sufijo "merged" y la relacion `base_model_relation: finetune`).

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla la configuracion del LoRA (rango, alpha, modulos objetivo) ni el numero de pasos de entrenamiento. La unica informacion funcional es que el objetivo del ajuste es la lectura de imagenes de documentos y la produccion de salidas JSON.

## Capacidades

- Lectura de imagenes de documentos: el modelo esta ajustado para interpretar capturas o fotografias de documentos y extraer su contenido.
- Generacion de JSON estructurado: la salida esperada es un objeto JSON con los datos extraidos, lo que facilita su integracion en pipelines automatizados.
- Comprension multimodal imagen-texto: al derivar de Qwen2-VL, conserva la capacidad de procesar imagenes junto con instrucciones textuales.
- Generacion de texto en vietnamita e ingles: los dos idiomas declarados en la model card.
- Carga directa con Transformers: compatible con `Qwen2VLForConditionalGeneration` y `AutoProcessor`.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio adicionales: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de documentos administrativos: el modelo puede recibir la imagen de un formulario o certificado y devolver un JSON con los campos relevantes, lo que permite automatizar la entrada de datos en sistemas de gestion.
- Extraccion de datos de facturas y recibos: adecuado para procesar imagenes de facturas y obtener importes, fechas y emisores en formato estructurado, reduciendo la transcripcion manual.
- Procesamiento de documentos en vietnamita: al estar ajustado y declarar soporte de vietnamita, encaja en flujos de digitalizacion de documentacion local (por ejemplo, tramites o registros en Vietnam).
- Integracion en pipelines de OCR inteligente: puede actuar como capa de interpretacion sobre imagenes ya capturadas, transformando el contenido visual en JSON consumible por una base de datos o una API.
- Prototipado rapido de asistentes documentales: su tamano de 2,2 mil millones de parametros y su licencia Apache 2.0 permiten desplegarlo en entornos de desarrollo para validar casos de uso antes de escalar a modelos mayores.
- Investigacion academica y competiciones: disenado para el concurso "Hoi thi Ky thuat AI 2026", sirve como referencia para estudiar el ajuste LoRA de VLMs en tareas de extraccion estructurada.
- Automatizacion de la captura de datos en entornos con poco presupuesto de computo: al ser un modelo de 2B, puede ejecutarse en hardware modesto comparado con VLMs de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 2,2 mil millones de parametros en precision FP16 se estiman en torno a 5-6 GB de VRAM, y en cuantizacion de 8 bits alrededor de 3 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, una GPU consumer con 8 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070) deberia ser suficiente para inferencia en FP16.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo, aunque el autor no lo confirma.
- Opciones de despliegue: carga directa con Transformers mediante `Qwen2VLForConditionalGeneration` y `AutoProcessor`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hoi Thi AI 2026 VLM V3 (este modelo) | 2.208.985.600 | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2-VL-2B-Instruct (modelo base) | aproximadamente 2B | no disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente utilizado |
| Otros VLMs de tamano similar | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con su modelo base, Qwen2-VL-2B-Instruct, del que hereda arquitectura y licencia y al que anade el ajuste LoRA para extraccion de JSON. No se dispone de datos de rendimiento comparativo con otras alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Qwen2-VL-2B-Instruct, podria heredar los sesgos del modelo base, pero el autor no los documenta.
- Riesgo de alucinacion: no evaluado por el autor; en tareas de extraccion de documentos, la generacion de campos JSON inexistentes o incorrectos es un riesgo plausible que requiere validacion posterior.
- Limitaciones de contexto o idioma: solo se declaran vietnamita e ingles; el rendimiento en castellano no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no aporta garantias ni documentacion sobre el proceso de entrenamiento.
- Caveats para produccion: el modelo tiene 0 descargas y 0 valoraciones, carece de benchmarks publicados y no documenta el dataset de entrenamiento; no se recomienda su uso en produccion sin una evaluacion propia exhaustiva.
- El ajuste esta orientado a un caso de uso muy concreto (documentos a JSON); su rendimiento fuera de ese dominio es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quan186/hoi-thi-ai-2026-vlm-v3-merged
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Paper de Qwen2-VL: no disponible en la informacion proporcionada
- Repositorio o demo del autor: no disponible en la informacion proporcionada
