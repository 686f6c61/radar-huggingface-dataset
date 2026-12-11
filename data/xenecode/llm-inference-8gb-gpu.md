# xenecode/llm-inference-8gb-gpu

## Resumen

Inkling 2 Mini es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por Thinking Machines, del que se derivan estas cuantizaciones GGUF de 2 bits. El repositorio `xenecode/llm-inference-8gb-gpu` publica tres variantes optimizadas específicamente para que un modelo de 26.070 millones de parámetros totales pueda ejecutarse en una GPU de 8 GB de VRAM, un escenario tradicionalmente reservado a modelos de 7-8B en cuantización de 4 bits.

La innovación del autor no reside en el modelo base sino en la redistribución de precisión: los tensores de atención se cuantizan a 4 o 6 bits, los tensores de bucle (loop) se mantienen en 16 bits, y el espacio ahorrado se destina a una caché de expertos en VRAM que acelera la escritura. Con esta configuración, la variante más rápida alcanza 63,5 tokens/s en una RTX 4060 de 8 GB con contexto de 48K, frente a los 20,4 tokens/s del archivo original de Unsloth con la configuración por defecto de llama.cpp.

El modelo está pensado para desarrolladores que quieren desplegar un LLM de razonamiento con tool calling en hardware de consumo, incluyendo agentes de código, sin renunciar a una ventana de contexto de 49.152 tokens. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con tensores de bucle (loop) y atención; transformer híbrido según nomenclatura del autor |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | no disponible (no se especifica el número de expertos ni el ratio de activación) |
| Longitud de contexto | 49.152 tokens (configurada en los comandos de ejemplo, `--ctx-size 49152`) |
| Tipos de cuantizacion | GGUF: IQ2_XXS (base), Q2_K_XL (base GSQ-RCO), con atención en Q4_K o Q6_K y tensores loop en F16; KV cache en q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors en el modelo base |
| Tamano de los archivos | 7,65 GiB (8,21 GB), 9,00 GiB (9,67 GB) y 7,77 GiB (8,34 GB) según variante |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Fecha de creacion | 2026-11-26 |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 26,07B parámetros. La model card del repositorio no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información corresponde al modelo original de Thinking Machines, no a esta cuantización. Lo que sí se documenta es la estructura interna relevante para la cuantización: el modelo contiene 144 tensores `loop_*_ctrl_*`, 24 tensores `attn_rel` y 41 tensores de atención almacenados por encima de Q4_K en el archivo de ISTA-DASLab. Los tensores de bucle actúan como controladores recurrentes y se mantienen en F16 para preservar su estabilidad numérica.

La innovación técnica de esta ficha es la estrategia de cuantización selectiva. En la variante `UD-IQ2_XXS-q4att-loopf16`, los tensores de atención pasan a Q4_K y los de bucle a F16, ahorrando unos 264 MB respecto al archivo original de Unsloth. En la variante `GSQ-RCO-Q2_K_XL-q4att-loopf16`, los 144 tensores `loop_*_ctrl_*` bajan de F32 a F16, los 24 `attn_rel` de BF16 a Q4_K y los 41 tensores de atención por encima de Q4_K se reducen a Q4_K, ahorrando 118,7 MiB. En la variante `UD-IQ2_XXS-q6att-loopf16`, la atención sube a Q6_K manteniendo la perplejidad prácticamente idéntica (7,8825 frente a 7,8846 del original). El espacio liberado se reasigna a una caché de expertos en VRAM (`--moe-cache-mib`), que es lo que permite el salto de rendimiento.

El autor añade además un parche a llama.cpp que incorpora kernels de CPU más rápidos, kernels F16 para los controladores de bucle y una técnica de *tail-skip* de MoE: se descartan los expertos clasificados del 6.º al 8.º cuando su peso de enrutamiento es igual o inferior a 0,10, lo que aporta un 4,5% adicional de velocidad de escritura.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla Jinja (`--jinja`).
- Razonamiento con modo de pensamiento acotado: el flag `--reasoning-budget 2048` limita la fase de razonamiento a 2048 tokens, útil para agentes de código.
- Tool calling y function calling, presumiblemente heredados del modelo base (la model card no los detalla explícitamente).
- Capacidad de agente multi-paso, orientada según el autor a "coding agents".
- Contexto largo de hasta 49.152 tokens, con rendimiento medido a 43-45K tokens de contexto.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión o audio: no disponible.

## Casos de uso

- **Agentes de código en estación de trabajo local**: con `--reasoning-budget 2048` y tool calling, el modelo puede encadenar edición de archivos, ejecución de tests y corrección de errores en un bucle de agente. Cabe en una RTX 4060 de 8 GB, lo que permite tener el agente ejecutándose en la misma máquina donde se desarrolla, sin depender de APIs externas.
- **Asistente de programación con contexto de repositorio**: los 49.152 tokens de contexto permiten cargar varios archivos fuente, el historial de conversación y la documentación del proyecto. La lectura de prompt a 747 tokens/s hace viable reinyectar contexto en cada turno sin penalización excesiva.
- **Atención al cliente automatizada en hardware de consumo**: el modelo puede gestionar conversaciones multi-turno largas (hasta 43-45K tokens con 45-47 tokens/s de escritura) en un servidor con una única GPU de 8 GB, lo que reduce el coste de infraestructura frente a alternativas que requieren A100 o H100.
- **Generación de documentación técnica por lotes**: la velocidad de escritura de 57-63 tokens/s permite procesar lotes de READMEs, docstrings y changelogs en una sola GPU consumer. La variante `GSQ-RCO-Q2_K_XL` es preferible por su menor perplejidad (7,8549 frente a 8,0370).
- **Prototipado de pipelines RAG**: con 49K de contexto y lectura de prompt rápida, el modelo puede recibir 20-30 fragmentos recuperados y responder con citas. El despliegue vía `llama-server` expone una API compatible con endpoints, lo que facilita integrarlo en un backend existente.
- **Evaluación de modelos en investigación con presupuesto limitado**: el repositorio permite reproducir experimentos de cuantización selectiva y medir el impacto de la precisión de atención y de los tensores de bucle en la perplejidad, con un coste de hardware de gama media.
- **Chat local con privacidad de datos**: al ejecutarse íntegramente en local con llama.cpp, ningún dato sale de la máquina, lo que lo hace apto para entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

Los datos publicados son de velocidad y perplejidad, no de benchmarks académicos (MMLU, HumanEval, GSM8K). Entorno de medida: RTX 4060 8 GB, Ryzen 5 5600X, 16 GB RAM, Windows 11, contexto de 48K, llama.cpp `b13075-mix` con parche del autor y tail-skip de MoE activado.

| Metrica | UD-IQ2_XXS-q4att-loopf16 | GSQ-RCO-Q2_K_XL-q4att-loopf16 | UD-IQ2_XXS-q6att-loopf16 |
|---|---|---|---|
| Tamano | 7,65 GiB (8,21 GB) | 9,00 GiB (9,67 GB) | 7,77 GiB (8,34 GB) |
| Velocidad de escritura (prompt corto) | 63,5 tok/s (caché 1536 MiB); 60,6-62,4 tok/s (caché 1300 MiB) | 57,6-58,9 tok/s (caché 512-768 MiB) | no medido |
| Velocidad a 43-45K de contexto | 47,1-47,5 tok/s | 45,7 tok/s (43,4K) | no medido |
| Lectura de prompt | 747 tok/s | 700-720 tok/s | no medido |
| Perplejidad (menor es mejor) | 8,0370 | 7,8549 | 7,8825 (build antiguo) |

La perplejidad se mide con 16 fragmentos de 512 tokens y un error estándar de ±0,33. La referencia de velocidad es el archivo original de Unsloth con configuración por defecto de llama.cpp: 20,4 tokens/s, es decir, 3,1 veces más lento que la variante rápida.

## Requisitos de hardware

- **VRAM**: 8 GB es el objetivo de diseño. La variante rápida usa una caché de expertos de 1536 MiB en escritorio inactivo o 1300 MiB si el escritorio consume VRAM; la variante de mayor calidad usa 512-768 MiB.
- **GPU recomendadas**: RTX 4060 8 GB (medida de referencia), RTX 3060 Ti 8 GB, RTX 3070 8 GB, RTX 4060 Ti 8 GB. Cualquier GPU con 8 GB o más y soporte CUDA. Para las variantes de 9,67 GB se necesita gestionar el desbordamiento a memoria compartida.
- **Cabe en GPU consumer**: sí, en GPUs de 8 GB con la configuración documentada. El autor advierte que si la memoria de GPU desborda a "shared GPU memory" de Windows, la velocidad cae un 11-15% con solo 64 MiB de desbordamiento y la lectura de prompt se degrada unas 3,5 veces.
- **RAM del sistema**: unos 6,9 GB libres con `--load-mode none`. Se recomienda 16 GB de RAM total como mínimo.
- **Despliegue**: llama.cpp (`llama-server`) con el parche y `build.cmd` del repositorio del autor; requiere compilar la fuente `b13075-mix-55ce265` de Unsloth. Compatible con endpoints. No se documenta soporte para vLLM, TGI u Ollama en la información disponible.
- **Ajustes clave**: `-ot` para mantener los expertos de las capas 0-5 y 18-23 en RAM (las capas 6-17 se ejecutan tres veces por token y sus expertos van a GPU), `--moe-cache-cpu-share 0.95`, `--load-mode none` para evitar el bloat de mmap en Windows, KV cache en q4_0 con flash attention, `-ub 1024`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad en 8 GB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini (este repo, q4att) | 26,07B totales | 49.152 | 63,5 tok/s (RTX 4060) | Apache 2.0 | GGUF en HF |
| Inkling 2 Mini (original Unsloth, sin parche) | 26,07B totales | 48K+ | 20,4 tok/s (RTX 4060) | Apache 2.0 | GGUF en HF |
| Inkling 2 Mini (GSQ-RCO, mayor calidad) | 26,07B totales | 49.152 | 57,6-58,9 tok/s | Apache 2.0 | GGUF en HF |

No se dispone de datos de benchmarks que permitan comparar con modelos de tamaño o tarea equivalente (por ejemplo, MoE de 20-30B en cuantización de 2 bits). La comparación se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- **Perplejidad elevada**: 7,85-8,04 en las variantes de 2 bits, con un error estándar de ±0,33. La cuantización agresiva degrada la calidad frente al modelo base en BF16, aunque el autor no publica la perplejidad de referencia del original sin cuantizar.
- **Dependencia de un parche no oficial**: el rendimiento de 63,5 tok/s requiere compilar llama.cpp con el parche del autor y variables de entorno específicas (`LLAMA_MOE_TAIL_SKIP_THRESH`, `LLAMA_MOE_TAIL_SKIP_KEEP`). Sin ellas, el rendimiento cae al del archivo original.
- **Sensibilidad al desbordamiento de VRAM**: cualquier desbordamiento a memoria compartida de Windows degrada gravemente el rendimiento. Es necesario monitorizar el Administrador de tareas y ajustar `--moe-cache-mib` a la baja.
- **Tail-skip de MoE**: descarta expertos con peso de enrutamiento ≤0,10, lo que puede afectar a la calidad en dominios donde los expertos de cola son relevantes. Se puede desactivar con `LLAMA_MOE_TAIL_SKIP_THRESH=0`.
- **Idiomas no documentados**: no se especifica qué idiomas soporta el modelo base, por lo que no se puede garantizar un rendimiento adecuado en castellano sin evaluación previa.
- **Riesgo de alucinación**: inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad.
- **Sin benchmarks académicos**: no hay resultados de MMLU, HumanEval ni GSM8K en la información disponible, lo que impide comparar la calidad del razonamiento con alternativas.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `thinkingmachines/Inkling-2-Mini` por si impone condiciones adicionales.
- **Fecha del modelo**: el repositorio está fechado en noviembre-diciembre de 2026; verificar la vigencia de los enlaces y del build de llama.cpp referenciado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xenecode/llm-inference-8gb-gpu
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del parche y guía de configuración: https://github.com/xenecodd/llm-inference-8gb-gpu
- Cuantización de referencia ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-Q2_K_XL
- Cuantización de referencia Unsloth (base UD-IQ2_XXS): no disponible como enlace directo en la información proporcionada
- llama.cpp: https://github.com/ggml-org/llama.cpp
