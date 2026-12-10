# saudeawd/gemma-3-4b-it-ukr-school-math-pot-lora

## Resumen

El modelo `saudeawd/gemma-3-4b-it-ukr-school-math-pot-lora` es un adaptador LoRA (Low-Rank Adaptation) construido sobre el modelo base `google/gemma-3-4b-it`, desarrollado por el usuario saudeawd en el contexto del curso UCU AI 2026 y de la competicion de Kaggle "Ukrainian School Math with Small LLMs". Su proposito es resolver problemas de matematicas escolares de quinto grado en ucraniano mediante la estrategia de program-of-thought (PoT): el modelo no responde con el resultado numerico directamente, sino que genera un pequeno programa en Python que, al ejecutarse, calcula la respuesta. El adaptador se entrena para producir ese codigo de forma fiable y ejecutable.

El adaptador tiene un tamano de repositorio de 0,2 GB, lo que corresponde a los pesos LoRA en formato safetensors, con rango r=16 y alpha=16 aplicado a todas las proyecciones de atencion y MLP del modelo de lenguaje. Se entrena sobre el modelo base Gemma 3 de 4 mil millones de parametros, que aporta la ventana de contexto y las capacidades multilingues subyacentes; el adaptador especializa ese modelo para un dominio muy concreto (problemas verbales de matematicas en ucraniano) y una tecnica de resolucion muy concreta (generacion de codigo ejecutable).

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso de destilacion y ajuste fino con LoRA sobre Gemma 3 para una tarea educativa en un idioma de recursos limitados como el ucraniano; por otro, ilustra el patron program-of-thought con validacion por ejecucion y self-consistency, que alcanza una precision de hasta el 99,3% en el conjunto de validacion. Es un adaptador de investigacion, no un modelo de proposito general, y su uso esta sujeto a la licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Gemma 3 |
| Parametros totales | 4B en el modelo base; el adaptador LoRA anade un numero no especificado de parametros entrenables (r=16, alpha=16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3 4B IT) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el entrenamiento se realizo en float16 |
| Idiomas soportados | ucraniano (uk) para la tarea; el modelo base Gemma 3 es multilingue |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | google/gemma-3-4b-it |
| Tamano del repositorio | 0,2 GB |
| Rango LoRA | r=16, alpha=16, dropout 0 |
| Modulos adaptados | todas las proyecciones de atencion y MLP del modelo de lenguaje |
| Epocas | 2 |
| Learning rate | 0,0002 (cosine, 5% warm-up) |
| Batch efectivo | 8 |
| Longitud maxima | 1024 tokens |
| Optimizador | AdamW 8-bit |
| Hardware de entrenamiento | 1x Tesla T4 (float16) |
| Duracion del entrenamiento | 48 minutos |
| Ejemplos de entrenamiento | 2724 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 3 4B IT, un transformer decoder-only del que la informacion proporcionada no detalla la arquitectura interna (atencion, capas, etc.). El adaptador LoRA tiene rango 16 y alpha 16, sin dropout, y se inyecta en todas las proyecciones de atencion y MLP del modelo de lenguaje. El entrenamiento se realizo con Unsloth sobre una unica GPU Tesla T4 en float16, con 2 epocas, learning rate 0,0002 con scheduler coseno y 5% de warm-up, batch efectivo 8 y longitud maxima de 1024 tokens. La perdida se calcula unicamente sobre la respuesta del asistente (el programa Python generado).

Los datos de entrenamiento combinan dos fuentes. Primero, destilacion de soluciones del profesor: Qwen/Qwen3-4B-Instruct-2507 genero 4 soluciones PoT por cada uno de los 1068 problemas de la particion de entrenamiento de `train.csv`; cada solucion se ejecuto y se conservo solo si su respuesta coincidia con la respuesta gold, con un maximo de 2 soluciones distintas por problema, resultando en 2045 ejemplos. Segundo, problemas sinteticos: el mismo profesor genero nuevos problemas por habilidad usando los enunciados de entrenamiento como referencia de estilo, eliminando copias exactas de `train.csv`/`test.csv`; cada problema se resolvio 4 veces y se conservo solo si al menos 3 respuestas coincidian, excluyendo las habilidades donde el profesor tenia menos del 90% de precision en problemas reales (D-ADD, D-MUL10, F-MIXED, D-SUB), lo que dio 1253 ejemplos. No se usaron LLM propietarios para crear, etiquetar ni resolver los datos. La innovacion tecnica principal es el uso de program-of-thought con validacion por ejecucion y self-consistency para filtrar el ruido de las etiquetas del profesor.

## Capacidades

- Generacion de codigo Python para resolver problemas verbales de matematicas escolares (quinto grado) en ucraniano, siguiendo el patron program-of-thought.
- Ejecucion verificable: la respuesta se obtiene al ejecutar el codigo generado, que debe dejar el resultado en la variable `answer`.
- Uso de utilidades disponibles en el entorno de ejecucion: `Fraction`, `gcd`, `lcm`, `math` y `round_half_up(x, ndigits)` para redondeo escolar.
- Razonamiento aritmetico multi-paso dentro del dominio de problemas escolares (sumas, restas, multiplicaciones, divisiones, fracciones y mezclas, segun las habilidades del dataset).
- Capacidad de autoconstencia (self-consistency) al muestrear multiples soluciones y votar, lo que eleva la precision hasta el 99,3% en validacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no disponible; el modelo esta especializado en una unica tarea.
- Capacidades multilingues: limitadas al ucraniano para la tarea; el modelo base Gemma 3 es multilingue pero el adaptador no se entrena para otros idiomas.
- Capacidades especiales: modo program-of-thought (generacion de codigo ejecutable) en lugar de respuesta directa.

## Casos de uso

- Resolucion automatica de deberes de matematicas de quinto grado en ucraniano: el modelo recibe el enunciado y la tematica (skill) y devuelve un programa Python que, al ejecutarse, produce la respuesta; es adecuado porque el filtrado por ejecucion garantiza que el resultado sea verificable y no una alucinacion numerica.
- Evaluacion educativa asistida: un profesor puede enviar lotes de problemas y ejecutar los programas generados para obtener respuestas canonicas con trazabilidad del calculo, util para corregir ejercicios de forma masiva.
- Generacion de explicaciones paso a paso: como el modelo produce codigo, el programa sirve como explicacion formal del procedimiento aritmetico, lo que puede mostrarse al alumno como solucion detallada.
- Integracion en plataformas de tutoria: el adaptador puede desplegarse junto al modelo base Gemma 3 4B IT para responder consultas de estudiantes ucranianos, con la ventaja de que la respuesta se valida ejecutando el codigo antes de mostrarla.
- Investigacion en destilacion con program-of-thought: sirve como referencia reproducible de como destilar un profesor (Qwen3-4B-Instruct-2507) en un adaptador LoRA pequeno con filtrado por ejecucion y self-consistency, para estudiar el efecto del ruido de etiquetas.
- Benchmarking de modelos pequenos en idiomas de bajos recursos: el adaptador y su conjunto de validacion de 458 problemas permiten comparar estrategias (0-shot, 3-shot, self-consistency, fine-tuning) en ucraniano con una metrica de exact match bien definida.
- Prototipado rapido en entornos con GPU consumer: al ser un adaptador de 0,2 GB sobre un modelo de 4B, puede cargarse en una unica GPU de gama media para experimentos de aula o demos, aunque la informacion no especifica requisitos exactos de VRAM.

## Benchmarks y rendimiento

Los datos de validacion proporcionados corresponden a 458 problemas reservados de la particion de entrenamiento, con exact match de la respuesta canonica:

| Modelo / estrategia | Precision |
|---|---|
| Gemma, PoT 0-shot (notebook 02b) | 90,6% |
| Gemma, PoT 3-shot (notebook 02b) | 97,4% |
| Gemma, PoT 3-shot, self-consistency@5 (notebook 02b) | 97,8% |
| Fine-tuned A (solo particion de entrenamiento), PoT 0-shot | 96,9% |
| Fine-tuned B (+ sinteticos), PoT 0-shot | 98,5% |
| Fine-tuned B, PoT 0-shot, self-consistency@5 | 99,3% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia, el modelo base Gemma 3 4B IT en float16 requiere aproximadamente 8-10 GB, y en cuantizacion de 4 bits puede caber en GPUs consumer de 8 GB, pero estos valores no los confirma la model card.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4 (16 GB); para inferencia se puede usar la misma T4, asi como A100, H100 o RTX 4090, aunque no se especifican requisitos oficiales.
- Cabe en GPU consumer: probablemente si, en tarjetas con 8-16 GB de VRAM segun cuantizacion, pero no confirmado en la informacion disponible.
- Opciones de despliegue: el adaptador es PEFT y se carga con la libreria `peft` sobre el modelo base; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada. La ejecucion del codigo generado requiere un interprete Python con las utilidades indicadas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saudeawd/gemma-3-4b-it-ukr-school-math-pot-lora | 4B (base) + LoRA | no disponible | 98,5% PoT 0-shot; 99,3% con self-consistency@5 | gemma | Hugging Face (0 descargas) |
| google/gemma-3-4b-it (base, sin adaptador) | 4B | no disponible | 90,6% PoT 0-shot; 97,4% PoT 3-shot | gemma | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (profesor usado para destilar) | 4B | no disponible | no disponible como modelo de la tarea; se uso como profesor | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo resuelve problemas verbales de matematicas escolares de quinto grado en ucraniano; fuera de ese dominio su comportamiento no esta garantizado.
- Dependencia del ejecutor de codigo: la respuesta solo es valida si el programa generado se ejecuta en un entorno con `Fraction`, `gcd`, `lcm`, `math` y `round_half_up`; sin ese entorno, la salida no es verificable.
- Riesgo de alucinacion en el codigo: aunque el filtrado por ejecucion reduce errores, el modelo puede generar programas que fallen o produzcan resultados incorrectos en problemas atipicos o con enunciados ambiguos.
- Sesgos: no se documentan sesgos especificos, pero el entrenamiento se limita a problemas sinteticos y destilados de un unico profesor (Qwen3-4B-Instruct-2507), lo que puede introducir sesgos de estilo y de resolucion.
- Habilidades excluidas: las habilidades D-ADD, D-MUL10, F-MIXED y D-SUB se excluyeron del entrenamiento sintetico por baja precision del profesor, por lo que el adaptador puede rendir peor en esos tipos de problema.
- Limitaciones de idioma: el adaptador esta entrenado solo para ucraniano; no se garantiza su funcionamiento en otros idiomas.
- Restricciones de licencia: la licencia es "gemma", sujeta a los terminos de uso de Gemma; es necesario revisar las condiciones para uso comercial antes de desplegarlo en produccion.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion sin validacion externa.
- Sin datos de benchmarks estandar ni de latencia/throughput, lo que limita la evaluacion para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/saudeawd/gemma-3-4b-it-ukr-school-math-pot-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Profesor usado para destilacion: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Competicion de Kaggle: "Ukrainian School Math with Small LLMs" (no se proporciona URL directa en la informacion)
- Curso UCU AI 2026, Homework 4 (no se proporciona URL directa en la informacion)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
