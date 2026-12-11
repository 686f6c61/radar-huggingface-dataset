# ravipanchal/digital-darwin-invoice-lora

## Resumen

Digital Darwin invoice LoRA es un adaptador LoRA para el modelo Qwen/Qwen3-0.6B, desarrollado por el usuario ravipanchal, orientado a la extraccion estructurada de datos de facturas (invoice headers) en formato JSON. El adaptador se entrena sobre la revision `c1899de289a04d12100db370d81485cdf75e47ca` del modelo base en precision FP16 y esta pensado para convertir texto de cabeceras de factura en JSON valido con campos extraidos.

El modelo resuelve un problema concreto de automatizacion documental: la extraccion de campos estructurados a partir de facturas bilingues (ingles y hindi) sin necesidad de un pipeline OCR complejo ni de un modelo de gran tamano. Al apoyarse en Qwen3-0.6B, un modelo de 0,6 mil millones de parametros, el adaptador es muy ligero y apto para despliegues con recursos limitados.

La relevancia actual del adaptador es limitada pero ilustrativa: demuestra que un modelo pequeno con un adaptador LoRA especifico puede superar drasticamente a su base en una tarea de extraccion estructurada. Segun la model card, el modelo base obtiene un 0,00% de JSON valido y un F1 de campos de 0,0000, mientras que el LoRA alcanza un 100,00% de JSON valido, un F1 de 0,9717 y un 80,50% de coincidencia exacta sobre un conjunto de prueba de 200 filas con disenos reservados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en FP16) |
| Idiomas soportados | Ingles (en) e hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parametros. El adaptador LoRA se entrena en FP16 sobre 1.500 cabeceras de factura ficticias y bilingues (ingles e hindi). No se especifica en la informacion disponible el rango del adaptador, el numero de modulos objetivo ni la composicion exacta del dataset mas alla del numero de ejemplos.

El benchmark se realiza sobre disenos reservados (held-out layouts) con 200 filas de prueba. Segun la model card, el rendimiento sobre facturas escaneadas reales no se ha medido. No se indica si hubo RLHF, DPO ni ninguna otra fase de alineacion; el entrenamiento parece ser un ajuste supervisado especifico para la tarea de extraccion.

## Capacidades

- Extraccion de campos estructurados de cabeceras de factura en formato JSON.
- Generacion de JSON valido: segun la model card, el 100,00% de las salidas del LoRA son JSON valido en el conjunto de prueba.
- Capacidad bilingue limitada a ingles e hindi, segun los tags del modelo.
- Tarea de extraccion especifica: no se documentan capacidades generales de razonamiento, codigo o matematicas mas alla de las heredadas del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Digitalizacion de facturas en papel: el adaptador convierte el texto de la cabecera de una factura en un objeto JSON con los campos extraidos, lo que permite ingerir facturas en un sistema de contabilidad sin transcripcion manual. Es adecuado por su tamano reducido y su alta tasa de JSON valido en el benchmark.
- Procesamiento por lotes de facturas bilingues: al soportar ingles e hindi, puede emplearse en entornos con proveedores o clientes de la India y del Reino Unido o Estados Unidos, procesando lotes de cabeceras en un pipeline automatizado.
- Preprocesado en pipelines OCR: el adaptador puede situarse despues de un motor OCR que extraiga el texto de la cabecera y encargarse de la normalizacion a JSON, reduciendo la logica de parseo manual.
- Prototipado rapido de sistemas de extraccion documental: al ser un LoRA sobre un modelo de 0,6B, permite iterar y desplegar en una sola GPU consumer, lo que resulta util para validar un caso de negocio antes de invertir en modelos mayores.
- Integracion en herramientas internas de contabilidad: el script de prediccion (`predict.py`) acepta un fichero JSONL de entrada y produce un JSONL de predicciones, lo que facilita su inclusion en un flujo ETL existente.
- Filtrado y validacion de datos: la salida JSON estructurada permite validar campos obligatorios (por ejemplo, numero de factura, fecha, importe) de forma programatica antes de insertar los registros en una base de datos.

## Benchmarks y rendimiento

Resultados segun la model card, sobre un conjunto de prueba de 200 filas con disenos reservados:

| Modelo | JSON valido | F1 de campos | Coincidencia exacta |
|---|---:|---:|---:|
| Base (Qwen3-0.6B) | 0,00% | 0,0000 | 0,00% |
| LoRA (este adaptador) | 100,00% | 0,9717 | 80,50% |

No se han publicado otros resultados de benchmarks en la informacion disponible. El rendimiento sobre facturas escaneadas reales no se ha medido.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 0,6 mil millones de parametros; en FP16 requiere aproximadamente 1,2 GB solo para pesos, y en cuantizacion de 8 bits o 4 bits baja de 1 GB. El adaptador anade un consumo marginal.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM deberia ser suficiente; una RTX 3060, RTX 4060 o superior es mas que adecuada.
- Cabe en GPU consumer: si, en la mayoria de GPU consumer modernas e incluso en algunas integradas con suficiente memoria compartida.
- Opciones de despliegue: al ser un adaptador LoRA sobre Qwen3-0.6B, puede servirse con vLLM, TGI o llama.cpp/Ollama tras fusionar o cargar el adaptador, segun el soporte de cada herramienta para LoRA. La model card menciona un script `predict.py` propio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada. Como referencia estructural, se compara con el modelo base y con la categoria de adaptadores de extraccion documental:

| Modelo | Parametros | Contexto | JSON valido (benchmark del autor) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Digital Darwin invoice LoRA | 0,6B (base) | no disponible | 100,00% | Apache 2.0 | Hugging Face |
| Qwen3-0.6B (base) | 0,6B | no disponible | 0,00% | Apache 2.0 | Hugging Face |
| Alternativas de extraccion documental | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos comparables con datos publicados en la informacion disponible.

## Limitaciones y advertencias

- El rendimiento sobre facturas escaneadas reales no se ha medido; el benchmark se limita a 200 filas de disenos reservados y a datos ficticios.
- El entrenamiento se realizo sobre 1.500 cabeceras ficticias, por lo que la generalizacion a formatos reales, ruido OCR o variaciones tipograficas es incierta.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar valores de campos si el texto de entrada es ambiguo o incompleto, aunque la tasa de JSON valido sea alta.
- Cobertura linguistica limitada a ingles e hindi; no se documenta soporte de castellano ni de otras lenguas.
- No se documentan sesgos conocidos, pero al entrenarse con datos ficticios bilingues podria reflejar sesgos de esos datos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-0.6B, tambien Apache 2.0 segun los tags.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validacion externa.
- No se documentan la longitud de contexto efectiva ni el comportamiento con entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/ravipanchal/digital-darwin-invoice-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Revision del modelo base: c1899de289a04d12100db370d81485cdf75e47ca
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
