# Taras-Sambirskiy/iskra-100m

## Resumen

Iskra-100M v0.1 es un modelo de lenguaje decoder-only de aproximadamente 110 millones de parámetros entrenado desde cero (inicialización aleatoria, sin destilación ni pesos de terceros) por Taras-Sambirskiy. Se distribuye como modelo base: continúa texto y no sigue instrucciones de chat; el autor anuncia una versión SFT separada bajo el nombre `iskra-100m-chat`. Es relevante por su transparencia: documenta arquitectura, mezcla de datos, hiperparámetros y evaluación comparada contra GPT-2 124M y SmolLM2-135M con intervalos de error pareados.

La arquitectura es un transformer causal con innovaciones poco habituales en este tamaño: GQA con 9 cabezas de consulta y 3 de clave/valor, QK-norm, una compuerta sigmoide por cabeza sobre la salida de atención y una capa "canon" de mezcla causal por canal de las 4 posiciones previas insertada tras el bloque 9 de 23. Usa tokenizador de SmolLM2 (49.152 tokens) y una ventana de contexto de solo 1.024 tokens, lo que limita su uso práctico a tareas de contexto corto.

El entrenamiento consumió 2.066.743.296 tokens (≈2,07B) en 14.516 pasos sobre una única NVIDIA H100 80GB, con un coste declarado de unos 11 dólares en Modal. La licencia Apache-2.0 cubre pesos y código, aunque los datasets de origen mantienen sus propias licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con GQA, QK-norm, compuerta sigmoide por cabeza y capa canon |
| Parametros totales | 109.858.816 (embeddings de entrada/salida atados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (solo se documenta bf16 en entrenamiento y fp16 en evaluación) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (pesos y código; no relicencia los datasets) |
| Formato de pesos | safetensors, con código de modelado propio (`modeling_iskra.py`) |
| Capas / anchura | 23 capas, d_model 576 |
| Atención | 9 cabezas Q, 3 cabezas KV, dimensión de cabeza 64, RoPE θ = 100.000, QK-norm |
| MLP | SwiGLU, dimensión oculta 1.536 |
| Vocabulario | 49.152 (tokenizador de SmolLM2) |
| Salida | Soft-capping de logits a 20, z-loss 1e-4 durante entrenamiento |
| Tokens de entrenamiento | 2.066.743.296 (≈2,07B) en 14.516 pasos |
| Hardware de entrenamiento | 1× NVIDIA H100 80GB (Modal), bf16 autocast, ≈2,1 horas |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con 23 bloques y anchura 576. La atención usa GQA (9 cabezas de consulta, 3 de clave/valor) con RoPE de θ = 100.000 y normalización de Q y K (QK-norm). Sobre la salida de cada bloque de atención se aplica una compuerta sigmoide por cabeza calculada a partir de la entrada del bloque. Tras el bloque 9 se inserta una capa "canon": una mezcla causal por canal de las 4 posiciones anteriores, aprendida e inicializada a cero, que introduce un componente de convolución causal ligera en la pila. El MLP es SwiGLU con dimensión oculta 1.536. La salida aplica soft-capping de logits a 20 y se entrenó con z-loss de 1e-4.

El entrenamiento se realizó en dos fases con un total de 2.066.743.296 tokens (batch 128 × 1.024). Se usó el optimizador Muon (Newton–Schulz con escalado RMS de Moonlight) para las matrices de peso 2-D y AdamW para el resto, con lr pico de 6e-4, 500 pasos de warmup y un schedule warmup–stable–decay con decaimiento lineal hasta el 10% en el último 15% de pasos. La mezcla principal (≈1,78B tokens) fue: 45% FineWeb-Edu (score ≥ 3), 30% DCLM-baseline 1.0, 15% Cosmopedia v2, 5% FineMath 4+ y 5% UltraData-Code. La fase de decaimiento (≈0,29B tokens) usó 65% Ultra-FineWeb-L3, 30% Cosmopedia v2 y 5% UltraData-Code. No se menciona RLHF ni DPO: es un modelo base sin alineamiento.

## Capacidades

- Generación de texto autoregresiva y continuación de texto en inglés.
- Razonamiento básico de sentido común y comprensión lectora a nivel de modelo de ~100M (ver benchmarks).
- Aritmética y matemáticas elementales, favorecidas por el 5% de FineMath 4+ en la mezcla.
- Generación de código Python, con entrenamiento específico sobre UltraData-Code (niveles L2/L3).
- Capacidad multilingüe: no disponible; la model card declara únicamente inglés.
- Tool calling / function calling: no soportado (modelo base sin SFT).
- Agentes y razonamiento multi-paso: no soportado de forma fiable; sin entrenamiento de instrucciones.
- Modo thinking, visión o audio: no disponibles.
- Contexto máximo de 1.024 tokens, lo que restringe tareas de ventana larga.

## Casos de uso

- Investigación en entrenamiento desde cero: sirve como referencia reproducible de una pipeline completa (datos, Muon, schedule) con un coste de ~11 dólares, útil para estudiar recetas de preentrenamiento a pequeña escala.
- Experimentos de arquitectura: la combinación de GQA, QK-norm, compuerta por cabeza y capa canon permite ablaciones controladas frente a un transformer estándar del mismo tamaño.
- Generación de texto corto y autocompletado: adecuado para continuar fragmentos de menos de 1.024 tokens en inglés, como descripciones, resúmenes de una frase o completado de plantillas.
- Clasificación por continuación (cloze): el modelo se evaluó con MMLU como continuación de texto; puede usarse para puntuar opciones en tareas de elección múltiple mediante log-verosimilitud.
- Filtrado y scoring de datos: útil como modelo pequeño para calcular perplejidad o puntuar calidad de textos en pipelines de curación de datasets.
- Prototipado educativo: su tamaño (0,4 GB de repo) permite ejecutarlo en CPU o en GPUs de gama baja para demostraciones de tokenización, atención y generación.
- Base para SFT ligero: al ser un modelo base Apache-2.0, puede ajustarse con instrucciones para tareas acotadas, siempre que se acepte la ventana de 1.024 tokens.

## Benchmarks y rendimiento

Evaluación zero-shot con lm-evaluation-harness 0.4.8, fp16 en una Kaggle T4, mismos ajustes para ambos modelos (acc_norm donde se indica; MMLU como continuación de texto).

| Tarea | Métrica | Iskra-100M | SE | GPT-2 124M | SE |
|---|---|---:|---:|---:|---:|
| hellaswag | acc_norm | 0.3106 | 0.0046 | 0.3117 | 0.0046 |
| arc_easy | acc_norm | 0.4301 | 0.0102 | 0.3965 | 0.0100 |
| arc_challenge | acc_norm | 0.2551 | 0.0127 | 0.2261 | 0.0122 |
| piqa | acc_norm | 0.6170 | 0.0113 | 0.6230 | 0.0113 |
| winogrande | acc | 0.5130 | 0.0140 | 0.5130 | 0.0140 |
| openbookqa | acc_norm | 0.3280 | 0.0210 | 0.2740 | 0.0200 |
| mmlu_continuation | acc | 0.2584 | 0.0037 | 0.2538 | 0.0037 |

Media de las 7 tareas: 0.388 para Iskra-100M frente a 0.371 para GPT-2 124M.

Comparación pareada (puntos × 100; victoria/derrota si |diferencia| ≥ 2 SE pareados):

| vs Iskra-100M v0.1 | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | WinoGrande | OpenBookQA | MMLU (cloze) | Media (7) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GPT-2 124M | −0,1 ± 0,4 (empate) | +3,4 ± 0,9 (victoria) | +2,9 ± 1,2 (victoria) | −0,6 ± 0,9 (empate) | +0,0 ± 1,7 (empate) | +5,4 ± 1,6 (victoria) | +0,5 ± 0,3 (empate) | +1,63 ± 0,43 (victoria, z = 3,8) |
| SmolLM2-135M | −12,0 ± 0,4 (derrota) | −15,5 ± 1,0 (derrota) | −4,2 ± 1,2 (derrota) | −6,9 ± 1,0 (derrota) | −1,7 ± 1,8 (empate) | −0,4 ± 1,8 (empate) | −4,1 ± 0,3 (derrota) | −6,39 ± 0,46 (derrota, z = −14,0) |

Comparación indicativa con GPT-3 Small (125M, cifras publicadas por OpenAI, harness distinto, sin error pareado):

| Modelo (tokens de entrenamiento) | HellaSwag | PIQA | ARC-Easy | ARC-Challenge | OpenBookQA | WinoGrande | Media (6) |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-3 Small (300B), publicado | 0.337 | 0.646 | 0.436 | 0.266 | 0.356 | 0.520 | 0.427 |
| Iskra-100M v0.1 (2,07B), harness propio | 0.293 | 0.634 | 0.480 | 0.212 | 0.196 | 0.513 | 0.388 |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,22 GB en fp16/bf16 (109,9M parámetros × 2 bytes) más overhead de activaciones y caché KV; en la práctica cabe en cualquier GPU con ≥1 GB.
- Cuantización: no se documentan ficheros GGUF ni cuantizaciones publicadas; habría que generarlas a partir de los safetensors.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, T4, incluso iGPU con suficiente memoria compartida); para entrenamiento se usó una H100 80GB.
- Cabe en GPU consumer: sí, con margen amplio; también es viable en CPU para inferencia de baja concurrencia.
- Opciones de despliegue: transformers con `trust_remote_code=True` (obligatorio por la arquitectura personalizada en `modeling_iskra.py`); vLLM, TGI, llama.cpp u Ollama requerirían portar el código de modelado, ya que la arquitectura no es estándar.
- Latencia y throughput: no disponibles; el autor no publica mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tokens de entrenamiento | Media 7 tareas (harness propio) | Licencia | Disponibilidad de pesos |
|---|---:|---:|---:|---:|---|---|
| Iskra-100M v0.1 | 109,9M | 1.024 | 2,07B | 0.388 | Apache-2.0 | Sí (safetensors + código) |
| GPT-2 124M | 124M | 1.024 | No disponible | 0.371 | MIT (pesos públicos) | Sí |
| SmolLM2-135M | 135M | 8.192 | ≈2T | ≈0,452 (implícito: +6,39 puntos sobre Iskra) | Apache-2.0 | Sí |
| GPT-3 Small 125M | 125M | 2.048 | 300B | 0.427 (media de 6, harness de OpenAI) | No pública | No |

Iskra-100M supera a GPT-2 124M en media con 16 veces menos tokens de entrenamiento, pero queda claramente por debajo de SmolLM2-135M, que usa un contexto ocho veces mayor y unos 1.000 veces más tokens.

## Limitaciones y advertencias

- Modelo base sin SFT ni alineamiento: no sigue instrucciones, no mantiene formato de chat y puede producir continuaciones incoherentes o tóxicas.
- Ventana de contexto de solo 1.024 tokens: inadecuado para documentos largos, conversaciones multi-turno o RAG con contexto extenso.
- Solo inglés: no hay evidencia de competencia en castellano u otros idiomas.
- Riesgo elevado de alucinación y de errores factuales, propio de un modelo de 110M entrenado con 2B tokens.
- Arquitectura personalizada: requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar `modeling_iskra.py` antes de usarlo en producción.
- Sin soporte documentado en vLLM, llama.cpp u Ollama; el despliegue estándar pasa por transformers, con menor throughput.
- Licencia Apache-2.0 sobre pesos y código, pero los datasets subyacentes (FineWeb-Edu, DCLM, Cosmopedia, FineMath, UltraData-Code, Ultra-FineWeb) mantienen sus propias licencias; FineWeb-Edu y DCLM derivan de Common Crawl y están sujetos a sus términos de uso.
- Sin datos publicados sobre sesgos, robustez adversarial ni comportamiento en dominios sensibles.
- El checkpoint es la versión v0.1; el autor anuncia una versión chat que aún no está disponible en la información consultada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Taras-Sambirskiy/iskra-100m
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset DCLM-baseline 1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset SmolLM corpus (Cosmopedia v2): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset UltraData-Code: https://huggingface.co/datasets/openbmb/UltraData-Code
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Paper GPT-3 (referencia de comparación): https://arxiv.org/abs/2005.14165
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
