# NLPDutchCryptograms/qwen2.5-14b-cryptograms-reasoning-lora-lr1e-4

## Resumen

Este repositorio contiene un adaptador LoRA para el modelo base Qwen2.5-14B-Instruct, entrenado para resolver pistas de criptogramas neerlandeses (cryptogrammen), un tipo de crucigrama críptico. El adaptador, desarrollado por el grupo NLPDutchCryptograms en el marco de un proyecto de curso de PLN en la KU Leuven (2026-2027), produce una cadena de razonamiento en cuatro pasos fijos (enlace directo, juego de palabras, construccion y control) que termina con la linea `Antwoord:` seguida de la solucion.

El interes de este adaptador no reside en su rendimiento absoluto, sino en su valor como evidencia experimental: forma parte de un estudio que compara, con datos, prompt, hiperparametros y semilla identicos, el efecto de incluir pasos de razonamiento en los datos de entrenamiento frente a entrenar solo con la respuesta. Este adaptador concreto es una verificacion de robustez del adaptador de razonamiento a tasa de aprendizaje 2e-4, reentrenado a 1e-4.

Los resultados son negativos: el adaptador de razonamiento obtiene un 1,0 % de exact match con decodificacion greedy, por debajo del modelo base sin ajuste (4,0 %) y del adaptador de respuesta directa (5,0 %). El modelo tiene 14 mil millones de parametros, licencia CC BY-SA 4.0 y solo soporta neerlandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 14 mil millones (modelo base); el adaptador LoRA ocupa 0,3 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-14B-Instruct soporta 32.768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | neerlandes (nl) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-14B-Instruct, un transformer decoder-only de 14 mil millones de parametros. Se entrena mediante LoRA (Low-Rank Adaptation) con la libreria PEFT, con una tasa de aprendizaje de 1e-4 (frente a 2e-4 en la variante principal del estudio). El conjunto de entrenamiento es NLPDutchCryptograms/DutchCryptograms-Reasoning, que contiene pistas de criptogramas neerlandeses con una traza de razonamiento estructurada en cuatro pasos: `Directe link`, `Woordspel`, `Constructie` y `Controle`, seguidas de `Antwoord:`.

El diseno experimental es de pares controlados: cada modelo base se ajusta dos veces con los mismos datos, prompt, hiperparametros y semilla, una vez con objetivo pista → respuesta y otra con pista → razonamiento → respuesta. La unica diferencia es la presencia de los pasos de razonamiento en el texto objetivo. El conjunto de test consta de 100 pistas no usadas en entrenamiento ni en seleccion de checkpoint; el de validacion, 50 pistas. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en neerlandes con un formato de razonamiento fijo de cuatro pasos y respuesta final etiquetada.
- Resolucion de pistas de criptogramas neerlandeses (cryptogrammen) con enumeracion de letras.
- Razonamiento multi-paso guiado por plantilla (enlace directo, juego de palabras, construccion, control).
- Generacion de multiples muestras por pista para estrategias de pass@k.
- No se documenta soporte de tool calling, function calling, vision, audio ni otros idiomas distintos del neerlandes.
- No se documenta modo thinking nativo con etiquetas think; el razonamiento se materializa en texto plano estructurado.

## Casos de uso

- Investigacion sobre razonamiento en modelos de lenguaje: el adaptador sirve como condicion experimental controlada para medir si los pasos de razonamiento en los datos de entrenamiento mejoran la exactitud en una tarea de resolucion de pistas.
- Reproducibilidad de estudios de ajuste fino: al publicarse junto al codigo, el dataset y el resto de adaptadores del estudio, permite replicar el protocolo completo con semilla fija y comparar tasas de aprendizaje.
- Analisis de calibracion y robustez: la diferencia entre exact match greedy (1,0 %) y pass@20 (12,0 %) es util para estudiar la diversidad de las muestras y el efecto de la temperatura en tareas de respuesta corta.
- Generacion de datos sinteticos de razonamiento: el formato de cuatro pasos puede reutilizarse como plantilla para anotar pistas de crucigramas cripticos en neerlandes.
- Evaluacion de adaptadores LoRA en produccion de bajo coste: con 0,3 GB de pesos, el adaptador se puede cargar y descargar sobre el modelo base para experimentar con distintas variantes sin duplicar el modelo completo.
- Docencia en PLN: ejemplo completo de pipeline de ajuste fino con PEFT, evaluacion con intervalos bootstrap y analisis de resultados negativos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados). Test: 100 pistas; corchetes, intervalo bootstrap del 95 %.

| Sistema | Exact match (%) | Longitud correcta (%) | pass@20 (%) |
|---|---|---|---|
| Qwen2.5-14B-Instruct sin ajuste | 4,0 [1,0; 8,0] | 20,0 | 9,0 [4,0; 15,0] |
| LoRA pista → respuesta | 5,0 [1,0; 10,0] | 28,0 | 10,0 [5,0; 16,0] |
| LoRA pista → razonamiento → respuesta (este adaptador) | 1,0 [0,0; 3,0] | 13,0 | 12,0 [6,0; 19,0] |

| Diferencia pareada (puntos porcentuales) | Exact match | pass@20 |
|---|---|---|
| Este adaptador − modelo base | −3,0 [−7,0; +0,0] | +3,0 [−2,0; +8,0] |
| Adaptador de razonamiento − adaptador de respuesta | −4,0 [−9,0; +0,0] | +2,0 [−3,0; +8,0] |

En validacion (50 pistas, greedy): modelo base 3/50; pista → respuesta 4/50; pista → razonamiento → respuesta 2/50.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 14 mil millones de parametros requiere aproximadamente 28 GB en FP16; el adaptador LoRA anade 0,3 GB. Con cuantizacion de 8 bits, en torno a 15 GB; con 4 bits, en torno a 8-9 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 con offloading parcial o para cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizacion de 8 o 4 bits; en GPUs de 16 GB solo con cuantizacion de 4 bits y posible offloading.
- Opciones de despliegue: transformers + peft (probado con transformers 5.20.2 y peft 0.21.3), accelerate; vLLM y TGI admiten adaptadores LoRA, aunque no se documenta compatibilidad explicita con este adaptador; llama.cpp/Ollama requeririan fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact match (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-14B + LoRA razonamiento, lr 1e-4) | 14 B + LoRA | no disponible | 1,0 % | CC BY-SA 4.0 | Hugging Face |
| qwen2.5-14b-cryptograms-answer-lora-lr1e-4 | 14 B + LoRA | no disponible | 5,0 % (segun la tabla del estudio) | CC BY-SA 4.0 | Hugging Face |
| Qwen2.5-14B-Instruct sin ajuste | 14 B | 32.768 (no confirmado en esta ficha) | 4,0 % | Apache 2.0 (modelo base) | Hugging Face |

## Limitaciones y advertencias

- Rendimiento inferior al modelo base en exact match con decodificacion greedy (−3 puntos porcentuales); el intervalo de la diferencia pareada toca el cero, por lo que la conclusion del autor es que el razonamiento no mejora la tarea.
- Resultados declarados por el autor y no verificados de forma independiente.
- Solo neerlandes; no se documenta soporte multilingue.
- El adaptador espera un prompt exacto (mensaje de sistema en neerlandes, pista con enumeracion e instruccion de terminar con `Antwoord:`); fuera de ese formato el comportamiento no esta caracterizado.
- Riesgo de alucinacion alto en la tarea: el 87 % de las respuestas con greedy no respetan ni siquiera la longitud de la enumeracion.
- Tamano de evaluacion reducido (100 pistas de test, 50 de validacion), con intervalos de confianza amplios.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia.
- El modelo base Qwen2.5-14B-Instruct tiene su propia licencia (Apache 2.0); conviene revisar ambas al desplegar.
- Proyecto de curso con 0 descargas y 0 likes; sin mantenimiento conocido ni garantias de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-reasoning-lora-lr1e-4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Dataset: https://huggingface.co/datasets/NLPDutchCryptograms/DutchCryptograms-Reasoning
- Codigo del estudio: https://github.com/NLPDutchCryptograms/DutchCryptograms-Reasoning-code
- Adaptador de respuesta directa (lr 1e-4): https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-answer-lora-lr1e-4
- Adaptador de razonamiento (lr 2e-4): https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-reasoning-lora
- Adaptador de respuesta, Qwen2.5-1.5B: https://huggingface.co/NLPDutchCryptograms/qwen2.5-1.5b-cryptograms-answer-lora
- Adaptador de razonamiento, Qwen2.5-1.5B: https://huggingface.co/NLPDutchCryptograms/qwen2.5-1.5b-cryptograms-reasoning-lora
- Adaptador de respuesta, Qwen2.5-3B: https://huggingface.co/NLPDutchCryptograms/qwen2.5-3b-cryptograms-answer-lora
- Adaptador de razonamiento, Qwen2.5-3B: https://huggingface.co/NLPDutchCryptograms/qwen2.5-3b-cryptograms-reasoning-lora
