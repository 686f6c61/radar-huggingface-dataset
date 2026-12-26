# rafiki-ai-paneotech/momo-sms-parser-rules

## Resumen

`momo-sms-parser-rules` es un parser de reglas escrito en TypeScript, publicado por Rafiki AI (PANEOTECH PTY LTD), que extrae la informacion estructurada de mensajes de confirmacion de dinero movil recibidos por SMS o WhatsApp. Cubre diez proveedores (M-Pesa, Airtel Money, MTN MoMo, Orange Money, Wave, Tigo Pesa, T-Kash, HaloPesa, Moov Money y EzyPesa) en ingles, kiswahili y frances, y devuelve el tipo de transaccion, el proveedor y los campos de codigo, importe, moneda, nombre, numero, fecha, hora, saldo y comision. No es una red neuronal: es una bateria de expresiones regulares sin dependencias, con cantidades convertidas a numeros y monedas normalizadas a codigos ISO.

El paquete es el port a TypeScript de la linea base en Python publicada junto al dataset `momo-synthetic-data` (`momo_common.py`). Es relevante por su perfil de despliegue: al no requerir modelo ni entorno de ejecucion de IA, puede ejecutarse en el navegador, en una aplicacion movil o en un servidor pequeno, y su coste de inferencia es lineal en la longitud del texto. En el conjunto de evaluacion publicado de 160 mensajes alcanza un micro F1 de campo de 0,816 y un 87,5 % de acierto en el tipo de transaccion, por encima del 77,5 % obtenido por su contraparte neuronal `momo-message-parser` en el mismo conjunto para esa tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reglas deterministas (expresiones regulares) en TypeScript, sin dependencias |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa un mensaje completo; coste lineal en la longitud del texto) |
| Tipos de cuantizacion | no aplica (no hay pesos) |
| Idiomas soportados | Ingles (en), kiswahili (sw), frances (fr) |
| Licencia | MIT (PANEOTECH PTY LTD) |
| Formato de pesos | no aplica; codigo fuente TypeScript ejecutable directamente en Node 22.6 o posterior con `--experimental-strip-types` |

## Arquitectura y entrenamiento

No hay entrenamiento ni pesos: el sistema es un conjunto de reglas basadas en expresiones regulares que reconocen los patrones textuales de los mensajes de confirmacion de cada proveedor, clasifican el tipo de transaccion (`received`, `sent`, `payment`, `withdrawal`, `deposit`, `reversal`, `airtime` o `none`) e identifican los campos. La conversion de cantidades a numeros, la retirada de espacios y signos en los numeros de telefono y la normalizacion de monedas a codigos ISO se aplican antes de la comparacion exacta de campos.

El diseño es puro: no accede al entorno ni a la red, nunca lanza excepciones y no registra el texto procesado. La interfaz publica expone `parseMomoRules(text)` y `toMomoSchema(text, raw)`, con un esquema de salida del tipo `{ is_transaction, type, provider, amount: { text, value, currency }, ... }`. El conjunto de evaluacion cubre 22 formatos de proveedor del dataset `momo-synthetic-data`; no se documenta ningun proceso de RLHF, DPO ni anotacion adicional.

## Capacidades

- Extraccion de tipo de transaccion: `received`, `sent`, `payment`, `withdrawal`, `deposit`, `reversal`, `airtime` y `none` para mensajes que no son confirmaciones.
- Identificacion del proveedor entre diez operadores de dinero movil.
- Extraccion de campos: codigo de transaccion, importe, moneda, nombre, numero, fecha, hora, saldo y comision.
- Normalizacion de importes como numeros y de monedas como codigos ISO.
- Deteccion de mensajes no transaccionales mediante la etiqueta `none`.
- Soporte de mensajes recibidos por SMS o por WhatsApp.
- Sin requisitos de modelo: ejecutable en navegador, aplicacion movil o servidor pequeno.

## Casos de uso

- Conciliacion de cobros en un comercio: el parser convierte el SMS o el mensaje de WhatsApp del cliente en un registro con importe, moneda, saldo y codigo de transaccion, de modo que el sistema de caja puede cruzar el pago sin intervencion manual. Es adecuado porque la extraccion es determinista y no necesita GPU. Conviene recordar que el mensaje no prueba el pago: la verificacion final debe hacerse contra el proveedor.
- Registro financiero personal en una aplicacion movil: la aplicacion lee los mensajes entrantes en el dispositivo y guarda cada transaccion como un objeto con tipo, importe y fecha. Al ejecutarse en el navegador o en el telefono, el contenido sensible no sale del dispositivo.
- Enrutado de notificaciones en un back office: mensajes con tipo `none` se descartan y las confirmaciones se dirigen a la cola de tesoreria o de atencion al cliente segun el proveedor detectado.
- Deteccion de reembolsos y reversos: la clasificacion `reversal` permite marcar automaticamente operaciones que deben compensarse en el sistema contable.
- Investigacion sobre fraude y mensajes sospechosos: el parser separa el tipo de transaccion para alimentar analisis posteriores y puede combinarse con un detector de estafas, dado que los mensajes fraudulentos imitan confirmaciones reales.
- Despliegue en entornos con recursos limitados: una ONG o un operador de pagos con infraestructura minima puede procesar lotes de SMS en un servidor pequeno o en una funcion sin servidor, con coste lineal en el texto y sin infraestructura de inferencia.
- Extraccion multiidioma en mercados de Africa Oriental y Occidental: los mismos mensajes en ingles, kiswahili y frances se procesan con la misma interfaz.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Micro F1 de campos en `data/parse/heldout.jsonl` (160 mensajes, 22 formatos, telefonos enmascarados) | 0,816 |
| Acierto en tipo de transaccion en el mismo conjunto | 87,5 % |
| Micro F1 de campos en copia no enmascarada | 0,845 |
| Micro F1 de campos de `momo-message-parser` en el mismo conjunto | 77,5 % (tipo de transaccion) |

La evaluacion se reproduce con `node --experimental-strip-types score.ts heldout.jsonl`. La coincidencia de campos es exacta tras normalizar importes como numeros, numeros sin espacios ni signos y monedas como codigos ISO.

## Requisitos de hardware

- VRAM: 0 GB. No hay pesos ni inferencia en acelerador.
- CPU: cualquier CPU; el coste de procesamiento es lineal en la longitud del texto y no se publican medidas de latencia ni de rendimiento por segundo.
- Compatibilidad: Node.js 22.6 o posterior para ejecutar los archivos `.ts` con `--experimental-strip-types`; tambien puede compilarse a JavaScript para entornos sin TypeScript en tiempo de ejecucion.
- Opciones de despliegue: navegador, aplicacion movil empaquetada con el codigo, funcion sin servidor o servidor pequeno. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Restricciones de entorno: la libreria es pura, sin acceso a red, sin escritura de registros del texto y sin lanzar excepciones, lo que simplifica su insercion en pipelines existentes.

## Comparativa con modelos similares

| Sistema | Enfoque | Parametros | Idiomas | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `momo-sms-parser-rules` | Reglas regex en TypeScript | no aplica | en, sw, fr | no disponible | Micro F1 de campos 0,816; tipo 87,5 % en 160 mensajes | MIT | Hugging Face |
| `momo-message-parser` (mismo autor) | Modelo neuronal de extraccion | no disponible | no disponible | no disponible | Tipo de transaccion 77,5 % en el mismo conjunto | no disponible | Hugging Face |
| Linea base Python `momo_common.py` | Reglas regex en Python | no aplica | en, sw, fr | no disponible | Medida original sobre el conjunto de evaluacion antes de publicarse | publicada junto al dataset `momo-synthetic-data` | Hugging Face |

## Limitaciones y advertencias

- Los formatos de mensaje cambian: si un proveedor reformula su texto, la regla correspondiente deja de funcionar. El conjunto de evaluacion cubre 22 formatos, no todos los que existen en uso.
- Los nombres se leen tal como aparecen en el mensaje y no se contrastan con el proveedor.
- Un mensaje con aspecto de confirmacion no constituye prueba de pago: debe verificarse la operacion con el proveedor. Existen mensajes fraudulentos que imitan confirmaciones; el autor enlaza un banco de pruebas de estafas para este riesgo.
- El enmascarado de numeros de telefono en el conjunto de evaluacion publicado reduce la metricas: en la copia sin enmascarar el micro F1 de campos sube de 0,816 a 0,845, y el campo `number` es el mas afectado.
- Cobertura linguistica limitada a ingles, kiswahili y frances; no se documenta soporte para otras lenguas.
- La licencia MIT permite uso comercial y modificacion con atribucion a PANEOTECH PTY LTD; conviene conservar el aviso de copyright.
- El paquete registra 0 descargas y 0 likes y se creo el 26 de diciembre de 2026, por lo que no hay evidencia publica de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/rafiki-ai-paneotech/momo-sms-parser-rules
- Dataset `momo-synthetic-data`: https://huggingface.co/datasets/rafiki-ai-paneotech/momo-synthetic-data
- Modelo complementario `momo-message-parser`: https://huggingface.co/rafiki-ai-paneotech/momo-message-parser
- Banco de pruebas de estafas de dinero movil: https://huggingface.co/datasets/rafiki-ai-paneotech/mobile-money-scam-bench
