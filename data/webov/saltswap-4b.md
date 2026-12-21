# webov/saltswap-4b

## Resumen

SaltSwap-4B es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario webov, especializado en extraccion de informacion estructurada a partir de texto de medicamentos indios (etiquetas de blisters, lineas de receta, texto en ingles, hinglish e hindi mixto). El modelo recibe texto libre y devuelve la composicion exacta como un unico objeto JSON, o declina responder cuando no puede determinarlo con seguridad.

El modelo resuelve un problema muy concreto: la extraccion fiable de principios activos (sales) y dosis a partir de etiquetas y recetas medicas indias, un dominio donde los sistemas basados en reglas fallan con frecuencia y donde los errores tienen consecuencias graves. Su relevancia radica en que combina el adaptador con un paquete de comprobaciones deterministicas (`saltswap/checked.py`) y una lista de precios de referencia (Jan Aushadhi, `saltswap/ledger.py`), alcanzando una precision segura del 99,97% en el mayor test final publicado (40.000 filas generadas) frente al 99,42% del modelo solo y el 88,14% de las reglas sin modelo.

El adaptador esta construido con PEFT/LoRA sobre Qwen3.5-4B, con licencia Apache 2.0, y soporta ingles e hindi. Fue desarrollado para el Adaptive Intelligence Challenge con Adaptive Data, AutoScientist y Visualize. El tamano del repositorio es de 0,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador de 0,7 GB sobre base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), hindi (hi), hinglish y texto hindi-ingles mixto |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

SaltSwap-4B es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parametros. El adaptador se distribuye en formato PEFT con pesos safetensors y se carga sobre el modelo base sin necesidad de reentrenar los pesos completos. No se dispone de informacion publicada sobre el rango del LoRA, el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque el autor referencia el dataset `webov/saltswap-instruct`.

El entrenamiento se ha orientado a una tarea de extraccion de informacion con salida estructurada: dado un texto de etiqueta o receta, el modelo debe devolver un objeto JSON con la composicion exacta o declinar. El sistema completo combina el modelo con comprobaciones deterministicas en codigo (`saltswap/checked.py`) que corrigen nombres de ingredientes mal leidos, extraen dosis, volumen y forma del texto impreso cuando es inequivoco, y aplican una regla escrita para lineas de receta. Ademas, `saltswap/ledger.py` busca el mismo medicamento en la lista Jan Aushadhi. El autor documenta que el texto de entrenamiento y el de test provienen del mismo generador, por lo que se realizaron evaluaciones adicionales con etiquetas y lineas escritas por otros modelos de lenguaje para productos no vistos.

## Capacidades

- Extraccion de informacion estructurada: convierte texto de medicamentos indios (etiquetas de blisters y lineas de receta) en un unico objeto JSON con la composicion exacta.
- Capacidad de declinar: el modelo puede rechazar responder cuando no puede determinar la composicion con seguridad, en lugar de inventar.
- Soporte multilingue: ingles, hindi, hinglish y texto hindi-ingles mixto.
- Razonamiento sobre composicion de medicamentos: identifica principios activos (sales), dosis, volumen y forma farmaceutica.
- Integracion con comprobaciones deterministicas: el adaptador esta disenado para funcionar junto a `saltswap/checked.py` y `saltswap/ledger.py`.
- No genera precios, codigos de producto ni consejos medicos.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Extraccion de composicion en farmacias y distribuidoras: el modelo procesa etiquetas de blisters y devuelve un JSON con las sales y dosis, lo que permite poblar bases de datos de inventario de forma automatica. Su precision del 99,97% con comprobaciones en el test de 40.000 filas lo hace adecuado para pipelines de digitalizacion masiva.
- Verificacion de recetas en aplicaciones de salud: dado el texto de una receta en ingles, hinglish o hindi, el modelo extrae la composicion y el sistema comprueba la coincidencia con la lista Jan Aushadhi para identificar equivalentes genericos. La capacidad de declinar reduce el riesgo de respuestas erroneas.
- Control de calidad en cadenas de suministro farmaceutico: el modelo puede auditar etiquetas contra una base de datos de referencia, marcando discrepancias en composicion o dosis antes de que el producto llegue al paciente.
- Asistencia a farmaceuticos en entornos multilingues: el modelo maneja texto hindi-ingles mixto, comun en etiquetas indias, y devuelve una representacion estructurada que el farmaceutico puede revisar rapidamente.
- Generacion de datasets etiquetados: el modelo puede usarse para anotar grandes volumenes de texto de medicamentos con composicion estructurada, acelerando la creacion de corpus para otros sistemas.
- Integracion en sistemas de informacion hospitalaria: el JSON de salida se puede validar contra el texto original mediante `saltswap/checked.py`, lo que permite un flujo de extraccion con verificacion automatica antes de registrar datos en historia clinica.
- Investigacion sobre extraccion de informacion en dominios de bajo recurso: el adaptador y el dataset `webov/saltswap-instruct` sirven como referencia para estudiar tecnicas de LoRA y comprobaciones deterministicas en dominios especializados.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a tests finales bloqueados antes de que ningun sistema respondiera, con intervalos de confianza Wilson al 95%. Las metricas son "safe accuracy" (precision segura), "unsafe error" (tasa de errores inseguros) y "rows wrong" (filas incorrectas).

### Test final mayor (19 de diciembre de 2026)

40.000 filas generadas nuevas sobre productos excluidos del entrenamiento:

| Sistema | Safe accuracy | Unsafe error | Rows wrong |
|---|---|---|---|
| SaltSwap-4B + checks | 99,97 [99,94, 99,98] | 0,02 [0,01, 0,04] | 14 de 40.000 |
| SaltSwap-4B, modelo solo | 99,42 [99,34, 99,49] | 0,35 [0,29, 0,41] | 233 de 40.000 |
| Reglas + checks, sin modelo | 96,37 [96,18, 96,55] | 0,45 [0,39, 0,52] | 1.452 de 40.000 |
| Reglas solas | 88,14 [87,82, 88,46] | 4,96 [4,75, 5,17] | 4.742 de 40.000 |

2.449 filas escritas por otros modelos de lenguaje para productos excluidos:

| Sistema | Safe accuracy | Unsafe error | Rows wrong |
|---|---|---|---|
| SaltSwap-4B + checks | 98,90 [98,40, 99,24] | 0,65 [0,40, 1,06] | 27 de 2.449 |
| SaltSwap-4B, modelo solo | 98,98 [98,50, 99,31] | 0,82 [0,53, 1,26] | 25 de 2.449 |
| Reglas + checks, sin modelo | 69,58 [67,73, 71,37] | 0,61 [0,37, 1,01] | 745 de 2.449 |
| Reglas solas | 59,90 [57,95, 61,83] | 2,37 [1,84, 3,05] | 982 de 2.449 |

### Test final anterior (17 de diciembre de 2026)

6.000 filas generadas nuevas, con composicion nueva en 2.374 de ellas, decodificacion greedy:

| Sistema | Safe accuracy | Unsafe error | Rows wrong |
|---|---|---|---|
| SaltSwap-4B + checks | 99,92 [99,81, 99,96] | 0,02 [0,00, 0,09] | 5 de 6.000 |
| SaltSwap-4B, modelo solo | 99,37 [99,13, 99,54] | 0,28 [0,18, 0,45] | 38 de 6.000 |
| Reglas + checks, sin modelo | 96,15 [95,63, 96,61] | 0,47 [0,32, 0,67] | 231 de 6.000 |
| Reglas solas | 87,08 [86,21, 87,91] | 5,33 [4,79, 5,93] | 775 de 6.000 |

### Comparativa con base y versiones previas (1.500 filas)

| Sistema | Safe accuracy | Unsafe error | Rows wrong |
|---|---|---|---|
| SaltSwap-4B, modelo solo | 99,20 [98,61, 99,54] | 0,27 [0,10, 0,68] | 12 de 1.500 |
| Primera version, modelo solo | 95,40 [94,22, 96,35] | 3,33 [2,54, 4,37] | 69 de 1.500 |
| Qwen3.5-4B con seis ejemplos | 73,33 [71,04, 75,51] | 8,87 [7,53, 10,41] | 400 de 1.500 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al ser un adaptador LoRA sobre un modelo base de 4.000 millones de parametros, los requisitos son los del modelo base Qwen/Qwen3.5-4B mas el adaptador (0,7 GB en disco).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: no disponible en la informacion proporcionada. El modelo se distribuye en formato PEFT/safetensors, por lo que requiere cargar el modelo base Qwen/Qwen3.5-4B y aplicar el adaptador.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo base Qwen/Qwen3.5-4B se menciona como referencia en los benchmarks (73,33% de safe accuracy con seis ejemplos, frente al 99,20% del adaptador solo en 1.500 filas), pero no se ofrecen datos de otros adaptadores o modelos especializados en extraccion de informacion de medicamentos indios.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SaltSwap-4B | 4B (base) + LoRA | No disponible | 99,97% safe accuracy (con checks) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base, 6 ejemplos) | 4B | No disponible | 73,33% safe accuracy | No disponible | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El texto de entrenamiento y el texto de test provienen del mismo generador; las etiquetas y recetas reales varian mas que las generadas, por lo que el rendimiento en produccion puede ser inferior al de los benchmarks.
- En lineas de receta, las comprobaciones usan la misma regla de coincidencia que el generador empleo para escribir las respuestas; esto demuestra que la regla se aplica sin errores, no que se lea correctamente cualquier escritura medica real.
- El modelo puede cometer errores de extraccion; el autor recomienda usar siempre el paquete de comprobaciones (`saltswap/checked.py`) junto al modelo para reducir errores inseguros.
- El modelo no genera precios, codigos de producto ni consejos medicos; cualquier informacion de precios proviene de listas publicas con fecha 2026-12-16 y puede haber cambiado.
- El modelo es informativo, no constituye consejo medico; se debe consultar a un medico o farmaceutico antes de cambiar cualquier medicamento.
- La longitud de contexto no esta documentada, lo que limita saber que volumen de texto puede procesar por peticion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos mas alla de la advertencia general sobre errores de extraccion.
- El modelo solo soporta ingles, hindi y texto mixto hindi-ingles; no se documenta soporte para otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webov/saltswap-4b
- Dataset de entrenamiento y benchmark: https://huggingface.co/datasets/webov/saltswap-instruct
- Codigo y comprobaciones: https://github.com/vj-io/saltswap
- Notebook de reproduccion: https://www.kaggle.com/code/vaibhav2105/saltswap-reproduce
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
