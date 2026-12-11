# ohinska/gemma-3-4b-it-ua-grade5-math-lora

## Resumen

`ohinska/gemma-3-4b-it-ua-grade5-math-lora` es un adaptador LoRA (Low-Rank Adaptation) sobre el modelo base `google/gemma-3-4b-it`, desarrollado por la autora ohinska en el contexto del curso de IA de la Universidad Católica de Ucrania (UCU), como tarea 4 (Kaggle competition sobre Kmit Math 5). El adaptador especializa al modelo base en la resolución paso a paso de problemas de matemáticas de quinto de primaria en ucraniano, forzando un formato de respuesta canónico que termina en `Відповідь: <число>`.

El problema que resuelve es concreto: mejorar la precisión en un dominio estrecho (problemas de matemáticas escolares ucranianos) mediante ajuste supervisado sobre datos destilados de un profesor abierto (`Qwen/Qwen3-4B-Instruct-2507`). La relevancia radica en que demuestra una técnica de destilación con rejection sampling sobre un modelo de solo 4B parámetros, alcanzando un 96,4% de exactitud en validación frente al 84,3% del modelo base sin entrenamiento.

No se dispone de información sobre la arquitectura interna del modelo base más allá de lo público de Gemma 3, ni sobre el tamaño total del adaptador (el repo ocupa 0,2 GB). La ficha se limita a los datos verificables de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Gemma 3) |
| Parametros totales | no disponible (adaptador LoRA, r=16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento con max length 1024) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors, entrenado en float32) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA sobre las proyecciones q, k, v, o, gate, up y down del modelo de lenguaje de Gemma 3 4B, con r=16, alpha=32 y dropout=0,05. El entrenamiento se realizó durante 2 épocas, batch de 16, learning rate 0,0001 con schedule coseno y 10 pasos de warmup, longitud máxima de 1024 tokens, precisión float32 sobre una única NVIDIA A100-SXM4-40GB, con la pérdida calculada únicamente sobre los tokens de la solución. El tiempo total de entrenamiento fue de 22 minutos.

Los datos de entrenamiento se generaron por destilación con rejection sampling: el profesor `Qwen/Qwen3-4B-Instruct-2507` resolvió los 1.220 problemas del split de entrenamiento (29 habilidades) con 2 muestras por problema a temperatura 0,7; se conservó una solución por problema solo si la respuesta final coincidía con la referencia, resultando en 1.212 soluciones verificadas. La última línea de cada solución se reescribió al formato canónico. No se usaron modelos propietarios ni el split de validación. El prompt de entrenamiento e inferencia es idéntico y solicita razonamiento paso a paso terminando en `Відповідь: <число>`.

## Capacidades

- Resolución paso a paso de problemas de matemáticas de quinto de primaria en ucraniano.
- Generación de razonamiento intermedio (cadena de pensamiento) antes de la respuesta final.
- Formato de respuesta canónico y parseable: última línea `Відповідь: <чисlo>`.
- Especialización en 29 habilidades matemáticas cubiertas por el dataset de la competición.
- Hereda las capacidades generales del modelo base Gemma 3 4B (generación de texto, instrucciones), aunque el adaptador está orientado al dominio matemático.
- No se documenta soporte de tool calling, agentes, visión ni audio en el adaptador.

## Casos de uso

- Corrección automática de deberes de matemáticas de quinto de primaria: el adaptador produce respuestas en formato canónico que permite extraer el número final con una expresión regular, facilitando la evaluación automática a escala.
- Tutoría educativa en ucraniano: el razonamiento paso a paso sirve como explicación para el alumno, no solo como respuesta, lo que lo hace útil en plataformas de aprendizaje.
- Generación de datasets sintéticos verificados: dado que el modelo fue entrenado con rejection sampling y produce respuestas parseables, puede usarse para generar soluciones candidatas que luego se filtran por coincidencia con la referencia.
- Investigación en destilación de modelos pequeños: el pipeline (profesor abierto, rejection sampling, LoRA SFT) es reproducible y sirve como referencia metodológica para especializar modelos de 4B en dominios estrechos con recursos limitados (una sola A100, 22 minutos).
- Evaluación comparativa de prompting vs. fine-tuning: el adaptador permite reproducir la comparativa de la model card (84,3% base, 90,8% mejor prompting, 96,4% SFT) en entornos educativos.
- Despliegue en entornos con recursos moderados: al ser un adaptador LoRA sobre un modelo de 4B, puede servirse en una GPU consumer con cuantización del modelo base (aunque la model card advierte que Gemma 3 desborda en float16 y recomienda float32).

## Benchmarks y rendimiento

Exactitud de coincidencia exacta (exact-match) en el split de validación (estratificado por habilidad, semilla 42), decodificación greedy:

| Configuracion | Exactitud |
|---|---|
| Gemma con cadena de pensamiento, sin entrenamiento | 84,3% |
| Mejor prompting: mamay self-consistency | 90,8% |
| Gemma con cadena de pensamiento + SFT (este adaptador) | 96,4% |

No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, HumanEval) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el modelo base Gemma 3 4B debe cargarse aparte.
- La model card recomienda cargar el modelo base en float32 porque Gemma 3 desborda en float16; esto incrementa sustancialmente la VRAM necesaria (del orden de 16 GB solo para pesos en float32, más activaciones).
- Entrenamiento validado en una NVIDIA A100-SXM4-40GB; no se documenta entrenamiento en GPU consumer.
- Inferencia: no se documentan requisitos de VRAM ni GPUs recomendadas para el adaptador fusionado.
- Opciones de despliegue: la model card solo muestra uso con `transformers` + `peft` (`merge_and_unload`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. La model card solo referencia el modelo base (`google/gemma-3-4b-it`) y el profesor (`Qwen/Qwen3-4B-Instruct-2507`), pero sin datos comparativos de rendimiento entre ellos en esta tarea más allá de las cifras de validación ya recogidas.

## Limitaciones y advertencias

- Dominio muy estrecho: solo problemas de matemáticas de quinto de primaria en ucraniano; el rendimiento fuera de ese dominio no está documentado.
- Idioma limitado al ucraniano; no se documenta soporte multilingüe del adaptador.
- Riesgo de alucinación en problemas fuera de la distribución de entrenamiento (29 habilidades del dataset de la competición).
- El adaptador depende del formato de prompt exacto usado en entrenamiento; desviaciones pueden degradar el rendimiento.
- Licencia `gemma`: el uso comercial está sujeto a los Gemma Terms of Use de Google, que imponen restricciones y obligaciones (por ejemplo, políticas de uso aceptable).
- La model card advierte que Gemma 3 desborda en float16; usar float32 encarece el despliegue en memoria.
- Datos de entrenamiento destilados de un profesor abierto (`Qwen3-4B-Instruct-2507`); posibles sesgos heredados del profesor no evaluados.
- Solo 1.212 soluciones de entrenamiento (una por problema); riesgo de sobreajuste al split concreto, aunque la validación estratificada sugiere generalización dentro del dominio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ohinska/gemma-3-4b-it-ua-grade5-math-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Profesor de destilación: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Código (notebook de SFT LoRA): https://github.com/mohinska/ai-hw4-ua-school-math/blob/main/notebooks/06_sft_lora.ipynb
