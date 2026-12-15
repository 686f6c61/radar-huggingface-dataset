# yinkiet/po-extraction-lora

## Resumen

`yinkiet/po-extraction-lora` es un adaptador LoRA de rango 16 publicado por el usuario yinkiet que convierte imagenes de paginas de ordenes de compra (purchase orders) en objetos JSON estructurados. Se construye sobre el modelo multimodal `Qwen/Qwen3-VL-4B-Instruct` mediante la libreria PEFT de Hugging Face y se distribuye como un repositorio de unos 0,1 GB con pesos en safetensors, no como un modelo completo.

El adaptador se entrena durante tres epocas sobre 129 ordenes sinteticas publicas verificadas por maquina, procedentes de 79 proveedores distintos, y los pesos finales corresponden al paso 99 del optimizador. La evaluacion del autor sobre 40 ordenes sinteticas de 25 proveedores no vistos reporta una precision de campo del 98,35 % frente al 71,79 % del modelo base sin ajustar, con 30 de 40 documentos extraidos de forma exacta y cero fallos de esquema.

Su relevancia radica en que demuestra un caso de uso muy concreto de ajuste fino ligero sobre un VLM de 4B parametros: extraccion documental estructurada con validacion de esquema, desplegable en hardware modesto con cuantizacion de 4 bits NF4. Es, sin embargo, un adaptador experimental con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y entrenado solo con datos sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre un modelo base multimodal Qwen3-VL de 4B parametros; el adaptador usa la arquitectura transformer del modelo base |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-VL-4B-Instruct tiene aproximadamente 4B parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Inferencia evaluada con 4-bit NF4; el adaptador en si se distribuye en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | No disponible para el adaptador; el modelo base se distribuye bajo Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 acoplado a `Qwen/Qwen3-VL-4B-Instruct`, un modelo de vision-lenguaje de la familia Qwen3-VL. El adaptador no modifica la arquitectura del modelo base: anade matrices de bajo rango en las capas seleccionadas para especializar la tarea de extraccion de ordenes de compra a partir de imagenes de paginas.

El entrenamiento consistio en tres epocas sobre 129 ordenes de compra sinteticas publicas verificadas por maquina, generadas a partir de 79 proveedores distintos, con pesos finales tomados del paso 99 del optimizador. El corpus de entrenamiento procede del dataset `AyoubChLin/Company-document-dataset-v2`. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplico RLHF, DPO u otra fase de alineamiento. La evaluacion se realizo con renders de PDF a 200 dpi, decodificacion greedy e inferencia en 4 bits NF4.

## Capacidades

- Extraccion de ordenes de compra desde imagenes de paginas a JSON estructurado.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`).
- Manejo de documentos de varias paginas: la instruccion indica suministrar todas las imagenes de pagina en orden de lectura.
- Salida restringida a JSON, pensada para validarse contra un esquema proporcionado en el mensaje de sistema.
- Extraccion de campos de cabecera y de lineas de pedido (line items), segun las metricas de evaluacion del autor.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, modo thinking, audio ni otras modalidades.

## Casos de uso

- Digitalizacion de ordenes de compra en papel o PDF escaneado: el adaptador convierte cada pagina renderizada a 200 dpi en JSON con cabecera y lineas de pedido, reduciendo la introduccion manual en departamentos de compras.
- Integracion en un pipeline de cuentas a pagar: tras la extraccion, el JSON se valida contra un esquema y se contrastan importes y codigos de articulo con el documento fuente antes de registrarlo en el ERP.
- Procesamiento por lotes de archivos historicos: al ser un adaptador LoRA sobre un modelo de 4B, puede ejecutarse en GPU de consumo con cuantizacion NF4 para reprocesar grandes volumenes de ordenes archivadas.
- Extraccion asistida con revision humana: el JSON generado se presenta a un operador que confirma o corrige campos, aprovechando la tasa de exito de documento exacto del 75 % (30/40) reportada por el autor.
- Normalizacion de datos de proveedores: el adaptador se entreno con ordenes de 79 proveedores distintos, por lo que puede usarse como punto de partida para extraer datos de multiples formatos de proveedor antes de consolidarlos.
- Base para ajuste especifico de dominio: al ser un adaptador PEFT pequeno (0,1 GB), un equipo puede reentrenarlo con sus propias ordenes para adaptar el esquema de campos y el idioma a su organizacion.
- Prototipado rapido de extraccion documental: permite evaluar la viabilidad de un flujo VLM + JSON con coste de computo bajo antes de invertir en un sistema de extraccion dedicado.

## Benchmarks y rendimiento

Evaluacion del autor sobre 40 ordenes sinteticas publicas de 25 proveedores no vistos, con renders de PDF a 200 dpi, decodificacion greedy e inferencia en 4 bits NF4. Las filas se emparejaron en orden contra la referencia verificada por maquina.

| Metrica | Modelo base sin ajustar | Adaptador |
|---|---:|---:|
| Precision de campo | 71,79 % | 98,35 % |
| Lineas de pedido exactas | 25/88 | 80/88 |
| Documentos exactos | 0/40 | 30/40 |
| Fallos de parseo JSON | 0/40 | 0/40 |
| Fallos de esquema | 7/40 | 0/40 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos de extraccion documental de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene aproximadamente 4B parametros; en 4 bits NF4 (configuracion usada en la evaluacion) se estima un consumo del orden de 3 a 4 GB de VRAM para los pesos, mas memoria para el procesador de imagen y el contexto. No se proporciona una cifra oficial en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM deberia poder ejecutar el modelo base en 4 bits; GPU de datacenter como A100 o H100 permiten mayor throughput y precision completa en bf16 (en torno a 8-10 GB de VRAM para pesos).
- GPU de consumo: cabe en tarjetas como RTX 3060 de 12 GB, RTX 4070, RTX 4080 o RTX 4090 con cuantizacion de 4 bits; en GPUs de 8 GB puede ser ajustado segun la longitud de contexto y el numero de imagenes por peticion.
- Opciones de despliegue: la model card documenta la carga con `peft`, `transformers` (`AutoModelForImageTextToText`, `AutoProcessor`) y `device_map="auto"`. No se documentan en la informacion disponible integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el adaptador se apoya en `Qwen/Qwen3-VL-4B-Instruct` (modelo base, aproximadamente 4B parametros, licencia Apache 2.0); no se han encontrado en la informacion disponible comparativas con otros adaptadores de extraccion documental ni con modelos especializados de extraccion de ordenes de compra.

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yinkiet/po-extraction-lora | Adaptador LoRA r16 sobre base de ~4B | No disponible | 98,35 % precision de campo; 30/40 documentos exactos (evaluacion del autor) | No disponible (base Apache 2.0) | Hugging Face, 0 descargas |
| Qwen/Qwen3-VL-4B-Instruct (base sin ajustar) | ~4B | No disponible | 71,79 % precision de campo; 0/40 documentos exactos | Apache 2.0 | Hugging Face |
| Otros adaptadores o modelos de extraccion documental | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con 129 ordenes sinteticas de 79 proveedores; el rendimiento en ordenes reales con disenos, idiomas y campos distintos puede degradarse de forma significativa.
- El propio autor advierte de que las ordenes reales pueden usar disenos, idiomas y campos diferentes, y recomienda comprobar recuentos de filas, codigos de articulo e importes monetarios contra el documento fuente.
- Una linea omitida puede desplazar las filas siguientes aunque el JSON sea valido respecto al esquema; la validacion de esquema no garantiza la correccion del contenido.
- La evaluacion se realizo sobre datos sinteticos del mismo origen que el entrenamiento (proveedores retenidos pero misma distribucion sintetica), por lo que las cifras de 98,35 % y 30/40 no son extrapolables sin validacion propia.
- No se declara licencia para el adaptador; el modelo base es Apache 2.0, pero el uso comercial del adaptador requiere aclarar la licencia con el autor.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos, aunque al tratarse de un VLM generativo existe riesgo de inventar campos o valores ausentes en la imagen.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni mantenimiento continuado.
- La carga requiere fijar la revision del modelo base registrada en la configuracion del adaptador; usar otra revision puede romper la compatibilidad de pesos.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/yinkiet/po-extraction-lora
- Modelo base Qwen/Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset de entrenamiento AyoubChLin/Company-document-dataset-v2: https://huggingface.co/datasets/AyoubChLin/Company-document-dataset-v2
