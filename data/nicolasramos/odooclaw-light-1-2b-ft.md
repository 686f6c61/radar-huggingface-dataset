# nicolasramos/odooclaw-light-1.2b-ft

## Resumen

OdooClaw Light 1.2B FT es un ajuste fino del modelo LiquidAI/LFM2.5-1.2B-Instruct de Liquid AI, desarrollado por el usuario nicolasramos y publicado en Hugging Face. Su proposito es actuar como agente de tool calling dentro de Odoo, un ERP de codigo abierto, permitiendo que el usuario formule peticiones en lenguaje natural en el chat de Odoo y que el modelo seleccione la herramienta adecuada de entre las expuestas via MCP (Model Context Protocol). Forma parte de la coleccion OdooClaw, que incluye tambien una variante Medium de 2.6B parametros y una version MLX para Apple Silicon.

El modelo cuenta con 1.170.340.608 parametros totales segun los pesos en safetensors, lo que lo situa en la categoria de modelos ultraligeros. Su propuesta de valor es el despliegue en hardware muy limitado: la model card afirma que funciona en un Mac Mini con 8 GB de RAM y que ocupa 628 MB en cuantizacion de 4 bits. La version actual documentada es la v18 (agosto de 2026), que sustituye a la v8 y mejora de forma sustancial el rendimiento en conversaciones multi-turno.

La relevancia del modelo radica en su enfoque deliberado: en lugar de priorizar la latencia bruta, el autor opta por sacrificar algo de velocidad para mantener calidad en conversaciones con historial. Segun la model card, los modelos mas pequenos (0.35B) colapsan cuando existe historial de conversacion, lo que los hace inviables para un chat real. Esta orientacion lo hace interesante para integraciones ERP en entornos con recursos restringidos, aunque sus cifras de precision en tareas de negocio y facturacion siguen siendo moderadas (en torno al 41-42 % en las baterias de evaluacion de la v18).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5 de Liquid AI; la model card no detalla la arquitectura interna) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de despliegue con llama-server) |
| Tipos de cuantizacion | 4 bits (GGUF Q4_K_M y version MLX 4-bit); otros no disponibles |
| Idiomas soportados | es, en (segun tags de Hugging Face y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (Q4_K_M), MLX (Apple Silicon), Modelfile para Ollama |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LFM2.5-1.2B-Instruct de Liquid AI; la model card del ajuste fino unicamente identifica el modelo base y menciona el script de entrenamiento `train_lfm25_12b.py`. No se especifica si se trata de un transformer denso, un modelo hibrido o una arquitectura con componentes de espacio de estados, ni se documentan el numero de tokens de entrenamiento ni la composicion del dataset.

Lo que si se documenta es el proceso de ajuste: la v18 se entreno con una distribucion balanceada que coincide con la evaluacion y con variedad natural en los ejemplos, lo que segun el autor corrigio el desajuste observado en la v8. El objetivo del entrenamiento es el tool calling dentro de Odoo via MCP: el modelo recibe la peticion del usuario y el catalogo de herramientas disponibles, y debe emitir la llamada correcta. El despliegue recomendado emplea temperatura 0.0, top-k 50 y repeat-penalty 1.05, lo que sugiere un uso orientado a la determinacion y estabilidad de la salida mas que a la creatividad.

## Capacidades

- Generacion de texto conversacional en espanol e ingles.
- Tool calling y function calling orientados a las herramientas de Odoo expuestas via MCP.
- Mantenimiento de conversaciones multi-turno con historial: la model card reporta un 96,2 % en la bateria de conversacion de 1000 casos (v18).
- Seleccion de la herramienta adecuada a partir de lenguaje natural en el chat de Odoo.
- Tareas de creacion de registros en el ERP (bateria de creacion con 61,2 % en v18).
- Tareas de negocio y facturacion (42,4 % y 41,1 % respectivamente en v18).
- No se documentan capacidades de vision, audio, modo thinking explicito ni razonamiento matematico general.

## Casos de uso

- Asistente conversacional dentro del chat de Odoo: el modelo interpreta la peticion del usuario en lenguaje natural y emite la llamada a la herramienta MCP correspondiente, aprovechando su ventana de 8192 tokens para conservar el contexto de la conversacion.
- Despliegue en mini-PC o VPS de bajos recursos: con 628 MB en 4 bits y la posibilidad de ejecutarse en un Mac Mini de 8 GB, permite ofrecer asistencia ERP sin infraestructura GPU dedicada.
- Creacion de registros en el ERP: la bateria de creacion de la v18 alcanza un 61,2 %, adecuado para flujos de alta de clientes, productos o pedidos donde el modelo propone la herramienta y los parametros.
- Consulta de facturas y datos financieros: con un 41,1 % en la bateria de facturas, puede emplearse como primer nivel de asistencia, dejando la confirmacion final al usuario o a un sistema de validacion.
- Automatizacion de tareas administrativas repetitivas: integrado via llama.cpp u Ollama en un pipeline interno, el modelo traduce instrucciones en espanol a llamadas de herramienta sobre la API de Odoo.
- Prototipado y demos de agentes ERP: su licencia Apache 2.0 y su tamano reducido facilitan probar arquitecturas de agentes con MCP antes de escalar a la variante Medium 2.6B.
- Integracion en entornos Apple Silicon: la version MLX 4-bit permite ejecucion local en portatiles y equipos de sobremesa de Apple, con las tasas de generacion reportadas por el autor.

## Benchmarks y rendimiento

Resultados de evaluacion publicados en la model card (baterias de 1000 casos, v18 frente a v8):

| Bateria (1000 casos) | v8 (antigua) | v18 (actual) |
|---|---|---|
| Conversacion (990) | 61,6 % | 96,2 % |
| Creacion (1000) | 62,2 % | 61,2 % |
| Negocio (1000) | 27,7 % | 42,4 % |
| Facturas (1000) | 27,4 % | 41,1 % |

Rendimiento de generacion en Apple Silicon con MLX, segun la model card:

| Maquina | tok/s |
|---|---|
| Mac Mini M1 (8 GB) | 146,4 |
| MacBook M1 Max (32 GB) | 265,1 |
| Mac Studio M1 Ultra (64 GB) | 643,4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 628 MB en cuantizacion de 4 bits segun la model card; el repo completo ocupa 6,0 GB (incluye safetensors, GGUF y otros artefactos).
- Cabe en GPU de consumo: si, por su tamano de 1,17B parametros en 4 bits; tambien en equipos sin GPU dedicada, como un Mac Mini M1 de 8 GB.
- GPU recomendadas: no se especifican; cualquier GPU con al menos unos pocos GB de memoria libre es suficiente para la version cuantizada. Para los pesos en safetensors en precision original se requiere mas memoria, aunque el dato exacto no esta disponible.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), Ollama (mediante el `Modelfile` incluido), MLX en Apple Silicon. No se documenta soporte explicito de vLLM o TGI.
- Contexto de despliegue recomendado: `-c 8192 --parallel 1 -t 4`, temperatura 0.0, top-k 50, repeat-penalty 1.05.
- Throughput: entre 146,4 y 643,4 tok/s en hardware Apple M1 segun la maquina; no se documentan latencias en GPU x86.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OdooClaw Light 1.2B FT | 1,17B | 8192 (despliegue documentado) | Tool calling para Odoo via MCP | Apache 2.0 | Hugging Face (safetensors, GGUF, MLX) |
| OdooClaw Medium 2.6B FT | 2,6B (segun model card) | no disponible | Tool calling para Odoo, mayor precision en negocio y finanzas | no disponible en la informacion | Hugging Face (coleccion OdooClaw) |
| LiquidAI LFM2.5-1.2B-Instruct | 1,2B | no disponible | Modelo base de instrucciones general | no disponible en la informacion | Hugging Face |
| Modelos de 0.35B citados por el autor | 0,35B | no disponible | Tool calling generico | no disponible | no disponible |

Segun la model card, la variante Medium 2.6B ofrece mayor precision en tareas de negocio y finanzas, pero es entre 2 y 4 veces mas lenta y requiere el doble de memoria. Los modelos de 0,35B son mas rapidos pero, segun el autor, fallan al manejar historial de conversacion.

## Limitaciones y advertencias

- Precision limitada en tareas de negocio y facturacion: 42,4 % y 41,1 % respectivamente en las baterias de la v18, lo que exige validacion humana o automatizada antes de ejecutar acciones en produccion.
- La bateria de creacion apenas mejora respecto a la v8 (61,2 % frente a 62,2 %), por lo que la fiabilidad en altas de registros sigue siendo parcial.
- Riesgo de alucinacion en la seleccion de herramientas y en los parametros de las llamadas: no se documentan mecanismos internos de verificacion.
- Ambito funcional restringido: el ajuste esta orientado a Odoo y MCP; su rendimiento en tareas generales de texto, codigo o matematicas no esta documentado.
- Idiomas: solo se declaran espanol e ingles; no hay evaluacion de otros idiomas.
- Contexto: el despliegue documentado usa 8192 tokens; no se especifica la longitud maxima nativa del modelo base.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias sobre el comportamiento del modelo.
- El modelo se publico con 0 likes y 190 descargas en el momento de la consulta, lo que indica una validacion externa muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nicolasramos/odooclaw-light-1.2b-ft
- Version MLX para Apple Silicon: https://huggingface.co/nicolasramos/odooclaw-light-1.2b-ft-mlx
- Coleccion OdooClaw: https://huggingface.co/collections/nicolasramos/odooclaw
- Variante Medium 2.6B: https://huggingface.co/nicolasramos/odooclaw-medium-2.6b-ft
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Sitio del proyecto: https://odooclaw.dev
- Repositorio GitHub: https://github.com/nicolasramos/odooclaw
- Odoo (ERP): https://www.odoo.com
