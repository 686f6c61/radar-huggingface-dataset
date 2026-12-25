# Wan0play/Qwen-4-Helix-35B

## Resumen

Qwen-4-Helix-35B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) publicado por el usuario Wan0play en Hugging Face, derivado de la familia Qwen 4 y presentado bajo la denominación interna Helix-Chimera-32B-A3B. El modelo combina una arquitectura MoE de aproximadamente 32,4B parámetros totales con unos 3B parámetros activos por token, y se distribuye junto a Argus, un entorno de escritorio nativo en Rust que actúa como estación de trabajo de IA local con control de visión por computador, edición de vídeo y asistencia de código.

La propuesta resulta relevante porque apunta a un despliegue completamente local sobre hardware de consumo profesional (Intel Arc Pro B60 de 24 GiB), con una ventana de contexto elástica declarada de hasta 2.000.000 de tokens, decodificación especulativa, tablas de memoria offloaded en NVMe y soporte de computer-use y agentes de escritorio. El repositorio ocupa 96,4 GB e incluye pesos en safetensors y GGUF, con licencia Apache 2.0.

Conviene señalar que la model card mezcla especificaciones del modelo con las de la aplicación Argus y contiene afirmaciones de rendimiento muy específicas (velocidades de decodificación, porcentajes de acierto en suites propias) que no están respaldadas por benchmarks públicos independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con enrutamiento por expertos y capas críticas preservadas a 256/256 expertos |
| Parametros totales | 20.989.018.112 según metadatos del Hub; la model card declara 32,42B de núcleo más una tabla de memoria Q8_0 de 20,48B (52,90B totales) |
| Parametros activos | Aproximadamente 3B (denominación A3B) |
| Longitud de contexto | Hasta 2.000.000 de tokens (ventana elástica declarada); 128K en Tier-0 residente en VRAM |
| Tipos de cuantizacion | GGUF (Q8_0, Q5_0 mencionados), safetensors; esquema propietario CSQ556 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts derivada de Qwen 4, con 192 expertos por capa en su versión previa (Helix-Chimera-29B-A3B) y un núcleo de 32,42B parámetros con unos 3B activos. La model card describe un proceso de poda guiado por sensibilidad: de 10.240 expertos enrutados se retienen 9.408, mientras que 14 capas críticas identificadas mediante análisis hessiano conservan la totalidad de sus 256 expertos. El enrutamiento se construyó a partir de un mapa de 116.739 tokens.

Se mencionan además técnicas de inferencia como decodificación especulativa (RadixArk DFlash2), kernels SYCL para Intel Arc Battlemage, máscaras KV de alta precisión en cuatro capas de atención (L3, L7, L23, L39) y vectores de steering para controlar la verbosidad. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con modo de razonamiento y sensibilidad optimizada para código y prosa.
- Soporte de tool calling y function calling, con reutilización de caché KV para herramientas (97-99% de reutilización declarada).
- Razonamiento multi-paso y comportamiento de agente, orientado a computer-use y automatización de escritorio.
- Control de visión por computador y grounding visual mediante una cascada de tres niveles (parches en caché, OCR local y modelos auxiliares GroundGUI-8B / Qwen4-VL).
- Edición de vídeo y audio integrada en la aplicación Argus (perfiles Log, gradación ACES 2.0, medición LUFS BS.1770).
- Asistencia de código con auto-corrección y edición exacta.
- Capacidad de contexto largo (hasta 2M de tokens declarados) con concurrencia de hasta 4 peticiones.
- Capacidad de rebobinado de razonamiento ("dead-end thought rewinding") declarada en el entorno Argus.

## Casos de uso

- Asistencia de programación en local: el modelo puede integrarse en un editor o pipeline de CI/CD para generar y revisar código, aprovechando el soporte de tool calling y la reutilización de caché KV para herramientas.
- Agente de escritorio con control visual: mediante las herramientas screen_control, screen_action y screen_annotate descritas en Argus, el modelo puede operar aplicaciones no protegidas y ejecutar tareas multi-paso con confirmación en línea.
- Atención al cliente con contexto largo: la ventana elástica de hasta 2M de tokens permite mantener historiales extensos de conversación multi-turno sin truncar.
- Automatización de tareas administrativas: extracción y edición exacta de documentos con verificación anti-alucinación, útil en flujos donde se requiere precisión en la edición.
- Producción de vídeo y audio: la integración con Argus Cinema permite edición con gradación de color, medición de sonoridad y exportación en formatos profesionales.
- Análisis de documentos extensos: el contexto de 128K residente en VRAM y el resto en DDR4/NVMe permite resumir o consultar corpus largos en una máquina local.
- Prototipado de investigación en IA local: sirve como banco de pruebas para técnicas de decodificación especulativa, cuantización y offloading de expertos en hardware Intel Arc.

## Benchmarks y rendimiento

Los datos disponibles provienen exclusivamente de suites internas del autor, no de benchmarks públicos estándar. Se presentan a continuación tal como aparecen en la model card, sin verificación independiente.

| Suite | Resultado declarado | Notas |
|---|---|---|
| Hard Fluid-IQ (v3_24hard) | 23/24 (95,83%) | 4/4 ARC Spatial, 4/4 Hard Coding, 4/4 Unseen, 4/4 Math, 4/4 Interactive, 3/4 Deep Memory |
| Standard Workstation (v2_44tasks) | 41/44 (93,18%) | Verificadores deterministas, 0 truncamientos |
| Anti-Hallucination & Exact-Edit (14 tareas) | 13/14 (92,9%) | 6/6 Hallucination, 3/3 Coding, 2/2 Loop |
| Velocidad de decodificación (código / prosa / prosa 28K) | 105-118 / 67-70 / 77,6 tok/s | Sobre Intel Arc Pro B60 24 GiB |
| Prefill y reutilización KV de herramientas | 1.612-1.647 tok/s · 97-99% reutilización | Con tabla PLE Q8_0 en NVMe |
| Huella VRAM en B60 (total con KV) | 22,12-22,58 GiB | Bajo el límite de 22,92 GiB, sin spill |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 22,12-22,58 GiB en el escenario declarado por el autor (Q8_0 con KV de 128K en Tier-0), con el resto de la tabla de memoria offloaded en NVMe (0 MiB de VRAM adicional).
- GPU recomendada por el autor: Intel Arc Pro B60 de 24 GiB, con kernels SYCL/Battlemage.
- No se documenta compatibilidad con GPU NVIDIA (A100, H100) ni con tarjetas de consumo como RTX 4090; la información disponible no permite confirmar si el modelo funciona en ellas.
- Opciones de despliegue: el autor distribuye un motor propio (helix-engine.exe) y la aplicación Argus.exe; se mencionan formatos GGUF, lo que sugiere compatibilidad potencial con llama.cpp, pero no se detalla en la información disponible.
- Latencia y throughput: 105-118 tok/s en código, 67-70 tok/s en prosa, 1.612-1.647 tok/s de prefill, y un arranque de 14-23 s desde NVMe, según mediciones del autor.
- Concurrencia: hasta 4 peticiones simultáneas (-np 4).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-4-Helix-35B (este) | ~32,4B totales / ~3B activos | Hasta 2M (declarado) | Apache 2.0 | Hugging Face (Wan0play) |
| Helix-Chimera-29B-A3B (versión previa) | 29B totales / ~3B activos | 2M | Apache 2.0 | Hugging Face (Wan0play) |
| Modelos MoE de la familia Qwen 4 | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificables de otros modelos comparables de la misma categoría en la información proporcionada; las comparaciones con la versión previa 29B-A3B provienen de la propia model card.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; el entrenamiento solo en inglés limita su uso en otros idiomas.
- Riesgo de alucinación: el autor declara verificadores anti-alucinación en sus suites internas, pero no hay evaluación independiente que lo confirme.
- Limitaciones de contexto e idioma: el modelo solo soporta inglés; la ventana de 2M de tokens depende de un esquema de offloading en DDR4 y NVMe cuya latencia real no está verificada fuera del entorno del autor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el ecosistema Argus y los binarios propietarios asociados pueden tener condiciones distintas no detalladas.
- Caveats para producción: las cifras de rendimiento y precisión provienen de benchmarks propios del autor y no han sido replicadas de forma independiente; la dependencia de hardware Intel Arc y de kernels SYCL limita la portabilidad; el repositorio mezcla el modelo con una aplicación de escritorio, lo que complica la separación de componentes; el tamaño del repo (96,4 GB) y la necesidad de almacenamiento NVMe para la tabla de memoria añaden requisitos operativos.
- La discrepancia entre los parámetros del Hub (20,99B) y los declarados en la model card (32,42B de núcleo, 52,90B totales) debe tenerse en cuenta al planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Wan0play/Qwen-4-Helix-35B
- Notas de versión: ./RELEASE_NOTES.md (relativo al repositorio)
- Guía visual PDF: ./docs/Qwen_4_Helix_35B_Visual_Guide.pdf
- Referencia técnica de Argus: ./argus/ARGUS_TECHNICAL_REFERENCE.md
- Suite de benchmarks: ./benchmarks/Benchmarks.md
- Canal de YouTube del autor: https://www.youtube.com/@UnbiasedByDefault
