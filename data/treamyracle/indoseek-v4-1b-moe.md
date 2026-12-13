# treamyracle/indoseek-v4-1b-moe

## Resumen

IndoSeek-V4 es un modelo de lenguaje causal de tipo Mixture-of-Experts (MoE) de 1.044.555.094 parámetros totales, desarrollado por el usuario treamyracle y publicado bajo licencia MIT. Implementa la arquitectura DeepSeek-V4 combinando atención híbrida (sliding window attention, compressed sparse attention y hierarchical compressed attention), mezcla de expertos con enrutamiento hash y aprendido, y un tokenizador Byte-Level BPE de 32.768 entradas orientado al indonesio. Su ventana de contexto nativa alcanza los 131.072 tokens (128K).

El modelo se presenta explícitamente como una prueba de concepto de investigación: las seis etapas de entrenamiento (curaduría del tokenizador, pre-entrenamiento a 4K, extensión a 16K/64K/128K, SFT y GRPO, destilación on-policy, QAT MXFP4 y evaluación a 128K) se ejecutaron de extremo a extremo en GPUs A100 de Google Colab con un presupuesto de cómputo reducido. Por tanto, valida la arquitectura, la estabilidad numérica y la fidelidad de cuantización, pero no está pensado como modelo de producción para razonamiento matemático zero-shot ni para emisión fiable de tool calls.

Su relevancia actual radica en que reproduce fielmente un diseño de DeepSeek-V4 a escala pequeña, con innovaciones como el mezclado residual mHC, atención dispersa con indexador Lightning y cuantización MXFP4 con QAT, lo que lo convierte en una referencia útil para estudiar eficiencia de KV-cache y estabilidad de MoE en contextos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido tipo DeepSeek-V4 con MoE y atención híbrida (2 SWA + 11 CSA + 11 HCA) |
| Parametros totales | 1.044.555.094 (incluye módulo MTP de profundidad 1) |
| Parametros activos | ~209.989.520 por token (excluyendo embeddings y cabeza); ~277.098.384 incluyéndolos |
| Longitud de contexto | 131.072 tokens (128K) nativa |
| Tipos de cuantizacion | MXFP4 (E2M1, grupo 1×32) con QAT; dequantización verificada a FP8 (E4M3, 128×128); KV-cache en BF16 y FP8 |
| Idiomas soportados | Indonesio (id) e inglés (en), según la model card |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DeepSeek-V4 con 24 bloques transformer. Las dos primeras capas usan sliding window attention (n_win=128) junto con enrutamiento hash determinista en las capas 0-2. Las capas pares a partir de la 2 emplean compressed sparse attention (CSA, m=4, top_k=256) con un Lightning Indexer que calcula puntuaciones QK en MXFP4 y las convierte a BF16. Las capas impares desde la 3 usan hierarchical compressed attention (HCA, m'=128) con DeepSeekMoE aprendido (softplus de raíz cuadrada y sesgo aux-free). El mezclado residual mHC proyecta sobre el politopo de Birkhoff mediante Sinkhorn-Knopp (t_max=20), garantizando norma espectral ||H_res||_2 ≤ 1.0. Cada capa MoE tiene 1 experto compartido y 32 expertos enrutados con top-4, con SwiGLU clampado en [-10, 10].

El entrenamiento se estructuró en seis etapas ejecutadas en A100 de Colab: curaduría del tokenizador indonesio de 32K, pre-entrenamiento a 4K (1.000 pasos), extensión de contexto a 16K, 64K y 128K (200 pasos, 14,4M tokens), SFT con 36 pasos y GRPO con 8 pasos por especialista, destilación on-policy de vocabulario completo, QAT MXFP4 y evaluación a 128K. Incluye un módulo MTP (multi-token prediction) de profundidad 1 con 40,8M parámetros como objetivo especulativo en entrenamiento. El presupuesto de cómputo es deliberadamente reducido, lo que limita la madurez de las capacidades finales.

## Capacidades

- Generación de texto causal en indonesio e inglés.
- Razonamiento con modos de esfuerzo configurables: Non-think (27,0 tokens de media, 0 de pensamiento), Think High (63,17) y Think Max (112,0), con cumplimiento estructural del 100% en formato.
- Razonamiento multi-turno con pensamiento intercalado: preservación de etiquetas think entre llamadas de herramienta y poda en fronteras de usuario verificadas al 100%.
- Soporte declarado de tool calling mediante etiquetas DSML (tool_calls), aunque el autor advierte que su emisión fiable requiere más cómputo de SFT/RL.
- Contexto largo nativo de 128K con KV-cache de 135,50 MB en BF16 y 67,75 MB en FP8.
- Indexación dispersa con recuperación top-k verificada (98,19%-99,24% según configuración).
- Capacidades matemáticas zero-shot limitadas según la propia model card.
- No se declaran capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Estudio de eficiencia de atención en contextos largos: sirve como banco de pruebas reproducible para medir reducción de KV-cache (45,34× frente a GQA-4 en BF16 a 128K) y FLOPs de decodificación (22,36× de reducción total) en A100.
- Investigación de estabilidad en MoE: permite validar empíricamente convergencia de Sinkhorn-Knopp (desviación 0,0000000) y balanceo de expertos (32/32 activos en todas las capas) en un modelo de 24 capas.
- Procesamiento de documentos largos en indonesio: con 128K de contexto puede ingerir contratos, informes o transcripciones extensas en ese idioma para tareas de resumen o extracción, aunque con calidad limitada por el cómputo de entrenamiento.
- Experimentación con cuantización MXFP4: el pipeline QAT con dequantización sin pérdida (max_abs_diff = 0.0) lo hace útil para estudiar despliegues de bajo bit en hardware compatible.
- Evaluación de decodificación especulativa: el módulo MTP de profundidad 1 permite investigar objetivos multi-token y su efecto en latencia de generación.
- Prototipado de asistentes conversacionales multi-turno con modos de razonamiento: útil para probar la gestión de etiquetas think y la latencia de reutilización de KV (1,50× a 512 tokens), aunque no para producción crítica.
- Docencia y reproducción de arquitecturas DeepSeek: al ejecutarse en Colab A100, es adecuado para cursos o talleres que necesiten reproducir un pipeline completo de entrenamiento y evaluación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KV-cache BF16 a 4K / 16K / 64K / 128K | 4,96 MB / 17,59 MB / 68,13 MB / 135,50 MB |
| KV-cache FP8 a 4K / 16K / 64K / 128K | 2,48 MB / 8,80 MB / 34,06 MB / 67,75 MB |
| Reduccion de KV vs GQA-4 (BF16 / FP8) a 128K | 45,34× / 90,69× |
| Reduccion de FLOPs de atencion core a 128K | 31,88× |
| Reduccion de FLOPs totales de decodificacion a 128K | 22,36× |
| Aceleracion de atencion medida en A100 a 128K | 11,73× |
| Norma espectral mHC (24 capas) | 1,000000 |
| Desviacion fila/columna doblemente estocastica | 0,0000000 |
| Expertos enrutados activos por capa | 32/32 |
| Recuperacion top-k Lightning Indexer (S=1024, k=64) | 99,24% (held-out QAT) / 98,71% (suite multi-dominio) |
| Recuperacion top-k (S=2048, k=64) | 98,19% |
| Recuperacion top-k (S=4096, k=256) | 98,61% |
| Cumplimiento estructural de modos de razonamiento | 100% |
| Latencia de instrucciones rapidas (KV reuse vs re-prefill) | 1,50× a 512 tokens |

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,1 GB para pesos (1,04B parámetros) más el KV-cache (135,50 MB a 128K en BF16, 67,75 MB en FP8).
- En MXFP4 los pesos se reducen a aproximadamente 0,5 GB, aunque la dequantización a FP8 se realiza sin pérdida.
- GPU recomendadas: A100-SXM4-80GB es la plataforma de referencia donde se midieron los benchmarks de eficiencia; H100 también es compatible.
- Cabe holgadamente en GPUs de consumo como RTX 4090 (24 GB), RTX 4080 o incluso RTX 3090, dado el reducido tamaño de pesos y KV-cache.
- Opciones de despliegue: PyTorch nativo (librería declarada); no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: la model card reporta una aceleración de atención de 11,73× a 128K en A100 y una mejora de latencia de 1,50× con reutilización de KV a 512 tokens (245,7 ms), pero no se publican cifras absolutas de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndoSeek-V4 1B MoE | 1,04B | ~210M | 128K | MIT | Hugging Face |
| DeepSeek-V2-Lite | 15,7B | 2,4B | 128K | DeepSeek License | Hugging Face |
| Qwen2.5-1.5B | 1,5B | denso | 32K | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B | 1,7B | denso | 8K | Apache 2.0 | Hugging Face |

La comparación con DeepSeek-V2-Lite es la más directa en cuanto a familia arquitectónica (MoE con atención dispersa), aunque IndoSeek-V4 es un orden de magnitud menor. Frente a densos de tamaño similar como Qwen2.5-1.5B o SmolLM2-1.7B, IndoSeek-V4 ofrece contexto mucho mayor (128K frente a 32K u 8K) y menor cómputo activo por token, pero carece de benchmarks de calidad publicados que permitan comparar rendimiento real en tareas estándar. No se dispone de datos comparativos de MMLU, HumanEval o GSM8K para ninguno de los modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de prueba de concepto: el autor advierte que la precisión matemática zero-shot y la emisión fiable de tool calls requieren mayor escala de pre-entrenamiento y SFT/RL.
- Presupuesto de entrenamiento muy reducido (1.000 pasos en etapa 1, 200 pasos y 14,4M tokens en etapa 2, 36 pasos SFT y 8 GRPO por especialista), lo que limita la madurez de las capacidades.
- Riesgo elevado de alucinación y de respuestas incoherentes fuera de los dominios vistos en entrenamiento.
- Cobertura lingüística limitada a indonesio e inglés; no se garantiza calidad en castellano ni en otros idiomas.
- El soporte de tool calling está declarado pero no validado a escala; no debe asumirse fiabilidad en producción.
- Aunque la licencia es MIT y permite uso comercial, la calidad del modelo no lo hace apto para despliegues críticos sin evaluación exhaustiva previa.
- No se han publicado evaluaciones de sesgo, toxicidad ni seguridad.
- El repositorio ocupa 117 GB, muy superior al tamaño de los pesos, lo que puede complicar la descarga y el almacenamiento.
- No se confirma compatibilidad con runtimes de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita su integración en pipelines estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/treamyracle/indoseek-v4-1b-moe
- Repositorio de pesos (safetensors): incluido en el repositorio de Hugging Face
- Figuras de evaluación: eval/figures/fig1_efficiency_kv_flops.png y eval/figures/fig2_mhc_moe_health.png (referenciadas en la model card)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
