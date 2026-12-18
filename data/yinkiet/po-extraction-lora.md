# yinkiet/po-extraction-lora

## Resumen

`yinkiet/po-extraction-lora` es un adaptador LoRA de rango 16 entrenado sobre el modelo multimodal Qwen/Qwen3-VL-4B-Instruct para extraer pedidos de compra (purchase orders) desde imagenes de pagina a JSON estructurado. Lo publica el usuario yinkiet en Hugging Face como un adaptador PEFT (repo de 0,1 GB) con pipeline `image-text-to-text`, pensado para convertir PDF, PNG o JPG en datos de negocio validables contra un esquema.

El problema que resuelve es acotado pero frecuente: digitalizar documentos de compra heterogeneos (79 proveedores distintos en el corpus) sin entrenar un modelo desde cero. El adaptador se entreno durante tres epochs sobre 129 pedidos sinteticos publicos verificados por maquina, con pesos finales del paso de optimizador 99. Su relevancia practica esta en la mejora medida frente al modelo base sin ajustar: la exactitud de campo pasa del 71,79 % al 98,35 % y los fallos de esquema se reducen de 7/40 a 0/40 en el conjunto de evaluacion.

No es un modelo fundacional ni un checkpoint completo: es un delta de bajo rango que requiere cargar el modelo base Qwen3-VL-4B-Instruct en la revision registrada en la configuracion del adaptador. La licencia del adaptador no esta declarada; el modelo base se distribuye bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT, rango 16) sobre Qwen3-VL-4B-Instruct (transformer multimodal vision-lenguaje) |
| Parametros totales | No disponible (adaptador; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Inferencia evaluada con 4-bit NF4; el adaptador en si se distribuye en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | No disponible para el adaptador; el modelo base es Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 acoplado a Qwen/Qwen3-VL-4B-Instruct, un modelo multimodal de 4.000 millones de parametros que procesa imagenes y texto. El adaptador no modifica la arquitectura del base: anade matrices de bajo rango entrenables sobre las capas del transformer, de modo que la carga requiere `PeftModel.from_pretrained` sobre el modelo base cargado en la revision exacta indicada en `PeftConfig`.

El entrenamiento se realizo durante tres epochs sobre 129 pedidos de compra sinteticos publicos verificados por maquina, procedentes de 79 proveedores, usando el dataset AyoubChLin/Company-document-dataset-v2. Los pesos finales corresponden al paso de optimizador 99. No se documentan en la informacion disponible detalles sobre composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales. La evaluacion se hizo con renders de PDF a 200 dpi, decodificacion greedy e inferencia en 4-bit NF4.

## Capacidades

- Extraccion de campos de pedidos de compra desde imagenes de pagina a JSON estructurado.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`), con soporte para multiples paginas en orden de lectura.
- Salida controlada por esquema: el esquema de extraccion y sus reglas de etiquetado se suministran en el mensaje de sistema.
- Generacion de JSON con cero fallos de parseo y cero fallos de esquema en el conjunto de evaluacion (40 documentos).
- Capacidad de procesar documentos de varios proveedores y layouts distintos (79 proveedores en entrenamiento, 25 proveedores no vistos en evaluacion).
- Capacidades heredadas del modelo base Qwen3-VL-4B-Instruct (vision-lenguaje general, razonamiento, texto), aunque no estan documentadas ni evaluadas en la model card del adaptador.
- No se documenta soporte de tool calling, agentes, modo thinking ni capacidades multilingues especificas del adaptador.

## Casos de uso

- Digitalizacion de pedidos de compra en un ERP: el adaptador convierte PDF, PNG o JPG de pedidos en JSON validable contra un esquema, listo para insertar en el sistema de compras; la exactitud de campo del 98,35 % en documentos sinteticos lo hace adecuado para flujos con validacion posterior.
- Automatizacion de cuentas a pagar: extraer lineas de pedido, codigos de articulo e importes para conciliar con facturas; requiere comprobar recuentos de filas e importes contra el documento fuente.
- Procesamiento por lotes de archivo documental: al ser un adaptador ligero (0,1 GB) sobre un base de 4B, se puede desplegar junto al base en un unico servicio y procesar volumenes de pedidos con decodificacion greedy.
- Integracion en aplicaciones locales con datos confidenciales: la model card recomienda mantener pedidos confidenciales en una app local en lugar de la demo publica de Hugging Face, de modo que el adaptador encaja en despliegues on-premise.
- Validacion de proveedores y auditoria: extraer campos de pedidos de 79 proveedores distintos para comparar formatos y detectar discrepancias en codigos de articulo o importes.
- Pipeline de extraccion con verificacion humana: usar el JSON como borrador estructurado y validar contra el esquema antes de su uso, aprovechando el 0/40 de fallos de esquema en evaluacion.
- Prototipado rapido de extraccion documental: cargar el adaptador con PEFT y el procesador de imagenes para probar un esquema nuevo con pocos ejemplos, dado el bajo coste de entrenamiento (129 documentos, 3 epochs).

## Benchmarks y rendimiento

Evaluacion sobre 40 pedidos sinteticos publicos de 25 proveedores no vistos, comparando el modelo base sin ajustar y el adaptador, con renders a 200 dpi, decodificacion greedy e inferencia 4-bit NF4:

| Metrica | Base sin ajustar | Adaptador |
|---|---:|---:|
| Exactitud de campo | 71,79 % | 98,35 % |
| Lineas de pedido exactas | 25/88 | 80/88 |
| Documentos exactos | 0/40 | 30/40 |
| Fallos de parseo JSON | 0/40 | 0/40 |
| Fallos de esquema | 7/40 | 0/40 |

No se han publicado resultados de benchmarks en la informacion disponible para tareas generales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,1 GB; el modelo base Qwen3-VL-4B-Instruct en 4-bit NF4 ocupa aproximadamente 2-3 GB de pesos, mas overhead de procesador de imagenes y cache de activaciones (estimacion, no publicada en la model card).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del base (4B), cabe en GPUs consumer de gama alta con cuantizacion 4-bit (por ejemplo, RTX 4090, 24 GB) y en GPUs de datacenter (A100, H100) con margen amplio.
- Cabe en consumer GPU: si, con cuantizacion 4-bit NF4, que es la configuracion usada en la evaluacion.
- Opciones de despliegue: PEFT + transformers (`PeftModel.from_pretrained` sobre `AutoModelForImageTextToText`) con `device_map="auto"`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia, el unico punto de comparacion documentado es el modelo base Qwen3-VL-4B-Instruct sin ajustar, con los resultados de la tabla de benchmarks anterior (71,79 % de exactitud de campo y 7/40 fallos de esquema frente al 98,35 % y 0/40 del adaptador).

| Modelo | Parametros | Contexto | Rendimiento en extraccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yinkiet/po-extraction-lora | Adaptador LoRA r16 sobre base 4B | No disponible | 98,35 % exactitud de campo; 30/40 documentos exactos | No disponible (base Apache 2.0) | Hugging Face (27 descargas) |
| Qwen/Qwen3-VL-4B-Instruct (base sin ajustar) | 4B | No disponible | 71,79 % exactitud de campo; 0/40 documentos exactos | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Entrenado solo con 129 pedidos sinteticos publicos de 79 proveedores; pedidos reales pueden usar layouts, idiomas y campos distintos.
- Riesgo de alucinacion y de desplazamiento de filas: una linea omitida puede desplazar las filas siguientes aunque el JSON sea valido contra el esquema; hay que comprobar recuentos de filas, codigos de articulo e importes contra el documento fuente.
- Solo 30/40 documentos exactos en evaluacion: el 25 % restante contiene al menos un error de campo o de linea.
- La licencia del adaptador no esta declarada, por lo que el uso comercial no esta garantizado; el modelo base es Apache 2.0.
- No se documentan idiomas soportados; la evaluacion se hizo sobre pedidos sinteticos en el idioma del dataset, no verificado en la informacion disponible.
- La demo publica de Hugging Face procesa los archivos en la plataforma; los pedidos confidenciales deben procesarse en local.
- Requiere cargar el modelo base en la revision exacta registrada en la configuracion del adaptador; una revision distinta puede degradar el rendimiento.
- La salida debe validarse contra el esquema antes de usarse en produccion; el esquema y las reglas de etiquetado deben suministrarse en el mensaje de sistema.
- No hay datos de latencia, throughput ni de comportamiento con documentos escaneados de baja calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yinkiet/po-extraction-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/AyoubChLin/Company-document-dataset-v2
- Demo (Space): https://huggingface.co/spaces/yinkiet/po-extract
