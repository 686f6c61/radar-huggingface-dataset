# zenlm/zen6-flash

## Resumen

Zen 6 Flash (27B + DFlash2) es un modelo de lenguaje multimodal y orientado a agentes, publicado por Hanzo AI y Zen LM en colaboración con Zoo Labs Foundation bajo licencia Apache 2.0. Su rasgo diferencial es que se distribuye como pesos ternarios de 1,58 bits (valores {-d, 0, +d}) en formato GGUF, lo que permite ejecutar un modelo de 27.000 millones de parámetros en aproximadamente 5,95-7,63 GB de disco y RAM, con decodificación nativa CUDA, Metal, ROCm, Vulkan y CPU.

El modelo emplea un backbone híbrido con bloques intercalados de atención lineal Gated-DeltaNet (GDN) y atención completa con Grouped-Query Attention, junto con un proyector de visión multimodelo (`mmproj`) y decodificación especulativa mediante un borrador de difusión por bloques (DFlash2) que, según el autor, duplica la velocidad de decodificación. Está post-entrenado directamente en el espacio de pesos ternarios mediante QAT (Quantization-Aware Training) con Straight-Through Estimator y optimizadores Muon + AdamW.

Su relevancia actual radica en dos factores: la combinación de un tamaño efectivo de 27B con un huella de memoria de ~6-7 GB (apta para GPU de consumo y CI en CPU) y su enfoque explícito en tool calling MCP (fs, exec, code, git, test, hanzo) con recuperación de errores y abstención calibrada. El modelo se encuentra en estado de pre-release staging, pendiente de certificación completa `hanzo-gate` 12/12.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida transformer: bloques Gated-DeltaNet (GDN, atención lineal) intercalados con bloques de atención completa GQA; MLP SwiGLU; proyector de visión multimodelo (`mmproj`) |
| Parámetros totales | 27B según la model card (metadatos del Hub: 1.924.404.480 pesos en el artefacto principal; el tamaño exacto por artefacto no está desglosado) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Ternaria nativa: PQ2_0 (2,125 bpw), PTQ1_0 (1,750 bpw), Q2_0 (2,250 bpw, grupo 64); también Q8_0, Q4_0, BF16 y MLX 4-bit / 2-bit (expansión ternaria) según la model card |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 (`LICENSE` y `NOTICE` incluidos) |
| Formato de pesos | GGUF (PQ2_0, PTQ1_0, Q2_0, Q8_0, BF16); MLX 4-bit y 2-bit; BF16 masters |

Artefactos publicados en el repositorio (41,2 GB totales):

| Archivo | Formato | Tamaño | Descripción |
|---|---|---|---|
| `zen6-27b-PQ2_0.gguf` | PQ2_0 (2,13 bpw) | 7,21 GB | Modelo 27B ternario principal, decodificación más rápida en GPU/CPU |
| `zen6-27b-PTQ1_0.gguf` | PTQ1_0 (1,75 bpw) | 5,95 GB | Paquete ternario compacto |
| `zen6-27b-Q2_0.gguf` | Q2_0 (2,25 bpw) | 7,63 GB | Banda de compatibilidad grupo 64 |
| `zen6-27b-DFlash2-Q8_0.gguf` | Q8_0 | 2,06 GB | Borrador especulativo DFlash2 (difusión por bloques, ~2x decodificación) |
| `zen6-27b-mmproj-Q8_0.gguf` | Q8_0 | 629 MB | Proyector de visión |
| `zen6-27b-mmproj-BF16.gguf` | BF16 | 931 MB | Proyector de visión en precisión completa |

## Arquitectura y entrenamiento

El backbone alterna tres bloques de atención lineal Gated-DeltaNet por cada bloque de atención completa con Grouped-Query Attention, con MLPs SwiGLU. La innovación central es el uso de una base ortonormal de Sylvester-Walsh-Hadamard para rotar pesos lineales y embeddings de tokens ($H_B[r,c] = (-1)^{\text{popcount}(r \& c)}/\sqrt{B}$, con vectores de signo $\pm 1$ por canal almacenados en los metadatos `prism.hadamard.*` del GGUF). Esta rotación elimina los valores atípicos en las activaciones, permitiendo que los pesos ternarios de grupo 128 mantengan una precisión equivalente a la densa.

El post-entrenamiento se realizó directamente en el espacio de pesos ternarios mediante QAT con Straight-Through Estimator y optimización híbrida Muon + AdamW. Los runs principales de alineación se hicieron sobre maestros BF16 canónicos (`zen6-*-aligned-bf16`), con exportaciones posteriores a Q8_0, Q4_0, MLX 4-bit y, finalmente, recuperación QAT con maestro BF16 para los formatos ternarios extremos PTQ1_0 y PQ2_0. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se usaron técnicas concretas de RLHF o DPO.

Formatos binarios de peso: PQ2_0 (tipo GGML 142, 34 B / 128 pesos = 2,125 bpw), PTQ1_0 (tipo 143, 28 B / 128 = 1,750 bpw, empaquetado base-3 de 5 trits/byte) y Q2_0 (tipo 42, 18 B / 64 = 2,250 bpw). Los runtimes soportados son `hanzo-engine` (CUDA, Metal, ROCm, Vulkan, CPU) con MTP, DFlash2, `SA_SPEC` (autómata de sufijos para lookup) y `GuardedDraft`; llama.cpp (Q2_0 en upstream b11556+) y `mlx-lm` en Apple Silicon.

## Capacidades

- Generación de texto conversacional multilingüe (lista de idiomas no declarada).
- Razonamiento multi-paso y ejecución de agentes con llamadas encadenadas a herramientas.
- Tool calling con ejecución `<tool_call>`, síntesis de `<tool_response>`, recuperación de errores y abstención calibrada de herramientas.
- Integración MCP (Model Context Protocol) con herramientas `fs`, `exec`, `code`, `git`, `test`, `hanzo` y de dirección de motores de juego.
- Multimodal imagen-texto-a-texto mediante proyector de visión (`mmproj` en Q8_0 y BF16).
- Personas de desarrollador personalizables (por ejemplo, NPCs de Godot, extractores JSON) sin sobrecarga de system prompt.
- Decodificación especulativa con DFlash2 (borrador de difusión por bloques, ~2x decodificación).
- Compatible con la API `/v1/chat/completions` de OpenAI mediante `hanzo engine serve`.
- Ejecución en CI/CD sin coste por token usando la variante `zen6-nano-2b-PTQ1_0.gguf` (~429 MB) en runners de CPU.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con salida estructurada y abstención calibrada ante consultas fuera de dominio, cualidad relevante en soporte donde las respuestas inventadas son costosas. La ventana de contexto exacta no está publicada, pero el diseño de atención lineal GDN está orientado a secuencias largas.
- Agentes de ingeniería de software: las herramientas `fs`, `exec`, `git` y `test` permiten ciclos de lectura de repositorio, ejecución de tests y recuperación de errores dentro de un mismo bucle de agente. La compatibilidad MCP facilita integrarlo con clientes que ya hablan ese protocolo.
- Generación de código en producción: con la API compatible con OpenAI y soporte de tool calling, puede insertarse en pipelines de CI/CD, revisión de PRs y extracción estructurada con el formato `qwen` o JSON personalizado.
- CI/CD sin coste por token: la variante nano de 2B en PTQ1_0 (~429 MB) sirve en runners de CPU con `llama-server -ngl 0` para pruebas de integración end-to-end de LLM y tool calling sin claves de API.
- NPCs y diálogo en motores de juego: la integración con director de motores de juego y las personas personalizables (Godot, por ejemplo) permiten generar respuestas de personajes con un formato y tono consistentes y footprint reducido.
- Análisis de imágenes en local: el proyector de visión Q8_0 (629 MB) o BF16 (931 MB) permite añadir comprensión de imagen a flujos locales de inspección de pantallas, documentación o QA visual.
- Asistentes de escritorio o desarrollo en Apple Silicon: los empaquetados MLX 4-bit y 2-bit (expansión ternaria) se ejecutan con `mlx-lm` en Mac sin GPU dedicada.
- Despliegue edge con memoria limitada: el paquete PTQ1_0 de 5,95 GB permite servir un 27B ternario en servidores con RAM/VRAM reducidas frente a un BF16 equivalente (~54 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los `eval_receipts/*.json` y `SHA256SUMS` se publicarán al completarse la certificación `hanzo-gate` 12/12, que actualmente está pendiente.

## Requisitos de hardware

- VRAM estimada por formato para el modelo de 27B (pesos, sin contar caché KV ni overhead del runtime):
  - PTQ1_0: 5,95 GB
  - PQ2_0: 7,21 GB
  - Q2_0: 7,63 GB
  - Con DFlash2 (Q8_0, 2,06 GB) y proyector de visión Q8_0 (629 MB) o BF16 (931 MB), añadir entre 2,7 y 3,0 GB adicionales si se usan ambas capacidades.
- GPU recomendadas: la model card cita soporte para CUDA, Metal, ROCm, Vulkan y CPU. No se publican recomendaciones explícitas de modelo de GPU.
- GPU de consumo: el paquete PQ2_0 (~7,2 GB) cabe en GPUs de consumo con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090) usando la ruta CUDA de `hanzo-engine` o `llama.cpp`. Con caché KV adicional, 8 GB puede ser insuficiente para contextos largos; 12 GB o más es la recomendación práctica.
- Despliegue: `hanzo-engine serve` (con MTP, DFlash2, `SA_SPEC` y `GuardedDraft`), `llama.cpp` (Q2_0 en b11556+), `mlx-lm` en Apple Silicon, y servidor local con API OpenAI-compatible en `http://127.0.0.1:36900/v1`.
- Latencia y throughput: la model card afirma que DFlash2 ofrece aproximadamente 2x de velocidad de decodificación respecto a la generación sin borrador, pero no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos comparativos verificados en la información proporcionada. Como referencia estructural, el modelo se posiciona frente a otros 27B en cuantización ternaria o ultra-baja (BitNet b1.58 y derivados GGUF de 2 bits tipo Q2_K / IQ2) y frente a modelos de 7-9B en cuantización estándar que ocupan una huella de memoria similar. Sin resultados de benchmarks publicados, la comparación de rendimiento no puede establecerse con rigor.

| Modelo | Parámetros | Contexto | Licencia | Huella mínima aprox. | Estado |
|---|---|---|---|---|---|
| Zen 6 Flash | 27B ternario | No disponible | Apache 2.0 | 5,95 GB (PTQ1_0) | Pre-release staging |
| Alternativas 27B Q2_K / IQ2 | 27B | No disponible en este análisis | Variable | ~9-10 GB | Depende del autor |
| Modelos 7-9B Q4_K_M | 7-9B | Variable | Variable | ~4,5-5,5 GB | Ampliamente disponibles |

## Limitaciones y advertencias

- Estado de pre-release: la model card indica explícitamente "Pre-release staging — pending full 12/12 `hanzo-gate` certification". Los resultados de evaluación (`eval_receipts/*.json`) y las sumas SHA256 se publicarán al certificarse. No usar en producción sin validación propia.
- No hay benchmarks publicados, por lo que no se puede contrastar la calidad frente a modelos de tamaño y cuantización comparables.
- La cuantización ternaria de 1,58 bits invita a una pérdida de precisión que la rotación Hadamard amortigua, pero la evidencia empírica no está publicada. Conviene evaluar tareas sensibles (matemáticas, código complejo, extracción de alta fidelidad) con un conjunto propio.
- Lista de idiomas no declarada. El soporte multilingüe no está verificado y debe probarse antes de asumir calidad en idiomas distintos del inglés.
- Longitud de contexto no declarada. El diseño GDN sugiere atención a secuencias largas, pero el valor exacto y el comportamiento de degradación no están documentados.
- Riesgo de alucinación y sesgos no caracterizados: la model card no incluye secciones de sesgo ni evaluaciones de seguridad.
- Compatibilidad de runtimes supeditada a versiones concretas: Q2_0 requiere llama.cpp b11556+; PQ2_0 y PTQ1_0 dependen de `hanzo-engine`. Otros motores (vLLM, TGI) no están listados como soportados.
- Algunos artefactos referenciados (`zen6-nano-2b-PTQ1_0.gguf` y maestros BF16) no aparecen en la tabla de artefactos de este repositorio; su disponibilidad en `zenlm/zen6-nano` u otro repo debe verificarse.
- Licencia Apache 2.0 permite uso comercial, con las atribuciones upstream preservadas en `NOTICE`.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen6-flash
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.org
- Zoo Labs Foundation: https://zoo.ngo
- hanzo-engine (runtime): https://github.com/hanzoai/engine
- CEO Antje Worring: https://www.linkedin.com/in/antje-worring/
- Founding CTO Zach Kelling: https://www.linkedin.com/in/zeekay/
- Repositorio nano referenciado en la model card: `zenlm/zen6-nano` (archivo `zen6-nano-2b-PTQ1_0.gguf`)
