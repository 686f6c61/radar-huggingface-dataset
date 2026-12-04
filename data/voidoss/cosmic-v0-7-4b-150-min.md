# VoidOSS/Cosmic-v0.7-4B-150-min

## Resumen

Cosmic v0.7 (checkpoint `150-min`) es un modelo de lenguaje de tipo sparse MoE de 4,13 mil millones de parametros desarrollado por Talmeez Ahmad bajo el paraguas del proyecto VoidOSS / TerminalDev-1. Se trata de un experimento de entrenamiento desde cero (from scratch) sin PyTorch, sin atencion Transformer clasica, sin cache KV y sin destilacion de modelos externos: la implementacion completa esta escrita en Rust con kernels CUDA propios. El checkpoint corresponde al Stage 6 del entrenamiento, tras 150 minutos de reloj en una unica GPU consumer RTX 4060 Ti de 8 GB.

El modelo es una publicacion de transparencia: el propio autor advierte que la calidad de las muestras ha retrocedido respecto al checkpoint `125-min` del Stage 5, y recomienda usar el checkpoint `200-min` para aplicaciones reales. La etapa 6 introdujo una correccion critica del bus de recall (`knowledge.rs`), un nuevo dataset sintetico de 48.000 ejemplos de Three.js verificados por ejecucion, y ventanas de 1.024 tokens.

Es relevante ahora como referencia de investigacion sobre arquitecturas alternativas al Transformer (zero-attention, MoE disperso, motor propio en Rust/CUDA) y sobre el coste real de entrenar desde cero en hardware de consumo, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE con zero-attention (sin atencion Transformer, sin cache KV), motor propio en Rust + CUDA |
| Parametros totales | 4,13 mil millones (4B) |
| Parametros activos | no disponible (el autor no publica el ratio de activacion) |
| Longitud de contexto | 1.024 tokens (ventanas de entrenamiento `--seq 1024`) |
| Tipos de cuantizacion | 4-bit nativo (`ccosmic-cb`, RMSE 0,00127) y checkpoint completo en precision de entrenamiento (`ccosmic`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ccosmic-cb` (4-bit, 3,85 GB) y `.ccosmic` (completo resumible, 8,82 GB); tokenizer BPE-6144 en `.cbpe` |
| Tokenizer | BPE con vocabulario de 6.144 tokens |
| Ventana de entrenamiento | 1.024 tokens, batch 2 |
| Hardware de entrenamiento | 1x NVIDIA RTX 4060 Ti (8 GB VRAM) |
| VRAM pico en entrenamiento | 5,78 GB |
| Throughput de entrenamiento | 991 tok/s |
| Pasos totales | 1.109 (182 en esta etapa) |

## Arquitectura y entrenamiento

La arquitectura es un MoE disperso sin atencion Transformer: el autor describe el diseno como "zero-attention", sin cache KV, implementado enteramente en Rust con kernels CUDA personalizados (`cuda/cosmic_gpu.cu`). Incluye un componente denominado "recall bus" (`knowledge.rs`) que actua como mecanismo de recuperacion de estado sobre el historial de tokens. En el Stage 6 se corrigio un bug de este bus: las versiones anteriores recuperaban el estado *en* la ocurrencia previa de un token en lugar del estado *inmediatamente posterior*, lo que impedia codificar el token siguiente. Con la correccion (`--kn-upgrade`, formato `CSK7`), el recall tipo needle paso del 1,56% (nivel de azar) al 100% en el motor real.

El entrenamiento es 100% from scratch, sin PyTorch ni destilacion de modelos externos. En esta etapa se incorporo el dataset `cosmic_omni_v5`: 48.000 ejemplos sinteticos de Three.js generados a partir de especificaciones explicitas (forma, material, color, layout, animacion, iluminacion, interaccion), cada uno ejecutado contra three.js real y validado contra su prompt antes de aceptarse. Se mezclaron con 29.419 ejemplos de replay (codigo, matematicas, logica, identidad) para mitigar el olvido catastrofico. En total se procesaron unos 1.460 ejemplos en 182 pasos. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de codigo, con enfasis declarado en modulos Three.js (escenas, materiales, animaciones, iluminacion).
- Generacion de texto general y respuesta a prompts en ingles.
- Razonamiento basico y aritmetica (con errores frecuentes segun el propio autor en este checkpoint).
- Tareas de logica y resolucion de problemas incluidas en el dataset de replay.
- Formato de respuesta estructurado: el modelo aprendio a emitir una checklist de requisitos antes del codigo.
- Recuperacion de informacion en contexto (needle recall) funcional a nivel de motor tras la correccion del bus.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre arquitecturas post-Transformer: sirve como banco de pruebas reproducible de un MoE zero-attention entrenado desde cero en una GPU de 8 GB, con codigo fuente completo en Rust y CUDA para inspeccionar y modificar.
- Estudio del olvido catastrofico y del replay de datos: la mezcla de 48.000 ejemplos nuevos con 29.419 de replay permite analizar como afecta la incorporacion de una habilidad nueva (Three.js) a las anteriores (codigo, matematicas, logica).
- Generacion de esqueletos de escenas Three.js en prototipado: el modelo produce planes de requisitos y codigo de escena, util como borrador inicial que un humano revisa antes de integrar.
- Analisis de fallos de recuperacion en contexto: la correccion del recall bus y la metrica needle recall (1,56% a 100%) lo convierten en un caso de estudio sobre mecanismos de memoria en modelos sin atencion.
- Educacion y divulgacion: el repositorio incluye fuente, build y checkpoints intermedios cada 25 minutos, lo que permite mostrar el proceso completo de entrenamiento de un LLM desde cero.
- Reproduccion de bajo presupuesto: con 5,78 GB de VRAM pico en entrenamiento, es una referencia para experimentos academicos en hardware consumer.
- No recomendado para atencion al cliente, produccion ni pipelines automatizados en este checkpoint: el autor indica explicitamente que la calidad ha retrocedido y remite al checkpoint `200-min`.

## Benchmarks y rendimiento

| Metrica | Valor | Nota |
|---|---|---|
| Val_BPC (precision completa) | 0,3937 | Evaluacion sobre 12 ejemplos fijos, batch 2; no comparable con checkpoints anteriores |
| Val_BPC (4-bit) | 0,3995 | Misma advertencia de ruido y no comparabilidad |
| Needle recall (motor real) | 100% | Frente a 1,56% (nivel de azar) antes de la correccion del bus |
| Throughput de entrenamiento | 991 tok/s | RTX 4060 Ti, batch 2, seq 1024 |
| VRAM pico de entrenamiento | 5,78 GB | RTX 4060 Ti |
| RMSE del checkpoint 4-bit | 0,00127 | Frente al checkpoint completo |
| QA de ejecucion | `past_diff = 0.00e0` | Sin picos de perdida |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB con el checkpoint 4-bit (`ccosmic-cb`, 3,85 GB) mas overhead del motor; unos 9 GB con el checkpoint completo (`ccosmic`, 8,82 GB).
- GPU recomendadas: cualquier GPU con al menos 8 GB para el checkpoint 4-bit; el autor entreno en una RTX 4060 Ti de 8 GB, por lo que ese es el minimo practico validado.
- Cabe en GPU consumer: si, en RTX 4060 Ti, RTX 4070, RTX 4080, RTX 4090 y equivalentes con 8 GB o mas.
- Opciones de despliegue: exclusivamente el motor propio del proyecto (`cargo build` con `build.rs` y `build_cosmic_gpu.bat`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato de pesos propietario `.ccosmic`.
- Latencia y throughput de inferencia: no disponible. Solo se publica throughput de entrenamiento (991 tok/s).
- Contexto maximo practico: 1.024 tokens; no se documenta extension por RoPE ni tecnicas de extrapolacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmic v0.7 4B (150-min) | 4,13B (MoE) | 1.024 | Zero-attention MoE, motor Rust/CUDA propio | Apache-2.0 | Hugging Face, formato propietario |
| Cosmic v0.7 4B (200-min) | 4,13B (MoE) | 1.024 | Idem, Stage 7 | Apache-2.0 | Hugging Face, recomendado por el autor |
| Qwen2.5-3B / Llama-3.2-3B | ~3B densos | 32K / 128K | Transformer con atencion estandar | Apache-2.0 / Llama | Ecosistema amplio (GGUF, vLLM, Ollama) |

La comparacion con modelos de la misma categoria (3-4B) es desfavorable en contexto (1.024 frente a 32K-128K) y en ecosistema de despliegue. La singularidad de Cosmic radica en su arquitectura y en la transparencia total del proceso de entrenamiento, no en rendimiento medido con benchmarks estandar, que no se han publicado.

## Limitaciones y advertencias

- Calidad degradada en este checkpoint: el autor afirma que las muestras empeoraron respecto al `125-min` y que el modelo a menudo responde a un prompt distinto del solicitado (plan de torus-knot para un cubo cian, `count_words` para un palindromo, aritmetica incorrecta).
- Evaluacion no fiable: el BPC se calcula sobre 12 ejemplos fijos con batch 2 y no es comparable entre checkpoints.
- Contexto muy limitado: 1.024 tokens, insuficiente para la mayoria de casos de produccion.
- Solo ingles: sin soporte multilingue declarado.
- Formato propietario: los pesos `.ccosmic` / `.ccosmic-cb` requieren el motor propio; no hay conversion a GGUF ni safetensors documentada.
- Riesgo de alucinacion elevado: el modelo genera planes de requisitos plausibles pero frecuentemente desalineados con el prompt.
- Sesgos: no se documenta ninguna evaluacion de sesgos; el dataset es sintetico y generado por especificaciones, lo que puede introducir sesgos de distribucion en las tareas cubiertas.
- Licencia Apache-2.0: permite uso comercial, pero el estado del modelo en este checkpoint desaconseja cualquier despliegue en produccion.
- Sin soporte de tool calling ni agentes: no apto para pipelines automatizados que requieran integracion con herramientas.
- Checkpoint de transparencia: su proposito es documentar el historial de entrenamiento, no servir como modelo final.

## Enlaces

- Hugging Face: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-150-min
- Checkpoint recomendado (200-min): https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-200-min
- Checkpoint 50-min: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-50-min
- Checkpoint 75-min: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-75-min
- Checkpoint 100-min: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-100-min
- Repositorio fuente (Rust + CUDA): https://github.com/TerminalDev-1/Cosmic
