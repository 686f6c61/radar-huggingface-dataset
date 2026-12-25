# Xylolabs/loyal-6gb-Tenstorrent-Tensix

## Resumen

Loyal 6GB para Tenstorrent Tensix es una exportación ternaria del modelo LoyalAI/loyal-6gb, un transformer de 26,90B parámetros derivado de Qwen/Qwen3.8-27B, preparado por Xylolabs para ejecutarse en aceleradores NPU de Tenstorrent (arquitectura Blackhole). El modelo empaqueta las 400 proyecciones lineales ternarias `TQ1_0` en tensores de 2 bits `tq2` (`bfp2c`, grupo de tamaño 256), con los vectores de signo `explicit-post` plegados offline en los trits y una rotación de entrada compartida de bloque 1024 aplicada en tiempo de ejecución.

El propósito de esta ficha es ofrecer una alternativa cuantizada que reduce el peso del modelo a 8,915 GB (frente a los 53,8 GB en 16 bits) manteniendo una ventana de contexto de 262K y capacidades de razonamiento, llamada a herramientas y pensamiento. Es relevante ahora porque abre la puerta a desplegar modelos de 27B en hardware NPU de bajo consumo y en equipos locales sin depender de GPU convencionales.

La exportación mantiene paridad de salida verificada con el GGUF de referencia en 9 prompts de prueba, con rendimiento medido en una sola NPU Blackhole p300c de 32 GiB de DRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + GQA (heredado de Qwen3.8-27B), con proyecciones ternarias |
| Parametros totales | 26,90B |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | Ternaria: `TQ1_0` original repackeado a 2 bits `tq2` (`bfp2c`, grupo 256), embeddings int8 agrupados (G=256), normas y estado GDN en BF16/FP32 |
| Idiomas soportados | no disponible (los prompts de verificación incluyen inglés, coreano, aritmética, código, ciencia, lógica e historia) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `ternary-bfp2c/`), compatible con transformers |

## Arquitectura y entrenamiento

Xylolabs parte del conferido `LoyalAI/loyal-6gb` (commit `5a1e0aadca6e25468146e0ef18e1f191102de693`), que a su vez deriva de Qwen/Qwen3.8-27B. El backbone es un transformer híbrido que combina Gated DeltaNet (GDN) con atención GQA estándar. Las 400 proyecciones lineales que originalmente usaban cuantización ternaria `TQ1_0` se transforman en tensores `tq2` de 2 bits con grupo de 256, integrando los signos `explicit-post` en los trits durante una fase offline y aplicando en runtime una rotación de entrada de bloque 1024.

El entrenamiento heredado es el del modelo base Loyal 6GB, un modelo ternario de 27B orientado a asistentes personales locales. La model card del modelo base indica que este es el primer checkpoint y que el entrenamiento sigue en curso. Los detalles sobre el volumen de tokens, composición del dataset o etapas de RLHF/DPO no se especifican en la información disponible.

La innovación técnica clave de esta exportación es el repackeado para TT-Metal/TT-NN de Tenstorrent: soporta dos niveles de fidelidad (`hifi2` por defecto y `hifi4`), modo traced y eager, y permite ejecutar los matmuls ternarios con literalidad próxima al bit original.

## Capacidades

- Generación de texto en conversational y modo base, incluido chain-of-thought con etiquetas think (heredadas de Qwen3.8-27B).
- Razonamiento multi-paso: soporta decodificación con historial largo de 262K tokens.
- Llamada a herramientas y function calling: usa formato compatible con Loyal; los benchmarks BFCL v3/v4 del modelo base indican buen soporte.
- Agentes con memoria y tareas multi-turno: el modelo base fue entrenado específicamente para τ²-bench y τ³-bench.
- Multilingüe: los prompt de verificación incluyen inglés y coreano; el conjunto completo de idiomas no está detallado.
- Resolución de problemas aritméticos, lógica y generación de código en la evaluación de paridad.
- Capacidad de instrucción: IFEval e IFBench del modelo base son competitivos frente a Qwen3.8 27B y Bonsai 2.5 27B.

## Casos de uso

- Asistente personal local en portátil con NPU Tenstorrent Blackhole: el modelo cabe en los 32 GiB de DRAM de una p300c y deja ~19 GiB libres, permitiendo ejecutar un asistente de 27B con contexto de 262K junto a otras aplicaciones.
- Atención al cliente multi-turno: la ventana de 262K y las métricas BFCL/τ³ del modelo base lo hacen adecuado para conversaciones largas con historial y llamadas a herramientas de backend.
- Automatización de agentes de tareas: uso de tool calling en pipelines de decisión multi-paso (τ²-bench, BFCL v4) sobre hardware Tenstorrent de bajo consumo.
- Generación de código asistida en equipos de desarrollo sin GPU: el modelo se ejecuta en NPU Tenstorrent, útil en entornos corporativos con hardware dedicado.
- Inferencia en edge/robótica: el bajo peso (8,9 GB en el repo, 12,25 GiB de DRAM del dispositivo) permite desplegar LLM local en estaciones con poca memoria.
- Evaluación de cuantización ternaria: como referencia reproducible para comparar `hifi2` vs `hifi4` y modo traced vs eager, con paridad verificada contra `loyal-6gb.gguf`.
- Investigación en modelos híbridos Gated DeltaNet + GQA:用例 adecuado para estudiar el comportamiento de GDN en hardware no-GPU con cuantización ternaria.

## Benchmarks y rendimiento

Los benchmarks del modelo base Loyal 6GB (proporcionados en la model card) frente a Qwen 3.8 27B y Bonsai 2.5 27B:

| Capacidad | Benchmark | Qwen 3.8 27B | Bonsai 2.5 27B | Loyal 6GB |
|---|---|---:|---:|---:|
| Seguimiento de instrucciones | IFEval | 91,3 | 90,8 | 91,8 |
| Seguimiento de instrucciones (reglas nuevas) | IFBench | 71,0 | 71,0 | 75,9 |
| Resolución de problemas de usuario | τ²-bench | 80,6 | 82,0 | 82,4 |
| Llamada a herramientas | BFCL v3 | 71,2 | 72,6 | 76,2 |
| Herramientas y memoria | BFCL v4 | 70,8 | 67,2 | 75,0 |
| Completado de tareas | τ³-bench | 72,8 | 73,9 | 84,2 |

Desglose de BFCL v4 para Loyal 6GB: Non-live AST 84,4; Live 78,2; Irrelevance detection 77,9; Multi-turn 53,0; Memory 69,3.

Rendimiento de esta exportación en 1 NPU Blackhole p300c (32 GiB DRAM, 19,49 GiB libres a max_seq=4352):

| Fidelidad | Modo | pp32 (tok/s) | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | DRAM (GiB) |
|---|---|---:|---:|---:|---:|---:|
| hifi2 (defecto) | traced | 122,01 | 152,76 | 14,21 | 14,01 | 12,25 / 31,74 |
| hifi4 | traced | 100,62 | 131,75 | 10,31 | 10,20 | 12,25 / 31,74 |
| hifi4 | eager | 102,10 | 131,77 | 5,67 | 5,20 | 12,25 / 31,87 |

Paridad: 9/9 prompts character-exact frente a `loyal-6gb.gguf` en llama.cpp, con decodificación greedy (temp=0).

## Requisitos de hardware

- NPU Tenstorrent Blackhole p300c (1 chip, 32 GiB DRAM): ocupación de 12,25 GiB de DRAM del dispositivo, 19,49 GiB libres con max_seq=4352. Diseñado explícitamente para TT-QuietBox 2.
- No se especifica soporte para GPU NVIDIA/AMD ni para inferencia en CPU; el runtime es `tensix-runner` sobre TT-Metal/TT-NN (versión 0.83.0).
- No cabe en una consumer GPU convencional con el formato de esta exportación (safetensors bfp2c + kernels Tensix).
- Despliegue: repo `XylolabsInc/tensix-runner` y `XylolabsInc/tensix-kernels` (commit `fafffbe`). Comando: `tensix-runner run ... --kernels /path/to/tensix-kernels --trace "..."`.
- Latencia y throughput medidos arriba: pp32 hasta 122 tok/s, tg128 hasta 14,21 tok/s en hifi2 traced.
- Para comparar: el modelo base en GGUF (`loyal-6gb.gguf`) se ejecuta en llama.cpp en hardware convencional, pero no es el objeto de esta exportación.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Formato / hardware | Cuantización | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|---|
| Xylolabs/loyal-6gb-Tenstorrent-Tensix (este) | 26,90B | 262K | safetensors, Tenstorrent Blackhole | Ternaria bfp2c (2 bits) | Apache 2.0 | HF, repo pequeño, 0 descargas |
| LoyalAI/loyal-6gb | 27B | 262K | GGUF, llama.cpp | Ternaria (6,16 GB) | Apache 2.0 | HF, ampliamente disponible |
| Bonsai 2.5 27B | 27B | no disponible | no disponible | Ternaria | no disponible | referencia de la model card |
| Qwen 3.8 27B | 27B | no disponible | 16 bits (53,8 GB) | FP16/BF16 | no disponible | modelo base en HF |

En benchmarks de instrucciones y herramientas (IFEval, BFCL, τ²-bench), Loyal 6GB supera a Bonsai 2.5 27B y a Qwen 3.8 27B. Esta exportación añade paridad character-exact con el GGUF en 9 prompts y rendimiento medido en NPU Tenstorrent, algo que las alternativas no ofrecen.

## Limitaciones y advertencias

- Es el primer checkpoint del modelo base; el entrenamiento sigue en curso y los resultados pueden cambiar.
- La evaluación de benchmark es limitada en número de prompts (9/9) y en idiomas verificados (inglés y coreano principalmente); el resto de idiomas no está detallado.
- El modelo base es ternario, por lo que puede presentar pérdidas de precisión en tareas numéricas extremas o de precisión fina.
- El repo de esta exportación tiene 0 descargas y 0 likes; es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.
- Licencia Apache 2.0 heredada; existen restricciones/avisos de trademarks (Tenstorrent, Tensix, Blackhole, Wormhole) que no deben usarse de forma que sugiera afiliación.
- La cuantización ternaria introduce un riesgo mayor de alucinación en contextos largos; la paridad verificada se limita a 9 prompts concretos.
- Depende de versiones específicas de TT-NN (0.83.0) y commits concretos de tensix-kernels y tensix-runner; cambios de versión pueden romper el rendimiento o la paridad.
- El formato `bfp2c` no es directamente portable a llama.cpp ni a vLLM/TGI estándar; requiere el runtime específico.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/loyal-6gb-Tenstorrent-Tensix
- Modelo base Loyal 6GB: https://huggingface.co/LoyalAI/loyal-6gb
- Modelo base Qwen 3.8 27B: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF de referencia: https://huggingface.co/LoyalAI/loyal-6gb/resolve/main/loyal-6gb.gguf
- Repo tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repo tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Overview de Loyal 6GB: https://loyal.ai/6gb
- τ²-bench: https://github.com/sierra-research/tau2-bench/tree/v0.2.0
- τ³-bench: https://github.com/sierra-research/tau2-bench/tree/v1.0.1
