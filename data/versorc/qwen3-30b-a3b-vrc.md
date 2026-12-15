# VersorC/Qwen3-30B-A3B-VRC

## Resumen

Qwen3-30B-A3B-VRC es una cuantizacion del modelo Qwen3-30B-A3B de Qwen, empaquetada en el contenedor propietario `.vrc v6` por el autor VersorC para su motor de inferencia `versorc-moe`, escrito en Rust y basado en Vulkan 1.3. El modelo base es un Mixture-of-Experts con 30,53B parametros totales y 3,3B activos (128 expertos enrutados, top-8), y esta cuantizacion no elimina ninguna capa, experto ni cabeza de atencion: comprime los 30,53B parametros en un unico fichero de 10,24 GiB.

La relevancia de esta ficha radica en que propone una via alternativa a GGUF para ejecutar un MoE de 30B en hardware de consumo muy limitado: segun el autor, permite inferencia interactiva en una GPU de portatil con 6 GB de VRAM mas 16 GB de RAM del sistema. El codec emplea una estrategia mixta de dos niveles: atencion densa, LM head y expertos calientes (capas L0-L9) en `Clifford4-DP4A` a 4,25 bpw, y expertos frios (capas L10-L47) en `E8-DP4A` a 2,25 bpw sobre la retícula de Gosset E8.

El proyecto es de nicho y muy reciente (creado en diciembre de 2026), con cero descargas y cero likes en el momento de la consulta, y depende de un runtime externo especifico. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), L=48, d_model=2048, n_heads=32 (KV=4), head_dim=128, QK-Norm por cabeza |
| Parametros totales | 30,53B |
| Parametros activos | 3,3B (128 expertos enrutados, top-8) |
| Longitud de contexto | No disponible en la informacion proporcionada (los benchmarks se midieron con `--ctx-size 4096`) |
| Tipos de cuantizacion | Codec mixto "Mixed Strata": Clifford4-DP4A a 4,25 bpw (atencion densa, LM head y MoE L0-L9) y E8-DP4A a 2,25 bpw sobre retícula Gosset E8 (MoE L10-L47) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.vrc v6` propietario (10,24 GiB, paginas alineadas a 4096 B, tokenizer BPE, plantilla de chat y CRC32 embebidos); no es GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-30B-A3B, un transformer Mixture-of-Experts con 48 capas, dimension de modelo 2048, 32 cabezas de atencion con 4 cabezas KV, dimension de cabeza 128 y normalizacion QK por cabeza. El vocabulario es de 151.936 tokens. El enrutamiento usa 128 expertos con top-8, lo que da 3,3B parametros activos por token sobre un total de 30,53B.

Esta publicacion no entrena el modelo: es una recuantizacion del checkpoint oficial de Qwen. La innovacion tecnica se concentra en el codec de compresion "Mixed Strata", que aplica dos esquemas de cuantizacion distintos segun la sensibilidad de la capa: las capas mas criticas (atencion densa, LM head y los primeros diez bloques MoE) se codifican con Clifford4-DP4A a 4,25 bits por peso, mientras que los bloques MoE mas profundos (L10-L47) se codifican con E8-DP4A a 2,25 bits por peso usando la retícula E8 de Gosset. Segun el autor, no se poda ninguna capa, experto ni cabeza de atencion. No se proporcionan datos sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO, mas alla de lo que pueda documentar la ficha oficial de Qwen3-30B-A3B.

## Capacidades

- Generacion de texto autoregresiva en modo directo (`--no-think`) y en modo de razonamiento con etiquetas think.
- Razonamiento multi-paso y cadenas de pensamiento, heredadas del modelo base Qwen3-30B-A3B.
- Generacion de codigo y matematicas, segun las capacidades del modelo base (no se aportan benchmarks propios).
- Tool calling / function calling: el autor reporta una llamada a herramienta valida en JSON en 1,16 s en su hardware de prueba.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Inferencia con cache KV cuantizada (`--kv-cache q8`) y servidor HTTP compatible con APIs OpenAI, Anthropic y Ollama (`--serve --port 11434`).
- Interfaz TUI de terminal alineada a 64B (`--tui`).

## Casos de uso

- Ejecucion local de un MoE de 30B en un portatil con GPU de 6 GB: el modelo cabe integramente en 6 GB de VRAM mas 16 GB de RAM del sistema mediante residencia dual-GPU zero-copy, lo que permite trabajar con un modelo de clase 30B sin servidor dedicado.
- Asistente de codigo en estacion de trabajo personal: el modo de razonamiento con etiquetas think y el soporte de tool calling permiten integrarlo en flujos de edicion asistida y ejecucion de comandos desde el terminal mediante la TUI o el servidor HTTP local.
- Servidor local compatible con OpenAI/Ollama: el flag `--serve --port 11434` expone una API que puede sustituir a Ollama en herramientas existentes (clientes de chat, IDEs, frameworks de agentes) sin cambiar el codigo cliente.
- Prototipado de agentes multi-paso en entornos con presupuesto de memoria ajustado: los 3,3B parametros activos reducen el coste por token frente a un modelo denso de 30B, y la llamada a herramienta en JSON permite encadenar acciones.
- Evaluacion de tecnicas de cuantizacion extrema: el codec mixto Clifford4/E8 a 4,25 y 2,25 bpw es un caso de estudio para investigadores interesados en compresion de MoE y en el impacto de la cuantizacion por estratos.
- Inferencia aislada en entornos sin CUDA: al usar Vulkan 1.3 como backend, el motor puede ejecutarse en GPU AMD, Intel o NVIDIA, lo que facilita despliegues en equipos heterogeneos.
- Analisis offline de documentos y generacion de resumenes con contexto de 4096 tokens, el tamano con el que se midieron los benchmarks del autor.

## Benchmarks y rendimiento

El autor publica mediciones de silicio (throughput y telemetria) en una NVIDIA GeForce RTX 4050 Laptop de 6 GB GDDR6 mas AMD Radeon 680M iGPU y 16 GB DDR5, con Vulkan 1.3, `--kv-cache q8` y `--ctx-size 4096`:

| Metrica | Valor medido |
|---|---|
| Throughput de prefill | 163,2 tok/s |
| Throughput de decode | 29,3-31,1 tok/s en rafaga; 18,7 tok/s sostenido sobre 1.385 tokens |
| Residencia fisica | 100% zero-copy dual-GPU en 6 GB VRAM + 16 GB RAM (2.006 MB RTX 4050 + 4.138 MB Radeon 680M UMA/GTT = 6.144/6.144) |
| Telemetria | `majflt=0`, 1,36 GB RSS de host, S1a=89,2 GB/s (46,5%), S1b=27,3 GB/s (56,8%), S5a=56,2 us/capa, S5c=+5,7 pp Online Zipf, H3 llamada a herramienta JSON valida en 1,16 s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son de rendimiento de inferencia, no de exactitud de tareas.

## Requisitos de hardware

- VRAM estimada: el contenedor completo ocupa 10,24 GiB; el autor demuestra residencia en 6 GB de VRAM mas 16 GB de RAM del sistema mediante reparto dual-GPU zero-copy.
- GPU recomendadas: el caso medido es una RTX 4050 Laptop de 6 GB; al usar Vulkan 1.3, deberia funcionar en GPUs AMD, Intel y NVIDIA con soporte Vulkan, aunque no se publican pruebas en otras tarjetas.
- Cabe en GPU de consumo: si, segun el autor, en una GPU de portatil de 6 GB acompanada de 16 GB de RAM del sistema.
- Opciones de despliegue: exclusivamente `versorc-moe` (motor Rust con Vulkan 1.3), con modos `run`, `--tui`, `--serve --port 11434` e `inspect`. No hay soporte declarado para vLLM, llama.cpp, Ollama, TGI ni otros runtimes, y el formato `.vrc v6` no es GGUF.
- Latencia y throughput: prefill de 163,2 tok/s y decode de 18,7 tok/s sostenido en el hardware de prueba descrito arriba.
- Almacenamiento: 10,24 GiB para el fichero `.vrc`; la descarga se hace con reanudacion HTTP a `~/.local/share/versorc/models`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-VRC (esta ficha) | 30,53B totales / 3,3B activos | No disponible (medido a 4096) | 163,2 tok/s prefill, 18,7 tok/s decode sostenido en RTX 4050 Laptop 6 GB | Apache-2.0 | Contenedor `.vrc v6` solo para `versorc-moe` |
| Qwen/Qwen3-30B-A3B (modelo base) | 30,53B totales / 3,3B activos | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Apache-2.0 | Pesos originales en Hugging Face, ejecutables en runtimes estandar |
| Versiones GGUF cuantizadas de Qwen3-30B-A3B | 30,53B totales / 3,3B activos | Depende del runtime | No disponible en la informacion proporcionada | Apache-2.0 (heredada) | Amplia disponibilidad en llama.cpp, Ollama y similares |

No se dispone de datos de benchmarks de calidad del modelo base ni de las versiones GGUF en la informacion proporcionada, por lo que no es posible comparar exactitud entre formatos. La diferencia principal frente a las alternativas es el formato propietario y el motor exclusivo, no la arquitectura.

## Limitaciones y advertencias

- Dependencia total de `versorc-moe`: el formato `.vrc v6` no es compatible con llama.cpp, vLLM, Ollama, TGI ni ninguna otra herramienta estandar; sin el motor Rust propietario el fichero es inutilizable.
- Proyecto de nicho y sin validacion comunitaria: cero descargas y cero likes en el momento de la consulta, creado en diciembre de 2026; no hay evidencia independiente de que las cifras de rendimiento o la calidad de la cuantizacion se reproduzcan.
- Riesgo de perdida de calidad por cuantizacion agresiva: los bloques MoE L10-L47 se codifican a 2,25 bpw, una tasa muy baja que puede degradar la exactitud en tareas de razonamiento y codigo; no se publican benchmarks de calidad que lo descarten.
- Riesgo de alucinacion: heredado del modelo base Qwen3-30B-A3B; no se documenta ningun ajuste que lo mitigue.
- Idiomas soportados no disponibles: aunque el modelo base es multilingue, la ficha no declara que idiomas conserva tras la cuantizacion.
- Longitud de contexto no disponible: los benchmarks se midieron a 4096 tokens y no se confirma el contexto maximo del contenedor.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-30B-A3B y del motor `versorc-moe`, cuyo repositorio no detalla licencia en la informacion proporcionada.
- Caveat de produccion: las metricas de silicio son de una unica configuracion de portatil (RTX 4050 Laptop 6 GB + Radeon 680M + 16 GB DDR5); no hay datos de escalado a otros equipos ni de estabilidad en cargas prolongadas mas alla de 1.385 tokens.
- Etiquetas think: el modo de razonamiento esta soportado, pero la ficha no detalla el comportamiento del modo directo (`--no-think`) ni su efecto en la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VersorC/Qwen3-30B-A3B-VRC
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Motor de inferencia versorc-moe: https://github.com/versorc/versorc-moe
- Nucleo matematico versorc-math: https://github.com/versorc/versorc-math
