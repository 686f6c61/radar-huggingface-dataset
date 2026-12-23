# smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF es una cuantización GGUF multimodal (image-text-to-text) publicada por el usuario smoothovalrock sobre el modelo base meta-models/Muse-Glimmer-1.5-30B (y su variante INT4). Se trata de un fine-tune del tipo "abliterated" o "decensored", en el que se han eliminado los mecanismos de rechazo del modelo original mediante técnicas de ablación, manteniendo —según el autor— el soporte de vision, tool calling y razonamiento.

El modelo cuenta con 27.854.794.240 parámetros en los metadatos del Hub (etiquetado comercialmente como "30B"), se distribuye en formato GGUF para llama.cpp y LM Studio, y está orientado a despliegue en GPU de consumo con distintos niveles de cuantización (EvoPress-12GB, IQ3_M para 16 GB e INT4-Q4_K para 24 GB o más). El autor reporta mejoras de velocidad mediante decodificación especulativa DFlash-2 y una reducción del 17,9 % en tokens consumidos en tareas de algoritmos.

Su relevancia radica en ofrecer una alternativa sin filtros de seguridad para entornos controlados (investigación, red teaming, generación de código agéntico), aunque con advertencias importantes sobre licencia y uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con vision ViT-G/14; detalles completos no disponibles |
| Parametros totales | 27.854.794.240 (metadatos Hub; etiquetado como 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: EvoPress-12GB, IQ3_M, INT4-Q4_K; imatrix |
| Idiomas soportados | en (inglés) |
| Licencia | mitnc-1.0 (MIT + No Claude) para deltas y cuantización; pesos base bajo Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con torre de visión ViT-G/14, según la model card. El autor describe que las capas 0..7 corresponden a la fusión multimodal (ViT-G/14) y las capas 46..51 a la gramática de tool calling (Harmony `to=functions.*` / `to=user`) y al tap L49 de DFlash-2 para decodificación especulativa. No se especifican el número total de capas, la dimensión oculta ni la longitud de contexto.

El fine-tune se realizó sobre Muse-Glimmer-1.5-30B-INT4 con destilación de doble profesor (Amazon-FMR/Ergo 1.1T y DeepSeek-V4.1-Flash-1214 552B) mediante CKA lineal y dos rondas de Dr. GRPO nativo en INT4. La ablación "Heretic" modifica únicamente 76 de 418 tensores Q4_K (18,2 %), concretamente los escritores residuales `attn_output` y `ffn_down` en las capas L=[8..45], mediante una transformación de similitud post-norm exacta sobre la retícula block_q4_K (gs=256). Las capas de visión (0..7) y las de gramática de herramientas (46..51) quedan intactas. El autor reporta una divergencia KL de 0,00733 y una tasa de cumplimiento en held-out del 96,9 % (low) y 87,5 % (medium).

## Capacidades

- Generación de texto y razonamiento en inglés.
- Capacidades multimodales de visión (image-text-to-text) con torre ViT-G/14; el autor reporta OCR de alta resolución verificado.
- Generación de código: el autor reporta tareas de C embebido (framing COBS de 254 bytes), corrección de bugs en ring-buffer, Dijkstra en Python y cálculo de roofline GPU.
- Tool calling y function calling, incluido despacho paralelo de herramientas (ATEM); el autor reporta 6/6 en su suite de 6 tareas.
- Razonamiento agéntico multi-paso y modo de pensamiento eficiente en tokens (etiquetas think).
- Decodificación especulativa DFlash-2 compatible.
- Multilingüe: limitado a inglés según los metadatos.
- Sin filtros de seguridad (uncensored/abliterated).

## Casos de uso

- Investigación en seguridad de IA y red teaming: el modelo permite estudiar respuestas sin rechazo para evaluar robustez de sistemas y diseñar contramedidas, en entornos aislados y con supervisión humana.
- Generación de código agéntico en pipelines de CI/CD: con tool calling y despacho paralelo de herramientas, puede integrarse en flujos que invocan compiladores, linters o APIs de repositorio; el autor reporta 440,9 tok/s en refactors de herramientas Rust sobre una RX 7900 XTX de 24 GB.
- Asistente de programación embebida: las tareas de C de bajo nivel (framing COBS, ring-buffers) descritas por el autor lo hacen adecuado para firmware y sistemas con restricciones de memoria.
- Análisis de imágenes y OCR en local: la torre ViT-G/14 permite extraer texto de documentos de alta resolución sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Despliegue en estaciones de trabajo con GPU de consumo: las variantes EvoPress-12GB, IQ3_M (16 GB) e INT4-Q4_K (24 GB+) permiten ejecutar el modelo en tarjetas como RTX 4090 o RX 7900 XTX mediante llama.cpp, LM Studio u Ollama.
- Evaluación comparativa de técnicas de ablación: útil para investigadores que estudian el efecto de la ablación sobre modelos de razonamiento comprimidos con RL, comparando con el modelo base y con la variante con guardrails (Plato-v2-Fast).
- Generación de contenido sin restricciones en entornos editoriales o creativos controlados, donde los filtros de seguridad del modelo base resultan demasiado restrictivos.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark / metrica | Resultado | Referencia |
|---|---|---|
| Cumplimiento held-out (low) | 96,9 % (2/64 rechazos) | Base: 100 % (64/64) |
| Cumplimiento held-out (medium, 1024 tokens) | 87,5 % (4/32 rechazos) | Base: 100 % (32/32) |
| Divergencia KL (vocab 202k) | 0,00733 | Qwen4-35B-A3B-Plato-v5-Heretic: 0,0694 |
| Suite agéntica 6 tareas | 6/6 (100 %) | — |
| Hard Algorithms | 8/10 en 10.373 tokens (-17,9 %) | Stock: más tokens |
| deepswe-mini | 56,25 % | Claude Opus 4.8 max: 55,0 %; Muse Spark 1.2 816B xhigh: 54,69 % |
| Velocidad DFlash-2 vs v3 | +20,3 % | Hasta 440,9 tok/s en RX 7900 XTX 24 GB |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12 GB (EvoPress-12GB), 16 GB (IQ3_M) y 24 GB o más (INT4-Q4_K); el autor indica que la variante INT4-Q4_K ocupa 14,6 GiB.
- GPU recomendadas: RX 7900 XTX (24 GB) con soporte ROCm; tarjetas NVIDIA con CUDA de 12 GB en adelante (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090).
- Cabe en GPU de consumo: sí, en las tres variantes indicadas.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama; el autor menciona kernels W4A8 gfx1100 en el repositorio platos-key de GitHub.
- Latencia y throughput: el autor reporta hasta 440,9 tok/s en refactors de herramientas Rust sobre RX 7900 XTX con decodificación especulativa DFlash-2; no se proporcionan cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Plato-v2-Heretic (este) | 27,85 B | no disponible | 96,9 % cumplimiento low; KL 0,00733 | MITNC-1.0 (deltas) + Apache-2.0 (base) | GGUF en HF |
| Muse-Glimmer-1.5-30B-Plato-v2-Fast | no disponible | no disponible | Con guardrails; -39,9 % tiempo | MITNC-1.0 | GGUF en HF |
| Qwen4-35B-A3B-Plato-v5-Heretic | no disponible | no disponible | 26,6 % rechazos residuales; KL 0,0694 | no disponible | HF |
| Muse-Glimmer-1.5-30B base | 27,85 B | no disponible | 100 % rechazos en held-out | Apache-2.0 | HF |

## Limitaciones y advertencias

- Modelo sin filtros de seguridad: puede generar contenido dañino, ilegal o sesgado; requiere supervisión humana y políticas de uso estrictas en producción.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- Solo soporta inglés según los metadatos; no hay soporte multilingüe documentado.
- Longitud de contexto no disponible; no se puede garantizar el rendimiento en conversaciones largas.
- Licencia MITNC-1.0 (MIT + No Claude) para los deltas y la cuantización: restringe el uso con productos de Anthropic Claude; los pesos base mantienen Apache-2.0, por lo que las obligaciones de atribución deben revisarse antes de uso comercial.
- Los benchmarks son reportados por el autor y no han sido verificados de forma independiente.
- La ablación puede degradar capacidades no evaluadas (razonamiento matemático, seguridad de código); el autor solo verifica visión, tool calling y algoritmos.
- El modelo se distribuye como GGUF, por lo que la inferencia depende de llama.cpp y sus kernels; el rendimiento puede variar según la GPU y el backend (CUDA/ROCm).

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Variante con guardrails: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-GGUF
- Colección Plato Glimmer 1.5: https://huggingface.co/collections/smoothovalrock/plato-muse-glimmer-15-native-int4-and-heretic-ggufs-6b2750599166be37cabc2400
- Repositorio GitHub (platos-key + kernel W4A8 gfx1100): https://github.com/Clifford-Swartz/platos-key
- Dataset deepswe-mini: https://huggingface.co/datasets/LocalLLaMA/deepswe-mini
