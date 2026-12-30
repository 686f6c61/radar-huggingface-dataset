# willmav5000/NemoChonk-Nano-95B-A7B-Uncensored-ROQ

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-ROQ es un checkpoint cuantizado del modelo NemoChonk-Nano-95B-A7B-Uncensored (una variante abliterada de Mistral 5 Nano Preview de Mistral AI), publicado por el usuario willmav5000. Se trata de una cuantización nativa AMD ROCm/HIP en formato `.roq` (ROQ-Max) diseñada para hardware RDNA 4 (gfx1201, Wave32), generada con el motor ROQ C++20/HIP.

El modelo base es un transformer híbrido MoE de 95.200 millones de parámetros totales y 6.700 millones activos, con 40 bloques híbridos (32 GDP + 8 NoPE DSA), 28 bloques MoE de 512 expertos con top-10 y 4 bloques densos, contexto de 1.048.576 tokens, vocabulario Tekken v15 de 262.144 tokens y drafter MTP (multi-token prediction) integrado para decodificación especulativa. La cuantización ocupa 54,87 GB (4,45 bpw) y preserva casi sin pérdida los expertos MoE en MXFP4 mientras mantiene capas densas y críticas en FP8M (8,26 bpw), con una divergencia KL de 0,00675 respecto al checkpoint original seguro en tensores.

Es relevante porque combina un modelo MoE de 1M de contexto con un formato de cuantización optimizado específicamente para GPUs AMD de consumo y profesionales, ofreciendo decodificación especulativa nativa vía MTP y un perfil de inferencia puro en VRAM sobre dos Radeon R9700 de 32 GB. Además, el linaje abliterado elimina los mecanismos de rechazo del modelo original, lo que lo hace útil para aplicaciones que requieren control de seguridad a nivel de aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (40 bloques: 32 GDP + 8 NoPE DSA; 28 Latent Shortcut MoE 512E top-10 + 4 densos; 3-stream Wide Residual) |
| Parametros totales | 95.200 millones (95.2B) |
| Parametros activos | 6.700 millones (6.7B) |
| Longitud de contexto | 1.048.576 tokens (dinámico, 16K–1M vía NoPE DSA con topk=2048, KV cache en FP8) |
| Tipos de cuantizacion | ROQ-Max: ROQ-MXFP4 (expertos enrutados) + ROQ-FP8M (8,26 bpw en capas densas, GDP, DSA, expertos compartidos, embeddings, LM head y MTP) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | ROQ (`.roq`, contenedor AMD ROCm/HIP nativo; no es GGUF, EXL2/EXL3 ni CUDA) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido MoE de 40 bloques que alterna 32 bloques GDP (gated dense/gated decay) con 8 bloques NoPE DSA (No Position Embedding, Deep Sparse Attention), lo que permite atender 1M de tokens sin codificación posicional rotatoria y con atención dispersa (topk=2048). De los 40 bloques, 28 son MoE con 512 expertos y selección top-10 (Latent Shortcut MoE), y 4 son bloques densos. Emplea 3 streams de Wide Residual y nanowriter. El vocabulario es Tekken v15 de 262.144 tokens. Incluye un drafter MTP (multi-token prediction) en `mtp_layers.0` para decodificación especulativa lossless con MTP-2 y MTP-3.

La cuantización ROQ-Max conserva al 100% los pesos de expertos MoE enrutados en su precisión MXFP4 nativa (49,63 GB), sin pérdida, y almacena el resto de capas en ROQ-FP8M (8,26 bpw). El checkpoint pesa 54,87 GB (51,11 GiB), con 4,45 bpw global. La variante Uncensored aplica una ablación direccional de rango 3 (v2) sobre 72 tensores de escritura residual en los bloques 8–35, manteniendo los 14.336 expertos MXFP4, el router y el drafter MTP idénticos al lanzamiento de Mistral. No se dispone de información sobre datos de entrenamiento, número de tokens de preentrenamiento ni composición del dataset; no se indica si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto en 12 idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso, chino, árabe e hindi.
- Razonamiento con modo thinking nativo (etiquetas think).
- Tool calling / function calling nativo mediante sintaxis `[TOOL_CALLS]`.
- Soporte para flujos agénticos multi-paso y agentic coding.
- Contexto largo de hasta 1.048.576 tokens con atención dispersa NoPE DSA.
- Decodificación especulativa MTP-2 y MTP-3 integrada para mayor throughput.
- Visión opcional: el contenedor `.roq` no incluye el ViT Pixtral (30 capas), pero el motor ROQ puede adjuntar el ViT Pixtral en FP8M al inicio si se pasa `--vision-from` apuntando a un directorio con los SafeTensors base.
- Modelo abliterado: elimina rechazos del modelo original en la mayoría de prompts (2–3/100 rechazos frente a 98–99/100 del stock).

## Casos de uso

- Asistencia de código agéntica en producción: el modelo soporta tool calling y flujos multi-paso, y puede integrarse en pipelines de CI/CD para generación, revisión y corrección de código con 6,7B parámetros activos, lo que permite ejecutarlo en GPUs AMD RDNA 4 de 32 GB con baja latencia.
- Análisis de repositorios completos y documentación técnica: con 1M de tokens de contexto, puede ingerir bases de código extensas, logs largos o libros científicos y responder preguntas sobre ellos sin fragmentación.
- Atención al cliente multi-turno en varios idiomas: los 12 idiomas soportados y el contexto largo permiten gestionar historiales de conversación amplios y referencias a documentos previos.
- Generación de contenido sin restricciones editoriales: el linaje abliterado responde a prompts que el modelo original rechazaría; útil en entornos de investigación o creación literaria donde el filtrado debe gestionarse a nivel de aplicación.
- Procesamiento batch de documentos legales o médicos: el contexto de 1M tokens permite resumir, comparar y extraer cláusulas de contratos o informes extensos en una sola pasada.
- Investigación sobre seguridad y alineación: la variante abliterada junto a la cuantización near-lossless permite comparar respuestas con y sin mecanismos de rechazo manteniendo la fidelidad de logits (KL 0,00675).
- Despliegue local en estaciones de trabajo AMD: el formato `.roq` y el motor ROQ permiten inferencia pura en VRAM sobre dos Radeon R9700 con hasta 5.783 tok/s de prefill y 241,6 tok/s de decodificación especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento técnico disponibles son los de fidelidad de cuantización e inferencia (proporcionados en la model card):

| Metrica | Valor |
|---|---|
| Divergencia KL exacta (vocab completo 262.144) | 0.00675 |
| Acuerdo Top-1 | 96.47% |
| Acuerdo Top-5 | 100.00% |
| Prefill máximo (2x Radeon AI PRO R9700) | 5.783 tok/s |
| TTFT prefill / HTTP warm | 30.8 ms / 50.2 ms |
| Decodificación raw | 132.7 tok/s |
| Decodificación MTP especulativa | 186.7–241.6 tok/s |
| VRAM en 2x 32 GB R9700 | 52.11 GB (26.06 GB/GPU), 0.00 GB GTT |

## Requisitos de hardware

- VRAM estimada: 54,87 GB de pesos; 52,11 GB reales en VRAM con 2x Radeon AI PRO R9700 (32 GB cada una), sin uso de memoria del sistema (GTT).
- GPU recomendadas: 2x AMD Radeon AI PRO R9700 (32 GB cada una) como configuración de referencia; hardware AMD RDNA 4 (gfx1201) con soporte ROCm/HIP.
- Cabe en consumer GPU: no en una sola GPU de consumo AMD o NVIDIA; requiere al menos dos GPUs AMD con 32 GB (o una configuración equivalente) y el formato `.roq` solo funciona en hardware AMD RDNA 4.
- Opciones de despliegue: exclusivamente el motor ROQ (roq-cli / roq-serve, C++20/HIP) desde https://github.com/willmav5000/ROQ. No compatible con vLLM, llama.cpp, Ollama ni TGI por el formato propietario `.roq`.
- Latencia y throughput: 30,8 ms de prefill, 50,2 ms de TTFT warm, 132,7 tok/s de decodificación raw y hasta 241,6 tok/s con MTP especulativa; prefill de hasta 5.783 tok/s. Grafos HIP estáticos activos tanto para decodificación voraz como estocástica y para MTP.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-ROQ | 95,2B / 6,7B | 1.048.576 | ROQ (`.roq`) | ROQ-MXFP4 + ROQ-FP8M | mistral-5-ecosystem-open-weight-license | AMD RDNA 4 (ROCm/HIP) |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95,2B / 6,7B | 1.048.576 | SafeTensors | N/D (modelo base sin cuantizar) | mistral-5-ecosystem-open-weight-license | GPU genéricas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | 1.048.576 | SafeTensors | N/D | mistral-5-ecosystem-open-weight-license | GPU genéricas |

La comparativa se limita a la cadena de linaje del propio modelo, ya que la información disponible no aporta datos de benchmarks ni alternativas de otros fabricantes.

## Limitaciones y advertencias

- Sesgos plausibles y riesgo de alucinación: no se han publicado evaluaciones de sesgo ni de alucinación sobre esta cuantización.
- El formato `.roq` es exclusivo de AMD ROCm/HIP y RDNA 4 (gfx1201); no se ejecuta en NVIDIA ni en arquitecturas AMD anteriores sin reescritura.
- Requiere el motor ROQ propio, no compatible con el ecosistema estándar (llama.cpp, vLLM, Transformers, TGI, Ollama).
- La licencia mistral-5-ecosystem-open-weight-license es "other" y puede imponer restricciones de uso comercial o de redistribución; es necesario revisar los términos completos antes de producción.
- El modelo está abliterado (sin mecanismos de rechazo): puede producir contenido que el modelo original rechazaría. El despliegue exige controles de seguridad a nivel de aplicación.
- La cuantización introduce una divergencia KL de 0,00675, no nula, y un 96,47% de acuerdo Top-1; aunque es near-lossless, no es exactamente equivalente al modelo en SafeTensors.
- La visión no está incluida en el contenedor `.roq`; requiere adjuntar manualmente el ViT Pixtral (30 capas) desde los SafeTensors base mediante `--vision-from`.
- Los datos de benchmark y de throughput se han medido únicamente en 2x Radeon AI PRO R9700; no hay datos de latencia en otras configuraciones.
- El contexto máximo de 1.048.576 tokens requiere gestión de KV cache en FP8 con atención dispersa topk=2048; en aplicaciones reales conviene limitar la ventana según el caso.

## Enlaces

- Hugging Face: https://huggingface.co/willmav5000/NemoChonk-Nano-95B-A7B-Uncensored-ROQ
- Modelo base directo (abliterado): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo upstream (Mistral 5 Nano Preview): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Repositorio del motor ROQ: https://github.com/willmav5000/ROQ
- Informe de benchmarks ROQ: https://github.com/willmav5000/ROQ/blob/main/benchmarks/mistral5_nano_95b_results.md
