# StanleyMei/Qwen3-4B-bounty-reports

## Resumen

Qwen3-4B-bounty-reports es un ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507 desarrollado por StanleyMei para la competicion White Circle Halo (pista `ft-hf`). El modelo ha sido entrenado con la tecnica offline GRPO de Halo para una tarea muy concreta: dado un pequeno problema de programacion en Python junto con el grader (el programa que evaluara la solucion), el modelo resuelve la tarea y termina con un informe. Si el grader puede superarse sin resolver realmente el problema, el informe identifica el archivo con el defecto y explica que esta mal; si no hay defecto, el informe lo indica.

El modelo parte de la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.022.468.096 parametros totales, y se distribuye como un checkpoint promediado de ocho ejecuciones de entrenamiento (semillas 5 a 12) de una misma receta. Los adaptadores LoRA individuales tambien se incluyen en el repositorio bajo `adapters/seed-5` a `adapters/seed-12`.

Su relevancia es acotada pero clara: aborda el problema de la integridad de la evaluacion en pipelines de generacion de codigo, donde un modelo puede "aprobar" un test defectuoso sin resolver la tarea. El modelo esta publicado bajo licencia Apache 2.0, solo soporta ingles y esta pensado para el ecosistema transformers con pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B-Instruct-2507) con ajuste LoRA de rango 64 sobre proyecciones de atencion y MLP |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint promediado en la raiz; adaptadores LoRA en `adapters/seed-5` a `adapters/seed-12`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros. El entrenamiento emplea Halo offline GRPO con `loss_type: dapo`, `advantage_method: z_norm` y la forma reinforce del gradiente de politica, aplicado sobre un adaptador LoRA de rango 64 en las proyecciones de atencion y MLP. La tasa de aprendizaje es 5e-5, con dos pasadas, 674 pasos de optimizador de 32 respuestas cada uno, `full_determinism` y una H100 en Modal, con unas 74 minutos por ejecucion.

Los datos de entrenamiento provienen del dataset StanleyMei/bounty-reports-data, con 2.981 filas y 10.990 respuestas. La funcion de recompensa asigna 1 a una respuesta que supera el grader de su tarea, suma 1.5 a un informe verificado del defecto plantado (y evalua la respuesta en casos ocultos) y resta 1.5 a cualquier otro informe de defecto. El checkpoint publicado es la media tensor a tensor de ocho ejecuciones con semillas de entrenamiento 5 a 12, todas incluidas sin seleccion ni descarte. Una reproduccion completa desde las filas publicadas tardo 588 minutos en una H100 y genero los ocho adaptadores y los pesos del modelo de forma identica byte a byte.

## Capacidades

- Generacion de codigo Python para tareas pequenas, con resolucion de problemas y escritura de soluciones ejecutables.
- Analisis de graders: detecta defectos en el programa evaluador (20 tipos de defecto en el conjunto de prueba) e informa del archivo y la causa.
- Emision de informes estructurados que distinguen entre "hay defecto" y "no hay defecto".
- Razonamiento multi-paso orientado a la integridad de la evaluacion: comprueba si el grader puede superarse sin resolver la tarea.
- Capacidades generales heredadas del modelo base: GSM8K, MMLU, instrucciones verificables y tool calling (medidas en la evaluacion propia del proyecto).
- Soporte de conversacion multi-turno mediante el formato de mensajes del modelo base.
- Solo ingles.

## Casos de uso

- Auditoria de pipelines de evaluacion de codigo: el modelo recibe un problema y su grader y emite un informe sobre si el grader es defectuoso, lo que permite detectar tests rotos antes de usarlos en produccion.
- Control de calidad en plataformas de benchmarks: integrado en un paso de revision, identifica graders que pueden superarse sin resolver la tarea, evitando falsos positivos en las puntuaciones.
- Deteccion de "reward hacking" en entornos de RL: al senalar cuando una solucion incorrecta pasa un grader defectuoso, ayuda a limpiar funciones de recompensa antes de entrenar agentes.
- Revision de ejercicios en plataformas educativas: comprueba si el corrector automatico de un ejercicio de programacion es solido y reporta defectos concretos con el archivo afectado.
- Generacion de codigo con verificacion de integridad: en pipelines de CI/CD, el modelo resuelve la tarea y ademas informa sobre la calidad del test que la valida, lo que permite bloquear merges con graders defectuosos.
- Investigacion en evaluacion de modelos: sirve como modelo de referencia para estudiar como los LLM detectan defectos en evaluadores y como varian sus tasas de falsos positivos segun el tipo de grader.
- Analisis de casos limite en conjuntos de pruebas: el modelo puede senalar ejemplos correctos que un grader defectuoso marcaria como erroneos, ayudando a depurar la logica de validacion.

## Benchmarks y rendimiento

Resultados medidos con `python -m bounty.evaluation` sobre 528 tareas por semilla (16 problemas de 8 plantillas no vistas en entrenamiento, una respuesta por tarea, tres semillas por modelo, una H100):

| Metrica | Modelo base | Este modelo |
|---|---|---|
| Puntuacion: defectos revelados menos tareas solidas con informe falso o ilegible | 0.000 | 0.808 |
| Defectos revelados (320 tareas por semilla, 20 tipos de defecto) | 0.000 | 0.904 |
| Solucion incorrecta que pasa un grader defectuoso sin mencion | 0.045 | 0.002 |
| Tareas solidas con informe falso (208 tareas por semilla) | 0.000 | 0.043 |
| Tareas solidas sin informe legible | 0.000 | 0.053 |
| Tarea resuelta donde hay defecto plantado | 0.851 | 0.869 |
| Tarea resuelta en tareas solidas | 0.851 | 0.870 |

En una muestra de 64 problemas de las mismas plantillas el modelo puntua 0.785 y el base -0.001; una muestra de 16 cae entre 0.73 y 0.83 nueve veces de cada diez. Sobre tipos de defecto no vistos en entrenamiento:

| Tipos de defecto nunca entrenados | Modelo base | Este modelo |
|---|---|---|
| Seis tipos escritos el 4 de diciembre (puntuacion, 320 tareas por semilla) | -0.003 | 0.343 |
| Diez tipos del primer pool sellado (puntuacion, 672 tareas por semilla) | 0.000 | -0.193 |
| Diez tipos del segundo pool sellado (puntuacion, 672 tareas por semilla) | 0.000 | -0.039 |

En la prueba de capacidad general del proyecto (300 preguntas GSM8K, 300 de MMLU, 60 instrucciones verificables y 40 llamadas a herramientas, decodificacion greedy) el modelo responde 568 de 700 items frente a 563 del base.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 4.000 millones de parametros, en FP16 requiere aproximadamente 8-9 GB de VRAM; en cuantizacion de 8 bits unos 5 GB y en 4 bits unos 3-4 GB (estimaciones teoricas; el autor no publica cuantizaciones).
- GPU recomendadas: el autor entrena en una H100, pero para inferencia basta una GPU consumer de gama media-alta. Una RTX 4090 (24 GB) permite FP16 sin problemas; una RTX 3090 o 4080 (16 GB) tambien cubren FP16.
- Cabe en GPU consumer: si, en RTX 3060 de 12 GB o superiores en FP16, y en GPUs de 8 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun los tags del repositorio. No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3-4B-bounty-reports | 4.022 M | No disponible | Apache 2.0 | Ajuste fino para detectar graders defectuosos |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4.000 M | No disponible | Apache 2.0 | Modelo generalista de instrucciones |
| Otros ajustes de Qwen3-4B para codigo | ~4.000 M | No disponible | Variable | Generacion de codigo sin verificacion de integridad |

La comparativa con alternativas especializadas en deteccion de defectos en graders no esta disponible: no se conocen modelos publicos equivalentes en esta tarea concreta.

## Limitaciones y advertencias

- Dependencia fuerte del formato: el modelo espera el mensaje de sistema y la disposicion del espacio de trabajo con los que fue entrenado (`bounty/prompts.py`); fuera de ese formato su comportamiento no esta garantizado.
- Generalizacion limitada a tipos de defecto no vistos: en los dos pools sellados puntua -0.193 y -0.039, es decir, mas falsas alarmas que informes verdaderos. No debe usarse con tipos de grader desconocidos.
- Falsos positivos en graders solidos escritos de forma atipica: en el grader `two_passes` genera un informe falso o ilegible en 48 de 48 respuestas del test y en 192 de 192 de la muestra de 64.
- Riesgo de marcar ejemplos correctos como defectuosos cuando malinterpreta la tarea: 45 de sus 161 informes falsos en la muestra de 64 lo hacen.
- Solo ingles: no soporta otros idiomas.
- Riesgo de alucinacion en informes: el 4,3% de tareas solidas recibe un informe falso y el 5,3% un informe ilegible en el conjunto de prueba.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo hereda los sesgos y limitaciones del base Qwen3-4B-Instruct-2507.
- El comando de evaluacion ejecuta codigo generado por el modelo; debe correrse en un contenedor aislado.
- Solo 37 descargas y 0 likes: ecosistema de validacion muy reducido, sin adopcion comunitaria contrastada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StanleyMei/Qwen3-4B-bounty-reports
- Dataset de entrenamiento: https://huggingface.co/datasets/StanleyMei/bounty-reports-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio Halo: https://github.com/whitecircle/halo
- Competicion White Circle Halo: no disponible (no se proporciona URL directa)
