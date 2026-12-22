# NMMAITA/jordan-invoice-qwen3vl-2b

## Resumen

Jordan Invoice Reader es un modelo de vision-lenguaje especializado en extraer datos estructurados de facturas jordanas, desarrollado por NMMAITA. Se trata de un fine-tuning con QLoRA de Qwen3-VL-2B-Instruct, orientado a devolver un unico objeto JSON con los campos exigidos por el sistema nacional de facturacion electronica de Jordania (JoFotara): datos del proveedor y comprador, numeros de factura y fecha, moneda, lineas de detalle, subtotal, tipo de IVA, cuota y total.

El modelo resuelve un problema acotado pero costoso en la practica: digitalizar facturas en arabe, ingles o mixtas con fiabilidad suficiente para integrarse en un flujo de contabilidad. Su relevancia radica en que un modelo de 2.000 millones de parametros, cuantizado a 4 bits y ejecutable en un portatil sin conexion, supera en precision a un modelo 13 veces mayor en el conjunto de prueba presentado por el autor.

El repositorio distribuye pesos GGUF para llama.cpp (Q4_K_M y Q8_0), un codificador visual en f16 y el adaptador LoRA en formato PEFT. La licencia es Apache 2.0 y los idiomas declarados son arabe e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3-VL-2B-Instruct) con adaptador LoRA |
| Parametros totales | 2B (modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (1,0 GB), Q8_0 (1,7 GB), codificador visual mmproj en f16 (0,76 GB); adaptador LoRA en 70 MB |
| Idiomas soportados | arabe, ingles (incluye facturas mixtas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y adaptador LoRA/PEFT para Transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B-Instruct, un modelo multimodal de tipo vision-lenguaje que procesa imagen y texto para generar texto. Sobre esa base se aplico un fine-tuning QLoRA en 4 bits NF4, con rango LoRA r=16 y alpha=32 sobre todas las proyecciones del modelo de lenguaje, durante 1 epoca y con la perdida calculada unicamente sobre la respuesta. El entrenamiento se ejecuto en una T4 gratuita de Kaggle en aproximadamente 4,4 horas.

Los datos consisten en 5.000 facturas jordanas sinteticas renderizadas desde HTML: recibos, facturas simples, facturas corporativas y disenos compuestos aleatoriamente con numeros senuelo. Las imagenes se sometieron a distorsiones de foto, escaneo, desvanecimiento y pliegues. Las etiquetas se generan antes del renderizado, por lo que son exactas. La version 2 del fine-tuning se entreno con disenos aleatorios para que el modelo aprenda a leer las etiquetas del documento en lugar de memorizar posiciones fijas de campos, lo que mejora notablemente la generalizacion a disenos no vistos.

## Capacidades

- Extraccion de campos de facturas jordanas a partir de una imagen (foto o escaneo), devolviendo un unico objeto JSON con 12 claves fijas: `supplier_name`, `supplier_tax_number`, `buyer_name`, `buyer_tax_number`, `invoice_number`, `invoice_date`, `currency`, `items`, `subtotal`, `tax_rate`, `tax_amount` y `total`.
- Extraccion de lineas de detalle con `description`, `quantity`, `unit_price` y `line_total`.
- Lectura de documentos en arabe, ingles o mixtos, incluyendo conversion de digitos arabigo-induos a 0-9.
- Normalizacion de fechas al formato YYYY-MM-DD (dia antes que mes en facturas jordanas) y de tipos de IVA como fraccion (0,16 para el 16 %).
- Manejo de importes con hasta tres decimales (fils) y monedas JOD o USD.
- Capacidad conversacional y de instrucciones heredada del modelo base Qwen3-VL-2B-Instruct.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Digitalizacion masiva de facturas para contabilidad: el modelo procesa cada imagen y devuelve JSON listo para insertar en un ERP o base de datos, con un coste marginal nulo al ejecutarse en local.
- Cumplimiento con JoFotara: los campos extraidos coinciden con los que exige el sistema nacional de facturacion electronica jordano, lo que permite generar los registros de envio con validacion previa.
- Despliegue en portatil sin conexion: con `llama-server` y los GGUF Q4_K_M mas el mmproj f16, el modelo corre en un MacBook con Apple Silicon a unos 12 segundos por factura, adecuado para pequenas oficinas con requisitos de privacidad.
- Procesamiento por lotes en servidor modesto: al ocupar alrededor de 1,8 GB en disco para el par Q4_K_M + mmproj, se puede desplegar en contenedores con poca memoria y atender peticiones via endpoint compatible con OpenAI.
- Revision asistida con validacion programatica: el flujo recomendado separa extraccion (modelo) y decision (codigo validador de totales, IVA, formato de NIF y fechas), de modo que las facturas con incoherencias se marcan para revision humana.
- Extraccion de lineas de detalle para conciliacion de compras: la F1 de 98,1 % en elementos permite reconstruir el desglose de productos y precios unitarios de facturas corporativas.
- Integracion en aplicaciones de gestion documental para pymes jordanas: el modelo puede actuar como primer paso de un pipeline OCR estructurado, con el parser y el validador del proyecto como capa de saneamiento.

## Benchmarks y rendimiento

Resultados sobre 300 facturas de prueba no vistas en entrenamiento (150 con disenos de entrenamiento y 150 con un diseno completamente excluido):

| Modelo | Precision documento | Precision campo | F1 elementos | JSON valido | Errores silenciosos |
|---|---|---|---|---|---|
| Qwen3-VL-2B base | 3,3 % | 55,6 % | 34,7 % | 95,0 % | 26,0 % |
| Fine-tuned v1 (3 disenos fijos) | 58,3 % | 90,4 % | 94,4 % | 99,7 % | 11,7 % |
| Fine-tuned v2 (fp16) | 88,3 % | 97,9 % | 98,1 % | 100 % | 4,7 % |
| Fine-tuned v2, Q4_K_M | 83,3 % | 98,0 % | 96,5 % | 100 % | 5,3 % |

En el diseno excluido del entrenamiento, la version 2 acierta completamente el 89 % de las facturas frente al 31 % de la version 1.

Comparativa sobre las mismas 62 facturas frente a un modelo 13 veces mayor:

| Mismo conjunto de 62 facturas | Precision documento | Precision campo | Errores silenciosos |
|---|---|---|---|
| Qwen3.8-27B (via Groq) | 25,8 % | 84,9 % | 41,9 % |
| Este modelo (v2) | 91,9 % | 98,1 % | 4,8 % |

## Requisitos de hardware

- VRAM estimada: alrededor de 1,8 GB para Q4_K_M + mmproj f16; aproximadamente 2,5 GB para Q8_0 + mmproj f16.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; tambien funciona en CPU y en Apple Silicon.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y portatiles con GPU integrada de gama media.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj`), Ollama y cualquier runtime compatible con GGUF multimodal; el adaptador LoRA permite usar Transformers + PEFT sobre el modelo base.
- Latencia y throughput: aproximadamente 12 segundos por factura en un MacBook con Apple Silicon, sin conexion y sin coste de API. No se han publicado cifras de throughput en GPU.
- Parametros de ejecucion sugeridos por el autor: `-c 8192 --image-max-tokens 1024 --jinja`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision documento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (v2, Q4_K_M) | 2B | no disponible | 83,3 % (fp16: 88,3 %) | Apache 2.0 | GGUF y LoRA en Hugging Face |
| Qwen3-VL-2B-Instruct base | 2B | no disponible | 3,3 % | Apache 2.0 | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 25,8 % (62 facturas) | no disponible | via Groq |
| Fine-tuned v1 | 2B | no disponible | 58,3 % | Apache 2.0 | no disponible |

La comparativa muestra que, en esta tarea concreta, un modelo especializado de 2B supera ampliamente tanto a su base sin fine-tuning como a un modelo generalista 13 veces mayor.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente con facturas sinteticas; el autor indica que hay una prueba en curso con fotos reales de movil y que cabe esperar puntuaciones menores en imagenes del mundo real.
- Solo cubre facturas jordanas en JOD o USD; formatos de otros paises no estan probados.
- Alrededor del 5 % de las respuestas son incorrectas sin infringir ninguna regla de validacion (errores silenciosos), por lo que el autor recomienda ejecutar siempre el validador y revisar manualmente los documentos importantes.
- El modelo depende de un prompt de instruccion muy especifico; desviarse de ese formato puede degradar la salida.
- Riesgo de alucinacion en campos ausentes o ilegibles: la instruccion pide usar `null`, pero no hay garantia de que se cumpla en todos los casos.
- No se documentan sesgos particulares ni evaluaciones de robustez frente a documentos manipulados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-2B-Instruct impone sus propios terminos que conviene revisar antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NMMAITA/jordan-invoice-qwen3vl-2b
- Demo (Space): https://huggingface.co/spaces/NMMAITA/jordan-invoice-reader
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
