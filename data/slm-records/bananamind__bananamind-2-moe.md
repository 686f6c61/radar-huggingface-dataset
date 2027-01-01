# SLM-Records/BananaMind__BananaMind-2-MoE

## Resumen

BananaMind-2-MoE es un modelo de lenguaje causal decoder-only de arquitectura Mixture of Experts dispersa (top-1) entrenado desde cero por BananaMind (registrado en el Hub bajo la organizacion SLM-Records). Con 25.086.592 parametros totales y aproximadamente 1.985.152 parametros activos por token, se posiciona como un modelo de escala muy reducida orientado a investigacion en arquitecturas MoE eficientes en parametros.

El modelo resuelve el problema de entrenar y evaluar arquitecturas dispersas de bajo coste computacional: reparte cada capa en 48 expertos SwiGLU de los que solo se activa uno por token, reduciendo el coste de inferencia respecto a un denso equivalente. Utiliza un tokenizador propio byte-level BPE de 8.192 tokens con separacion de digitos y una ventana de contexto de 4.096 tokens.

Es relevante ahora porque combina un entrenamiento de 30.000 millones de tokens con un curriculum progresivo (web, luego texto sintetico y matematicas) sobre datos abiertos (FineWeb-Edu, DCLM, Cosmopedia-v2, FineMath), y porque publica la receta completa de entrenamiento y evaluacion, algo poco comun en modelos de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa top-1 (BananaMind2MoE) |
| Parametros totales | 25.086.592 |
| Parametros activos | 1.985.152 por token |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere trust_remote_code) |

Detalles adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| Capas | 8 |
| Hidden size | 128 |
| Tamano intermedio por experto | 160 |
| Expertos por capa | 48 |
| Expertos activos por token | 1 (top-1, sin capacity drops) |
| Cabezas de atencion | 4 |
| Cabezas KV | 2 |
| Head dim | 32 |
| Estilo de atencion | Grouped-query attention con QK norm |
| MLP de expertos | SwiGLU |
| Embeddings posicionales | RoPE (theta 100.000) |
| Normalizacion | RMSNorm |
| Vocabulario | 8.192 |
| Embeddings | Entrada/salida atados |
| Clase HF | `BananaMind2MoEForCausalLM` |
| Modelo HF | `bananamind2_moe` |

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only con capas MoE dispersas: cada una de las 8 capas contiene 48 expertos MLP SwiGLU de dimension intermedia 160, con enrutamiento top-1 determinista en modo evaluacion y sin descarte por capacidad. La atencion usa GQA con 4 cabezas query y 2 cabezas KV (head dim 32), QK norm y RoPE con theta 100.000. El modelo emplea un tokenizador byte-level BPE propio de 8.192 tokens en el que los digitos se mantienen como tokens separados para evitar que los numeros se colapsen. Los embeddings de entrada y salida estan atados. El conteo de parametros activos incluye la matriz de embeddings/salida atada, todos los parametros de atencion y router, las normalizaciones y un experto seleccionado por capa.

El entrenamiento consumio 30.000 millones de tokens (29.999.726.592 registrados) en 55.485 pasos de optimizador, con secuencia de 4.096, micro batch 12 y acumulacion de gradientes 11 (batch efectivo de 132 secuencias, 540.672 tokens por paso). Se uso AdamW con betas (0.9, 0.95), pico de learning rate de 2,3e-3, 1.750 pasos de warmup y planificador warmup-stable-decay con decaimiento coseno; weight decay de 0,1 hasta 12.000 millones de tokens y 0,01 despues. Se aplicaron router balance loss de 0,01 y router z-loss de 1e-3, clipping de gradiente de 1,0, `torch.compile` activado y semilla 1337. La composicion del dataset fue FineWeb-Edu (16,5B, 55%), DCLM (9,0B, 30%), Cosmopedia-v2 (3,0B, 10%) y FineMath-4+ (1,5B, 5%), con curriculum progresivo que parte de datos web y aumenta gradualmente texto sintetico de libro de texto y matematicas. No se menciona RLHF ni DPO: es un modelo base sin ajuste conversacional.

## Capacidades

- Generacion de texto autorregresiva en ingles, con ventana de contexto de 4.096 tokens.
- Modelo base (no ajustado para chat ni instrucciones): completa texto, pero no sigue instrucciones de forma fiable.
- Razonamiento matematico basico y manejo de digitos, favorecido por el tokenizador que separa digitos y por la inclusion de FineMath-4+ en el entrenamiento.
- Soporte de cache KV mediante `DynamicCache` de Transformers.
- Enrutamiento top-1 determinista en evaluacion, lo que da reproducibilidad en inferencia.
- No se documenta soporte de tool calling, function calling, agentes, modo think, vision, audio ni capacidades multilingues (solo ingles).

## Casos de uso

- Investigacion sobre enrutamiento MoE: el modelo permite estudiar el comportamiento de top-1 sin capacity drops en una configuracion de 48 expertos por capa y 8 capas, con un coste de entrenamiento bajo y receta completa publicada.
- Experimentos de ablacion de tokenizadores: al usar un tokenizador BPE con digitos separados, sirve para medir el efecto de esa decision sobre tareas aritmeticas y de perplejidad frente a tokenizadores que fusionan numeros.
- Prototipado de pipelines de generacion en local: con 25M parametros totales y 1,98M activos, cabe en CPU o en GPU de gama baja, lo que permite validar codigo de integracion con Transformers antes de escalar a modelos mayores.
- Generacion de datos sinteticos de baja calidad controlada: util como generador de completaciones en ingles para cascadas de filtrado o como linea base en estudios de destilacion.
- Evaluacion comparativa de harnesses: al publicar resultados de `lm_eval` con valores sin redondear, sirve para comprobar reproducibilidad de harnesses de evaluacion en modelos pequenos.
- Docencia y formacion en arquitecturas MoE: la implementacion custom (`BananaMind2MoEForCausalLM`) es un ejemplo didactico de router, balance loss y z-loss en un modelo que se ejecuta en hardware modesto.

## Benchmarks y rendimiento

Resultados auto-evaluados con `lm_eval` (el autor indica que la evaluacion independiente en el Open SLM Leaderboard esta pendiente):

| Benchmark | Score | Metrica |
|---|---|---|
| Media | 34,90 | mean |
| ARC Easy | 34,64 | acc_norm,none |
| PIQA | 56,37 | acc_norm,none |
| ARC Challenge | 21,16 | acc_norm,none |
| HellaSwag | 27,45 | acc_norm,none |

Valores sin redondear: media 0,349047; ARC Easy 0,346380; PIQA 0,563656; ARC Challenge 0,211604; HellaSwag 0,274547. No se publican resultados de MMLU, GSM8K, HumanEval ni comparativas frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 25,1M parametros en fp32 los pesos ocupan unos 100 MB y en bf16 unos 50 MB, a lo que se suma la cache KV para 4.096 tokens (2 cabezas KV, head dim 32, 8 capas).
- GPU recomendadas: no disponibles; por tamano, cualquier GPU con soporte de bf16 (por ejemplo, gama RTX) es suficiente.
- Cabe en GPU de consumo y tambien en CPU: el repositorio ocupa 0,1 GB y el modelo se puede ejecutar en float32 en CPU segun el ejemplo de la model card.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (unica via documentada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura custom con codigo remoto la conversion a GGUF no esta garantizada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como referencia de categoria, los modelos de escala similar basados en datos abiertos (por ejemplo, la familia SmolLM, cuyo corpus SmolLM aparece como dataset de entrenamiento) tienen ordenes de magnitud mas de parametros; no se dispone de datos para una comparacion cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BananaMind-2-MoE | 25,1M totales / 1,98M activos | 4.096 | Apache 2.0 | Hugging Face (codigo custom) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones ni de chat: no debe usarse como asistente conversacional sin fine-tuning posterior.
- Solo ingles: no hay soporte documentado de otros idiomas.
- Ventana de contexto limitada a 4.096 tokens.
- Riesgo de alucinacion alto por escala y por ser un modelo base; los resultados de benchmark (media 34,90 en tareas de sentido comun) indican un rendimiento bajo en razonamiento.
- Sesgos: no se documenta analisis de sesgos ni composicion demografica del dataset mas alla de las fuentes citadas (FineWeb-Edu, DCLM, Cosmopedia-v2, FineMath-4+).
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python del autor del modelo; hay que auditar `modeling_*.py` antes de usarlo en produccion.
- Los resultados de evaluacion son auto-evaluados y dependen de la version del harness, el dtype y el entorno; la evaluacion independiente esta pendiente.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/BananaMind__BananaMind-2-MoE
- Datasets citados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Datasets citados: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Datasets citados: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Datasets citados: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
