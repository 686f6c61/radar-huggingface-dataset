# tdw419/zeroneg

## Resumen

ZeroNeg es un ajuste fino mediante QLoRA sobre el modelo base Qwen2.5-7B-Instruct, desarrollado por el usuario tdw419. Su propósito es muy específico: transformar cualquier afirmación negada en inglés en una representación estructurada de tres campos que separa lo que "el universo escucha" al eliminar las palabras de negación, un análisis de la distorsión semántica producida y la verdad fundamentada sin negaciones de lo que el hablante realmente quería decir. El modelo se inspira en los principios de E-Prime (inglés sin el verbo "to be") y en la reescritura semántica libre de negación.

El modelo resuelve un problema concreto en el procesamiento del lenguaje: las negaciones son ambiguas y problemáticas para sistemas de razonamiento y agentes. Al reescribir una afirmación negativa como una afirmación positiva fundamentada, se eliminan inversiones semánticas peligrosas (por ejemplo, "no incluyas comentarios" convertido erróneamente en "incluye comentarios"). ZeroNeg produce una salida JSON determinista que pasa un verificador formal.

Con 7.615.616.512 parámetros totales (heredados del base Qwen2.5-7B-Instruct) y un adaptador LoRA de tamaño reducido, el modelo está pensado para ejecutarse en local mediante llama.cpp o con la librería PEFT de Hugging Face. Su relevancia actual radica en que aborda un fallo estructural de los LLM en tareas de instrucción negativa, un problema crítico para pipelines de agentes y compiladores de directivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador QLoRA |
| Parametros totales | 7.615.616.512 (modelo base completo; el adaptador LoRA es de tamaño reducido) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita en la model card; el ejemplo de llama.cpp usa `-c 2048`. El base Qwen2.5-7B-Instruct soporta hasta 32.768 tokens nativos (dato del modelo base, no confirmado para el adaptador) |
| Tipos de cuantizacion | GGUF Q4_K_M publicado; el adaptador PEFT en safetensors; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

ZeroNeg es un adaptador QLoRA (LoRA cuantizado) aplicado sobre Qwen2.5-7B-Instruct, un transformer decoder-only con atención completa estándar. El adaptador se entrena para una tarea de reescritura semántica estructurada con un contrato de salida rígido: un único objeto JSON con los campos `what_was_heard`, `distortion_analysis` y `what_was_meant`, en ese orden exacto (razonamiento primero). El entrenamiento se realizó sobre el dataset `tdw419/zeroneg-dataset`, que combina 79 ejemplos semilla construidos a mano en 14 categorías (incluidas directivas) con una expansión mediante un modelo profesor local (qwen3:14b) en tres rondas: 611 candidatos generados, 458 aceptados y 175 rechazados con auditoría publicada. La versión final (v5) contiene 537 ejemplos (511 de entrenamiento y 26 de validación).

La innovación técnica principal no reside en la arquitectura sino en el contrato de verificación determinista implementado en la librería `neglib`: el campo `what_was_heard` debe ser byte-exacto igual a la entrada con las negaciones eliminadas, y `what_was_meant` debe contener cero tokens de negación (not, no, never, none, nothing, nowhere, neither, nor, without, cannot y todas las contracciones con `n't`). Además, el autor recomienda una prohibición de negación a nivel de motor mediante `logit_bias` en llama.cpp, que hace físicamente imposible que el modelo emita tokens de negación, garantizando el contrato independientemente de la distribución de entrada. El historial de versiones muestra una mejora progresiva: v1 con 219 ejemplos y 9/10 en la puerta de validación, v3 con 344 ejemplos y 16/17, hasta v5 con 537 ejemplos y 26/26.

## Capacidades

- Transformación de afirmaciones negadas en inglés a una representación JSON estructurada de tres campos con orden fijo.
- Reescritura semántica libre de negación: produce una verdad fundamentada positiva que sustituye la afirmación negativa.
- Análisis de distorsión: explica qué se invierte o distorsiona cuando se eliminan las negaciones.
- Compilación de directivas negativas: convierte instrucciones como "no incluyas comentarios" en su equivalente afirmativo correcto ("añade comentarios"), corrigiendo la inversión de prohibición de omisión.
- Salida determinista verificable: cada respuesta pasa un verificador formal (`neglib`) que comprueba igualdad byte-exacta y ausencia total de tokens de negación.
- Integración con llama.cpp mediante bandera de prohibición de negación a nivel de motor (`-l` con `logit_bias`).
- Uso como adaptador PEFT con Transformers.
- Capacidad de razonamiento multi-paso implícita: el campo `distortion_analysis` actúa como andamiaje de razonamiento que condiciona la respuesta final.
- No soporta tool calling, function calling, visión, audio ni agentes autónomos de forma nativa; su alcance es exclusivamente la reescritura semántica de negaciones en inglés.

## Casos de uso

- Compilación de directivas para agentes: en un pipeline de agentes, las instrucciones negativas ("no uses la herramienta X", "no generes código con comentarios") se transforman en afirmaciones positivas fundamentadas antes de pasarlas al solucionador. El A/B del autor muestra un 3/5 de cumplimiento con la directiva cruda frente a un 5/5 con la directiva compilada, lo que justifica su uso como preprocesador en sistemas de agentes.

- Preprocesamiento de prompts en atención al cliente: cuando un usuario escribe "no quiero que me llames", el modelo genera la verdad fundamentada ("prefiero que me contactes por correo electrónico") que un sistema downstream puede interpretar sin ambigüedad, reduciendo errores de inversión semántica en conversaciones multi-turno.

- Verificación de contratos en pipelines de generación: al integrar el adaptador en un paso de post-procesamiento, se puede comprobar con `neglib` que ninguna salida generada contenga negaciones no deseadas, útil en sistemas donde la ausencia de negación es un requisito formal (por ejemplo, especificaciones técnicas o documentación normativa).

- Reescritura de documentación técnica: convertir frases como "el sistema no admite reintentos" en "el sistema requiere una intervención manual ante fallos", eliminando la ambigüedad de la negación en manuales y guías para desarrolladores.

- Entrenamiento de modelos de razonamiento: usar las salidas de ZeroNeg como datos de destilación para enseñar a otros modelos a razonar sobre negaciones y a producir verdades fundamentadas, aprovechando el andamiaje `distortion_analysis` como cadena de razonamiento supervisada.

- Investigación en semántica formal y E-Prime: el modelo sirve como banco de pruebas para estudiar cómo los LLM manejan la negación y la reescritura semántica, con un contrato verificable que permite medir el rendimiento de forma objetiva y reproducible.

- Filtrado de contenido en moderación: transformar afirmaciones negadas de usuarios ("no voy a hacer daño a nadie") en su verdad fundamentada positiva permite a los sistemas de moderación analizar la intención real sin la distorsión que introduce la negación.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Construcción de semillas doradas (79 ejemplos, 14 categorías) | 79/79 correctos |
| Expansión con profesor (qwen3:14b, 3 rondas) | 611 candidatos → 458 aceptados, 175 rechazados |
| Puerta de comportamiento, decodificación greedy, validación reservada (26 filas) | 26/26 |
| A/B de compilación de directivas (5 directivas negativas → afirmativo fundamentado → solucionador) | Directiva cruda 3/5 vs. compilada 5/5 |
| Inversión de prohibición de omisión ("no incluir comentarios" → "añadir comentarios") | Presente en v3/v4, corregida en v5 |
| Prueba de humo GGUF Q4_K_M (llama.cpp) | 2/2 en el ejemplo canónico |
| Fila de fuga conocida ("I'm not scared of the dark.") greedy crudo | FALLO: introduce "no" en `what_was_meant` |
| Misma fila con prohibición de negación a nivel de motor activada | 5/5 correctos, cinco fundamentaciones válidas distintas |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son métricas específicas del contrato de verificación del propio modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador PEFT en safetensors requiere cargar el modelo base Qwen2.5-7B-Instruct completo, lo que supone aproximadamente 15 GB en FP16 o unos 8 GB en cuantización de 8 bits. La versión GGUF Q4_K_M reduce el requisito a unos 4,5-5 GB de VRAM.
- GPU recomendadas: A100 (40/80 GB) o H100 para FP16 sin cuantizar con contexto largo; RTX 4090 (24 GB) para FP16 o 8 bits; RTX 3090/4080 (16-24 GB) para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, la versión GGUF Q4_K_M cabe en GPUs con 6-8 GB de VRAM (RTX 3060, RTX 4060, etc.) y en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (recomendado por el autor, con soporte nativo de prohibición de negación mediante `logit_bias`), llama-server, Transformers + PEFT, y cualquier runtime compatible con GGUF. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El ejemplo de llama.cpp usa `-c 2048 -n 400`, lo que sugiere generaciones de hasta 400 tokens con contexto de 2048.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZeroNeg (tdw419) | 7,6 B (base) + adaptador LoRA | No disponible (ejemplo con 2048) | Reescritura semántica sin negación | Apache 2.0 | Hugging Face (PEFT + GGUF) |
| Qwen2.5-7B-Instruct (base) | 7,6 B | 32.768 tokens nativos | Generación de texto general, instrucciones | Apache 2.0 | Hugging Face |
| E-Prime fine-tunes genéricos | Variable | Variable | Reescritura sin verbo "to be" | Variable | No disponible |
| Modelos de reescritura semántica (p. ej. t5-large fine-tuned) | ~0,7 B | 512-1024 tokens | Parafraseo | Apache 2.0 | Hugging Face |

La comparativa directa con alternativas específicas de reescritura sin negación no está disponible en la información proporcionada. ZeroNeg se distingue por su contrato de verificación determinista y por la prohibición de negación a nivel de motor, características que no se han identificado en los modelos comparados.

## Limitaciones y advertencias

- El modelo solo soporta inglés (`en`); no se ha entrenado ni validado para otros idiomas.
- La fila de fuga conocida ("I'm not scared of the dark.") falla en decodificación greedy cruda: introduce "no" en `what_was_meant`. El autor recomienda mantener activada la prohibición de negación a nivel de motor en producción para garantizar el contrato.
- La puerta de validación de 26/26 se basa en una muestra pequeña (26 filas); el autor reconoce que la puerta "muestrea una porción del comportamiento" y que la garantía estructural es la prohibición a nivel de motor, no el ajuste fino por sí solo.
- El modelo está diseñado exclusivamente para la tarea de reescritura de negaciones; no es un modelo de propósito general y no debe usarse para generación de texto libre, código, matemáticas o razonamiento general.
- Riesgo de alucinación en la fundamentación: el campo `what_was_meant` puede generar una verdad plausible pero no verificable factualmente, ya que el modelo no tiene acceso al contexto del mundo real del hablante.
- El adaptador requiere cargar el modelo base Qwen2.5-7B-Instruct, lo que implica un consumo de recursos considerable en comparación con el tamaño del adaptador.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct tiene su propia licencia Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El dataset de entrenamiento es pequeño (537 ejemplos en v5) y generado en parte por un modelo profesor local, lo que puede introducir sesgos en la distribución de ejemplos y limitar la generalización a dominios no representados.
- No se han publicado evaluaciones en benchmarks estándar, por lo que no es posible comparar su rendimiento general con otros modelos de 7B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tdw419/zeroneg
- Dataset: https://huggingface.co/datasets/tdw419/zeroneg-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Librería PEFT: https://github.com/huggingface/peft
- llama.cpp: https://github.com/ggerganov/llama.cpp
