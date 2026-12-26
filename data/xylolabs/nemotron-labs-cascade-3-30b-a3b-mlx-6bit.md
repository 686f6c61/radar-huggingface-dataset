# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit es la cuantización a 6 bits en formato MLX del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, un Mixture-of-Experts (MoE) de 30.000 millones de parámetros totales con 3.000 millones activos por token. La build la publica Xylolabs, un tercero que cuantiza el checkpoint oficial de NVIDIA para su ejecución en Apple Silicon mediante la librería mlx-lm. El objetivo del modelo base es el razonamiento agéntico y la generación de código en entornos reales (SWE, uso de terminal, front-end, ciberseguridad y creación 3D), y esta versión cuantizada permite ejecutarlo en Mac con una fidelidad alta respecto al BF16 de referencia.

La relevancia de esta ficha es doble: por un lado, Cascade-3 introduce el entrenamiento con Cascade RL y destilación on-policy multidominio (MOPD) sobre casi un millón de entornos de tareas; por otro, la cuantización 6-bit MLX de Xylolabs sirve como alternativa ligera y verificada en Apple Silicon, con métricas publicadas de divergencia (KL) y acuerdo top-1 frente al modelo original. El repositorio tiene un tamaño de 26,2 GB y se apoya en el grupo de cuantización `group_size=64` sobre la revisión `69f8b672dd15` del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (etiqueta `nemotron_h`), transformer con capas MoE |
| Parámetros totales | ~30B (según nombre y model card) |
| Parámetros activos | ~3B (según nombre y model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 6-bit MLX (grupo `group_size=64`); el autor publica variantes 3-bit, 4-bit, 6-bit y 8-bit |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (`other` con `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (formato MLX con código personalizado `custom_code`) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 30B parámetros con 3B activos, identificado en el repositorio con el tag `nemotron_h` (arquitectura Nemotron híbrida) y con `custom_code` asociado. Se postentrena a partir de `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16`, el mismo modelo base utilizado en Cascade-2, según la model card.

El entrenamiento combina Cascade RL con destilación on-policy multidominio (MOPD) y se apoya en un corpus de casi 1 millón de entornos y tareas en ingeniería de software, uso de terminal, desarrollo front-end, ciberseguridad y creación 3D. La build publicada en este repositorio es una cuantización 6-bit realizada con el flujo de MLX sobre la revisión `69f8b672dd15` del checkpoint de NVIDIA, y fue evaluada contra la referencia PyTorch BF16 en particiones Wiki, Chat y Held-out; los detalles completos de comparación con otras builds comunitarias MLX están en `BENCHMARKS.md` y `accuracy-by-size.csv` del propio repositorio.

## Capacidades

- Generación de texto y razonamiento en modo conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento agéntico orientado a codificación: el modelo base se evalúa en benchmarks de SWE y entorno de terminal.
- Uso de herramientas y funciones: la orientación agéntica sugiere soporte de tool calling, aunque la model card no detalla la interfaz exacta.
- Multi-paso reasoning y resolución de tareas en entornos de software: el entrenamiento con Cascade RL y MOPD está orientado a flujos multi-paso.
- Capacidades multilingües: no disponibles en la información del repositorio.
- Capacidades de visión o audio: no disponibles en la información del repositorio.
- Capacidad especial: cuantización MLX 6-bit optimizada para Apple Silicon, con métricas de fidelidad publicadas.

## Casos de uso

- Asistente de programación en macOS local: se puede invocar `mlx_lm.generate` directamente sobre el repo y aprovechar los 3B parámetros activos para latencias bajas en Mac con Apple Silicon, por ejemplo para autocompletado o resolución de tareas puntuales de código.
- Agente de tareas de ingeniería de software (SWE): encaja en pipelines donde el modelo gestiona edición y navegación de repos, apoyándose en el corpus de entrenamiento de SWE y uso de terminal.
- Automatización de terminal: soporte para tareas de línea de comandos y scripts en entornos controlados, con resultados evaluados en los benchmarks de agentic coding del modelo base.
- Generación de código front-end: útil en flujos de creación de componentes y prototipos de interfaz, coherente con la especialización declarada del modelo base.
- Asistencia en ciberseguridad: tareas de análisis y generación de scripts en contextos de seguridad, dentro de los dominios de entrenamiento declarados.
- Generación 3D y scripting técnico: creación de código y scripts de modelado en 3D, uno de los dominios de entrenamiento del modelo base.
- Despliegue en portátiles Mac con presupuesto de VRAM/ memoria unificada: la cuantización 6-bit reduce el tamaño a 26,2 GB, lo que permite cargarla en equipos de gama alta con memoria unificada en función de la configuración de contexto.

## Benchmarks y rendimiento

La model card recoge una tabla de cuantizaciones del propio autor con métricas de fidelidad respecto a BF16, y una tabla comparativa del modelo base frente a otros modelos (Qwen3.6 35B-A3B, Qwen3.8 27B, Muse Glimmer-30B, Inkling2 Mini 26B-A5B y Qwen4 35B-A3B). La tabla comparativa aparece parcialmente truncada en la información disponible, por lo que solo se recogen los datos visibles.

| Repo | Tamaño (GB) | Mean KL | Top-1 | ans7 |
| --- | ---: | ---: | ---: | :---: |
| MLX 3-bit | 15,20 | 0,1063 | 85,76% | 7/7 |
| MLX 4-bit | 17,76 | 0,0531 | 89,83% | 7/7 |
| **MLX 6-bit (este repo)** | 26,18 | **0,0196** | **93,90%** | 7/7 |
| MLX 8-bit | 33,38 | 0,0119 | 95,23% | 7/7 |

Benchmarks del modelo base disponibles (fragmento visible de la tabla en la model card):

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) | Qwen4 35B-A3B | Nemotron-Labs-Cascade-3-30B-A3B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| SWE Verified | 73,4 | — | 76,0 | 79,2 | — | 75,7 |

Los resultados adicionales (GPQA-Diamond y resto de benchmarks agentic coding) están en la model card completa del modelo base, no en el fragmento disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 26,2 GB de pesos, por lo que la inferencia requiere al menos esa cifra más overhead de KV-cache y runtime; en Apple Silicon se recomienda, como orientación, memoria unificada de 32 GB o superior, y de 64 GB si se quiere contexto amplio.
- GPU recomendadas: el formato MLX está pensado para Apple Silicon (series M1/M2/M3/M4); en GPU NVIDIA no es el formato natural, ya que usa `mlx-lm` y safetensors MLX.
- Cabe en consumer GPU: en Mac con Apple Silicon de gama alta (con memoria unificada suficiente) sí; en RTX 4090 (24 GB) no cabe con 6-bit puro, aunque sí cabría la variante 4-bit (17,76 GB) del mismo autor.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate` indicado en la model card). Para otros backends (vLLM, llama.cpp, Ollama, TGI) no se indica compatibilidad en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Total / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (este, MLX 6-bit) | 30B / 3B | No disponible | SWE Verified 75,7 (base) | OpenMDW 1.1 | Hugging Face, formato MLX |
| Qwen3.6 35B-A3B | 35B / 3B | No disponible | SWE Verified 73,4 | No disponible | No disponible |
| Qwen3.8 27B | 27B / denso | No disponible | No disponible | No disponible | No disponible |
| Muse Glimmer-30B | 30B | No disponible | SWE Verified 76,0 | No disponible | No disponible |
| Inkling2 Mini 26B-A5B (loop) | 26B / 5B | No disponible | SWE Verified 79,2 | No disponible | No disponible |

Nota: los datos de contexto, licencia y disponibilidad de los comparadores no están en la información proporcionada; se indican como no disponibles.

## Limitaciones y advertencias

- La cuantización 6-bit introduce una divergencia medible respecto al BF16 de referencia (Mean KL 0,0196, Top-1 93,90%), por lo que tareas sensibles pueden degradarse frente al modelo original.
- Al ser un artefacto de terceros (Xylolabs), no es una release oficial de NVIDIA; conviene validar en el caso de uso concreto antes de producción.
- El modelo está entrenado con datos de SWE, terminal, front-end, ciberseguridad y 3D, lo que puede sesgar su comportamiento hacia tareas de código y dejar otros dominios con menor cobertura.
- Riesgo de alucinación en generación de código y comandos de terminal: en producción es recomendable ejecutar en sandbox y con validación de herramientas.
- Idiomas soportados oficiales: no disponibles en la información del repositorio, por lo que no se garantiza calidad multilingüe.
- Licencia OpenMDW 1.1: conviene revisar los términos exactos en `https://openmdw.ai/license/1-1/` antes de uso comercial, ya que no es una licencia Apache/MIT estándar.
- El repositorio depende de `custom_code` y de `mlx-lm`; la portabilidad fuera de Apple Silicon no está indicada.
- Modelo base de NVIDIA referenciado como `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` pero construido a partir de `NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16`; revisar la model card del modelo base para condiciones adicionales.

## Enlaces

- Repositorio Hugging Face (este): https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base Nano 30B-A3B BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Colección Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Colección Nemotron-Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Blog NVIDIA Nemotron Cascade-3: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Variante 3-bit: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit
- Repositorio de tooling Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
