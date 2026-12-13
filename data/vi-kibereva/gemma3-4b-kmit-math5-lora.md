# vi-kibereva/gemma3-4b-kmit-math5-lora

## Resumen

gemma3-4b-kmit-math5-lora es un adaptador LoRA (PEFT) entrenado sobre el modelo base `unsloth/gemma-3-4b-it-unsloth-bnb-4bit`, que a su vez deriva de `google/gemma-3-4b-it`. Lo desarrolla el usuario vi-kibereva y su proposito es resolver problemas de matematicas de quinto curso de primaria del curriculo ucraniano mediante generacion de codigo Python (Program-of-Thought), usando `fractions.Fraction` para aritmetica racional exacta y ejecucion determinista del codigo generado para extraer la respuesta final.

El adaptador se entrena con SFT sobre 1.220 problemas de un conjunto de 1.526, con un split estratificado 80/20 por habilidad matematica. La innovacion principal no esta en la arquitectura (el modelo base es un transformer denso de 4B parametros de la familia Gemma 3), sino en el enfoque: en lugar de pedir al modelo la respuesta numerica directa, se le entrena para emitir un bloque de Python ejecutable que asigna el resultado a la variable `answer`, lo que reduce errores de calculo y permite verificar la solucion.

Es relevante como ejemplo de adaptacion de bajo coste (entrenado en una unica GPU T4 de Google Colab) de un modelo generalista a un dominio muy concreto y a un idioma de recursos limitados como el ucraniano, con una mejora medible de +11,44 puntos porcentuales en exactitud sobre el prompt sin ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Gemma 3) con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA no disponible (repo de 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | Base cuantizada en 4-bit NormalFloat (QLoRA); adaptadores en bf16/fp16 |
| Idiomas soportados | Ucraniano (uk) y Python |
| Licencia | Gemma Terms of Use (heredada de google/gemma-3-4b-it) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer causal denso de la familia Gemma 3 con 4B parametros, cargado en cuantizacion 4-bit NormalFloat mediante Unsloth. El ajuste es QLoRA: los pesos base permanecen congelados en 4 bits y se entrenan adaptadores LoRA de bajo rango en bf16/fp16 usando `SFTTrainer` de TRL junto con Unsloth. El entrenamiento se ejecuto en una unica NVIDIA T4 de Google Colab con PEFT 0.22.0.

Los datos de entrenamiento son 1.220 problemas de matematicas de quinto curso en ucraniano, extraidos de un conjunto de 1.526 problemas que cubre mas de 20 habilidades matematicas (reduccion de fracciones, numeros mixtos, ecuaciones multiplicativas, conversion de unidades de masa, multiplicacion por potencias de 10, problemas de movimiento, etc.). El split es estratificado por habilidad con semilla 42 (80/20), garantizando cero fuga entre entrenamiento y validacion. La supervision consiste en trayectorias Program-of-Thought verificadas: soluciones en Python que usan `fractions.Fraction` para aritmetica exacta y asignan el resultado a `answer`. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de codigo Python para resolver problemas aritmeticos de nivel de quinto curso: fracciones, numeros mixtos, ecuaciones simples, conversiones de unidades y problemas de palabras.
- Razonamiento matematico mediante Program-of-Thought: el modelo emite codigo ejecutable en lugar de la respuesta numerica directa.
- Aritmetica racional exacta usando `fractions.Fraction`, lo que evita errores de redondeo en operaciones con fracciones.
- Comprension de enunciados de problemas matematicos en ucraniano.
- Salida estructurada: el codigo generado asigna la respuesta final a la variable `answer`, lo que facilita la extraccion automatica y la verificacion.
- No soporta tool calling generico, agentes multi-paso, vision ni audio segun la informacion disponible (aunque el modelo base Gemma 3 4B IT si tiene capacidades multimodales, este adaptador esta especializado solo en texto y matematicas).

## Casos de uso

- Correccion automatica de ejercicios de matematicas de primaria: el modelo genera codigo Python que se ejecuta en un sandbox y devuelve la respuesta exacta, lo que permite construir un sistema de evaluacion con verificacion determinista en lugar de comparar texto libre.
- Generacion de soluciones paso a paso para plataformas educativas en ucraniano: el bloque de codigo generado puede transformarse en una explicacion legible para el alumno, mostrando las operaciones intermedias con fracciones exactas.
- Tutoria matematica automatizada en escuelas ucranianas: el adaptador cubre mas de 20 habilidades del curriculo de quinto curso, lo que permite desplegarlo como asistente de refuerzo para ejercicios de fracciones, unidades y ecuaciones.
- Generacion de datasets sinteticos de problemas matematicos resueltos: dado que el modelo produce codigo verificable, se puede usar para crear pares problema-solucion de alta calidad que alimenten otros entrenamientos o bancos de ejercicios.
- Integracion en pipelines de evaluacion educativa: el codigo generado se ejecuta con timeouts en un entorno restringido y la respuesta se extrae de `answer`, lo que encaja en un sistema de calificacion por lotes sobre los 306 problemas de validacion u otros conjuntos similares.
- Prototipado rapido de asistentes matematicos de bajo coste: al ser un adaptador LoRA sobre un modelo de 4B cuantizado en 4 bits, se puede desplegar en una GPU consumer o en una T4 para demos y pruebas de concepto sin infraestructura dedicada.

## Benchmarks y rendimiento

| Metodo | Exactitud en validacion (306 muestras) | Correctas / Total |
|---|---|---|
| Baseline sin ajuste (PoT prompting) | 79,41% | 243 / 306 |
| QLoRA ajustado (PoT greedy) | 90,85% | 278 / 306 |
| QLoRA ajustado + ejecutor Python inteligente | 95,10% | 291 / 306 |

La mejora del ajuste frente al baseline es de +11,44 puntos porcentuales (79,41% → 90,85%), y el postprocesado con extraccion especifica de `numerator`/`denominator` y manejo del retorno de `solve()` eleva la exactitud hasta el 95,10%. La metrica es exact-match tras ejecutar el bloque de Python generado y extraer `answer`. No se han publicado resultados en benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4-bit NormalFloat ocupa aproximadamente 2,5-3 GB de pesos; con el adaptador LoRA y el contexto de generacion, se estima un consumo de 4-6 GB de VRAM en total (estimacion, no confirmada en la informacion disponible).
- GPU recomendadas: NVIDIA T4 (la usada en entrenamiento), RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU consumer: si, en tarjetas con al menos 6-8 GB de VRAM, como RTX 3060, RTX 4060 o superiores, dado el modelo base cuantizado en 4 bits.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card), vLLM con soporte de adaptadores LoRA, llama.cpp u Ollama si se fusiona el adaptador en los pesos base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma3-4b-kmit-math5-lora | 4B (base) + LoRA | no disponible | PoT en ucraniano, matematicas de primaria | Gemma Terms of Use | Hugging Face (0 descargas) |
| google/gemma-3-4b-it | 4B | no disponible | Modelo generalista multimodal | Gemma Terms of Use | Hugging Face |
| Qwen2.5-Math-7B | 7B | no disponible | Matematicas generalistas, ingles/chino | Apache 2.0 | Hugging Face |

La comparativa con Qwen2.5-Math-7B es orientativa: este adaptador esta especializado en un curriculo concreto y un idioma concreto, por lo que no es directamente intercambiable con modelos matematicos generalistas. No se dispone de datos de benchmarks comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito restringido: solo cubre matematicas de quinto curso; no es adecuado para matematicas simbolicas superiores, demostraciones o calculo.
- No apto para conversacion general ni dominios no matematicos sin un ajuste adicional.
- No genera la respuesta numerica directamente: requiere ejecutar el codigo Python generado para obtener el resultado; sin ejecucion, la salida no es util.
- Errores de formato y unidades: puede devolver fracciones reducidas completas cuando se pide solo numerador o denominador, o confundir factores de conversion metrica (por ejemplo, kilogramos a centners).
- Seguridad en la ejecucion: el codigo generado debe ejecutarse en un entorno restringido y con timeouts, ya que se trata de codigo Python arbitrario.
- Sesgos: no se documentan sesgos especificos, pero al entrenarse solo con problemas del curriculo ucraniano puede tener un rendimiento deficiente fuera de ese dominio o con variantes dialectales.
- Licencia: hereda los Gemma Terms of Use, que imponen restricciones de uso comercial y obligaciones de atribucion; conviene revisarlas antes de un despliegue en produccion.
- Riesgo de alucinacion: en problemas fuera de distribucion puede generar codigo sintacticamente valido pero logicamente incorrecto, o asignar `answer` a un valor erroneo sin que la ejecucion lo detecte.
- Madurez: el repositorio tiene 0 descargas y 0 likes, sin validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vi-kibereva/gemma3-4b-kmit-math5-lora
- Modelo base del adaptador: https://huggingface.co/unsloth/gemma-3-4b-it-unsloth-bnb-4bit
- Modelo original: https://huggingface.co/google/gemma-3-4b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
