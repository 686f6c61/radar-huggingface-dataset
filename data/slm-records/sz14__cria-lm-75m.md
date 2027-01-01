# SLM-Records/sz14__cRia-LM-75M

## Resumen

cRia-LM-75M es un modelo de lenguaje base de 75,7 millones de parámetros desarrollado por SLM-Records, construido como un Transformer recursivo relajado (Relaxed Recursive Transformer, RRT). La idea central es reutilizar un bloque recurrente de 11 capas que se evalúa dos veces, con parametrizaciones LoRA específicas en la segunda pasada, de modo que el modelo alcanza una profundidad efectiva de 24 capas almacenando parámetros únicos de solo 13 capas.

El entrenamiento se realizó en tres fases: preentrenamiento base con 10.000 millones de tokens y ventana de 2.048 tokens, un mid-training de capacidades con destilación de dos profesores (SmolLM2-360M con el mismo tokenizador y Qwen3.5-0.8B-Base mediante supervisión entre tokenizadores), y una extensión de contexto a 4.096 tokens sobre el corpus `codelion/sutra-1B` con 50 millones de tokens. El checkpoint publicado continúa desde esa etapa de contexto largo con 35 escalares de ganancia residual aprendidos y una época sobre los splits de entrenamiento de HellaSwag, ARC-Easy, ARC-Challenge, PIQA, SciQ y SWAG.

Es relevante ahora porque explora una alternativa de eficiencia paramétrica en el régimen de modelos muy pequeños (menos de 100 M), donde la compresión de la profundidad efectiva mediante recursión y la destilación desde modelos mayores permiten obtener capacidad de razonamiento y conocimiento con un coste de almacenamiento mínimo. Se publica bajo licencia Apache 2.0, con pesos en safetensors y código personalizado en la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Relaxed Recursive Transformer (RRT), causal decoder-only con atención QK-Norm |
| Parametros totales | 75.719.395 (75,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan recetas de cuantización) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB) |

Datos arquitectónicos adicionales: 13 capas Transformer únicas (1 prelude + 11 capas compartidas con 2 pasadas recurrentes + 1 coda), profundidad efectiva de 24 capas, hidden size 576, interfaz MLP 1.536 con SwiGLU, 9 cabezas de consulta y 3 cabezas KV con grouped-query attention, dimensión de cabeza 64, RMSNorm, RoPE con theta 100.000, vocabulario de 49.152 tokens con tokenizer BPE de SmolLM2 (tokenización por dígito), embedding atado y factorizado de rango 210 (matrices 49.152 x 210 y 210 x 576), LoRA recurrente de rango 172, 35 escalares de ganancia residual aprendidos y caché KV por recursión (una ranura por capa/pasada efectiva).

## Arquitectura y entrenamiento

El modelo organiza 13 capas Transformer únicas como `1 prelude + (11 capas compartidas x 2 pasadas) + 1 coda`, lo que produce una profundidad efectiva de 24 capas con el coste de almacenamiento de 13. El bloque recurrente de 11 capas se comparte entre ambas pasadas: en la segunda, las proyecciones lineales del bloque reciben actualizaciones LoRA de rango 172, de forma que las dos travesías comparten pesos base pero conservan capacidad específica por pasada. El diseño de capa sigue el de `HuggingFaceTB/SmolLM2-135M`, añadiendo QK-Norm para estabilidad. El embedding de entrada y la proyección de salida están atados mediante una factorización de rango 210, manteniendo el vocabulario completo de 49.152 tokens con menor coste paramétrico.

El entrenamiento consta de tres etapas documentadas. La etapa 1 preentrenó 10.000 millones de tokens a longitud de secuencia 2.048 con un objetivo combinado de entropía cruzada next-token y destilación a nivel de logits desde `HuggingFaceTB/SmolLM2-360M` (equilibrio dinámico CE/KD), con mezcla de muestreo de FineWeb-Edu (48 %), DCLM-Edu (32 %), Cosmopedia-v2 (12 %), FineMath-4+ (5 %) y StarCoder Python (3 %); optimizador Muon para parámetros matriciales y AdamW para el resto, con esquema warmup-stable-decay (1 % de warmup, decaimiento desde el 80 % del run). La etapa 2 (mid-training de capacidades, presupuesto de 2.000 millones de tokens, contexto 2.048) empleó destilación de dos profesores: KL con el mismo tokenizador desde SmolLM2-360M y supervisión entre tokenizadores desde `Qwen/Qwen3.5-0.8B-Base` mediante X-Token (arXiv:2605.21699), con el objetivo H-KL tras una auditoría de cobertura de tokenizador; el checkpoint publicado corresponde al paso 10.000, equivalente a 1.310.720.000 tokens de continuación a 131.072 tokens por paso de optimizador. La fase 2A (mezcla de inyección de capacidades) permanece activa hasta el 65 % del plan; la fuente Nemotron QA (8 % asignado) no estaba disponible al arrancar el run y el cargador la descartó renormalizando los pesos restantes. La etapa 3 extendió el contexto de 2.048 a 4.096 tokens con 50 millones de tokens sobre `codelion/sutra-1B`.

## Capacidades

- Generación de texto base en inglés, sin plantilla de chat ni ajuste de instrucciones.
- Modelado causal de lenguaje con predicción next-token y soporte de procesamiento por lotes en transformers.
- Destilación incorporada de conocimiento de SmolLM2-360M y Qwen3.5-0.8B-Base, orientada a reforzar capacidades de razonamiento y código.
- Mezcla de datos con presencia de código (StarCoder Python, 3 % en las etapas documentadas) y matemáticas (FineMath-4+, 5 %, más Nemotron-CC-Math-v1 en la mezcla de capacidades).
- Ventana de contexto de 4.096 tokens con caché KV por recursión (una ranura por capa efectiva/pasada).
- Soporte de tool calling / function calling: no disponible (modelo base, sin ajuste instructivo).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; sin ajuste para seguir instrucciones.
- Multilingüismo: limitado a inglés según los metadatos de idioma.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Experimentación académica en arquitecturas recurrentes: el modelo sirve como referencia pronta para validar el impacto del bloque compartido de 11 capas con dos pasadas y LoRA de rango 172 frente a un transformer equivalente de 24 capas aisladas.
- Evaluación de compresión paramétrica en el borde: con 75,7 M de parámetros y un repo de 0,3 GB, encaja en dispositivos con memoria muy limitada y permite medir la relación calidad/almacenamiento frente a modelos de 100-200 M convencionales.
- Fine-tuning para tareas específicas de dominio en inglés: al ser base, se puede adaptar con ajuste supervisado a clasificación, extracción de entidades o resúmenes dentro de ventanas de 4.096 tokens.
- Punto de partida de estudios de destilación entre tokenizadores: su pipeline documentado (KL con SmolLM2-360M más supervisión X-Token desde Qwen3.5-0.8B-Base) es replicable como baseline para investigar destilación cross-tokenizer.
- Generación de completados cortos en inglés en entornos de bajo consumo: escenarios de autocompletado de texto, generación de descripciones o plantillas simples donde una ventana de 4.096 tokens es suficiente.
- Benchmarking de código y matemáticas a pequeña escala: la inclusión de StarCoder Python, FineMath-4+ y Nemotron-CC-Math-v1 permite validar hasta qué punto a 75 M parámetros emergen habilidades de código y aritmética básica.
- Validación de infraestructura de despliegue: al requerir muy poca GPU, es útil para probar pipelines de inferencia con vLLM, llama.cpp o TGI antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es la composición de la época final sobre los splits de entrenamiento de HellaSwag, ARC-Easy, ARC-Challenge, PIQA, SciQ y SWAG; no hay puntuaciones de evaluación ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la información proporcionada. Estimación a partir del tamaño: 75,7 M de parámetros equivalen a unos 303 MB en FP32, aproximadamente 151 MB en FP16/BF16 y del orden de 40-80 MB en cuantizaciones de 4-8 bits, más caché KV por pasada recursiva y tokens de contexto (9 cabezas Q, 3 cabezas KV, dimensión 64, una ranura por capa/pasada efectiva).
- GPU recomendadas: el modelo cabe con holgura en cualquier GPU consumer (RTX 4090, RTX 3090, RTX 3060, incluso iGPU y placas con 4-8 GB) y no requiere A100 ni H100. Para entrenamiento o destilación con lotes grandes sí conviene una GPU con ≥16 GB.
- Opciones de despliegue: transformers con `custom_code` (el modelo requiere código personalizado de confianza remota), además de los backends habituales según viabilidad de conversión (vLLM, TGI, llama.cpp, Ollama) — no se documenta soporte verificado en la información disponible.
- Latencia y throughput estimados: no disponibles. A 75,7 M de parámetros y dos pasadas sobre 11 capas compartidas, el coste por token es muy bajo en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No hay datos de rendimiento publicados para establecer comparaciones cuantitativas. Comparativa estructural con alternativas de tamaño parecido:

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cRia-LM-75M | 75,7 M | 4.096 | RRT (13 capas únicas, 24 efectivas) | Apache 2.0 | Hugging Face, transformers con custom_code |
| HuggingFaceTB/SmolLM2-135M | 135 M | 2.048 (en la versión base) | Transformer decoder-only estándar | Apache 2.0 | Hugging Face, transformers, backends estándar |
| Qwen/Qwen3.5-0.8B-Base (profesor) | ~800 M | no disponible en la información | Transformer decoder-only | no disponible en la información | usado como profesor de destilación |
| HuggingFaceTB/SmolLM2-360M | 360 M | no disponible en la información | Transformer decoder-only | no disponible en la información | Hugging Face |

No se conoce el rendimiento comparado en benchmarks de ninguna de estas combinaciones a partir de la información disponible.

## Limitaciones y advertencias

- Modelo base: no está ajustado a instrucciones ni dispone de plantilla de chat; no debe usarse directamente en asistentes conversacionales sin fine-tuning.
- Solo inglés: los metadatos y la model card declaran exclusivamente `en`; cualquier uso en castellano degradará la calidad.
- Ventana de contexto de 4.096 tokens: insuficiente para documentos extensos o conversaciones largas.
- Riesgo de alucinación: con 75,7 M de parámetros y destilación parcial de profesores (1.310.720.000 tokens de continuación en la etapa 2), la fiabilidad factual será limitada y no hay evaluaciones que la acoten.
- Sesgos: no se documentan evaluaciones de sesgo; la mezcla combina datasets educativos en inglés (FineWeb-Edu, DCLM-Edu, Cosmopedia) que suelen heredar sesgos de sus fuentes.
- Caveat de entrenamiento: la fase 2A no incluyó Nemotron QA (8 % previsto y renormalizado), y el checkpoint publicado no completó el presupuesto completo de 2.000 millones de tokens (paró en el paso 10.000, 1,31 mil millones).
- Contaminación de benchmarks: la época final del checkpoint publicado entrena sobre los splits de HellaSwag, ARC-Easy, ARC-Challenge, PIQA, SciQ y SWAG, por lo que cualquier evaluación en esos conjuntos está contaminada y no es válida.
- Código personalizado: requiere `trust_remote_code=True` en transformers, con la implicación de seguridad que conlleva ejecutar código del autor del modelo.
- Licencia Apache 2.0: permite uso comercial con atribución, pero no se documentan garantías ni cláusulas adicionales específicas del modelo.
- Sin datos de cuantización ni de despliegue verificados: la viabilidad en llama.cpp, Ollama, vLLM o TGI no está confirmada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/sz14__cRia-LM-75M
- Visor de arquitectura: https://hfviewer.com/sz14/cRia-LM-75M
- paper X-Token: https://arxiv.org/abs/2605.21699
- paper arXiv:2410.20672: https://arxiv.org/abs/2410.20672
- paper arXiv:2411.09009: https://arxiv.org/abs/2411.09009
- Datasets referenciados en los metadatos: HuggingFaceFW/fineweb-edu, HuggingFaceTB/dclm-edu, HuggingFaceTB/smollm-corpus, HuggingFaceTB/cosmopedia, HuggingFaceTB/finemath, bigcode/starcoderdata, epfml/FineWeb-HQ, wikimedia/wikipedia, nvidia/Nemotron-CC-Math-v1, codelion/sutra-1B
