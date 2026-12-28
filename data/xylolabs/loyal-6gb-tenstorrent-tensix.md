# Xylolabs/loyal-6gb-Tenstorrent-Tensix

## Resumen

Loyal 6GB es un modelo de lenguaje de 27B parámetros con pesos ternarios (valores -1, 0 y +1) desarrollado por Loyal AI, orientado a asistentes personales ejecutados en local. El checkpoint original empaqueta tokenizador, plantilla de chat y pesos en un único GGUF de 6,16 GB, unas 8,7 veces más pequeño que el mismo modelo en 16 bits (53,8 GB), y conserva una ventana de contexto de 262K tokens junto con modo de razonamiento ("etiquetas think") y llamadas a herramientas.

Este repositorio concreto, `Xylolabs/loyal-6gb-Tenstorrent-Tensix`, es una exportación ternaria de Loyal 6GB preparada por Xylolabs Inc. para aceleradores Tenstorrent Blackhole (arquitectura Tensix). Las 400 proyecciones lineales ternarias `TQ1_0` se repackean en tensores de 2 bits `tq2` (`bfp2c`, grupo de 256) con vectores de signo `explicit-post` plegados offline y una rotación de entrada compartida por bloques de 1024 aplicada en tiempo de ejecución. El resultado es una carpeta de 8,915 GB que, según el autor, reproduce exactamente carácter a carácter las salidas greedy del `loyal-6gb.gguf` de referencia en 9 de 9 prompts de verificación.

Su relevancia reside en tres puntos: el modelo base deriva de Qwen3.8-27B (arquitectura híbrida Gated DeltaNet + GQA), el formato permite ejecutar un modelo de 27B en una sola NPU Blackhole de 32 GiB de DRAM con latencia de generación de ~14 tok/s, y la licencia Apache 2.0 faculta su uso comercial. Es además un primer checkpoint: el autor declara que el entrenamiento sigue en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet (GDN) + GQA, derivado de Qwen3.8-27B; pesos ternarios en el export Tensix |
| Parametros totales | 26,90B (modelo base Loyal 6GB) |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | 262K tokens (modelo base); benchmark de velocidad medido hasta `max_seq=4352` |
| Tipos de cuantizacion | Ternaria `TQ1_0` (upstream GGUF) repackeada a `tq2` / `bfp2c`, grupo G=256, rotación de bloques de 1024; embeddings y LM head int8 agrupado (G=256); normas y estado GDN en BF16/FP32 |
| Idiomas soportados | no disponible (los prompts de verificación incluyen inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para Tenstorrent/ttnn (`ternary-bfp2c/`); GGUF en el modelo base `LoyalAI/loyal-6gb` |

Tamaño del repositorio: 8,9 GB. Tamaño de la carpeta `ternary-bfp2c/`: 8,915 GB.

## Arquitectura y entrenamiento

El modelo base Loyal 6GB construye sobre Qwen3.8-27B, un transformer híbrido que combina capas Gated DeltaNet con atención GQA. Sobre esa base, Loyal AI aplica una cuantización ternaria extrema: prácticamente todos los pesos de las proyecciones lineales toman valores -1, 0 o +1, lo que reduce el almacenamiento a 2 bits por parámetro efectivo y da el GGUF de 6,16 GB del checkpoint upstream. El modelo conserva la ventana completa de 262K tokens y mantiene el formato de llamadas a herramientas de la familia Loyal.

El export de Xylolabs no reentrena el modelo, sino que reorganiza los pesos para el hardware Tensix: las 400 proyecciones ternarias `TQ1_0` se repackean en tensores `tq2`/`bfp2c` de 2 bits con grupo de 256, los vectores de signo `explicit-post` del checkpoint original se pliegan offline dentro de los trits y la rotación de entrada compartida por bloques de 1024 se aplica en tiempo de ejecución. Los embeddings y la cabeza LM se guardan en int8 agrupado (G=256), mientras que las normas y el estado de la Gated DeltaNet permanecen en BF16/FP32. El autor ofrece dos niveles de fidelidad de cómputo para las matmuls ternarias, `hifi2` (por defecto) y `hifi4`. Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están detallados en la información disponible; solo se indica que el checkpoint es el primero y que el entrenamiento continúa.

## Capacidades

- Generación de texto en modo base y con plantilla de chat.
- Modo de razonamiento previo a la respuesta, mediante etiquetas think.
- Llamadas a herramientas (tool calling) con el formato de la familia Loyal; evaluado en BFCL v3 y v4.
- Seguimiento de instrucciones, incluidas reglas nuevas (IFEval, IFBench).
- Resolución de tareas de agente multi-paso y con memoria (τ²-bench, τ³-bench).
- Uso de contexto largo: ventana de 262K tokens en el modelo base.
- Capacidad multilingüe no documentada formalmente; los tests incluyen inglés y coreano.
- Aritmética, código, ciencia, lógica e historia aparecen en el conjunto de prompts de verificación del export.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- **Asistente personal en portátil**: el checkpoint original cabe en 6,16 GB y conserva 262K tokens de contexto, de modo que puede gestionar conversaciones largas y memoria de sesión sin salir del equipo del usuario.
- **Automatización de atención al cliente con herramientas**: los resultados de τ²-bench (82,4) y BFCL v3 (76,2) indican robustez en selección y encadenamiento de herramientas, útil para flujos multi-turno con consultas a bases de datos o APIs internas.
- **Agentes de tareas largas**: τ³-bench de 84,2 y BFCL v4 Multi-turn de 53,0 lo sitúan como candidato para orquestación de varios pasos con memoria intermedia, aunque el modo multi-turno sigue siendo el punto más débil.
- **Despliegue en borde sobre NPU Tenstorrent**: el export `ternary-bfp2c/` ocupa una sola Blackhole p300c (32 GiB DRAM) con 12,25 GiB de DRAM en dispositivo, lo que permite servir inferencia en local sin GPU de consumo dedicada.
- **Pipelines de código con verificación de paridad**: la salida greedy del export es idéntica token a token al GGUF en llama.cpp en los 9 prompts probados, lo que facilita validar migraciones de llama.cpp a `tensix-runner` en entornos de CI.
- **Generación de código y matemáticas en local**: los prompts de verificación cubren código, aritmética, lógica y ciencia, y el modelo se ejecuta a 10-14 tok/s en generación, ritmo suficiente para autocompletado interactivo en un equipo personal.
- **Investigación sobre cuantización ternaria**: el repositorio documenta el pipeline de repackaging `TQ1_0` → `tq2`/`bfp2c` y permite reproducir experimentos de fidelidad `hifi2` frente a `hifi4`.

## Benchmarks y rendimiento

Benchmarks publicados por el autor del modelo base Loyal 6GB, comparados con Qwen 3.8 27B (16 bits) y Bonsai 2.5 27B (otro modelo ternario de 27B):

| Capability | Benchmark | Qwen 3.8 27B | Bonsai 2.5 27B | Loyal 6GB |
|---|---|---:|---:|---:|
| Seguimiento de instrucciones | IFEval | 91,3 | 90,8 | 91,8 |
| Seguimiento de instrucciones (reglas nuevas) | IFBench | 71,0 | 71,0 | 75,9 |
| Resolución de problemas de usuario | τ²-bench | 80,6 | 82,0 | 82,4 |
| Llamadas a herramientas | BFCL v3 | 71,2 | 72,6 | 76,2 |
| Herramientas y memoria | BFCL v4 | 70,8 | 67,2 | 75,0 |
| Completado de tareas | τ³-bench | 72,8 | 73,9 | 84,2 |

Desglose de BFCL v4 para Loyal 6GB:

| Test | Loyal 6GB |
|---|---:|
| Non-live AST | 84,4 |
| Live | 78,2 |
| Irrelevance detection | 77,9 |
| Multi-turn | 53,0 |
| Memory | 69,3 |

Rendimiento del export Tensix en 1 chip Blackhole p300c (32 GiB DRAM, 19,49 GiB libres con `max_seq=4352`), greedy (`temp=0`), `tensix-runner` de 2026-12-21, `tensix-kernels` fafffbe sobre TT-NN 0.83.0:

| Fidelity | Modo | pp32 (tok/s) | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | DRAM (GiB) |
|---|---|---:|---:|---:|---:|---:|
| `hifi2` (defecto) | traced | 122,01 | 152,76 | 14,21 | 14,01 | 12,25 / 31,74 |
| `hifi4` | traced | 100,62 | 131,75 | 10,31 | 10,20 | 12,25 / 31,74 |
| `hifi4` | eager | 102,10 | 131,77 | 5,67 | 5,20 | 12,25 / 31,87 |

Paridad: `hifi2` traced, `hifi4` traced y `hifi4` eager generan salidas greedy idénticas entre sí y coinciden carácter a carácter con `loyal-6gb.gguf` en llama.cpp en 9 de 9 prompts.

## Requisitos de hardware

- **Export Tensix (`ternary-bfp2c/`)**: 1 chip Tenstorrent Blackhole p300c con 32 GiB de DRAM; 12,25 GiB de DRAM de dispositivo y 19,49 GiB libres con `max_seq=4352`. No se ejecuta en GPU convencional: requiere la pila `tt-metal`/TT-NN y `tensix-runner`.
- **Modelo base GGUF**: 6,16 GB de fichero, lo que lo hace apto para equipos con 8-16 GB de memoria unificada o de GPU según el backend de llama.cpp; esta ficha no dispone de cifras medidas para esas configuraciones.
- **GPUs recomendadas**: no aplica al export Tensix; para el GGUF base no hay GPU concretas medidas en la información disponible.
- **Opciones de despliegue**: `tensix-runner` con `tensix-kernels` (v0.4.0) para el export Tensix; llama.cpp para el GGUF base. No se menciona soporte para vLLM, TGI, SGLang ni Ollama.
- **Latencia y throughput**: en Blackhole con `hifi2` traced, 122,01 tok/s en pp32, 152,76 tok/s en pp512 y 14,21 tok/s en tg128 (14,01 con profundidad 4096). Con `hifi4` traced, 100,62 / 131,75 / 10,31 tok/s; en modo eager `hifi4`, la generación cae a 5,67 tok/s.
- **Primera ejecución**: compila los kernels, por lo que es más lenta que las posteriores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| Loyal 6GB (base) | 26,90B | 262K | Ternario GGUF 6,16 GB | Apache 2.0 | IFEval 91,8; BFCL v3 76,2; τ³ 84,2 |
| Bonsai 2.5 27B | 27B | no disponible | Ternario | no disponible | IFEval 90,8; BFCL v3 72,6; τ³ 73,9 |
| Qwen 3.8 27B | 27B | no disponible | 16 bits, 53,8 GB | no disponible | IFEval 91,3; BFCL v3 71,2; τ³ 72,8 |
| Export Tensix de Loyal 6GB | 26,90B | 262K | `tq2`/`bfp2c` safetensors, 8,915 GB | Apache 2.0 | Paridad exacta con GGUF en 9 prompts; 14,21 tok/s tg128 en 1 Blackhole |

Frente a los dos modelos de referencia, Loyal 6GB supera a ambos en los seis benchmarks reportados, con la mayor ventaja en τ³-bench (84,2 frente a 73,9 y 72,8) y BFCL v4 (75,0 frente a 67,2 y 70,8). El punto débil relativo es BFCL v4 Multi-turn, con 53,0.

## Limitaciones y advertencias

- **Checkpoint en entrenamiento**: el autor declara explícitamente que Loyal 6GB es el primer checkpoint y que el entrenamiento continúa; los pesos y resultados pueden cambiar.
- **Limitación de hardware severa en este export**: solo está previsto para Tenstorrent Blackhole/Tensix mediante `tensix-runner` y TT-NN; no es directamente usable en GPU NVIDIA ni en CPU.
- **Multi-turno débil**: BFCL v4 Multi-turn se queda en 53,0, el resultado más bajo de todos los publicados.
- **Riesgo de alucinación**: no hay evaluación de tasas de alucinación; como modelo de 2 bits efectivos por parámetro, la fidelidad de conocimiento factual debe validarse por caso de uso.
- **Sesgos**: no se documenta análisis de sesgos, composición del dataset ni idiomas cubiertos, por lo que no se puede acotar el riesgo de sesgo lingüístico o cultural.
- **Idiomas**: la información pública solo menciona inglés y coreano en los tests; el rendimiento en castellano no está verificado.
- **Licencia y marcas**: Apache 2.0 permite uso comercial, pero la ficha advierte de que es un proyecto comunitario independiente no afiliado ni patrocinado por Tenstorrent Inc., y que Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de esa compañía.
- **Dependencia de versión**: el rendimiento y la paridad se han medido con TT-NN 0.83.0 y `tensix-kernels` fafffbe; versiones distintas pueden alterar resultados.
- **Trazabilidad**: el repo registra 0 descargas y 0 likes en el momento de la consulta y fue creado el 21 de diciembre de 2026, por lo que existe poca validación externa independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/loyal-6gb-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- GGUF del modelo base: https://huggingface.co/LoyalAI/loyal-6gb/resolve/main/loyal-6gb.gguf
- Modelo subyacente: Qwen/Qwen3.8-27B (referencia en el campo `base_model`)
- Guía de ejecución del export: https://modelzoo.xylolabs.com/m/loyal-6gb-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantización BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Página del modelo base: https://loyal.ai/6gb
- τ²-bench: https://github.com/sierra-research/tau2-bench/tree/v0.2.0
- τ³-bench: https://github.com/sierra-research/tau2-bench/tree/v1.0.1
