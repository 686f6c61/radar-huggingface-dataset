# PelerinCorp/datasheet-extractor

## Resumen

Fine Print (datasheet-extractor) es un modelo de extraccion de informacion desarrollado por PelerinCorp que lee datasheets en PDF de componentes electronicos y devuelve las especificaciones clave como un unico registro JSON. Se obtiene mediante ajuste fino con LoRA (rango 16, 3 epocas) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4 000 millones de parametros, a partir de 1 080 datasheets (387 reguladores LDO, 320 amplificadores operacionales y 373 reguladores step-down integrados).

El modelo cubre tres familias de componentes con 14, 15 y 17 campos respectivamente: rango de tension de entrada, tipo y valores de salida, corriente de salida, dropout, corriente de reposo, rango de temperatura, encapsulados, GBW, slew rate, frecuencia de conmutacion, eficiencia pico, entre otros. Su relevancia practica radica en que convierte documentos tecnicos no estructurados en datos consultables, con una precision medida del 92,9 % al 95,1 % de campos correctos sobre 45 datasheets fuera del conjunto de entrenamiento.

Se distribuye en formato GGUF cuantizado a 4 bits (Q4_K_M, 2,5 GB) para llama.cpp y Ollama, con una demo web publica y el codigo de extraccion de texto exacto con el que fue entrenado. La licencia es Apache 2.0 y el modelo esta orientado unicamente a ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Instruct-2507) con adaptador LoRA rango 16 |
| Parametros totales | Aproximadamente 4 000 millones (modelo base Qwen3-4B-Instruct-2507; dato no verificado en el recuento del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; la entrada se trunca a 12 000 caracteres de texto extraido |
| Tipos de cuantizacion | Q4_K_M (GGUF, 4 bits); el modelo base admite otras cuantizaciones GGUF estandar |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (datasheet-extractor-Q4_K_M.gguf, 2,5 GB); adaptador LoRA sobre el modelo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4 000 millones de parametros, y se ajusta con LoRA de rango 16 durante 3 epocas sobre 1 080 datasheets. Los datos de entrenamiento no incluyen el PDF completo: el texto se extrae con PyMuPDF 1.28.2, se conservan las primeras paginas y las mas densas en especificaciones, las tablas almacenadas por columnas se leen por filas y se envian al modelo los primeros 12 000 caracteres junto con una instruccion fija. Las respuestas de entrenamiento fueron generadas por DeepSeek V4.1 Flash (deepseek-ai/DeepSeek-V4.1-Flash-1017, licencia MIT) a traves de Hugging Face Inference Providers, con 1 328 datasheets procesados por unos 2,31 USD; 21 de las 1 080 respuestas de entrenamiento llevan correcciones manuales. Se eliminaron del conjunto los datasheets casi identicos a ejemplos de test o benchmark.

La innovacion tecnica principal no reside en la arquitectura, sino en el pipeline de extraccion de texto acoplado al prompt de entrenamiento: el modelo esta calibrado para un formato concreto de lectura del PDF, de modo que usar otra extraccion degrada la precision. El resultado medido del ajuste fino frente al modelo base, sobre 210 datasheets retenidos y evaluados contra las respuestas del profesor, eleva la proporcion de campos correctos del 80,5 % al 93,7 % en LDO, del 68,7 % al 93,0 % en amplificadores operacionales y del 78,1 % al 96,5 % en reguladores buck, con JSON valido en todos los casos.

## Capacidades

- Extraccion estructurada de especificaciones a JSON para tres familias: reguladores LDO (14 campos), amplificadores operacionales (15 campos) y reguladores step-down con interruptor integrado (17 campos).
- Generacion de JSON valido en el 100 % de las evaluaciones reportadas.
- Conversacion de un solo turno efectivo: la entrada es texto extraido del PDF mas una instruccion fija; no esta disenado para dialogos multi-turno.
- Capacidad multilingue limitada al ingles; el vocabulario de especificaciones maneja unidades, rangos y nombres de encapsulado en ingles.
- No dispone de tool calling, function calling, modo de razonamiento extendido, vision ni audio en la informacion proporcionada.
- Compatible con endpoints (etiqueta endpoints_compatible) y ejecutable en llama.cpp y Ollama via GGUF.

## Casos de uso

- Rellenado previo de bases de datos de componentes: procesar por lotes los datasheets de un catalogo y volcar el JSON en una base SQL o documental para su revision posterior por un ingeniero.
- Comparacion de candidatos para diseno: extraer los campos clave de varios reguladores o amplificadores y construir tablas comparativas de corriente de salida, dropout, rango de tension o relacion con encapsulados disponibles.
- Indexacion para buscador tecnico: alimentar un indice de busqueda con campos estructurados (rango de entrada, corriente de salida, encapsulado) para filtrar partes por especificacion numerica.
- Automatizacion de tareas de compras o BOM: a partir de un listado de referencias, recuperar especificaciones de los datasheets disponibles para comprobar sustitutos equivalentes.
- Asistencia en documentacion de productos: pregenerar fichas internas a partir de datasheets de fabricante y marcar los campos de temperatura, corriente de reposo o eficiencia pico para revision humana.
- Evaluacion de librerias y trazabilidad de datos: el codigo incluido (extract_specs.py, build_dataset.py, app.py) permite reproducir el mismo pipeline offline en PC sin GPU, util para equipos que no pueden enviar PDFs a servicios externos.

## Benchmarks y rendimiento

Evaluacion local sobre 45 datasheets fuera del conjunto de entrenamiento, con 15 por familia, comparando la cuantizacion de 4 bits ejecutada en un portatil frente a una clave revisada:

| Modelo | LDO (15) | Amplificadores operacionales (15) | Buck (15) |
|---|---|---|---|
| Esta version (4 bits, portatil) | 94,3 % (198/210) | 95,1 % (214/225) | 92,9 % (237/255) |
| Version anterior (solo LDO y op-amps) | 92,4 % (194/210) | 93,8 % (211/225) | No cubierto |

Comparacion frente al modelo base sobre 210 datasheets retenidos, puntuados contra las respuestas del profesor:

| Modelo | LDO | Amplificadores operacionales | Buck |
|---|---|---|---|
| Qwen3-4B-Instruct-2507 base | 80,5 % | 68,7 % | 78,1 % |
| Fine Print (ajuste LoRA) | 93,7 % | 93,0 % | 96,5 % |

En los 30 datasheets compartidos entre versiones, la nueva corrige 11 campos e introduce 4 errores; puntua mejor en 6 datasheets, peor en 2 y empata en 22. El autor advierte que esta muestra no permite establecer una mejora de rendimiento (test de signos emparejado bilateral, p = 0,289). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia con la cuantizacion Q4_K_M: archivo GGUF de 2,5 GB; con llama-cpp-python cabe holgadamente en GPU consumer de 6 a 8 GB de VRAM (RTX 3060, RTX 4070, RTX 4090) y en CPU.
- En la demo de referencia se ejecuta en CPU por defecto: 5 a 10 minutos por datasheet con dos nucleos; mas rapido con mas nucleos o con compilacion GPU de llama-cpp-python.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas para el GGUF Q4_K_M; A100 y H100 no son necesarias para esta carga, aunque acelerarian el tiempo por documento.
- Opciones de despliegue: llama.cpp / llama-cpp-python, Ollama mediante el GGUF, y despliegue local mediante la aplicacion FastAPI/Gradio descrita en la model card (app.py, http://127.0.0.1:7860). No se documenta soporte de vLLM ni TGI.
- Throughput y latencia: no se proporcionan cifras de tokens por segundo; el unico dato de latencia es el tiempo por datasheet en CPU indicado arriba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fine Print (datasheet-extractor) | ~4 000 millones (base Qwen3-4B-Instruct-2507) + LoRA rango 16 | Entrada truncada a 12 000 caracteres | Extraccion de especificaciones de datasheets de electronica a JSON | Apache 2.0 | GGUF en Hugging Face, demo web y codigo local |
| Qwen3-4B-Instruct-2507 (modelo base) | ~4 000 millones | No disponible en esta informacion | Modelo generalista conversacional | Apache 2.0 | Hugging Face |
| Version anterior de Fine Print | ~4 000 millones (base) | Igual que la version actual | Solo LDO y amplificadores operacionales | No disponible en esta informacion | No disponible en esta informacion |

No se dispone en la informacion proporcionada de otros modelos comparables especificamente orientados a la extraccion de especificaciones de datasheets electronicos.

## Limitaciones y advertencias

- Un valor que solo aparezca mas alla de los 12 000 caracteres de texto leido se pierde; ocurre en datasheets largos con tablas de pedido al final.
- Los PDF escaneados (imagenes de paginas) no producen resultado: el modelo necesita texto real.
- Solo cubre reguladores LDO, amplificadores operacionales y reguladores buck con interruptor integrado; otras familias (convertidores boost, controladores sin interruptor integrado, MOSFET, etc.) no estan soportadas y el modelo devolvera los campos de la familia seleccionada sea cual sea el PDF.
- Aproximadamente 1 de cada 17 campos es erroneo en datasheets nuevos; el propio autor recomienda verificar en el datasheet qualquer dato del que se dependa.
- Errores tipicos observados: confundir columnas minimo/maximo con el valor tipico, dar una clasificacion absolute maximum como rango de alimentacion de operacion, tomar la corriente de reposo en el modo de operacion equivocado (conmutacion en lugar de sin conmutacion, total en lugar de por amplificador), cifras en otra unidad, encapsulados inexistentes en el texto y fabricantes inferidos cuando el texto no los nombra.
- El modelo esta entrenado con una extraccion y un prompt concretos; usar otro metodo de extraccion de texto o otro prompt incrementa los errores.
- No esta destinado a decisiones criticas para la seguridad sin revision humana (prellenado de bases de datos, comparacion de candidatos e indexacion de busqueda son los usos previstos).
- Solo ingles; no se garantiza el manejo correcto de datasheets en otros idiomas.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios, sin restriccion de campo de uso en la informacion disponible.
- Los conjuntos de datos de datasheets y respuestas de entrenamiento no estan publicados, lo que limita la auditoria de sesgos o de cobertura de fabricantes.

## Enlaces

- Hugging Face: https://huggingface.co/PelerinCorp/datasheet-extractor
- Demo online: https://fineprint-pelerin.vercel.app
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo profesor citado: deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio de ruedas CPU para llama-cpp-python: https://abetlen.github.io/llama-cpp-python/whl/cpu
- Codigo de extraccion y aplicacion: carpeta code/ dentro del repositorio de Hugging Face (extract_specs.py, build_dataset.py, app.py)
