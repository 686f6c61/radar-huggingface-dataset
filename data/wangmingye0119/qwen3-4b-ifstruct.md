# wangmingye0119/Qwen3-4B-IFStruct

## Resumen

Qwen3-4B-IFStruct es un ajuste fino (fine-tuning) de Qwen/Qwen3-4B orientado a una tarea muy concreta: seguir instrucciones de salida estructurada en JSON y YAML de forma estricta, respetando nombres de campo, tipos, rangos numericos, valores permitidos, longitudes de lista, objetos envolventes y bloques de codigo. Lo publica el usuario wangmingye0119, que lo entrena mediante QLoRA y DPO sobre datos sinteticos generados con el propio Qwen3-4B, en un portatil con una RTX 5060 de 8 GB.

La relevancia del modelo esta en su especializacion: en lugar de competir en capacidades generales, optimiza el cumplimiento estricto de esquemas, un requisito habitual en pipelines de extraccion de datos, validacion de formularios y generacion de configuraciones. El autor reporta 91,40 sobre el benchmark IFStruct v1.0 (1.828 de 2.000 prompts), frente a 83,15 en la primera ronda del ajuste, con una licencia Apache 2.0 permisiva y pesos disponibles en safetensors y GGUF.

El modelo se distribuye con 587 descargas y 1 like en el momento de la consulta, con un repositorio de 12,3 GB que incluye multiples formatos de pesos. El autor advierte explicitamente de que la evaluacion no es completamente ciega y de que las capacidades generales no se han medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3-4B (detalles de capas no disponibles) |
| Parametros totales | 4B (segun el nombre del modelo base Qwen3-4B; cifra no verificada en la model card) |
| Parametros activos | No aplica (no es MoE; no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Safetensors (pesos fusionados sin cuantizar), GGUF Q8_0 incluido en el repositorio; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B y se ajusta con QLoRA en cuantizacion nf4 con rango 32, fusionando posteriormente los adaptadores en los pesos completos. Los datos de entrenamiento son tareas sinteticas generadas por un generador propio con temas, listas de campos y listas de opciones propias: el contenido lo redacta el propio Qwen3-4B con decodificacion restringida, se renderiza mediante codigo y solo se conserva si el validador de IFStruct lo acepta.

El proceso se desarrollo en varias rondas. La primera uso 2.047 ejemplos durante 2 epocas; la segunda, 1.928 ejemplos durante 1 epoca incluyendo las tareas falladas en la primera ronda. La tercera introdujo entrenamiento por preferencias (DPO) sobre unas 150 parejas de respuesta correcta y respuesta erronea del propio modelo. La cuarta anadio 3.304 ejemplos durante 1 epoca y DPO sobre 265 parejas; la quinta, DPO sobre 219 parejas nuevas. La sexta ronda no contiene entrenamiento adicional: los pesos se extrapolaron como ronda 5 + 1,0 x (ronda 5 - modelo de ronda 4 antes de su DPO), con el factor 0,5 o 1,0 elegido sobre tareas propias y comprobado en un conjunto nuevo de 600.

## Capacidades

- Generacion de texto e instrucciones de salida estructurada en JSON y YAML con cumplimiento estricto de campos, tipos, rangos numericos, valores permitidos, longitudes de lista, objetos envolventes y bloques de codigo.
- Cumplimiento de esquemas validables automaticamente mediante el evaluador IFStruct.
- Conversacion y generacion de texto en ingles (pipeline text-generation, tag conversational).
- Compatible con endpoints (tag endpoints_compatible).
- Soporte de modo en etiquetas think heredado de Qwen3, aunque el autor recomienda desactivarlo (enable_thinking=False) para esta tarea.
- Soporte de tool calling, agentes, multilingue, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de datos estructurados en pipelines ETL: recibir texto no estructurado y producir JSON validado contra un esquema con tipos y rangos controlados, aprovechando que el modelo fue entrenado especificamente para respetar restricciones de campo y valor.
- Generacion de configuraciones YAML para infraestructura o aplicaciones: el modelo enuncia que sigue instrucciones sobre nombres de campo, valores permitidos y anidamiento, lo que reduce la necesidad de postprocesado y validadores adicionales.
- Rellenado automatico de formularios y pasarelas de validacion: en encuestas o backends con reglas de campos obligatorios, listas cerradas y rangos de valores, el modelo puede generar respuestas que pasen la validacion al primer intento, algo relevante cuando reintentar es costoso.
- Produccion de respuestas para APIs que exigen contrato rigido: endpoints que devuelven objetos con envolventes concretos y listas de longitud fija, donde el modelo esta entrenado para respetar objectos envolventes y longitudes de lista.
- Despliegue en entornos con recursos limitados: al ser un modelo de 4B con GGUF Q8_0 disponible y entrenado en una GPU de 8 GB, es adecuado para inferencia local o en servidores modestos mediante llama.cpp.
- Evaluacion comparativa de cumplimiento de esquemas: el uso del validador IFStruct permite integrar el modelo en baterias de pruebas internas de robustez ante instrucciones de formato en competencia con modelos base.
- Prototipado rapido de asistentes con salida estructurada en investigacion: como punto de partida reproducible sobre Qwen3-4B con licencia Apache 2.0, sirve para experimentar con ajuste fino por preferencias aplicado a formatos.

## Benchmarks y rendimiento

| Modelo | IFStruct v1.0 (2.000 prompts) |
|---|---|
| Qwen3-4B-IFStruct ronda 1 | 83,15 |
| Qwen3-4B-IFStruct ronda 3 | 87,30 |
| Qwen3-4B-IFStruct ronda 4 | 88,75 |
| Qwen3-4B-IFStruct ronda 5 | 89,50 |
| Qwen3-4B-IFStruct ronda 6 (este modelo) | 91,40 (1.828 de 2.000) |

Detalles de la evaluacion oficial reportada por el autor: un unico ejecucion sobre todo el conjunto de pruebas, temperatura 0, max_tokens 16.000, sin decodificacion restringida, thinking desactivado, con el archivo GGUF Q8_0 del repositorio servido por llama.cpp con 8 peticiones en paralelo y sin reintentos. Las peticiones que superaron el limite de 120 segundos del evaluador cuentan como fallos (19 de 2.000 sin respuesta), de modo que hardware mas lento puede obtener puntuaciones inferiores. El error de muestreo se estima en mas o menos 1,2 puntos. Los pesos safetensors corresponden al mismo modelo antes de la cuantizacion y no se puntuaron por separado. El Qwen3-4B sin modificar no se ejecuto sobre el test oficial en esta evaluacion.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma cifrada; al tratarse de un derivado de Qwen3-4B, el archivo GGUF Q8_0 del repositorio es la opcion de despliegue cuantizada documentada, y el autor confirma haber servido con llama.cpp en una RTX 5060 de 8 GB con 8 peticiones en paralelo.
- GPU recomendadas: no disponibles de forma especifica en la documentacion del modelo; la propia model card acredita la RTX 5060 de 8 GB como suficiente para servirlo en Q8_0 mediante llama.cpp.
- Cabe en GPU de consumo: si, segun el autor, en una RTX 5060 de 8 GB con el archivo Q8_0.
- Opciones de despliegue: llama.cpp con GGUF Q8_0 (documentado por el autor); el repositorio es compatible con endpoints (tag endpoints_compatible). Otras opciones (vLLM, Ollama, TGI) no estan documentadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles; la evaluacion oficial impuso un limite de 120 segundos por peticion, con 19 de 2.000 sin respuesta en el hardware usado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-IFStruct | 4B (segun base) | No disponible | IFStruct v1.0: 91,40 | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Qwen/Qwen3-4B | 4B | No disponible | No ejecutado sobre IFStruct en esta evaluacion | Apache 2.0 (licencia del base) | Hugging Face |
| Otros modelos de 4B para salida estructurada | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion con datos en la informacion proporcionada es frente a las rondas previas del propio ajuste y frente a la referencia negativa de que el Qwen3-4B base no se evaluo en el test oficial. No hay datos de terceros comparables.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado para una unica habilidad y las capacidades generales no se midieron, por lo que pueden ser peores que las del modelo base Qwen3-4B.
- Evaluacion no completamente ciega: no se usaron prompts del test para entrenar ni temas del test, pero el formato del test se estudio de antemano (estadisticas globales y seis prompts de muestra) y, tras la primera ronda, los recuentos de tipos de error en el conjunto de test se usaron para ampliar las tareas de entrenamiento (listas de opciones mas largas, textos mas largos, rangos numericos mas dificiles).
- El test oficial se ejecuto cinco veces (rondas 1, 3, 4, 5 y 6); cada ronda llego al test oficial solo despues de superar al modelo anterior en tareas propias, lo que puede inflar la puntuacion final por seleccion.
- La unica lista de opciones compartida con el test es easy/medium/hard.
- La ronda 6 no tiene entrenamiento: es una extrapolacion de pesos (ronda 5 + 1,0 x (ronda 5 - ronda 4), y el factor 0,5 o 1,0 se eligio en tareas propias y se comprobo en un conjunto nuevo de 600 ejemplos).
- El salto de la ronda 4 a la 5 podria deberse al azar, segun el propio autor.
- Los campos de texto muy largos aun pueden acabar en repeticion.
- Solo se declara soporte de ingles.
- Riesgo de alucinacion: aunque el modelo se mide por cumplimiento de esquema, no hay datos sobre exactitud factual en la informacion disponible.
- La puntuacion se obtuvo con hardware concreto y limite de 120 segundos; en hardware mas lento puede bajar.
- Recomendacion de uso: desactivar thinking (enable_thinking=False) y usar temperatura 0.
- Licencia Apache 2.0, permisiva para uso comercial, aunque la limitacion de capacidades generales debe tenerse en cuenta en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangmingye0119/Qwen3-4B-IFStruct
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
