# Zaharko/gemma-3-4b-ukr-math-pot-lora

## Resumen

Zaharko/gemma-3-4b-ukr-math-pot-lora es un adaptador LoRA entrenado sobre google/gemma-3-4b-it para resolver problemas de matematicas de quinto grado en ucraniano mediante program-of-thought: el modelo no responde con el resultado directamente, sino que escribe un programa corto en Python que, al ejecutarse, deja el valor final en la variable `answer`. Lo desarrolla el usuario Zaharko en el contexto de la tarea 4 del curso de Inteligencia Artificial 2026 de la UCU, y el repositorio incluye solo los pesos del adaptador (0,2 GB), no el modelo base.

El interes practico esta en el enfoque: en lugar de ajustar el modelo para que razone en lenguaje natural, se le entrena para delegar el calculo aritmetico a un interprete de Python, lo que elimina errores de calculo y hace verificable cada respuesta. El adaptador se entrena con 6.599 ejemplos (2.310 reales del conjunto de entrenamiento del curso y 4.289 sinteticos generados con Python para 29 habilidades distintas), con soluciones generadas por Qwen/Qwen3-4B y filtradas por ejecucion correcta.

La relevancia es acotada pero clara: demuestra que un modelo de 4B parametros con un adaptador LoRA de rango 16, entrenado en 55 minutos sobre una sola GPU T4 de Kaggle, puede alcanzar un 98,69% de acierto en un dominio estrecho y bien definido, siempre que el problema se reformule como generacion de codigo ejecutable. No es un modelo de proposito general ni compite con modelos frontera; es una receta reproducible para tareas matematicas verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre google/gemma-3-4b-it (transformer decoder-only del modelo base) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso max length 768 |
| Tipos de cuantizacion | No disponible; el adaptador se entrena con pesos base en 16 bits y fp16 |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma (licencia del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | r=16, alpha=32, dropout 0 |
| Modulos adaptados | Todas las proyecciones de atencion y MLP del modelo de lenguaje |
| Libreria | peft, con Unsloth y TRL SFT en el entrenamiento |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-3-4b-it, un transformer decoder-only de 4.000 millones de parametros. El ajuste es un LoRA de rango 16 con alpha 32 y dropout 0 sobre todas las proyecciones de atencion y MLP del modelo de lenguaje, manteniendo los pesos base en 16 bits. El entrenamiento se hizo con Unsloth y TRL SFT en una sola GPU Kaggle T4 en fp16, una epoca, learning rate 2e-4 con schedule coseno y warmup del 3%, batch efectivo de 16 (4 x 4 de acumulacion), longitud maxima de 768 tokens y perdida calculada solo sobre la respuesta. El tiempo total fue de 55 minutos y la perdida final de entrenamiento, 0,195.

Los datos combinan 1.220 problemas reales del `train.csv` del curso (con un 20% estratificado reservado para validacion, semilla 42) y 4.350 problemas sinteticos generados por scripts propios para las 29 habilidades evaluadas, con respuestas exactas y eliminando duplicados textuales contra validacion y test. Las soluciones las genera Qwen/Qwen3-4B en modo no-thinking y solo se conservan si el programa ejecutado produce la respuesta conocida; los problemas sin resolver tienen un reintento con 4 muestras a temperatura 0,9. En total, 6.599 ejemplos (2.310 del conjunto de entrenamiento, hasta 2 soluciones por problema, y 4.289 sinteticos). La innovacion tecnica es el formato program-of-thought con verificacion por ejecucion, que convierte el ajuste en un problema de generacion de codigo con recompensa determinista.

## Capacidades

- Generacion de programas Python cortos que resuelven problemas aritmeticos de quinto grado en ucraniano, con comentarios que explican los pasos.
- Uso de `Fraction` para calculo exacto con decimales y fracciones (por ejemplo, `Fraction('12.53')` o `Fraction(3, 4)`).
- Salida estructurada: el resultado final se almacena en la variable `answer` y se devuelve dentro de un bloque de codigo `python`.
- Razonamiento aritmetico verificable: el calculo se delega al interprete, lo que reduce errores numericos frente a la generacion directa.
- Cobertura de 29 habilidades matematicas distintas segun la taxonomia del curso.
- Conversacional de un solo turno de usuario con la plantilla de chat de Gemma.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ucraniano en el dominio entrenado; el modelo base soporta mas idiomas, pero el adaptador no fue evaluado en ellos.
- Capacidades especiales: modo thinking, vision o audio no disponibles en el adaptador.

## Casos de uso

- Correccion automatica de deberes de matematicas de primaria en ucraniano: el sistema recibe el enunciado, obtiene un programa Python, lo ejecuta en un sandbox con `Fraction` disponible y compara `answer` con la solucion del profesor, con verificacion determinista y trazabilidad del calculo.
- Generacion de soluciones paso a paso para plataformas educativas: los comentarios del codigo generado sirven como explicacion intermedia, y el bloque `python` puede renderizarse como solucion reproducible para el alumno.
- Evaluacion de modelos pequenos en tareas verificables: el adaptador sirve como linea base de referencia (98,69% en validacion) para comparar estrategias de prompting, self-consistency o modelos mayores en el mismo conjunto de problemas.
- Construccion de datasets sinteticos con verificacion: el pipeline de generacion y filtrado por ejecucion descrito en la model card es reutilizable para crear pares problema-solucion en otros dominios matematicos con garantia de exactitud.
- Asistente embebido en entornos con recursos limitados: al ser un adaptador de 0,2 GB sobre un modelo de 4B, puede desplegarse en una GPU consumer o incluso en CPU con cuantizacion del modelo base, para un tutor de matematicas offline en ucraniano.
- Investigacion sobre program-of-thought: permite estudiar como un modelo de 4B distribuye el razonamiento entre lenguaje natural y codigo, y medir el impacto de la verificacion por ejecucion en la precision final.

## Benchmarks y rendimiento

| Metrica | Decodificacion | Resultado |
|---|---|---|
| Precision en validacion (306 problemas reservados de `train.csv`) | greedy | 98,69% |
| Precision en validacion (306 problemas reservados de `train.csv`) | self-consistency (T = 0,7) + greedy, voto mayoritario | 98,69% |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible. Todos los errores de validacion se concentran en una sola habilidad, F-REDUCE ("por que numero maximo se puede reducir una fraccion"): el modelo construye `Fraction(a, b)`, que ya viene reducida, y despues toma el MCD de los numeros reducidos.

## Requisitos de hardware

- El adaptador ocupa 0,2 GB; hay que sumar el modelo base gemma-3-4b-it, que en fp16 requiere aproximadamente 8 GB de VRAM y en cuantizacion de 4 bits alrededor de 2,5-3 GB.
- GPU recomendadas: el entrenamiento se hizo en una Kaggle T4 (16 GB). Para inferencia, una RTX 4090, L4 o A100 sobran; una RTX 3060 de 12 GB o una RTX 4060 Ti de 16 GB son suficientes en fp16.
- Cabe en GPU consumer: si, con el modelo base cuantizado en 4 bits cabe incluso en GPUs de 8 GB.
- Opciones de despliegue: vLLM o TGI con el adaptador LoRA cargado sobre el modelo base, llama.cpp u Ollama con el modelo base cuantizado (el adaptador debe fusionarse o convertirse previamente), y transformers con PEFT para prototipado.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento reportado (55 minutos, una T4) da una idea del orden de magnitud del coste de ajuste, no de la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zaharko/gemma-3-4b-ukr-math-pot-lora | 4B (base) + LoRA r=16 | No disponible | Program-of-thought verificado por ejecucion, ucraniano | Gemma | Hugging Face, 0 descargas, 0 likes |
| google/gemma-3-4b-it | 4B | No disponible en la informacion proporcionada | Modelo instructivo general multilingue | Gemma | Hugging Face, ampliamente usado |
| Qwen/Qwen3-4B | 4B | No disponible en la informacion proporcionada | Modelo general con modo thinking y no-thinking | Apache 2.0 | Hugging Face, usado como profesor en este dataset |

No se dispone de datos publicados que permitan comparar el rendimiento de estos modelos en el mismo conjunto de problemas ucranianos de quinto grado, por lo que la comparativa se limita a parametros, licencia y enfoque.

## Limitaciones y advertencias

- Dominio muy estrecho: solo problemas de matematicas de quinto grado en ucraniano y solo las 29 habilidades del curso; fuera de ese ambito el comportamiento no esta caracterizado.
- Sesgo de datos: el 65% de los ejemplos son sinteticos generados por scripts propios, lo que puede introducir patrones artificiales en los enunciados y en la distribucion de habilidades.
- Dependencia del profesor: las soluciones se filtran por la respuesta de Qwen/Qwen3-4B ejecutada correctamente, de modo que los errores sistematicos del profesor que coincidan con la respuesta conocida no se detectan.
- Errores conocidos en F-REDUCE por construccion incorrecta de `Fraction` y posterior MCD; es la unica fuente de fallo en validacion.
- Riesgo de alucinacion en el codigo generado: el adaptador puede producir programas que se ejecutan sin error pero calculan algo distinto del enunciado, por lo que en produccion es imprescindible ejecutar en sandbox y validar la salida.
- Requiere un interprete Python con `Fraction` disponible y un entorno aislado; ejecutar codigo generado por un modelo sin sandbox es un riesgo de seguridad.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia del modelo base, que impone restricciones y obligaciones de atribucion; el adaptador hereda esas condiciones.
- Sin senal de adopcion: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni de validacion externa.
- El adaptador no incluye el modelo base; hay que descargarlo por separado y respetar su licencia.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Zaharko/gemma-3-4b-ukr-math-pot-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo profesor utilizado para generar soluciones: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio de la tarea del curso (carpeta `code/`): no disponible como enlace directo en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
