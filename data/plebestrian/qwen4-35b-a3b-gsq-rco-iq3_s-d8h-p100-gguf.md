# Plebestrian/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura MoE (Mixture of Experts) de Qwen, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Esta ficha describe la cuantización GGUF IQ3_S-D8H-P100 publicada por el usuario Plebestrian en Hugging Face, que combina una base cuantizada GSQ-RCO IQ3_S con capas densas y cabeza de salida en Q8_0 ("D8H"), orientada específicamente a la ejecución en una única GPU Tesla P100 de 16 GB con el motor Strata.

La particularidad de esta versión es que reemplaza las proyecciones densas y el head de salida por tensores Q8_0 copiados byte a byte del cuantizado de Unsloth, mientras mantiene los expertos MoE en IQ3_S. Según la model card, el resultado alcanza unas 101 t/s en promedio con contexto de 256k, un 22 % más rápido que el IQ3_S base en el mismo hardware, con una divergencia KL ligeramente mejor (0,0918 frente a 0,0954 en contexto corto).

La relevancia de esta ficha es doble: documenta una técnica de cuantización mixta aplicable a hardware sin `dp4a`, y muestra un modelo MoE de 35B ejecutable en una GPU de 16 GB de gama profesional antigua, con la tabla de embeddings por capa (PLE) en BF16 de ~41 GB en RAM del sistema. Es un proyecto de aficionado, con mediciones en una sola máquina y código de parcheo generado con asistencia de IA y sin revisión línea a línea.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con capas SSM y MTP; arquitectura base Qwen4-35B-A3B |
| Parámetros totales | 35.000 millones (56.376.690.560 contados por el Hub, incluyendo PLE y capa MTP) |
| Parámetros activos | ~3.000 millones por token |
| Longitud de contexto | 256k |
| Tipos de cuantización | IQ3_S (expertos MoE), Q8_0 (proyecciones densas, cabeza de salida, `blk.2.ffn_down_exps`, capa MTP), BF16 (tabla PLE); soporta además Q5_0/Q5_1, Q4_0 e IQ4_NL en la PLE según Strata |
| Idiomas soportados | No disponibles |
| Licencia | Otra (mixed-per-file), con enlace a `LICENSES/README.md` |
| Formato de pesos | GGUF, dos shards (`00001-of-00002.gguf` de 17,8 GB y `00002-of-00002.gguf` de 41 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con capas de tipo SSM, un router de expertos y una capa MTP (Multi-Token Prediction) destinada a decodificación especulativa. En esta cuantización, los expertos se mantienen en IQ3_S, mientras que las 74 proyecciones densas que no estaban en Q8_0 (`attn_qkv_gate`, `attn_q`, `attn_output`, `ssm_out`) y el `output.weight` se sustituyen por tensores Q8_0 de Unsloth. También se actualizan a Q8_0 la proyección descendente del experto de la capa 2 (`blk.2.ffn_down_exps`, que Strata no puede ejecutar en GPU en IQ2_S) y la capa MTP (`blk.40`, de Q4_K a Q8_0, correspondiente a la actualización del 7 de diciembre de Qwen).

La motivación técnica es el cuello de botella de la P100: al carecer de `dp4a` (producto escalar entero de 8 bits por hardware), el tiempo por token se consume en desempaquetar pesos cuantizados, no en leerlos. Reducir el reloj de la GPU un tercio costó un 28 % de velocidad, lo que confirma el problema aritmético. Los k-quants e i-quants son baratos en memoria pero caros de desempaquetar; Q8_0 es lo contrario y Strata tiene un kernel Pascal dedicado para él. La mezcla mantiene los expertos pequeños en VRAM y acelera las capas que más se ejecutan. El autor verificó compatibilidad entre ambos cuantizados: nombres y formas de tensores y pesos del router coinciden, los tensores sin cuantizar son idénticos salvo `ssm_a` (diferencia ~1e-8) y los que comparten tipo son byte-idénticos; en los que difieren, la brecha corresponde al redondeo del cuantizado GSQ (coseno 0,966–0,9998).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional (chat) y narrativa.
- Generación y edición de código en C++ y Python, incluyendo edición de ficheros de 30k tokens (~106 t/s según la model card).
- Razonamiento de múltiples pasos y procesado de prompts largos (lectura de un prompt de 30k a ~1.130 t/s).
- Contexto de 256k tokens.
- Capacidades multilingües: la model card evalúa divergencia KL sobre textos en alemán, francés, español, ruso, chino y japonés, aunque no se especifican los idiomas oficialmente soportados.
- Decodificación especulativa mediante capa MTP (`blk.40` en Q8_0).
- Tool calling / function calling y uso como agente: no disponible en la información proporcionada.
- Modo thinking y visión: no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional en local sobre Tesla P100: el modelo sostiene diálogos multi-turno con contexto de 256k y ~100 t/s en chat, adecuado para despliegues sin GPU moderna que exijan privacidad de datos.
- Edición de código en producción sobre ficheros grandes: con ~106 t/s al editar un fichero de 30k tokens, permite refactorizaciones o correcciones en pipelines internos sin salir de la máquina.
- Generación de código nuevo: ~112 t/s en tareas de escritura de código, útil para autocompletado o generación de módulos en entornos de desarrollo internos.
- Procesado de documentos largos: la ventana de 256k y la lectura de un prompt de 30k a ~1.130 t/s permiten resumir, extraer información o responder preguntas sobre documentos extensos en una sola pasada.
- Investigación y evaluación de cuantizaciones: la ficha y los datos de KL permiten reproducir y comparar estrategias de cuantización mixta (Q8_0 en densas, IQ3_S en expertos) en hardware sin `dp4a`.
- Prototipado de agentes con decodificación especulativa: la capa MTP en Q8_0 facilita experimentos de inferencia acelerada en entornos de hobby o laboratorio.
- Despliegue en estaciones con 64 GB de RAM y GPU de 16 GB: la tabla PLE puede sustituirse por IQ4_NL (11,5 GB) para ajustar el modelo a memoria de sistema más reducida.

## Benchmarks y rendimiento

La model card no presenta benchmarks estándar (MMLU, HumanEval, GSM8K), sino mediciones de divergencia KL frente al Q8_0 completo de Unsloth con `llama-perplexity --kl-divergence`, sobre textos locales (documentación de Strata y llama.cpp para prosa, fuente de llama.cpp para C++, gguf-py para Python, cadenas de interfaz multilingües).

Contexto corto (ventanas de 512 tokens, 32 por dominio):

| Modelo | Prosa | C++ | Python | Multilingüe | Media | Mismo token top |
|---|---:|---:|---:|---:|---:|---:|
| GSQ-RCO IQ3_S | 0,0633 | 0,1089 | 0,1262 | 0,0832 | 0,0954 | 91,6 % |
| Este modelo (IQ3_S-D8H) | 0,0602 | 0,1049 | 0,1241 | 0,0779 | 0,0918 | 91,7 % |

Contexto largo (ventanas de 32k tokens; cada token puntuado tiene al menos 16k de contexto):

| Modelo | Código | Prosa | Media | Mismo token top |
|---|---|---|---|---|
| GSQ-RCO IQ3_S | no disponible en la información proporcionada | no disponible | no disponible | no disponible |
| Este modelo (IQ3_S-D8H) | no disponible en la información proporcionada | no disponible | no disponible | no disponible |

Rendimiento de inferencia medido en una única Tesla P100 de 16 GB con Strata 0.2.38 y contexto de 256k:

| Escenario | Velocidad |
|---|---|
| Chat | ~100 t/s |
| Narrativa | ~87 t/s |
| Código nuevo | ~112 t/s |
| Edición de fichero de 30k tokens | ~106 t/s |
| Lectura de prompt de 30k tokens | ~1.130 t/s |
| Media general | ~101 t/s |

Compárese con el IQ3_S base: ~67 t/s tras ajuste, unas 22 % más lento (20 % en chat, 33 % en escritura de código). La capa MTP por sí sola aporta poco; la mayor parte de la ganancia viene de las capas densas. En una RX 6600 XT este D8H fue ~12 % más lento que el IQ3_S base.

## Requisitos de hardware

- VRAM necesaria para inferencia: ~17,8 GB del primer shard; con 16 GB de VRAM el primer shard se ajusta y la tabla PLE (41 GB en BF16) permanece en RAM del sistema. La PLE en IQ4_NL ocupa 11,5 GB y permite ajustar el modelo a una máquina de 64 GB de RAM.
- GPU recomendadas: Tesla P100 de 16 GB (objetivo de diseño). El autor indica que en GPUs más nuevas con `dp4a` o tensor cores conviene usar el GSQ RCO IQ3_S base o cuantizaciones superiores.
- Cabe en GPU de consumo: no confirmado para esta cuantización; en RX 6600 XT rinde ~12 % peor que el IQ3_S base. La PLE exige además suficiente RAM del sistema (~41 GB en BF16, ~11,5 GB en IQ4_NL).
- Opciones de despliegue: Strata 0.2.38 (motor probado en la model card). No se detallan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput estimados: ~101 t/s de generación promedio y ~1.130 t/s de lectura de prompt en Tesla P100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Rendimiento KL (media, contexto corto) | Licencia | Hardware objetivo |
|---|---|---|---|---|---|---|
| Este modelo (IQ3_S-D8H-P100) | ~35B (56,4B contados por el Hub, ~3B activos) | 256k | IQ3_S + Q8_0 densas + BF16 PLE | 0,0918 | Otra (mixed-per-file) | Tesla P100 16 GB + 64 GB RAM |
| GSQ-RCO IQ3_S | ~35B | 256k | IQ3_S | 0,0954 | No disponible | P100 (~22 % más lento en el mismo hardware) |
| Unsloth Q8_0 | ~35B | 256k | Q8_0 | Referencia (0) | No disponible | GPUs con tensor cores |
| Qwen4-35B-A3B base | ~35B (~3B activos) | 256k | BF16 | No disponible | No disponible | GPUs de gama alta |

No se dispone de datos de benchmarks estándar ni de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Proyecto de aficionado: las mediciones se hicieron en una sola máquina y el código de parcheo de Strata es en su mayoría generado con asistencia de IA y sin revisión línea a línea.
- Orientado a Tesla P100: en GPUs con `dp4a` o tensor cores es probablemente peor opción que el IQ3_S base o cuantizaciones superiores; en RX 6600 XT es ~12 % más lento que el IQ3_S base.
- Requiere los dos shards: el shard 2 (PLE en BF16, 41 GB) debe permanecer en RAM del sistema; una máquina con menos de ~64 GB puede sustituirlo por IQ4_NL (11,5 GB), con ~2 % más de divergencia KL en contexto corto.
- Licencia mixed-per-file: consultar `LICENSES/README.md` antes de uso comercial; los idiomas oficialmente soportados no se detallan.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- La brecha de cuantización frente a Q8_0 implica pérdida de calidad medida por KL (media 0,0918 en contexto corto, con 91,7 % de coincidencia en el token top).
- El modelo base Qwen4-35B-A3B puede tener sus propias limitaciones de licencia y seguridad no reflejadas en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Plebestrian/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF
- Licencias: https://huggingface.co/Plebestrian/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF/blob/main/LICENSES/README.md
- Motor Strata: https://github.com/Niko1221/Strata
- Notas de ajuste (TUNING-P100.md): https://huggingface.co/Plebestrian/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF/blob/main/TUNING-P100.md
- Base GSQ-RCO GGUF: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizado de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
