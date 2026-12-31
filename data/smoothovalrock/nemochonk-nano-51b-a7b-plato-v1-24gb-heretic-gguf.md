# smoothovalrock/NemoChonk-Nano-51B-A7B-Plato-v1-24GB-Heretic-GGUF

## Resumen

NemoChonk-Nano-51B-A7B-Plato-v1-24GB-Heretic-GGUF es una edición GGUF "carved" del modelo MoE mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario smoothovalrock. Se trata de un recorte del checkpoint original de 95B parámetros totales (512 expertos enrutados por bloque MoE) a 51B totales con 7B parámetros activos por token, reteniendo 256 de los 512 expertos en cada uno de los 28 bloques MoE mediante un proceso de selección por masa de probabilidad del router y una corrección de salida por mínimos cuadrados (Cholesky ridge) que pliega la contribución esperada de los expertos descartados en las matrices `ffn_latent_up` y `ffn_down_shexp`.

El objetivo es conseguir una inferencia 100 % residente en VRAM de una GPU de 24 GB (RTX 3090, RTX 4090, RX 7900 XTX o Apple Silicon de 24 GB+), incluyendo el modelo principal (16,65 GiB), una cabeza de decodificación especulativa MTP recortada (2,49 GiB), el proyector de visión `mmproj` (1,80 GiB) y una caché KV de 16K, con un total de 20,50 GiB cargados. El modelo es multimodal (pipeline `image-text-to-text`), está orientado a código y matemáticas, e incluye una LoRA reversible "Heretic" que permite restaurar el comportamiento de rechazo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 28 bloques MoE (base Mistral), cabeza MTP de decodificación especulativa y proyector de visión |
| Parametros totales | 51B (recorte del padre de 95B; 256 de 512 expertos por bloque) |
| Parametros activos | 7B por token |
| Longitud de contexto | No disponible (la verificación empírica usa caché KV de 16K) |
| Tipos de cuantizacion | GSQ-RCO-IQ2_XS (modelo principal), Q8_0 (tronco y `mmproj`), MXFP4 (cabeza MTP), F32 (LoRA) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE post-entrenado del linaje Mistral NemoChonk, con 95B parámetros totales y 7B activos, del que se hereda el tronco completo: subspace de rechazo de 3 puertas en base limpia pre-RL, ajuste con doble profesor (PCA-256 de 1,1T y PCA-512 de 552B) mediante CKA lineal y cross-entropy ponderada por salida, RL verificable on-policy con Dr. GRPO (`FastThink`) y una proyección de rechazo de rango 2 no conmutativa. Las 84 matrices compartidas y de cuello de botella latente (`ffn_up_shexp`, `ffn_down_shexp`, `ffn_latent_up`) se almacenan en Q8_0 (8,5 bpw) para evitar pérdidas de cuantización.

El proceso de recorte ("Plato's Key v1") perfiló la masa de probabilidad `NORMALIZED_SIGMOID` (top-10) del router sobre 1.536 estados ocultos en 16 dominios de código, sistemas y derivaciones matemáticas, reteniendo los 256 expertos principales por bloque (91,34 % de masa de probabilidad media, 93,2–94,3 % en bloques medios y profundos) mediante corte de slabs de bytes sin recuantización. Después se resolvió un sistema Cholesky regularizado FP64 de 4.864 × 4.864 por capa MoE para plegar la expectativa residual de los expertos descartados en las matrices Q8_0. La cabeza MTP (`blk.40`) se recortó de forma análoga a 256 expertos. Se incluye además una LoRA de rango 2 (`F32`) que actúa como adaptador reversible de rechazo: con `--lora-scaled ... -1.0` se restaura el comportamiento de rechazo original.

## Capacidades

- Generación de texto multimodal: pipeline `image-text-to-text` con proyector de visión Q8_0 incluido.
- Razonamiento y matemáticas: el tronco post-entrenado incluye etapas de RL verificable y entrenamiento con profesores especializados en derivaciones matemáticas.
- Generación de código: el perfilado de expertos se hizo sobre dominios de código y sistemas; el autor reporta un 100 % de aprobación en una batería de 10 algoritmos con tests unitarios.
- Decodificación especulativa: cabeza MTP co-recortada con 41–57 % de tasa de aceptación de borradores.
- Modo de razonamiento: la model card menciona etiquetas think y un modo `FastThink` de eficiencia en longitud.
- Multilingüismo: no disponible (los idiomas no están declarados en la ficha).
- Tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Comportamiento sin censura ("uncensored") con LoRA reversible para restaurar el rechazo.

## Casos de uso

- Inferencia local en GPU de 24 GB: el modelo cabe íntegro en VRAM (20,50 GiB con MTP, visión y KV de 16K) en RTX 3090, RTX 4090, RX 7900 XTX o Apple Silicon de 24 GB+, permitiendo ejecutar un MoE de 51B sin descarga a CPU.
- Asistencia de programación en estación de trabajo: con 7B parámetros activos y soporte de código, es adecuado para autocompletado y generación de funciones en IDE local, con la cabeza MTP acelerando la decodificación.
- Resolución de problemas matemáticos con razonamiento extendido: el tronco incluye RL verificable y modo think, útil para derivaciones paso a paso en entornos sin conexión.
- Análisis de imágenes y documentos técnicos: el proyector `mmproj` Q8_0 permite entrada imagen-texto, por ejemplo para describir diagramas o extraer información de capturas.
- Experimentación con modelos sin censura: la LoRA Heretic reversible permite comparar el comportamiento con y sin rechazo en el mismo checkpoint, útil para investigación sobre alineación y seguridad.
- Despliegue con decodificación especulativa: la cabeza MTP incluida permite medir el impacto de la decodificación especulativa en llama.cpp sobre hardware consumer.
- Evaluación de técnicas de recorte de MoE: el repositorio documenta el pipeline de selección de expertos y corrección Cholesky, sirviendo como referencia reproducible para investigar compresión de MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos empíricos reportados por el autor, medidos en AMD Radeon RX 7900 XTX 24 GB con ROCm 7.14 (`-ngl 999 -ngld 999`), son:

| Metrica | Valor |
|---|---|
| VRAM cargada (modelo + MTP + mmproj + KV 16K) | 20,50 GiB |
| VRAM total con escritorio Wayland activo | 22,00 / 23,98 GiB |
| Masa de probabilidad del router retenida | 91,34 % media (93,2–94,3 % en bloques medios/profundos) |
| Aceptación de borradores MTP | 41–57 % |
| Prueba de 10 algoritmos con tests unitarios | 100 % de aprobación |
| Throughput de decodificación | No disponible (la tabla aparece truncada en la información proporcionada) |

## Requisitos de hardware

- VRAM estimada: 16,65 GiB para el modelo principal; 20,50 GiB en total con cabeza MTP (2,49 GiB), `mmproj` (1,80 GiB) y caché KV de 16K; aproximadamente 18,7 GiB en modo solo texto sin `mmproj`.
- GPU recomendadas: cualquier GPU de 24 GB o más (NVIDIA RTX 3090, RTX 4090, AMD Radeon RX 7900 XTX) o Apple Silicon con 24 GB+ de memoria unificada. Para el checkpoint padre completo de 95B se recomienda 36–80 GB+ o inferencia híbrida con `--n-cpu-moe 20`.
- Cabe en GPU consumer: sí, en modelos de 24 GB; el autor deja ~3,5 GiB de margen para el compositor del sistema operativo.
- Opciones de despliegue: llama.cpp (formato GGUF nativo, con soporte de `--mmproj`, `--lora-scaled` y `-ngld` para la cabeza MTP). Otras herramientas no están mencionadas en la información disponible.
- Latencia y throughput: no disponible (el dato de throughput de la tabla de verificación está truncado en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-51B-A7B-Plato-v1-24GB-Heretic-GGUF | 51B totales / 7B activos (256 expertos) | No disponible (KV de 16K en pruebas) | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| NemoChonk-Nano-95B-A7B-Plato-v1-Heretic-GGUF (padre) | 95B totales / 7B activos (512 expertos) | No disponible | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face; requiere 36–80 GB+ |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | No disponible | No disponible en la información proporcionada | Checkpoint base en Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El recorte descarta el 50 % de los expertos por bloque; aunque se retiene el 91,34 % de la masa de probabilidad del router, puede degradar el rendimiento en dominios no representados en el perfilado (código, sistemas y matemáticas).
- La cuantización IQ2_XS del modelo principal es agresiva; el autor la compensa con Q8_0 en el tronco, pero la fidelidad respecto al padre no está verificada con benchmarks públicos.
- Riesgo de alucinación: no hay evaluación publicada de factualidad ni de tasas de alucinación.
- Idiomas soportados no declarados; no se garantiza un rendimiento multilingüe uniforme.
- Licencia `mistral-5-ecosystem-open-weight-license`: es necesario revisar `LICENSE.md` antes de uso comercial; las condiciones concretas no están detalladas en la información proporcionada.
- La variante "Heretic" está diseñada para eliminar el rechazo; el uso en producción conlleva riesgos de contenido inapropiado y responsabilidad del operador.
- El recuento de parámetros de la ficha de Hugging Face está marcado como no verificado; los tamaños de VRAM citados provienen de la model card del autor.
- El rendimiento medido corresponde a una única plataforma (RX 7900 XTX con ROCm); no hay datos para CUDA ni Apple Silicon.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/NemoChonk-Nano-51B-A7B-Plato-v1-24GB-Heretic-GGUF
- Repositorio padre (95B, 512 expertos): https://huggingface.co/smoothovalrock/NemoChonk-Nano-95B-A7B-Plato-v1-Heretic-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Otros releases de la familia Plato citados en la model card:
  - https://huggingface.co/smoothovalrock/Gemma-4-13B-A4B-Plato-v2-8GB-UD-IQ2_XXS-GGUF
  - https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-Ora-GGUF
  - https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5.5-16GB-UD3.5-IQ2_XXS-GGUF
  - https://huggingface.co/smoothovalrock/Gemma-4-13B-A4B-Plato-v1-Heretic-Uncensored-GGUF
  - https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF
  - https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF
  - https://huggingface.co/smoothovalrock/Gemma-4-26B-A4B-Plato-v1-Heretic-Uncensored-GGUF
