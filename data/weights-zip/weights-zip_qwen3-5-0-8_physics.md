# weights-zip/weights.zip_Qwen3.5-0.8_physics

## Resumen

`weights-zip_Qwen3.5-0.8B-Physics` es un modelo experimental de 0,8 mil millones de parametros construido sobre la arquitectura `qwen3_5` y publicado por la organizacion `weights-zip`. Su rasgo diferencial es el metodo de obtencion de pesos: el autor afirma haber generado el 99,985 % de los valores de peso desde cero, sin leer ningun byte de los pesos preentrenados de `Qwen3.5-0.8B`, mediante un proceso propietario de generacion de pesos ejecutado en 70 minutos sobre una unica GPU de consumo. El checkpoint resultante se presenta como especialista en fisica y matematicas estructuradas, con enfasis en cinetica relativista (relatividad especial de Einstein) y aritmetica entera paso a paso.

El modelo se distribuye en formato `safetensors` (488 tensores, 1,75 GB) bajo licencia Apache 2.0 y con la etiqueta de pipeline `text-generation`, aunque los metadatos del Hub tambien lo etiquetan como `image-text-to-text`. Su relevancia actual es metodologica mas que de rendimiento bruto: propone una via alternativa a la copia o al ajuste fino de pesos preentrenados, y reporta una mejora muy marcada frente al modelo base en un dominio acotado (87,5 % frente a 25,0 % de acierto en problemas de relatividad especial no vistos), ademas de una reduccion de latencia de 26x a 35x al cerrar de forma natural las etiquetas think dentro de un presupuesto de razonamiento de 5.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5` (transformer decoder-only, segun la libreria `transformers`) |
| Parametros totales | 873.438.784 (metadatos del Hub); la model card cita 0,8B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en 16 bits, `safetensors`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (488 tensores, 1,75 GB) |

## Arquitectura y entrenamiento

La arquitectura declarada es `qwen3_5`, la misma familia que el modelo base de referencia, con 488 tensores y 873.438.784 parametros en los metadatos del Hub. No se detalla en la informacion disponible el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea atencion lineal o decodificacion especulativa; la model card solo menciona que el modelo produce trazas de razonamiento dentro de etiquetas think a mas de 60 tokens por segundo.

El metodo de entrenamiento es el elemento central de la ficha. El autor afirma que el modelo se creo "completamente desde cero" con 0 bytes de pesos preentrenados de `Qwen3.5-0.8B` y sin LoRAs, en 70 minutos sobre una GPU de consumo, mediante un "proceso propietario de generacion de pesos". Como evidencia de procedencia independiente reporta tres comprobaciones: el 99,9849 % de los elementos de peso en 16 bits difieren del modelo base; el 51,1965 % de los 13.975.062.016 bits IEEE-754 en bruto difieren (7.154.745.012 bits, compatible con la distancia esperada de dos flujos de bits independientes); y los espectros de valores singulares normalizados de las matrices de 256x256 en las capas 0, 3, 11 y 23 tienen distancias L2 de 0,2516, 0,1737, 0,1783 y 0,2343, lo que segun el autor descarta que se trate de una permutacion o rotacion ortogonal de los pesos base. No se documenta el corpus de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto con modo de razonamiento activable (`enable_thinking=True`), que produce trazas internas delimitadas por etiquetas think y las cierra de forma natural.
- Resolucion de problemas de relatividad especial: adicion relativista de velocidades, transformacion entre marcos de referencia, energia cinetica relativista y energia en reposo.
- Aritmetica entera paso a paso y matematicas estructuradas de respuesta corta.
- Razonamiento multi-paso encadenado dentro de un presupuesto de tokens de pensamiento (evaluado con 5.000 tokens).
- Capacidad de vision o entrada imagen-texto: aparece en las etiquetas del repositorio (`image-text-to-text`) pero no se documenta su funcionamiento en la model card.
- Tool calling y function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponible; la model card solo muestra ejemplos en ingles.
- No incluye, segun el propio autor, conocimiento enciclopedico de web, conversacion abierta ni corpus de programacion.

## Casos de uso

- Validacion de ejercicios de relatividad especial en docencia universitaria: el modelo resuelve problemas de adicion de velocidades y energia cinetica relativista con respuesta entera directa, cerrando el razonamiento en 2-4 segundos, lo que permite integrarlo en un corrector automatico o en un asistente de practicas.
- Generador de problemas con solucion verificable: dada una plantilla de enunciado con velocidades y energias en reposo, el modelo produce la energia cinetica en el marco del observador; su formato de salida ("Give only the integer") facilita la comprobacion automatica contra una hoja de calculo.
- Simulacion de escenarios de fisica de particulas en laboratorio: calculo rapido de energias cineticas para haces de protones o iones pesados a velocidades fraccionarias de c, util como estimador de orden de magnitud en guiones de practicas o scripts de preanalisis.
- Prototipado de pipelines de razonamiento acotado: sirve como banco de pruebas para estudiar el comportamiento de las etiquetas think y el cierre natural del razonamiento en modelos pequenos, comparando presupuestos de tokens y tasas de exito.
- Investigacion sobre generacion de pesos desde cero: el checkpoint y sus metricas de procedencia (distancia de bits, espectros de valores singulares) permiten replicar y auditar metodologias alternativas al preentrenamiento clasico y al ajuste fino.
- Despliegue en entornos con recursos muy limitados: con 873 millones de parametros y 1,75 GB en `safetensors`, cabe en una GPU de consumo para tareas de inferencia por lotes de problemas matematicos cerrados, sin necesidad de infraestructura de servidor.
- Evaluacion comparativa de especializacion frente a modelos generalistas: util para medir cuanto se gana en un dominio estrecho frente a un modelo base del mismo tamano cuando se abandona el conocimiento general.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la evaluacion propia del autor sobre 8 problemas de relatividad especial no vistos (1 cuerpo y 2 naves), con `enable_thinking=True`, presupuesto de 5.000 tokens y `do_sample=False`.

| Metrica | weights-zip_Qwen3.5-0.8B-Physics | Qwen3.5-0.8B (base) |
|---|---|---|
| Acierto en relatividad especial (8 problemas) | 87,5 % (7/8) | 25,0 % (2/8) |
| Cierre natural de etiquetas think | 100 % (8/8) | 0 % |
| Tiempo por problema | ~2,3-4,0 s | 104,8-111,0 s (agota presupuesto) |
| Tokens de pensamiento por problema | 123-240 | 5.000 (sin cerrar) |
| Velocidad de generacion | mas de 60 tok/s | no disponible |

Ejemplos concretos reportados (todos con respuesta entera): dos naves a 0,8c y 0,6c con 60 GeV en reposo dan 125 GeV (240 tokens de pensamiento, 4,0 s); 0,5c y 0,5c con 54 GeV dan 36 GeV (146 tokens, 2,6 s); 0,6c y 0,6c con 40 GeV dan 45 GeV (139 tokens, 2,3 s); ion pesado a 12/13c con 65 GeV da 104 GeV (123 tokens, 2,9 s); haz de protones a 0,96c con 49 GeV da 126 GeV (185 tokens, 3,5 s). El modelo base fallo en los cinco casos agotando el presupuesto de pensamiento. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,75 GB en 16 bits solo para pesos; con cache KV y overhead de `transformers` se situa en torno a 3-4 GB en fp16/bf16. En cuantizacion de 8 bits rondaria 1 GB y en 4 bits unos 0,6 GB, aunque el autor no distribuye versiones cuantizadas.
- GPU recomendadas: cualquier GPU de consumo con 4 GB o mas de VRAM es suficiente para el modelo en 16 bits; el autor ejecuto la evaluacion en una "GPU de consumo" sin especificar el modelo.
- Cabe en GPU de consumo: si, desde tarjetas tipo RTX 3060 6 GB o superiores; tambien en Apple Silicon con memoria unificada.
- Opciones de despliegue: `transformers` es la via documentada (`AutoModelForCausalLM` y `AutoTokenizer`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el repositorio no ofrece GGUF.
- Latencia y throughput estimados: segun el autor, mas de 60 tokens por segundo y entre 2,3 y 4,0 segundos por problema completo con 123-240 tokens de pensamiento, en una GPU de consumo no especificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acierto en relatividad especial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| weights-zip_Qwen3.5-0.8B-Physics | 873.438.784 | no disponible | 87,5 % (7/8) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | 25,0 % (2/8) | no disponible en la informacion | Modelo base de referencia citado por el autor |
| Otros especialistas de fisica de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion solo es posible frente al modelo base declarado por el autor; no se han encontrado en la informacion proporcionada otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Alcance muy restringido: el autor declara explicitamente que el checkpoint es un especialista en fisica y matematicas estructuradas, sin conocimiento enciclopedico de web, sin conversacion abierta y sin corpus de programacion. No debe usarse como asistente generalista.
- Procedencia no verificada de forma independiente: las metricas de "100 % desde cero" (distancia de bits, espectros de valores singulares) son afirmaciones del autor; no hay publicacion revisada por pares ni codigo del proceso propietario de generacion de pesos.
- Rendimiento evaluado sobre una muestra muy pequena: 8 problemas de un unico dominio, lo que no permite extrapolar a relatividad general, mecanica cuantica ni matematicas generales.
- Riesgo de alucinacion en dominios fuera de su especialidad: al carecer de preentrenamiento general, las respuestas fuera de la cinetica relativista y la aritmetica entera son poco fiables.
- Dependencia del formato de prompt: el autor recomienda activar `enable_thinking=True` y anadir literalmente "Answer with only the answer."; sin esa instruccion el formato de salida puede degradarse.
- Idiomas no documentados: no se especifica que idiomas soporta; los ejemplos publicados estan en ingles, por lo que el uso en castellano no esta verificado.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el modelo se distribuye sin garantias y con 0 descargas y 0 likes, lo que indica ausencia de validacion por la comunidad.
- Fecha de creacion en el Hub (2026-12-14) y tamanos ligeramente inconsistentes entre la model card (1,75 GB, 0,8B) y los metadatos (1,8 GB, 873.438.784 parametros) conviene verificarlos antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/weights-zip/weights.zip_Qwen3.5-0.8_physics
- Sitio del autor: https://weights.zip
- Sitio personal del autor: https://danclark.org
- Perfil en X del autor: https://x.com/DataClark
