# sovthpaw/TurboFit-Qwen4-35B-A3B

## Resumen

TurboFit-Qwen4-35B-A3B es un paquete de despliegue (serving bundle) publicado por el usuario sovthpaw para el modelo base Qwen/Qwen4-35B-A3B. No contiene pesos del modelo base: incluye adaptadores LoRA en formato GGUF, un adaptador opcional de profundidad recurrente en safetensors y el binario del motor en Rust denominado colibri, junto con la receta de despliegue que permite ejecutar el modelo base en hardware que va desde una tarjeta gráfica de 4 GB hasta una máquina con solo RAM. Su propuesta central es la inferencia por streaming del banco de expertos desde SSD a RAM y VRAM, repartiendo el modelo entre ambos presupuestos de memoria.

El modelo base es un MoE de Qwen con 35B de parámetros totales y 3B activos, aunque el dato de parámetros reportado en el repo (6.881.280 en safetensors) corresponde al adaptador, no al modelo completo. El bundle añade un adaptador de harness Hermes (LoRA r=32 sobre las proyecciones q/k/v/o de las diez capas de atención completa, convertido a GGUF con 80 tensores) que, según las mediciones del autor, reduce un bucle de herramientas de cuatro turnos de 2029 a 905 tokens de salida (-55,4%) y el tiempo de pared de 23,6 s a 9,5 s (-60%), sin argumentos malformados en ninguno de los dos brazos.

La relevancia del proyecto es operativa: propone un rung de despliegue en el que el banco de expertos (10,1 GB a int2, unos 983 KB por experto y 0,31 GB por token frío) se transmite desde disco, de modo que máquinas sin GPU o con GPU modesta puedan servir un MoE de 35B. La licencia del bundle es Apache 2.0 y el motor está portado solo parcialmente: 5 de los 9 bloques que Qwen4 necesita ya existen en colibri bajo otros nombres, mientras que Gated DeltaNet (30 de las 40 capas), el embedding n-gram y PLE están pendientes de implementación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE del modelo base Qwen4-35B-A3B (35B totales, 3B activos); el bundle añade LoRA y un adaptador de profundidad recurrente opcional |
| Parametros totales | 35B en el modelo base; 6.881.280 en el artefacto safetensors del repo (adaptador, no pesos base) |
| Parametros activos | 3B (modelo base, segun el nombre del repo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int2 para el banco de expertos (10,1 GB); GGUF para el adaptador de harness; safetensors para el sidecar de bucle |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador harness-lora.gguf), safetensors (loop-adapter.safetensors), binario Rust x86_64 Linux (engine/coli) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos. El bundle de TurboFit no entrena el modelo base: aporta un adaptador LoRA de rango 32 aplicado sobre las proyecciones q, k, v y o de las diez capas de atención completa (80 tensores en GGUF, resultado de 10 capas × 4 proyecciones × pares a/b), derivado de harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview, que se adjunta con `--lora` de llama.cpp. Además incluye un sidecar opcional de profundidad recurrente (loop-adapter.safetensors) desactivado por defecto, activable con `turbofit-loop on [passes]`; el autor advierte que la vía GGUF no implementa profundidad recurrente, por lo que este artefacto es específico de la vía vLLM/strata.

La innovación técnica del bundle es el motor colibri en Rust, que gestiona el reparto de memoria entre VRAM, RAM y SSD y detecta el hardware en cascada: Apple unified, NVIDIA, AMD (ROCm), Vulkan (Intel Arc y otros) y CPU. El estado del port es parcial: de los 9 bloques que Qwen4 requiere, 5 ya existen en colibri bajo otros nombres (router MoE, GQA, hyper-connections, indexador DSA, MTP) y quedan por implementar Gated DeltaNet (presente en 30 de las 40 capas), el embedding n-gram y PLE. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B (MoE de 35B con 3B activos).
- Bucle de herramientas (tool loop) optimizado mediante el adaptador Hermes: en la medición del autor, cuatro turnos pasan de 2029 a 905 tokens de salida y de 23,6 s a 9,5 s de tiempo de pared, sin argumentos malformados.
- Soporte de function calling a través del harness adaptado, con argumentos válidos reproducidos en una segunda ejecución.
- Profundidad recurrente opcional (sidecar loop-adapter) para iteraciones de razonamiento adicionales, solo en la vía vLLM/strata.
- Despliegue en hardware heterogéneo: desde una tarjeta de ~3 GiB o ~5 GiB de RAM utilizable, con streaming de expertos desde SSD.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio y modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en equipos sin GPU: el bundle permite servir el MoE de 35B en una máquina con solo RAM, transmitiendo el banco de expertos (10,1 GB a int2) desde SSD a memoria, lo que habilita prototipado y demos en portátiles o servidores de bajo coste.
- Despliegue en GPU de consumo: con una tarjeta de ~3 GiB en adelante, el motor colibri coloca en VRAM lo que cabe y deja el resto del banco de expertos en RAM, permitiendo ejecutar un modelo de 35B en hardware que no podría alojarlo completo.
- Agentes con bucles de herramientas: el adaptador Hermes reduce un 55,4% los tokens de salida y un 60% el tiempo de pared en un bucle de cuatro turnos, lo que abarata pipelines de agentes con múltiples llamadas a funciones.
- Automatización de tareas con function calling: la ausencia de argumentos malformados en las mediciones del adaptador lo hace adecuado para integraciones donde los errores de esquema rompen el flujo (orquestadores, RPA, asistentes internos).
- Servicio principal en un stack multi-modelo: el bundle está pensado como modelo principal por defecto en todos los niveles de TurboFit, con un modelo auxiliar (Maple 20B-A1B) que se transmite desde SSD con 0 MiB de VRAM, útil para despliegues de dos modelos en una sola máquina.
- Experimentación con razonamiento recurrente: el sidecar loop-adapter permite activar pasadas adicionales de profundidad recurrente en la vía vLLM/strata para tareas que se benefician de más cómputo por token, sin cambiar de modelo base.
- Evaluación de motores de inferencia alternativos: el binario colibri y el manifiesto permiten reproducir el reparto VRAM/RAM/SSD y comparar latencia frente a llama.cpp o vLLM en el mismo hardware.

## Benchmarks y rendimiento

| Metrica | Valor medido por el autor |
|---|---|
| Bucle de herramientas, 4 turnos: tokens de salida | 2029 → 905 (-55,4%) |
| Bucle de herramientas, 4 turnos: tiempo de pared | 23,6 s → 9,5 s (-60%) |
| Argumentos malformados | 0 en ambos brazos, reproducido en una segunda ejecución |
| Turno único | Neutro (107 vs 105 tokens) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor declara que cualquier dato no medido en su página está etiquetado como tal.

## Requisitos de hardware

- VRAM estimada: desde ~3 GiB de VRAM o ~5 GiB de RAM utilizable; el banco de expertos ocupa 10,1 GB a int2, con unos 983 KB por experto y 0,31 GB por token frío.
- Reparto de memoria: VRAM aloja lo que cabe, RAM el resto del banco de expertos y SSD lo que no cabe en RAM; las máquinas solo-RAM son un nivel de despliegue de primera clase.
- GPU compatibles: detección en cascada sobre Apple unified, NVIDIA, AMD (ROCm), Vulkan (Intel Arc y otros) y CPU.
- GPU de consumo: el diseño apunta a tarjetas de ~3-4 GB en adelante; no se especifican modelos concretos (RTX 4090, A100, H100) en la información disponible.
- Opciones de despliegue: motor colibri (binario Rust x86_64 Linux) mediante `scripts/turbofit-stack plan` y `scripts/turbofit-stack up`; el adaptador de harness se adjunta con `--lora` de llama.cpp; el sidecar de bucle requiere la vía vLLM/strata.
- Latencia y throughput: solo se reporta el bucle de herramientas (23,6 s → 9,5 s en cuatro turnos); no hay cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TurboFit-Qwen4-35B-A3B (bundle) | 35B totales / 3B activos (base) | no disponible | -55,4% tokens y -60% tiempo en bucle de 4 turnos | Apache 2.0 | Hugging Face (repo del bundle) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |
| strata-engine/Qwen4-35B-A3B-Strata | 35B totales / 3B activos (base) | no disponible | no disponible | no disponible | Hugging Face; publica Loop.safetensors de 147 MB y cuantizaciones Balanced/Compact/Ultra .strata |
| harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview | 35B totales / 3B activos (base) | no disponible | no disponible | no disponible | Hugging Face; origen del adaptador Hermes |

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo base: es un bundle aditivo y verificable por hash; sin descargar Qwen/Qwen4-35B-A3B no hay modelo que servir.
- El port del motor colibri está incompleto: 5 de 9 bloques implementados y pendientes Gated DeltaNet (30 de 40 capas), embedding n-gram y PLE, lo que puede limitar la fidelidad de la inferencia frente a otras vías.
- El sidecar de profundidad recurrente no funciona en la vía GGUF; solo está disponible en vLLM/strata.
- El binario del motor es x86_64 Linux; no se indica soporte para macOS, Windows nativo ni ARM.
- El streaming desde SSD introduce dependencia del almacenamiento: el rendimiento puede degradarse con discos lentos o ante cargas concurrentes.
- El modelo base es un MoE con 3B activos: riesgos de alucinación y sesgos del modelo base no se documentan en la información disponible.
- Idiomas soportados y longitud de contexto no están declarados; conviene verificarlos en el repo del modelo base antes de producción.
- La licencia Apache 2.0 se aplica al bundle; las condiciones del modelo base deben comprobarse por separado.
- Las métricas de rendimiento provienen de una única configuración medida por el autor (un bucle de cuatro turnos, reproducido dos veces); no hay benchmarks estándar ni comparación independiente.

## Enlaces

- Repositorio del bundle: https://huggingface.co/sovthpaw/TurboFit-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto TurboFit: https://github.com/SouthpawIN/turbofit
- Alternativa con cuantizaciones .strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Origen del adaptador Hermes: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview
