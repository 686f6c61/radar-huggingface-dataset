# Piolodiusz/translator-en-pl-235m

## Resumen

Translator-235M (EN → PL) v1.0 es un modelo de traducción automática inglés-polaco entrenado desde cero por el autor independiente Piolodiusz. Se trata de un transformer encoder-decoder de 235.097.088 parámetros (12 capas en encoder y 12 en decoder, `d_model=768`), diseñado específicamente para la dirección en→pl y entrenado íntegramente en una única GPU de 12 GB. El modelo se distribuye en formato safetensors con pesos en `bfloat16` (aproximadamente 448 MB) bajo licencia GPL-2.0.

Su relevancia radica en que, con 2,5 veces menos parámetros que `facebook/nllb-200-distilled-600M`, supera a este último en todas las métricas declaradas sobre FLORES+ devtest (BLEU 21,49 frente a 18,47; chrF++ 48,65 frente a 45,34) y lo hace con una velocidad de inferencia de 93,5 frases por segundo frente a 42,3. Esto lo convierte en una alternativa ligera y especializada para pipelines de traducción en→pl donde el coste computacional y la latencia importan.

El modelo incorpora innovaciones técnicas propias de arquitecturas modernas (RoPE, RMSNorm, QK-Norm, SwiGLU, embeddings atados, FlashAttention) y un pipeline de entrenamiento en tres fases que culmina en optimización por preferencias (CPO-SimPO) sobre pares puntuados con XCOMET-lite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (12 capas encoder / 12 capas decoder) |
| Parametros totales | 235.097.088 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`max_seq_len=256`) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) y polaco (pl) |
| Licencia | GPL-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, bfloat16, ~448 MB) |

Detalles adicionales de configuracion: `d_model=768`, `n_heads=12`, `d_ff=2048`, `vocab_size=48.000` (SentencePiece). El repositorio incluye `config.json`, `model.safetensors`, `spm_en_pl_48k.model` y `modeling_translator.py` (codigo de modelado personalizado, no integrado en `transformers`).

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder clásico pero con componentes modernos: atención con RoPE en la self-attention, RMSNorm y QK-Norm para estabilidad, activación SwiGLU en las capas feed-forward, embeddings atados entre la capa de entrada y `lm_head` (`lm_head.weight == embed.weight`), y FlashAttention vía SDPA. Implementa KV-Cache tanto para decodificación greedy como para beam search por lotes. La tokenización usa un modelo SentencePiece de 48.000 tokens entrenado específicamente para el par en-pl.

El entrenamiento se realizó en tres fases sobre un corpus paralelo de aproximadamente 127,6 millones de pares en-pl mezclado con un 20 % de datos de dominio limpios. La fase 1 consistió en SFT a gran escala (40.000 pasos); la fase 2 aplicó "gold annealing" sobre datos curados limpios; y la fase 3 aplicó optimización por preferencias CPO-SimPO sobre 6.606 pares (simples y multi-frase) puntuados con XCOMET-lite, lo que según el autor eliminó el truncamiento multi-frase y mejoró la fluidez. Todo el entrenamiento cupo en una GPU de 12 GB.

## Capacidades

- Traducción automática unidireccional inglés → polaco, con soporte de beam search (beam=4, `length_penalty=0.6` en los benchmarks).
- Manejo de frases individuales y de fragmentos de 2-3 frases (hasta 256 tokens de contexto).
- Decodificación greedy y beam search por lotes con KV-Cache.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente seq2seq de traducción.
- No dispone de modo "thinking", visión, audio ni capacidades multimodales.
- Multilingüismo limitado estrictamente al par en→pl; no traduce desde otros idiomas ni hacia otros idiomas.
- No soporta instrucciones en lenguaje natural (no es un modelo chat); la entrada debe ser texto a traducir.

## Casos de uso

- Traducción de documentación técnica en→pl en pipelines de CI/CD: el modelo procesa fragmentos de hasta 256 tokens con 93,5 frases/s, lo que permite traducir lotes de documentación Markdown o reStructuredText de forma automatizada antes de cada release.
- Localización de interfaces y cadenas de producto: para cadenas cortas (menús, mensajes de error, tooltips) el modelo ofrece baja latencia y un tamaño de 448 MB que permite desplegarlo en el mismo contenedor que la aplicación.
- Traducción de artículos de wikis y bases de conocimiento: los benchmarks por dominio (wikibooks, wikinews, wikivoyage) muestran mejor MetricX-24-Ref que NLLB en los tres, lo que lo hace adecuado para contenido enciclopédico y de viajes.
- Pre-traducción asistida por traductor humano: al ser un modelo pequeño y rápido, puede generar borradores que un traductor polaco revise en un CAT tool, reduciendo el coste por palabra frente a modelos grandes.
- Procesamiento por lotes en hardware modesto: cabe en GPUs consumer de 12 GB (e incluso menos con `float32` en CPU para volúmenes pequeños), lo que permite ejecutar traducciones masivas en estaciones de trabajo sin infraestructura de datacenter.
- Traducción de correos y comunicaciones internas en→pl: con fragmentos de 2-3 frases y beam search, el modelo produce salidas fluidas para texto administrativo y de atención al cliente.
- Investigación y experimentación en traducción de bajo recursos: al ser entrenado desde cero y con código de modelado incluido (`modeling_translator.py`), sirve como base reproducible para estudiar SFT, annealing y CPO en pares de idiomas específicos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre FLORES+ devtest (1.012 frases), beam=4, `length_penalty=0.6`. Métricas no verificadas (`verified: false`).

| Modelo | BLEU ↑ | chrF++ ↑ | MetricX-24-Ref ↓ | MetricX-24-QE ↓ | Victorias/Empates/Derrotas vs NLLB | Velocidad |
|---|---|---|---|---|---|---|
| `facebook/nllb-200-distilled-600M` | 18,47 | 45,34 | 5,391 | 4,908 | baseline | 42,3 frases/s |
| Stage 1 — SFT (40k pasos) | 20,85 | 47,74 | 4,907 | 4,420 | 49,3 % / 16,8 % / 33,9 % | ~93 frases/s |
| Stage 2 — Gold Annealing | 21,01 | 47,60 | 4,817 | 4,398 | 51,5 % / 16,8 % / 31,7 % | ~93 frases/s |
| Stage 3 — CPO (v1.0, este modelo) | 21,49 | 48,65 | 4,729 | 4,137 | 51,8 % / 16,4 % / 31,8 % (+202) | 93,5 frases/s |

Desglose por dominio (MetricX-24-Ref ↓, menor es mejor): wikibooks 4,539 (NLLB: 5,336); wikinews 4,965 (NLLB: 5,309); wikivoyage 4,687 (NLLB: 5,539).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan ~448 MB; con overhead de activaciones y KV-Cache para lotes moderados, la inferencia cabe holgadamente en GPUs de 4-8 GB. En CPU funciona en `float32` (los pesos ocuparían ~940 MB).
- GPU recomendadas: cualquier GPU con soporte bfloat16 o float16 (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100). El autor entrenó el modelo en una única GPU de 12 GB.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~2 GB de VRAM libre para lotes pequeños; el cuello de botella es la latencia, no la memoria.
- Opciones de despliegue: el modelo no está integrado en `transformers`; requiere cargar `modeling_translator.py` con `safetensors` y `sentencepiece` (ver quickstart de la model card). No se documentan soportes oficiales para vLLM, llama.cpp, Ollama ni TGI. Al ser un encoder-decoder seq2seq, se puede envolver en un servidor propio (FastAPI, Triton) que cargue el módulo PyTorch.
- Latencia y throughput: 93,5 frases/s declaradas en el benchmark del autor (beam=4), aproximadamente 2,2 veces más rápido que `facebook/nllb-200-distilled-600M` (42,3 frases/s) en el mismo hardware de referencia (no especificado en detalle).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU (FLORES+ en→pl) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Translator-235M (EN-PL) v1.0 | 235 M | 256 tokens | 21,49 | GPL-2.0 | Hugging Face (repo propio, código de modelado incluido) |
| `facebook/nllb-200-distilled-600M` | 600 M | 512 tokens (típico NLLB) | 18,47 | CC-BY-NC-4.0 (uso no comercial) | Hugging Face, integrado en `transformers` |
| `facebook/nllb-200-distilled-1.3B` | 1,3 B | 512 tokens (típico NLLB) | no disponible en la información proporcionada | CC-BY-NC-4.0 | Hugging Face, integrado en `transformers` |
| `Helsinki-NLP/opus-mt-en-pl` | ~77 M | ~512 tokens | no disponible en la información proporcionada | CC-BY-4.0 (según el modelo original) | Hugging Face, integrado en `transformers` |

La comparación directa con NLLB-600M es la única respaldada por datos del autor. Frente a OPUS-MT, el modelo es más grande pero el autor no publica comparación; frente a NLLB, gana en las cuatro métricas y en velocidad, aunque pierde en ventana de contexto (256 frente a 512) y en soporte multilingüe (solo en→pl frente a 200 idiomas).

## Limitaciones y advertencias

- Ventana de contexto de solo 256 tokens: los documentos largos deben dividirse en fragmentos de 2-3 frases antes de la inferencia, lo que puede romper la coherencia referencial entre fragmentos.
- Traducción unidireccional: no traduce pl→en ni ningún otro par de idiomas.
- Modismos y acrónimos específicos de dominio pueden traducirse de forma literal, según reconoce el autor.
- Riesgo de alucinación y de omisión en frases ambiguas o con referencias anafóricas que excedan el fragmento de entrada.
- Sesgos: no se documentan análisis de sesgo; al entrenarse sobre un corpus web mixto (127,6 M de pares) puede heredar sesgos de género, culturales y de dominio presentes en los datos.
- Licencia GPL-2.0: es una licencia copyleft fuerte; el uso comercial es posible, pero la integración en productos propietarios puede obligar a liberar el código derivado. Conviene revisar la compatibilidad con la política legal de cada proyecto antes de producción.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); no han sido reproducidos de forma independiente.
- No está integrado en `transformers`: requiere cargar código personalizado (`modeling_translator.py`) y gestionar manualmente el tokenizador SentencePiece, lo que añade fricción operativa frente a modelos estándar.
- Sin soporte documentado para cuantización (GGUF, AWQ, GPTQ), lo que limita su despliegue en entornos con herramientas estándar de serving.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Piolodiusz/translator-en-pl-235m
- Dataset de evaluación FLORES+: https://huggingface.co/datasets/openlanguagedata/flores_plus
- Modelo de comparación NLLB-200 distilled 600M: https://huggingface.co/facebook/nllb-200-distilled-600M
- Repositorio de SentencePiece: https://github.com/google/sentencepiece
- Documentación de safetensors: https://github.com/huggingface/safetensors
