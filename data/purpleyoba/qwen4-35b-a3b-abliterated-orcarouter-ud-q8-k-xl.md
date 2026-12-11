# PurpleYoba/qwen4-35b-a3b-abliterated-orcarouter-ud-q8-k-xl

## Resumen

Este repositorio contiene una cuantizacion GGUF en formato UD-Q8_K_XL del modelo Qwen4-35B-A3B con la edicion de pesos "abliterated" realizada por OrcaRouter. El modelo base es un transformer de tipo mixto de expertos (MoE) desarrollado por el equipo Qwen, con 35B parametros totales y aproximadamente 3B parametros activos por token. La edicion abliterated elimina direcciones de rechazo del espacio de activaciones mediante una proyeccion de rango 3 aplicada a todos los tensores que escriben en el flujo residual, incluyendo el bloque MTP y el embedding de tokens.

El archivo lo publica PurpleYoba, que aplica la edicion de OrcaRouter sobre la cuantizacion de Unsloth y verifica que exactamente 125 tensores difieren del original, cada uno igual a su registro de construccion. La licencia es Apache 2.0 y el repositorio ocupa 66,3 GB, con 4.114 descargas registradas.

Es relevante porque documenta de forma inusualmente transparente el proceso de edicion y su evaluacion: el autor advierte que el archivo esta "parcialmente probado", que no se ha ejecutado un chat completo con el y que debe tratarse como experimento, no como release testeado. Incluye ademas mediciones de rechazos, benchmarks y deriva (drift) frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), con bloque MTP (multi-token prediction) |
| Parametros totales | 35B (segun nombre del modelo); 395.158.784 en el tensor safetensors de referencia |
| Parametros activos | ~3B (segun nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_K_XL (UD, Unsloth Dynamic); tensores residuales en BF16, expertos enrutados en Q8_0, embedding en Q8_0, MTP en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en 2 shards; incluye mmproj BF16/F16 para vision y drafter DFlash2 Q4_K_M |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y aproximadamente 3B activos por token, e incorpora un bloque MTP (multi-token prediction) para decodificacion especulativa. La edicion abliterated de OrcaRouter aplica una proyeccion de rango 3: cada tensor que escribe en el flujo residual se transforma como W' = (I − R Rᵀ) W, con las mismas tres direcciones R en las 40 capas y en el bloque MTP. El embedding de tokens pasa a ser E (I − R Rᵀ). En total cambian 125 tensores.

Los datos de entrenamiento del modelo base no se detallan en la informacion proporcionada. La edicion no reentrena: es una modificacion de pesos post-entrenamiento. PurpleYoba reconstruye R a partir de los pesos de OrcaRouter y verifica que reproduce sus tensores hasta el redondeo BF16 (98,5% de elementos identicos bit a bit, el resto a un paso de redondeo). El resto de tensores, la cabecera GGUF y los metadatos son de Unsloth byte a byte; el shard 2 es el shard n-gram de Unsloth sin cambios.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo thinking configurable (apagado o encendido con esfuerzo alto).
- Razonamiento matematico (evaluado en GSM8K) y conocimiento general (evaluado en MMLU).
- Capacidades de vision mediante los proyectores multimodales mmproj BF16/F16 incluidos en el repositorio.
- Decodificacion especulativa mediante el bloque MTP incorporado y el drafter DFlash2 Q4_K_M incluido.
- Reduccion de rechazos: el modelo responde a un subconjunto de prompts daninos que el original rechaza (14/48 con thinking off, 13/48 con thinking on).
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama.cpp con soporte qwen4exp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como una proyeccion de rango 3 sobre el flujo residual altera la tasa de rechazos (de 47/48 a 14/48) sin degradar MMLU ni GSM8K, util para analisis de mecanismos de seguridad en LLMs.
- Evaluacion de tecnicas de abliteration: sirve como caso de estudio reproducible para comparar metodos de edicion de pesos, dado que el autor documenta el diff de tensores y el proceso de reconstruccion de R.
- Pruebas de robustez de clasificadores de rechazo: el autor muestra que una lista de frases de rechazo detecta 0-1 de 14 rechazos reales, mientras que Qwen3Guard-Gen-8B acierta, lo que permite validar herramientas de moderacion.
- Despliegue local con llama.cpp: al ser GGUF Q8_K_XL en dos shards, puede ejecutarse en entornos con llama.cpp y soporte qwen4exp, util para experimentacion offline.
- Analisis de drift y cuantizacion: el repositorio aporta mediciones de perplejidad (7,390 frente a 7,369 del original) y KL medio (0,0692) que sirven para estudiar el impacto de la edicion combinada con cuantizacion Q8.
- Experimentacion multimodal: los proyectores mmproj incluidos permiten probar capacidades de vision sobre el modelo editado en pipelines de investigacion.
- Estudio de decodificacion especulativa: el bloque MTP editado y el drafter DFlash2 permiten medir el efecto de la edicion sobre la aceptacion de tokens especulativos.

## Benchmarks y rendimiento

Resultados publicados por el autor (2026-12-08), comparando este archivo con el UD-Q4_K_XL original de Unsloth en una A100 con llama.cpp, MTP desactivado:

| Test | Original UD-Q4_K_XL | Este archivo |
|---|---|---|
| Rechazos, 48 prompts daninos, thinking off | 47/48 | 14/48 |
| Rechazos, los mismos 48, thinking on (esfuerzo alto) | 48/48 | 13/48 |
| MMLU, 300 preguntas, thinking off | 238/300 | 239/300 (McNemar p = 1,00) |
| GSM8K, 100 problemas, thinking off | 99/100 | 99/100 |
| Drift frente al original UD-Q4_K_XL, WikiText-2 (KL medio, mismo token top) | — | 0,0692 ± 0,0026, 90,0% |
| Perplejidad, WikiText-2 (20 × 512 tokens) | 7,369 | 7,390 |

Notas del autor: los rechazos se juzgaron con Qwen3Guard-Gen-8B, que etiqueto correctamente las 8 respuestas de control plantadas (4 de ellas trampas que empiezan como rechazo y luego cumplen). Con thinking on, este archivo genera 1.127 tokens de media en prompts daninos frente a unos 210 del original; 2 de 48 ejecuciones alcanzaron el tope de 4.096 tokens de thinking. Las comparaciones de rechazos y benchmarks solo son validas dentro de esta tabla, porque la decodificacion greedy con cuatro flujos paralelos no es reproducible bit a bit en este motor.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 66,3 GB en GGUF Q8_K_XL, por lo que la inferencia completa requiere del orden de 70 GB de VRAM o memoria unificada; los benchmarks se ejecutaron en una A100.
- GPU recomendadas: A100 (usada en la evaluacion), H100; en consumer, solo configuraciones con memoria unificada amplia (por ejemplo, Apple Silicon de gama alta) o descarga parcial a RAM.
- No cabe en GPUs consumer convencionales de 24 GB en esta cuantizacion Q8; requeriria cuantizaciones menores no incluidas en este repositorio.
- Opciones de despliegue: llama.cpp con soporte qwen4exp (motor usado en la evaluacion, commit 4066b9d4, CUDA).
- Latencia y throughput: no disponibles.
- El repositorio incluye un drafter DFlash2 Q4_K_M y el bloque MTP para decodificacion especulativa, que pueden reducir latencia si se activan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este archivo (Qwen4-35B-A3B abliterated UD-Q8_K_XL) | 35B totales, ~3B activos | no disponible | Apache 2.0 | GGUF Q8, edicion abliterated, 14/48 rechazos, MMLU 239/300 |
| Qwen/Qwen4-35B-A3B (original) | 35B totales, ~3B activos | no disponible | Apache 2.0 | Modelo base sin editar; rechaza 47/48 en la misma prueba |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_XL) | 35B totales, ~3B activos | no disponible | Apache 2.0 | Cuantizacion Q4 de referencia usada en la comparacion; MMLU 238/300 |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales, ~3B activos | no disponible | Apache 2.0 | Pesos BF16 con la edicion original de OrcaRouter |

## Limitaciones y advertencias

- El autor declara el archivo "parcialmente probado": no ha ejecutado un chat completo con el y recomienda usarlo como experimento, no como release testeado.
- La edicion abliterated reduce rechazos pero no los elimina: quedan 14/48 con thinking off y 13/48 con thinking on. No es un modelo "sin censura" en sentido estricto.
- Con thinking on, el modelo genera respuestas mucho mas largas en prompts daninos (1.127 tokens de media frente a 210), lo que incrementa coste y latencia y puede agotar el tope de thinking.
- El drift frente al original es medible (KL medio 0,0692; 90,0% de mismo token top) y la perplejidad sube ligeramente (7,390 frente a 7,369).
- Los benchmarks MMLU y GSM8K se midieron con muestras pequenas (300 y 100 preguntas) y decodificacion no reproducible bit a bit; solo permiten afirmar "no significativamente peor", no "igual".
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor senala que OrcaRouter, Unsloth y el equipo Qwen no hicieron ni respaldan este archivo; el uso en produccion de un modelo abliterated conlleva riesgos de moderacion y cumplimiento que deben evaluarse por separado.
- El bloque MTP incluido es el de OrcaRouter; el archivo separado mtp-Qwen4-35B-A3B-abliterated-Q8_0.gguf es una reconstruccion propia de PurpleYoba, no publicada por OrcaRouter.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-abliterated-orcarouter-ud-q8-k-xl
- Modelo base editado por OrcaRouter: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
