# sync-strata/Balt-v2-shared

## Resumen

Balt-v2-shared es un repositorio de pesos compartidos para la familia de modelos Balt v2, una cuantización y redistribución del modelo mixto MoE Mistral-5-Nano (NemoChonk-Nano-95B-A7B-Preview) realizada por el usuario sync-strata bajo el formato propietario FITQ v2.0.0. No contiene un modelo autónomo, sino el tronco común (trunk) y los artefactos de runtime que comparten todas las variantes de la familia (S, M, L y XL): un GGUF de 4,07 GiB, un borrador especulativo DMTP-5, un drafter Linear-DFlash2, la capa MTP, el codificador visual Pixtral opcional y el tokenizador Tekken.

El paquete está diseñado para ejecutarse sobre Sync-Strata v0.3.0 o superior, un fork del motor Strata. Incluye decodificación especulativa en dos niveles (DMTP-5 y DFlash2), una capa MTP (multi-token prediction) y perfiles de expertos precalculados para optimizar el enrutamiento en la inferencia MoE. La relevancia inmediata es reducida: el repositorio tiene 0 descargas y 0 likes en el momento de su publicación, está licenciado bajo la licencia propietaria Mistral 5 Ecosystem Open-Weight y depende de un motor de inferencia no estándar, por lo que su adopción fuera de ese ecosistema es muy limitada.

El modelo base tiene 95B parámetros totales y 7B activos según su denominación; el repo compartido ocupa 9,18 GB. Su interés técnico reside en la integración de compresión FITQ v2 combinada con decodificación especulativa y predicción multi-token en un único paquete reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Mistral-5-Nano / NemoChonk-Nano-95B-A7B-Preview) con capa MTP y decodificación especulativa (DMTP-5, Linear-DFlash2) |
| Parametros totales | 95B (modelo base); pesos compartidos del paquete: 9,18 GB (~4,07 GiB de trunk) |
| Parametros activos | 7B (según denominación del modelo base A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ v2.0.0 (GDP4 + FQ6 output head, out6); drafter DFlash2 Q4/Q8; mmproj Q8_0; vocabulario draft en formato binario propio |
| Idiomas soportados | no disponibles (incluye vocabulario draft optimizado para japonés, 65.024 tokens) |
| Licencia | mistral-5-ecosystem-open-weight-license (open weight con atribución "2026 - Mistral") |
| Formato de pesos | GGUF (trunk y vision mmproj), formato propietario .strata (DMTP-5), .df2p (DFlash2), directorio mtp/ con bins nativos, tokenizer Tekken en JSON |

## Arquitectura y entrenamiento

El paquete está construido sobre Mistral-5-Nano (NemoChonk-Nano-95B-A7B-Preview), un modelo de mezcla de expertos con 95B parámetros totales y 7B activos. Balt v2 lo transforma mediante el esquema FITQ v2.0.0: el tronco compartido `m5n-trunk-v2.gguf` aplica GDP4 a los pesos lineales y FQ6 a la cabeza de salida (configuración `out6`). El paquete añade una capa MTP (multi-token prediction) con pesos densos (83,37 MiB) y expertos propios (1,18 GiB), además de perfiles de expertos precalculados (`expert-profile.bin`, `w8mtp.txt`, `w8pin.txt`) que guían el enrutamiento durante la generación.

La inferencia se acelera mediante dos borradores especulativos complementarios: `NemoChonk-Nano-95B-A7B-DMTP5.strata` (1,00 GiB) y `balt-dflash2-q4q8.df2p` (518,26 MiB, cuantizado en Q4/Q8), junto con un vocabulario draft específico (`draft_vocab_m5n_65024_ja3x.bin`, 65.024 tokens) optimizado para japonés, tres veces más probable en ese idioma. La parte multimodal opcional emplea el codificador visual Pixtral en Q8_0 (1,69 GiB) con un stub de vocabulario. No se han hecho públicos el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto en el modelo base Mistral-5-Nano (razonamiento, código y matemáticas son capacidades habituales de la familia Mistral, aunque no hay confirmación explícita en la información disponible).
- Multimodalidad opcional: el codificador Pixtral (`balt-m-vision-mmproj-q8_0.gguf`) permite procesar imágenes cuando se activa el perfil de visión.
- Decodificación especulativa en dos niveles (DMTP-5 y Linear-DFlash2), que reduce la latencia en generación autoregresiva.
- Predicción multi-token mediante la capa MTP incluida en `mtp/`.
- Perfiles de expertos para ajuste del enrutamiento MoE en inferencia.
- Soporte de japonés potenciado en la decodificación especulativa mediante vocabulario draft específico.
- Soporte de tool calling, agentes y multi-step reasoning: no confirmado en la información disponible (probable herencia del modelo base, no documentada aquí).
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Propósito técnico: eje central de una infraestructura de cuantización FITQ v2. La interfaz común permite a un equipo de investigación reproducir exactamente el mismo trunk y drafter al construir modelos derivados (Balt-v2-S/M/L/XL) sin duplicar el repositorio.
- Experimentación en decodificación especulativa: el paquete combina dos drafters y una capa MTP, por lo que es idóneo para comparar tasas de aceptación y latencia entre DMTP-5 y DFlash2 Q4/Q8 dentro de Sync-Strata.
- Evaluación de compresión MoE: permite medir la degradación de calidad de GDP4 + FQ6 sobre un modelo de 95B/7B activos frente al modelo base Mistral-5-Nano en tareas de código y matemáticas, si se dispone del holdout adecuado.
- Despliegue multimodal ligero: activando el mmproj Pixtral Q8_0 y el vocab stub, se puede servir a un modelo de 95B con entrada de imagen desde una única GPU de 80 GB, siempre que el motor soporte el formato .gguf de visión.
- Generación en japonés: el vocabulario draft optimizado para japonés (65.024 tokens) sirve para validar si la decodificación especulativa mejora el throughput en producción de contenido japonés.
- Investigación en formatos de checkpoint no estándar: los archivos `.strata`, `.df2p` y los metadatos de Hadamard y bit-widths expertos (`mtp/hadamard.txt`, `mtp/experts_k.txt`) son útiles para estudiar cuantización heterogénea por experto.
- Reproducibilidad: el repositorio incluye `SHA256SUMS.txt`, lo que facilita auditar la integridad del despliegue en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el trunk (4,07 GiB) + los expertos MTP (1,18 GiB) + drafter DMTP-5 (1,00 GiB) + drafter DFlash2 (518 MiB) suman aproximadamente 6,7 GiB de pesos. Con caché KV y overhead de runtime, lo razonable son 10-16 GiB para contexto moderado; no hay cifras oficiales.
- Con el codificador visual Q8_0 (1,69 GiB) activado se añaden ~2 GiB, por lo que se aconseja una GPU de al menos 16 GiB.
- GPU recomendadas: NVIDIA H100, A100 (40/80 GB) o L40S para uso en producción con contexto extendido; RTX 4090/5090/3090 de 24 GiB como opción consumer muy viable, dado que el modelo base es MoE con 7B activos y solo se carga una fracción de los pesos por token.
- No cabe con holgura en GPUs de 8 GiB (e. g., RTX 3070): el trunk solo ya ocupa ~4 GiB.
- Opciones de despliegue: Sync-Strata v0.3.0 (principal y único motor confirmado, fork de Strata MIT). llama.cpp, vLLM, Ollama y TGI no están confirmados; el formato FITQ v2 y los borradores .strata/.df2p son propietarios, por lo que el soporte fuera de Sync-Strata es incierto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Balt-v2-shared (FITQ v2) | 95B / 7B (base) | no disponible | Sin benchmarks | Mistral 5 Ecosystem Open-Weight | Hugging Face, 0 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | no disponible | No documentado | Mistral-5 Ecosystem Open-Weight | Hugging Face (referenciado) |
| Sync-Strata / Strata (motores) | — | — | — | MIT (Strata); licencia del fork no especificada | GitHub |
| Mistral-5-Nano (familia) | no disponible | no disponible | no disponible | Mistral-5 Ecosystem Open-Weight | no disponible |

No hay datos suficientes para comparar ventajas de rendimiento con terceros. La comparación relevante es exclusivamente con el modelo base Mistral-5-Nano, que es la fuente original; Balt-v2 añade cuantización FITQ, decodificación especulativa y perfiles de expertos, pero no se han publicado métricas que cuantifiquen la ganancia.

## Limitaciones y advertencias

- Repositorio recién creado (0 descargas, 0 likes): no hay evidencia empírica de calidad ni de estabilidad.
- Dependencia total de Sync-Strata v0.3.0 o superior: sin ese motor los formatos `.strata`, `.df2p` y los metadatos de FITQ no son interpretables por llama.cpp, vLLM, TGI ni Ollama.
- Licencia "open weight" con términos propietarios (Mistral 5 Ecosystem Open-Weight): conviene leer el archivo `LICENSE-Mistral-5-Ecosystem-Open-Weight.md` antes de cualquier uso comercial; no es una licencia permisiva tipo Apache 2.0.
- La cuantización GDP4 + FQ6 introduce una pérdida de precisión no cuantificada frente al modelo base; no hay benchmarks de referencia.
- Longitud de contexto, idiomas soportados y datos de entrenamiento no están documentados en el repo.
- El vocabulario draft optimizado para japonés sugiere un sesgo hacia ese idioma en la decodificación especulativa; no se ha verificado en otros idiomas.
- El modelo hereda los sesgos, el riesgo de alucinación y las limitaciones del modelo base Mistral-5-Nano, cuyas características no se documentan aquí.
- La atribución obligatoria ("2026 - Mistral") debe respetarse en cualquier redistribución.
- Es necesaria la verificación de integridad con `SHA256SUMS.txt` antes de desplegar en producción; los archivos grandes y de origen comunitario son susceptibles de manipulación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sync-strata/Balt-v2-shared
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Sync-Strata: https://github.com/hiruhiru2005/sync-strata
- Motor Strata (fork original, MIT): https://github.com/Niko1221/Strata
- Licencia: https://huggingface.co/sync-strata/Balt-v2-shared/blob/main/LICENSE-Mistral-5-Ecosystem-Open-Weight.md
- Checksums: https://huggingface.co/sync-strata/Balt-v2-shared/blob/main/SHA256SUMS.txt
