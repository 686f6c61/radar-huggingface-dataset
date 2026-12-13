# Uhama/dictai-lfm2.5-1.2b-gguf

## Resumen

DictAI LFM2.5-1.2B es un ajuste fino (fine-tune) del modelo LiquidAI/LFM2.5-1.2B-Instruct, publicado por el usuario Uhama en Hugging Face. Su proposito es muy concreto: formatear dictados de voz en frances sobre dispositivo (on-device) y convertirlos en texto estructurado, ya sea como listas de viñetas o como correos electronicos en texto plano. El modelo no genera contenido nuevo: transforma una transcripcion oral en una salida limpia y controlada, siempre envuelta en un objeto JSON con la clave `text`.

El modelo se distribuye unicamente en formato GGUF con cuantizacion Q4_0 (695.755.488 bytes, aproximadamente 0,65 GB), pensado para ejecutarse con llama.cpp en telefonos Android con ARMv8.2+ e instrucciones i8mm/KleidiAI, y en Macs con Apple Silicon mediante Metal. Esta orientado a un unico idioma, el frances, y su licencia es la LFM Open License v1.0, heredada del modelo base de LiquidAI.

Es relevante porque demuestra un patron habitual en el ecosistema abierto: tomar un modelo instruct pequeno (1,17 mil millones de parametros) y especializarlo en una tarea acotada con validacion explicita. El autor reporta 100/100 casos de JSON valido y cero fugas de HTML o Markdown en 100 dictados franceses no vistos, con latencias medianas de 885 ms en CPU de 4 hilos y 691 ms en Apple M1 con Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de LiquidAI/LFM2.5-1.2B-Instruct; arquitectura del modelo base no detallada en la informacion proporcionada) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (unico fichero publicado) |
| Idiomas soportados | frances (fr) |
| Licencia | LFM Open License v1.0 (etiqueta `other` en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base LFM2.5-1.2B-Instruct en la informacion proporcionada: no se especifica si es un transformer denso, un modelo hibrido con capas de espacio de estados o alguna otra variante. Lo que si se sabe es que DictAI es un ajuste fino supervisado del modelo instruct de LiquidAI, especializado en dos modos de formateo de dictado en frances: `list`, que produce listas de viñetas con el prefijo `• `, y `email`, que produce correos en texto plano estructurado. En ambos casos la salida es un JSON estricto con la forma `{"text": "..."}`.

El proceso de entrenamiento no esta documentado en la model card: no se indica el numero de ejemplos de ajuste, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La unica informacion de validacion es la evaluacion sobre 100 casos franceses no vistos, con resultados de 100/100 JSON validos, 100/100 sin fugas de HTML o Markdown, 51/51 listas de viñetas estrictas y 49/49 correos sin asunto inventado. La cuantizacion Q4_0 esta optimizada para ARMv8.2+ con i8mm y KleidiAI en Android, y para Metal en Apple Silicon.

## Capacidades

- Formateo de dictados en frances en modo `list`: convierte una transcripcion oral en una lista de viñetas limpia, preservando negaciones, cifras, nombres propios y autocorrecciones del hablante.
- Formateo de dictados en frances en modo `email`: genera correos en texto plano estructurado sin inventar asunto, destinatario ni firma.
- Salida JSON estricta: todas las respuestas se envuelven en `{"text": "..."}`, lo que facilita el parseo en aplicaciones cliente.
- Supresion de marcado: el modelo evita deliberadamente generar etiquetas HTML o Markdown en la salida.
- Ejecucion en dispositivo: disenado para inferencia local en moviles Android y Macs con Apple Silicon.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento extendido.

## Casos de uso

- Dictado por voz en aplicaciones moviles: el modelo recibe la transcripcion ASR de un dictado y devuelve una lista de viñetas o un correo formateado, ejecutandose en el propio telefono Android con llama.cpp y sin conexion a la nube.
- Notas rapidas manos libres: un usuario dicta tareas o recordatorios y el modelo los convierte en una lista `• ` consistente, respetando negaciones y cifras para no alterar el significado.
- Redaccion de correos por voz: el modo `email` transforma un dictado desordenado en un correo en texto plano con estructura clara, sin asunto ni firma inventados, apto para revision humana antes del envio.
- Asistentes de accesibilidad: personas con movilidad reducida pueden dictar contenido estructurado y obtener una salida limpia y predecible en formato JSON para integrarla en otras herramientas.
- Procesamiento por lotes de transcripciones: dado que la salida es JSON estricto, se puede encadenar en pipelines que reciben transcripciones ASR y publican listas o correos en un sistema de gestion documental.
- Aplicaciones de escritorio en Mac: gracias a la ruta Metal, el modelo puede integrarse en utilidades de dictado nativas de macOS con latencias medianas de 691 ms en un M1.
- Prototipado de interfaces de voz sin servidor: al caber en menos de 0,7 GB, permite validar productos de dictado en dispositivos de gama media sin coste de infraestructura.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros). Los unicos datos de rendimiento son los de validacion funcional y latencia:

| Metrica | Resultado |
|---|---|
| Casos de validacion (frances, no vistos) | 100 |
| JSON valido | 100/100 |
| Sin fugas de HTML/Markdown | 100/100 |
| Listas de viñetas estrictas | 51/51 |
| Correos sin asunto inventado | 49/49 |
| Latencia mediana en CPU de 4 hilos | 885 ms |
| Latencia mediana en Apple M1 con Metal | 691 ms |
| Tamano del fichero GGUF Q4_0 | 695.755.488 bytes |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q4_0 ocupa aproximadamente 0,65 GB, por lo que la memoria necesaria para los pesos es inferior a 1 GB; el consumo adicional depende de la ventana de contexto y del backend.
- GPU recomendadas: no se especifican. El modelo esta optimizado para CPU ARMv8.2+ con i8mm/KleidiAI y para Metal en Apple Silicon.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo moderna mediante llama.cpp, aunque la model card no documenta pruebas en GPU dedicadas.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); el tag `endpoints_compatible` del Hub sugiere compatibilidad con endpoints de inferencia, aunque no se detalla la configuracion.
- Latencia y throughput estimados: 885 ms de mediana en CPU de 4 hilos y 691 ms de mediana en Apple M1 con Metal para dictados tipicos; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con el modelo base del que deriva:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| DictAI LFM2.5-1.2B (este modelo) | 1,17 B | no disponible | fr | LFM Open License v1.0 | GGUF Q4_0 |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,17 B | no disponible | no disponible | LFM Open License v1.0 | no disponible |
| Otras alternativas de formateo de dictado | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion disponible otros modelos especializados en formateo de dictado frances con los que establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado solo para dos modos de formateo (`list` y `email`) en frances; fuera de ese dominio su comportamiento no esta validado.
- Un solo idioma: solo se declara soporte de frances; no hay evidencia de calidad en castellano u otros idiomas.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad o equidad; al derivar de un modelo instruct general, puede heredar sesgos del modelo base.
- Alucinacion: aunque la validacion reporta cero asuntos o firmas inventados en 49 correos, el riesgo de introducir contenido no dictado no puede descartarse en entradas atipicas.
- Contexto: la longitud de contexto no esta documentada, lo que impide garantizar el comportamiento con dictados muy largos.
- Licencia: la LFM Open License v1.0 impone condiciones especificas para uso comercial; deben revisarse antes de desplegar el modelo en produccion.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia, por lo que no cuenta con validacion de la comunidad.
- Integridad: el autor publica el SHA-256 del fichero GGUF (`66f64171329e3855f7ca6b375f8f25b1159e2cc6418d6bbc1b14ddf1c53a1555`), recomendable verificar antes de usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Uhama/dictai-lfm2.5-1.2b-gguf
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
