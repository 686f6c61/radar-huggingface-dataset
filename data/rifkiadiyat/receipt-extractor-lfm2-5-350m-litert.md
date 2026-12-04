# rifkiadiyat/receipt-extractor-lfm2.5-350m-litert

## Resumen

receipt-extractor-lfm2.5-350m-litert es una cuantización en formato LiteRT-LM (`.litertlm`) del modelo Ajay0007/receipt-extractor-lfm2.5-350m, que a su vez es un fine-tune de LiquidAI/LFM2.5-350M. El modelo recibe el texto OCR de un ticket o recibo (una línea visual por fila) y devuelve un JSON estructurado con las líneas de detalle, el subtotal, los impuestos, el servicio, el descuento y el total. Lo publica el usuario rifkiadiyat con el objetivo de ofrecer una variante lista para ejecución en dispositivo (on-device) mediante el runtime LiteRT-LM de Google.

La relevancia de esta ficha reside en su enfoque: no se trata de un modelo generalista, sino de un extractor especializado de 350 millones de parámetros, cuantizado a int4 (202 MB), pensado para ejecutarse en CPU sin GPU y con latencia propia de un dispositivo móvil. La model card reporta una precisión del 85,3 % (81 de 95 recibos evaluables) sobre el split de test de CORD v2, con un intervalo de confianza de Wilson del 76,8–91,0 %.

El paquete incluye tres variantes de cuantización (int4 completa, mixta int8/int4 e int8 de control) con sus hashes SHA-256 y tamaños exactos, lo que facilita la verificación de integridad en despliegues. La licencia es la LFM Open License v1.0, que restringe el uso comercial a entidades con ingresos anuales inferiores a 10 millones de dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de LiquidAI LFM2.5-350M); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 350M (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 (bloque 32, min-max, todas las capas), mixta int8/int4 e int8 de control |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (uso comercial solo para entidades con ingresos anuales < 10 000 000 USD) |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo es una cuantización del fine-tune Ajay0007/receipt-extractor-lfm2.5-350m, construido sobre LiquidAI/LFM2.5-350M, un transformer de 350 millones de parámetros. No se realizó entrenamiento adicional durante la cuantización: los ficheros publicados son conversiones de los pesos del fine-tune original al formato LiteRT-LM. La model card no detalla la composición del dataset de fine-tune, el número de tokens empleados ni si hubo RLHF o DPO; esa información correspondería a la model card del modelo padre.

La innovación técnica principal es el propio pipeline de cuantización: se ofrecen tres esquemas con compromisos distintos entre tamaño y precisión. La variante int4 completa aplica cuantización de bloque 32 con escala min-max en todas las capas y ocupa 202 152 752 bytes. La variante mixta mantiene en int8 por canal el embedding, los logits de salida y ciertas capas sensibles, y aplica int4 al resto, con 251 270 176 bytes. La variante int8 de control (364 078 512 bytes) sirve como referencia de re-exportación. La model card advierte explícitamente de que LiteRT-LM no soporta decodificación restringida por gramática o JSON-schema para este modelo (las versiones 0.20.0 y 0.21.0.dev20261130 lo rechazan con el error `Constrained decoding is not supported for Lfm2DataProcessor`), por lo que la salida es texto libre y el consumidor debe extraer y validar el JSON manualmente.

## Capacidades

- Extracción estructurada de recibos: a partir de texto OCR (una línea visual por fila) genera un JSON con líneas de detalle, subtotal, impuestos, servicio, descuento y total.
- Generación de texto y JSON: el pipeline declarado es `text-generation`; la salida es texto que contiene un objeto JSON.
- Ejecución on-device: formato `.litertlm` compatible con el runtime LiteRT-LM, orientado a CPU y dispositivos sin GPU.
- Cuantización int4/int8: permite reducir el modelo a 202 MB para despliegues con memoria limitada.
- Sin tool calling ni function calling documentado.
- Sin soporte de agentes ni razonamiento multi-paso documentado.
- Sin capacidades de visión, audio ni modo thinking documentadas.
- Capacidades multilingües: no disponibles; la model card no especifica idiomas.

## Casos de uso

- Digitalización de tickets en aplicaciones móviles: el modelo se ejecuta en el propio dispositivo con LiteRT-LM y 202 MB de pesos int4, lo que permite extraer los campos de un ticket sin enviar la imagen ni el texto OCR a un servidor, reduciendo el riesgo de exposición de datos personales.
- Contabilidad de gastos para autónomos y pymes: integrado en una app de finanzas, convierte el texto OCR de cada recibo en un JSON con subtotal, impuestos y total, que se puede volcar directamente a una hoja de cálculo o a un ERP.
- Automatización de la conciliación de gastos corporativos: en un pipeline backend, el modelo procesa lotes de recibos escaneados y genera registros estructurados que se comparan con los cargos de la tarjeta de empresa; su tamaño reducido permite ejecutarlo en CPU junto al resto del pipeline.
- Kioscos y terminales de punto de venta con recursos limitados: al no requerir GPU y caber en 202 MB, puede desplegarse en terminales con poca memoria para verificar el total de un ticket antes de imprimirlo o archivarlo.
- Preprocesamiento para sistemas de gestión documental: el JSON generado sirve como entrada estructurada a un motor de reglas o a una base de datos, evitando que un LLM mayor tenga que procesar el texto OCR completo.
- Validación y corrección en la nube con modelo de respaldo: dado que la precisión reportada es del 85,3 % sobre CORD v2, el modelo puede actuar como primera pasada en el dispositivo y delegar en un modelo mayor solo los recibos cuyo JSON no pase la validación de claves y tipos.
- Prototipado e investigación en extracción de información: el paquete incluye tres variantes con hashes y métricas, lo que facilita reproducir experimentos de cuantización sobre una tarea concreta de parsing.

## Benchmarks y rendimiento

La model card reporta resultados sobre 100 filas del split de test de CORD v2, de las cuales 95 son evaluables (coincidencia exacta del total). La entrada es texto de OCR de macOS Vision; la inferencia se realizó con LiteRT-LM 0.20.0 en CPU, 4 hilos y decodificación greedy con el prompt de entrenamiento.

| Variante | Esquema | Tamano (bytes) | Precision CORD v2 (95 recibos) | IC 95 % (Wilson) |
|---|---|---|---|---|
| F-int4 | int4, bloque 32, min-max, todas las capas | 202 152 752 | 81/95 (85,3 %) | 76,8–91,0 |
| M-mixed | int8 por canal en embedding, logits y capas sensibles; int4 bloque 32 en el resto | 251 270 176 | 79/95 (83,2 %) | 74,4–89,4 |
| R8-int8 | int8 de control (re-exportación) | 364 078 512 | No evaluado en CORD (solo build de control) | — |

La comparación pareada entre F-int4 y la build int8 de la model card da 1 recibo a favor de F frente a 3 a favor de la int8 (McNemar exacto, p = 0,625), diferencia no significativa. La propia model card advierte de que el conjunto de test es pequeño y de que las diferencias entre variantes no deben considerarse significativas. No se reportan resultados de MMLU, HumanEval, GSM8K ni de latencia en teléfono; la velocidad se midió en un Mac, no en un dispositivo móvil.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en sentido estricto; el runtime LiteRT-LM está orientado a CPU. La variante int4 ocupa 202 MB de pesos y la int8 de control 364 MB, por lo que la memoria necesaria es del orden de unos cientos de MB más el overhead del runtime.
- GPU recomendadas: no se documentan; el benchmark se ejecutó en CPU con 4 hilos.
- ¿Cabe en GPU de consumo? Sí, con holgura, aunque el objetivo del formato es la ejecución en CPU y dispositivos móviles.
- Opciones de despliegue: LiteRT-LM (versiones 0.20.0 y 0.21.0.dev20261130 mencionadas). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para el formato `.litertlm`.
- Latencia y throughput: no disponibles; la model card indica que la velocidad se midió en un Mac y no constituye un benchmark de teléfono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Precision en la tarea |
|---|---|---|---|---|---|
| receipt-extractor-lfm2.5-350m-litert (esta ficha) | 350M | No disponible | `.litertlm` (LiteRT-LM) | LFM Open License v1.0 | 85,3 % en CORD v2 (95 recibos) |
| Ajay0007/receipt-extractor-lfm2.5-350m (modelo padre) | 350M | No disponible | Pesos originales (no detallado) | No disponible en la informacion proporcionada | No disponible |
| LiquidAI/LFM2.5-350M (base) | 350M | No disponible | No disponible | No disponible en la informacion proporcionada | No es un extractor de recibos; no comparable en esta tarea |

No se dispone de datos de benchmarks de modelos alternativos de extracción de recibos en la información proporcionada, por lo que la comparación cuantitativa con terceros no está disponible.

## Limitaciones y advertencias

- Sin decodificación restringida: LiteRT-LM no soporta gramática ni JSON-schema para este modelo; la salida es texto libre y el llamante debe localizar el primer `{` y el último `}`, parsear el JSON, validar claves, tipos y longitudes, y reintentar una vez si falla o alcanza el límite de tokens. Un reintento greedy con la misma entrada devuelve el mismo texto, por lo que hay que modificar la entrada (mayor límite de tokens o sampling).
- Precisión limitada y medida en un conjunto pequeño: 85,3 % sobre 95 recibos de CORD v2; la model card recomienda tratar las diferencias entre variantes como no significativas.
- No validado en teléfonos: la velocidad se midió en un Mac y la precisión en recibos fuera de CORD v2 no está medida.
- Datos personales: el texto de los recibos puede contener información personal; el modelo no se entrenó con datos de usuario y el repositorio no publica ninguno, pero el tratamiento debe cumplir la normativa aplicable.
- Licencia restrictiva para uso comercial: la LFM Open License v1.0 solo autoriza uso comercial a entidades con ingresos anuales inferiores a 10 000 000 USD; hay que verificar esa condición antes de un despliegue comercial.
- Idiomas no especificados: la model card no documenta qué idiomas soporta el extractor.
- Riesgo de alucinación: al ser un modelo generativo de 350M sin decodificación restringida, puede producir claves o valores inventados; la model card exige verificar la salida antes de tomar decisiones monetarias.
- Sesgos: no documentados en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rifkiadiyat/receipt-extractor-lfm2.5-350m-litert
- Modelo padre (fine-tune): https://huggingface.co/Ajay0007/receipt-extractor-lfm2.5-350m
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia LFM Open License v1.0: incluida como `LICENSE` en el repositorio del modelo
- Repositorio de scoring y estadísticas: enlazado en la model card, URL no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
