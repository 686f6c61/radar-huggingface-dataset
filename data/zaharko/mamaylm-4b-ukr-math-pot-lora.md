# Zaharko/mamaylm-4b-ukr-math-pot-lora

## Resumen

Zaharko/mamaylm-4b-ukr-math-pot-lora es un adaptador LoRA sobre el modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4.000 millones de parametros derivado de la familia Gemma 3 de Google y ajustado por el INSAIT Institute para ucraniano. El adaptador especializa el modelo base en la resolucion de problemas matematicos de enunciado verbal de quinto curso del sistema educativo ucraniano mediante una estrategia de program-of-thought: el modelo genera un pequeno programa Python que, al ejecutarse, produce la respuesta en la variable `answer`.

El adaptador lo publica el usuario Zaharko como entrega de la tarea 4 del curso de Inteligencia Artificial 2026 de la UCU (Universidad Catolica Ucraniana). No es un modelo de proposito general ni un lanzamiento de producto: es un artefacto academico de 0,2 GB (solo los pesos del adaptador, no el modelo base) con datos de validacion muy concretos y un ambito de aplicacion estrecho.

Su relevancia es doble. Por un lado, demuestra que un ajuste LoRA de una sola epoca sobre una T4 de Kaggle, con 6.599 ejemplos y en 56 minutos, basta para llevar la precision de un modelo de 4B a un 98,69% en un subconjunto de tareas de razonamiento aritmetico. Por otro, ilustra el patron program-of-thought como alternativa a la generacion directa de la respuesta numerica, con verificacion automatica de las soluciones durante la construccion del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3 4B) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; el entrenamiento uso max_length 768) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; el modelo base admite cuantizacion estandar, no documentada aqui) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32, sin dropout, aplicado a todas las proyecciones de atencion y MLP del modelo de lenguaje del base MamayLM-Gemma-3-4B-IT-v1.0. El modelo base es un transformer decoder-only de la familia Gemma 3, ajustado previamente por INSAIT para ucraniano. El entrenamiento se hizo con Unsloth y TRL SFT, pesos base en 16 bits y fp16 sobre una unica GPU T4 de Kaggle, una epoca, learning rate 2e-4 con schedule coseno y warmup del 3%, batch efectivo de 16 (4 x 4 de acumulacion), longitud maxima de 768 y perdida calculada solo sobre la respuesta. Tiempo total: 56 minutos; perdida final de entrenamiento: 0,178.

El dataset combina 1.220 problemas reales del `train.csv` del curso (con un 20% estratificado reservado para validacion, semilla 42) y 4.350 problemas sinteticos generados con scripts propios para las 29 habilidades evaluadas, con respuesta exacta y filtrando los que coincidian textualmente con validacion o test. Las soluciones las genero el profesor Qwen/Qwen3-4B en modo no-thinking y solo se conservaron aquellas cuyo programa ejecutado devolvia la respuesta conocida; los problemas sin solucion valida tuvieron un reintento con 4 muestras a temperatura 0,9. En total, 6.599 ejemplos (2.310 reales, hasta 2 soluciones por problema, y 4.289 sinteticos). La innovacion tecnica central es el formato program-of-thought con verificacion por ejecucion: el modelo aprende a escribir codigo Python con `Fraction` para aritmetica exacta y a depositar el resultado en `answer`, lo que elimina errores de calculo del propio modelo de lenguaje.

## Capacidades

- Generacion de programas Python cortos que resuelven problemas matematicos de enunciado verbal, con comentarios que explican los pasos.
- Aritmetica exacta con fracciones y decimales mediante `Fraction` (por ejemplo, `Fraction('12.53')` o `Fraction(3, 4)`).
- Razonamiento multi-paso sobre 29 habilidades de matematicas de quinto curso (el autor no detalla la lista completa; menciona explicitamente F-REDUCE).
- Formato de respuesta controlado: devuelve unicamente un bloque ```` ```python ```` con el codigo y la variable `answer`.
- Comprension y generacion en ucraniano exclusivamente.
- No documentado: tool calling, function calling, uso como agente, modo thinking, vision, audio, capacidades multilingues fuera del ucraniano.

## Casos de uso

- Correccion automatica de deberes de matematicas: el modelo genera el programa, un interprete lo ejecuta y se compara `answer` con la solucion del profesor; la verificacion por ejecucion hace innecesario confiar en la aritmetica del LLM.
- Generacion de explicaciones paso a paso para plataformas educativas ucranianas: los comentarios del codigo sirven como justificacion del procedimiento para el alumno.
- Construccion de datasets sinteticos verificados: el patron (generar programa, ejecutar, conservar solo si acierta) se puede reutilizar para crear corpus de matematicas con respuesta exacta en otros niveles.
- Evaluacion comparativa de modelos ucranianos: el adaptador sirve como referencia de techo de rendimiento (98,69% en validacion) para medir modelos base sin ajuste en el mismo conjunto.
- Prototipado rapido en entornos con recursos limitados: al ser un adaptador LoRA sobre un base de 4B, se puede cargar y servir en una sola GPU consumer, lo que facilita demos y pruebas de concepto.
- Investigacion sobre program-of-thought: permite estudiar como un ajuste LoRA pequeno cambia el comportamiento de decodificacion de un modelo base hacia la generacion de codigo verificable.
- No se recomienda para atencion al cliente, generacion de codigo general, agentes o tareas fuera del dominio matematico de quinto curso en ucraniano.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision en validacion (306 problemas, decodificacion greedy) | 98,69% |
| Precision en validacion (self-consistency T=0,7 + greedy, voto mayoritario) | 98,69% |
| Perdida final de entrenamiento | 0,178 |

No se han publicado resultados en benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible. Todos los errores de validacion se concentran en una sola habilidad, F-REDUCE ("por que numero maximo se puede reducir una fraccion"): el modelo construye `Fraction(a, b)`, que ya esta reducida, y luego toma el MCD de los numeros reducidos.

## Requisitos de hardware

- El adaptador pesa 0,2 GB; hay que sumar el modelo base de 4B para la inferencia.
- VRAM estimada: no disponible de forma explicita; un modelo de 4B en fp16 requiere del orden de 8 GB y en cuantizacion de 4 bits alrededor de 3-4 GB, aunque el autor no publica cifras.
- GPU recomendadas: el entrenamiento se hizo en una unica T4 de Kaggle, lo que indica que la inferencia cabe en GPU consumer de gama media; no se documentan pruebas en A100, H100 ni RTX 4090.
- Despliegue: el adaptador es compatible con PEFT y Unsloth; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zaharko/mamaylm-4b-ukr-math-pot-lora | 4B (base) + LoRA | no disponible | 98,69% en validacion propia (306 problemas) | gemma | Hugging Face |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | no disponible | no disponible en esta ficha | gemma | Hugging Face |
| Qwen/Qwen3-4B (profesor del dataset) | 4B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

No se dispone de datos publicados que permitan una comparacion cuantitativa con alternativas en el mismo benchmark, ya que el conjunto de validacion es propio del curso.

## Limitaciones y advertencias

- Ambito muy restringido: solo matematicas de quinto curso en ucraniano; fuera de ese dominio el comportamiento no esta evaluado.
- Error sistematico conocido en la habilidad F-REDUCE por un razonamiento incorrecto sobre fracciones ya reducidas.
- Riesgo de alucinacion en el codigo generado: el diseno asume ejecucion y verificacion del programa; usarlo sin ejecutar `answer` elimina la garantia de correccion.
- Dependencia del interprete Python y de `Fraction`: el codigo debe ejecutarse en un entorno controlado, con implicaciones de seguridad si se ejecuta codigo generado sin sandbox.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google para la familia Gemma; conviene revisarlos antes de un despliegue en produccion.
- Sin datos de benchmarks estandar ni de rendimiento en GPU distintas de la T4 de entrenamiento.
- Modelo academico con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni mantenimiento posterior.
- El adaptador no incluye el modelo base: hay que descargarlo por separado y respetar su licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Zaharko/mamaylm-4b-ukr-math-pot-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B
- Codigo del curso (carpeta `code/` del repositorio de la tarea 4): no disponible como URL directa en la informacion proporcionada.
