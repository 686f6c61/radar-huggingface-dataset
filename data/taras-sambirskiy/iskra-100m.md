# Taras-Sambirskiy/iskra-100m

## Resumen

Iskra-100M v0.1 es un modelo de lenguaje decoder-only de aproximadamente 110 millones de parametros entrenado desde cero (inicializacion aleatoria, sin destilacion ni pesos heredados de otro modelo) por Taras-Sambirskiy. Se publica como modelo base: continua texto y no sigue instrucciones de chat; el autor anuncia una version SFT separada bajo el nombre `iskra-100m-chat`. Su relevancia es principalmente metodologica: documenta de forma transparente un ciclo completo de preentrenamiento de bajo coste (unas 2,1 horas en una H100 80GB, con un coste declarado de unos 11 dolares de computo en Modal).

La arquitectura es custom y combina atencion con GQA (9 cabezas de query, 3 de key/value, dimension de cabeza 64), RoPE con theta 100.000, QK-norm, una compuerta sigmoid por cabeza sobre la salida de atencion y una "canon layer" (mezcla causal por canal de las 4 posiciones anteriores, inicializada a cero) tras el bloque 9 de 23. El MLP es SwiGLU con hidden 1.536 y las embeddings de entrada y salida estan atadas. El contexto es de solo 1.024 tokens y el vocabulario de 49.152 entradas (tokenizer de SmolLM2).

El entrenamiento consumio 2.066.743.296 tokens (unos 2,07B) en 14.516 pasos con batches de 131.072 tokens, usando Muon para las matrices 2D y AdamW para el resto. Es, por tanto, un modelo muy por debajo de los presupuestos de tokens modernos (Chinchilla sugeriria del orden de 20 tokens por parametro) y su rendimiento queda en linea con GPT-2 124M y por detras de modelos pequenos recientes como SmolLM2-135M. Encaja en la categoria de "small language model" para investigacion, experimentacion arquitectonica y fine-tuning educativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only custom (GQA, RoPE, QK-norm, compuerta de atencion por cabeza, canon layer, SwiGLU) |
| Parametros totales | 109.858.816 (embeddings de entrada/salida atadas) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en bf16/fp; no se documentan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 (pesos y codigo; no relicencia los datasets de entrenamiento) |
| Formato de pesos | safetensors (repo de 0,4 GB), requiere `trust_remote_code=True` por el codigo custom `modeling_iskra.py` |

## Arquitectura y entrenamiento

El modelo tiene 23 capas con d_model 576, MLP SwiGLU de hidden 1.536 y atencion con 9 cabezas de query y 3 de key/value (GQA), dimension de cabeza 64, RoPE con theta 100.000 y QK-norm. Dos elementos son poco habituales en modelos de este tamano: una compuerta sigmoid por cabeza aplicada a la salida de atencion y calculada a partir de la entrada del bloque, y una "canon layer" tras el bloque 9 que realiza una mezcla causal por canal de las 4 posiciones anteriores con pesos aprendidos e inicializados a cero. La salida aplica soft-capping de logits a 20 y se entreno con z-loss de 1e-4. Al ser una arquitectura custom, la carga exige `trust_remote_code=True`.

El preentrenamiento uso 2.066.743.296 tokens en 14.516 pasos (batch efectivo de 131.072 tokens), con optimizador Muon (Newton-Schulz con escalado RMS estilo Moonlight) para matrices 2D y AdamW para el resto, learning rate pico 6e-4, 500 pasos de warmup y schedule warmup-stable-decay con decaimiento lineal al 10% en el ultimo 15% de pasos. Se ejecuto en bf16 con autocast en una unica NVIDIA H100 80GB en Modal durante aproximadamente 2,1 horas. Los datos se organizaron en dos fases: una fase principal (unos 1,78B tokens) con FineWeb-Edu con edu score >= 3 al 45%, DCLM-baseline 1.0 al 30%, Cosmopedia v2 al 15%, FineMath 4+ al 5% y UltraData-Code (Python, niveles L2/L3) al 5%; y una fase de decay (unos 0,29B tokens) compuesta al 65% por Ultra-FineWeb-L3, 30% Cosmopedia v2 y 5% UltraData-Code. No se documenta RLHF ni DPO: es un modelo puramente preentrenado.

## Capacidades

- Generacion de texto por continuacion: completa prompts y documentos en ingles; no esta alineado para seguir instrucciones.
- Razonamiento basico y conocimiento factual limitado, consecuencia directa de un presupuesto de entrenamiento de solo ~2B tokens.
- Capacidad incipiente de codigo en Python, gracias al 5% de UltraData-Code en ambas fases.
- Capacidad incipiente de matematicas, por el 5% de FineMath 4+ en la fase principal.
- No soporta tool calling ni function calling: no hay entrenamiento ni formato de herramientas.
- No soporta agentes ni razonamiento multi-paso de forma fiable.
- Multilingue: no; solo ingles.
- Capacidades especiales: ninguna (sin modo thinking, sin vision, sin audio); el modo de uso es continuacion de texto con los valores por defecto de `generation_config.json` (temperatura 0,7, top-p 0,9, penalizacion de repeticion 1,15 y prohibicion de 3-gramas repetidos).

## Casos de uso

- Investigacion sobre preentrenamiento de modelos pequenos: sirve como referencia reproducible de un pipeline completo (datos, Muon + AdamW, schedule WSD) con coste de computo documentado de unos 11 dolares, util para estudiar el efecto del presupuesto de tokens y de decisiones arquitectonicas concretas.
- Experimentacion arquitectonica: la canon layer y la compuerta de atencion por cabeza son piezas poco comunes que se pueden ablacionar o trasplantar a otros modelos pequenos para medir su impacto con presupuestos asequibles.
- Punto de partida para fine-tuning: al ser un base model Apache-2.0 de 110M parametros, es un candidato razonable para SFT ligero en tareas acotadas de dominio (clasificacion de texto, continuacion de plantillas) en una unica GPU de consumo.
- Generacion de texto de hobby y demos: continuacion de recetas, descripciones o parrafos cortos en ingles con fines ilustrativos, siempre con revision humana.
- Educacion: material didactico para explicar tokenizacion, GQA, RoPE, Muon o schedules de learning rate a partir de un modelo cuyo codigo y datos estan publicados.
- Pruebas de infraestructura de inferencia: su tamano (0,4 GB en safetensors) permite validar pipelines de carga con `trust_remote_code` y de generacion en entornos con recursos muy limitados.
- Baseline en evaluaciones internas: comparar arquitecturas custom contra GPT-2 124M con lm-evaluation-harness bajo ajustes identicos.

## Benchmarks y rendimiento

Evaluacion zero-shot con lm-evaluation-harness 0.4.8, fp16 en una Kaggle T4, `acc_norm` donde se indica y MMLU como continuacion de texto de la respuesta:

| Tarea | Metrica | Iskra-100M | SE | GPT-2 124M | SE |
|---|---|---:|---:|---:|---:|
| hellaswag | acc_norm | 0,3106 | 0,0046 | 0,3117 | 0,0046 |
| arc_easy | acc_norm | 0,4301 | 0,0102 | 0,3965 | 0,0100 |
| arc_challenge | acc_norm | 0,2551 | 0,0127 | 0,2261 | 0,0122 |
| piqa | acc_norm | 0,6170 | 0,0113 | 0,6230 | 0,0113 |
| winogrande | acc | 0,5130 | 0,0140 | 0,5130 | 0,0140 |
| openbookqa | acc_norm | 0,3280 | 0,0210 | 0,2740 | 0,0200 |
| mmlu_continuation | acc | 0,2584 | 0,0037 | 0,2538 | 0,0037 |

Media sobre las 7 tareas: 0,388 para Iskra-100M frente a 0,371 para GPT-2 124M. El propio autor advierte que la mayoria de diferencias por tarea estan dentro del margen de error: HellaSwag, PIQA, WinoGrande y MMLU son empates, y solo ARC-Easy (+3,4 puntos) supera dos errores estandar de la diferencia. Como referencia externa, SmolLM2-135M alcanza HellaSwag 0,431 en el mismo harness, muy por encima de Iskra-100M.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 0,4 GB en safetensors; en bf16/fp16 la inferencia cabe holgadamente en 1-2 GB de VRAM incluyendo overhead de activaciones con contexto de 1.024 tokens.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; el autor lo evaluo en una Kaggle T4 y entreno en una H100 80GB, pero el modelo no necesita hardware de datacenter.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo recientes (RTX 3060 en adelante, e incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via soportada; no se documentan conversiones a GGUF, vLLM, TGI ni Ollama, y la arquitectura custom complica dichas conversiones sin trabajo adicional. No se soportan batches con padding: usar batch size 1 o entradas de igual longitud.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HellaSwag (acc_norm) | Media 7 tareas | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Iskra-100M v0.1 | 109,9M | 1.024 | 0,3106 | 0,388 | Apache-2.0 | Hugging Face |
| GPT-2 124M | 124M | 1.024 | 0,3117 | 0,371 | MIT (pesos publicados por OpenAI) | Hugging Face |
| SmolLM2-135M | 135M | 8.192 | 0,431 | no disponible en esta ficha | Apache-2.0 | Hugging Face |

Iskra-100M iguala a GPT-2 124M en la media de las 7 tareas evaluadas y queda claramente por detras de SmolLM2-135M, que se entreno con un presupuesto de tokens muy superior y ofrece un contexto ocho veces mayor. La comparacion con SmolLM2 es la mas informativa sobre el coste de entrenar con solo ~2B tokens.

## Limitaciones y advertencias

- Modelo pequeno entrenado con solo ~2B tokens: afirma hechos incorrectos con seguridad y tiene razonamiento debil.
- Tendencia a repetirse; los valores por defecto de generacion (temperatura 0,7, top-p 0,9, penalizacion de repeticion 1,15, prohibicion de 3-gramas repetidos) la reducen pero no la eliminan.
- Es un modelo base: continua texto, no sigue instrucciones y no tiene ajuste de seguridad.
- Solo ingles; contexto de 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- No soporta batches con padding.
- Los datos de entrenamiento derivan de web (FineWeb-Edu y DCLM provienen de Common Crawl) y pueden contener sesgos y contenido ofensivo que el modelo puede reproducir.
- La licencia Apache-2.0 cubre pesos y codigo, pero no relicencia los datasets; FineWeb-Edu y DCLM estan ademas sujetos a los terminos de uso de Common Crawl.
- Uso previsto por el autor: investigacion y educacion, generacion de hobby y punto de partida para fine-tuning. No apto para consultas factuales, asesoramiento medico, legal o financiero ni decisiones sobre personas.
- La carga requiere `trust_remote_code=True` y ejecutar codigo del autor (`modeling_iskra.py`); conviene revisarlo antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Taras-Sambirskiy/iskra-100m
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset DCLM-baseline 1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset SmolLM corpus (Cosmopedia v2): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset UltraData-Code: https://huggingface.co/datasets/openbmb/UltraData-Code
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
