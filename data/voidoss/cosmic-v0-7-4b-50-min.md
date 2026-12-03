# VoidOSS/Cosmic-v0.7-4B-50-min

## Resumen

Cosmic v0.7 es un modelo de lenguaje de arquitectura sparse MoE desarrollado por VoidOSS (autoría de Talmeez Ahmad) e implementado desde cero en Rust y CUDA, sin dependencia de PyTorch ni de ningún framework de deep learning convencional. El checkpoint publicado, etiquetado como "50-min", corresponde a un entrenamiento de solo 50 minutos de reloj sobre una única GPU de consumo NVIDIA GeForce RTX 4060 Ti de 8 GB, acumulando 371 pasos y aproximadamente 3,04 millones de tokens. Con 4,13 mil millones de parámetros totales y 499,41 millones activos por token, emplea 24 expertos con enrutamiento top-2.

La propuesta técnica más singular es la eliminación completa de la autoatención clásica: no existe producto Q × K^T ni caché KV. En su lugar, el modelo utiliza ScopedAttention v2, con vidas medias espaciadas logarítmicamente entre 2 y 1024 tokens y compuertas de tasa de olvido, junto con knowledge.rs v2, un bus de recuperación indexado directamente en SRAM con complejidad O(1). El modelo completo cabe en 5,23 GB activos y 5,78 GB de pico en una GPU de 8 GB.

Es relevante ahora como experimento de investigación reproducible: demuestra que es posible entrenar un MoE de 4B con pesos híbridos (tronco compartido en BF16 y expertos en INT8 con redondeo estocástico) y un optimizador propio alojado en RAM del sistema, todo en hardware de consumo. No obstante, se trata de un checkpoint preliminar con alineación prompt-respuesta todavía en consolidación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE híbrida con ScopedAttention v2 (sin Q × K^T) y knowledge.rs v2; implementación nativa Rust + CUDA |
| Parametros totales | 4.132.721.664 (4,13B) |
| Parametros activos | 499,41M por token (L=20, D=1536, F_exp=1792, 24 expertos, top-2) |
| Longitud de contexto | No disponible de forma explícita; vidas medias de atención de 2 a 1024 tokens con retención de canal lento de 455 a 2048 tokens |
| Tipos de cuantizacion | BF16 (tronco compartido), Block-64 INT8 con redondeo estocástico IEEE (expertos), checkpoint de despliegue de 4 bits propietario (.ccosmic-cb) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Propietario: .ccosmic-cb (4 bits, 3,85 GB) y .ccosmic (checkpoint completo reanudable CSM7, 8,21 GB); tokenizador BPE-6144 en .cbpe |

## Arquitectura y entrenamiento

El modelo es un transformer sparse MoE de 20 capas con dimensión oculta 1536 y dimensión de experto 1792, con 24 expertos y enrutamiento top-2. La innovación principal reside en sustituir la autoatención estándar por dos mecanismos: ScopedAttention v2, que aplica vidas medias de retención espaciadas logarítmicamente (de 2 a 1024 tokens) con compuertas de tasa de olvido que preservan canales lentos de 455 a 2048 tokens, y knowledge.rs v2, un bus de recuperación quirúrgica indexado directamente en SRAM con complejidad O(1) y frescura inversamente lineal (52 veces más recuerdo a 300 tokens que en v0.6). No hay caché KV ni producto Q × K^T en ninguna capa.

El diseño de precisión es híbrido dentro de un único modelo: el tronco compartido (aproximadamente 169M de parámetros, 0,33 GB) se mantiene en BF16 e incluye embeddings, lm_head, router, RMSNorm, ScopedAttention v2 y knowledge.rs v2; los 24 expertos especialistas (aproximadamente 3,96B, 3,81 GB) usan pesos maestros Block-64 INT8 con redondeo estocástico sin sesgo (1,03 bytes por parámetro). El Cosmic Optimizer v4 (4,09 GB, 1,06 bytes por parámetro) reside en RAM del sistema fijada con cudaMallocHost y se transmite por tensor. El entrenamiento usó el corpus sintético cosmic_omni_v4 (55,71 MB de entrenamiento con 95.205 ejemplos verificados y 29,11M tokens BPE-6144; 2,24 MB de validación no vista con 3.866 ejemplos y 1,20M tokens), compuesto por Three.js con suelo paramétrico seguro, Python y JavaScript verificados por compilación, matemáticas y lógica evaluadas exactamente, y Q&A amplio. La pérdida de validación bajó de 6,4203 a 1,8667 BPC en la etapa 1 (185 pasos) y de 1,8667 a 0,6431 BPC en la etapa 2 (371 pasos acumulados), sin picos ni reinicios. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés con fluidez, incluyendo bloques de razonamiento delimitados por etiquetas think.
- Generación de código Three.js con sintaxis limpia: THREE.InstancedMesh, THREE.Object3D, THREE.Group y exportaciones de módulos ES.
- Generación de Python y JavaScript verificados por compilación en el corpus de entrenamiento.
- Razonamiento matemático y lógico con evaluación exacta en los datos de entrenamiento.
- Trazado de código (code-tracing) y Q&A general.
- Manejo limpio de fin de turno mediante el token especial <|eot|>.
- Capacidad de reanudación de entrenamiento desde el checkpoint completo CSM7.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni multimodalidad.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación sobre alternativas a la autoatención: el modelo sirve como banco de pruebas reproducible para estudiar ScopedAttention v2 y knowledge.rs v2 frente a atención clásica, al no requerir caché KV y caber en 8 GB de VRAM.
- Experimentación educativa en entrenamiento desde cero: el código fuente completo en Rust y CUDA, junto con el checkpoint reanudable, permite reproducir el pipeline de 50 minutos en una RTX 4060 Ti y estudiar optimizadores propios en RAM del sistema.
- Generación de escenas Three.js en prototipos: el modelo produce sintaxis de Three.js y exportaciones de módulos ES, útil para generar esqueletos de escenas en herramientas de autoría web 3D.
- Estudio de cuantización híbrida: el checkpoint de 4 bits (3,85 GB, RMSE 0,00127, delta de BPC +0,0045) permite analizar el impacto de la compresión Block-64 INT8 con redondeo estocástico en modelos MoE pequeños.
- Evaluación de compresión sin pérdida frente a BF16: el formato .ccosmic-cb reduce el peso a la mitad (7,70 GB a 3,85 GB) y sirve para medir degradación en tareas de código y razonamiento.
- Docencia sobre arquitecturas MoE dispersas: con 24 expertos y top-2, el modelo ilustra enrutamiento, carga de expertos y presupuesto de memoria en hardware de consumo.
- Pruebas de despliegue en GPU de 8 GB: sirve para validar pipelines de inferencia que deban operar con pico de 5,78 GB y sin desbordamiento WDDM.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| val_BPC etapa 1 (185 pasos) | 6,4203 a 1,8667 |
| val_BPC etapa 2 (371 pasos) | 1,8667 a 0,6431 |
| val_BPC tras compresion 4 bits | 0,6476 (delta +0,0045) |
| RMSE de compresion 4 bits | 0,00127 |
| QA de causalidad estricta | past_diff = 0,00e0 (sin fuga de tokens futuros); future_diff = 6,7371 |
| VRAM activa / pico | 5,23 GB / 5,78 GB en RTX 4060 Ti de 8 GB |
| Utilizacion de GPU | 91-100 % |
| Temperatura | 57-66 °C |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 5,23 GB activos y 5,78 GB de pico con el checkpoint de 4 bits en una RTX 4060 Ti de 8 GB; el checkpoint completo CSM7 ocupa 8,21 GB en disco.
- GPU recomendadas: NVIDIA GeForce RTX 4060 Ti de 8 GB (hardware de referencia verificado); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en RTX 4060 Ti de 8 GB sin desbordamiento WDDM; no se confirma en GPUs con menos de 8 GB.
- Opciones de despliegue: el modelo usa un runtime propio en Rust con kernels CUDA nativos (src/, cuda/cosmic_gpu.cu, Cargo.toml, build.rs, build_cosmic_gpu.bat); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta utilización de GPU del 91-100 % y temperatura de 57-66 °C durante el entrenamiento.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables con otros modelos en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parametros totales | Activos por token | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Cosmic v0.7 4B 50-min | 4,13B | 499,41M (MoE top-2) | Retención hasta 2048 tokens (no confirmado como ventana) | Apache-2.0 | Propietario (.ccosmic-cb, .ccosmic) |
| Alternativas de ~4B densas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican en la información proporcionada modelos comparables de la misma categoría (MoE de ~4B con atención sin Q × K^T entrenados desde cero en Rust/CUDA).

## Limitaciones y advertencias

- Checkpoint preliminar: con solo 3,04M tokens y 371 pasos, el modelo mezcla temas entre prompts y la alineación prompt-respuesta aún se está consolidando en la etapa 3 (50 a 75 minutos) y posteriores.
- Riesgo elevado de alucinación y de respuestas desalineadas por el escaso entrenamiento y el corpus sintético de 55,71 MB.
- Solo inglés; no se documenta soporte multilingüe.
- No se documenta soporte de tool calling, agentes ni multimodalidad, lo que limita su uso en pipelines de producción.
- El runtime es propietario y específico (Rust + CUDA), sin integración con ecosistemas estándar como Hugging Face Transformers, vLLM o llama.cpp; la licencia Apache-2.0 cubre el modelo, pero el código fuente se aloja en un repositorio externo.
- La ventana de contexto efectiva no está declarada formalmente; los valores de retención (455 a 2048 tokens) describen mecanismos internos, no una longitud máxima garantizada.
- El formato de pesos .ccosmic-cb y .ccosmic requiere el runtime del autor; no es convertible directamente a safetensors o GGUF según la información disponible.
- No se han publicado evaluaciones de sesgo, toxicidad ni seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-50-min
- Código fuente: https://github.com/TerminalDev-1/Cosmic
