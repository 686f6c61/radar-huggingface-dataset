# SLM-Records/Unluckyexe__gibc-v2-lm

## Resumen

gibc-v2-lm es un modelo de lenguaje base de 49,8 millones de parametros entrenado desde cero (inicializacion aleatoria, tokenizador propio, sin modelo profesor ni destilacion) por el autor SLM-Records. Se desarrollo para la Global Innovation Build Challenge V2, en la pista de desarrollo de LLM fundacionales con limite de 50 millones de parametros, y se publica bajo licencia Apache 2.0 con pesos en safetensors y codigo de modelo incluido en el repositorio.

El modelo emplea una arquitectura transformer de 14 capas y 512 dimensiones, con atencion de cabezas agrupadas (GQA, 8 cabezas de consulta y 4 de clave/valor), RoPE, QK-norm, conexiones residuales tipo U-Net y valor residual al estilo ResFormer. El contexto maximo es de 1.024 tokens y el tokenizador es un BPE byte-level propio de 32.768 entradas.

Su relevancia es metodologica: demuestra un entrenamiento completo de 20.000 millones de tokens en 8,58 horas de H100, con receta optimizada mediante un barrido de ablaciones de 12 brazos, usando Muon en matrices de bloque y AdamW en embeddings y normas. Es un modelo base sin ajuste a instrucciones, orientado a experimentacion, investigacion educativa y despliegue en entornos muy restringidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm RMSNorm, sin sesgos |
| Parametros totales | 49.822.228 (embeddings y cabeza atados, contados una vez); 33.045.012 sin embeddings |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; el autor no documenta cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32), final.pt (checkpoint crudo de PyTorch con el state_dict y model_cfg) |

Detalles arquitectonicos adicionales: 14 capas, d_model de 512, MLP de 1.536 con ReLU al cuadrado, 8 cabezas de consulta y 4 de clave/valor con dimension de cabeza de 64, RoPE con base 10.000, QK-norm, conexiones de salto U-Net entre la capa i y la 13 - i, valor residual ResFormer y logit softcap de 15. Embedding de 32.768 x 512 atado a la cabeza de salida. Requiere `trust_remote_code=True` y el archivo `modeling_gibc.py`.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de 14 capas y 512 dimensiones de modelo, con normalizacion RMSNorm previa a cada subcapa y sin terminos de sesgo. La atencion usa GQA con 8 cabezas de consulta y 4 de clave/valor (dimension de cabeza 64), RoPE de base 10.000 y QK-norm. El MLP tiene dimension intermedia de 1.536 con activacion ReLU al cuadrado. Incluye conexiones de salto simetricas tipo U-Net entre capas (la capa i recibe residual de la 13 - i), valor residual ResFormer en la atencion y un logit softcap de 15.

El entrenamiento se realizo integramente desde cero con inicializacion aleatoria y un tokenizador BPE byte-level propio de 32.768 entradas entrenado sobre una muestra de 3 GB de la mezcla de datos. Se procesaron 20.000 millones de tokens en 38.146 pasos de 524.288 tokens, consumiendo 8,58 horas de H100, mas 5,23 horas en un barrido de ablaciones de 12 brazos a 1B de tokens que fijo la receta. El optimizador combina Muon (lr 0,02, weight decay 0,01) en matrices de bloque y AdamW (lr 3e-3) en embeddings, normas y escalares, con un calendario warmup-stable-decay (1 % de warmup, decaimiento lineal hasta 0 en el ultimo 35 %). La composicion de datos en la fase principal (13B tokens) es 60 % FineWeb-Edu, 30 % DCLM-baseline, 5 % FineMath y 5 % FinePDFs; en la fase de decaimiento (7B tokens) es 60 % FineWeb-Edu int_score>=4, 22,5 % FineMath, 7,5 % FineWeb-Edu, 5 % DCLM y 5 % Wikipedia en ingles. Se aplico descontaminacion eliminando todo documento con solapamiento de 13-gramas con WikiText-103 (4.969 documentos) y 16 articulos de Wikipedia.

## Capacidades

- Generacion de texto continuando una secuencia: es un modelo base sin ajuste a instrucciones ni a chat.
- Razonamiento basico y respondizacion ante preguntas simples en contexto, con resultados limitados en tareas de conocimiento general.
- Capacidad aritmetica elemental evaluada con ArithMark (40,20 % en ArithMark-3.0 en 0-shot).
- Comprension de sentido comun limitada: PIQA 60,28 %, HellaSwag 31,87 % y ARC-Challenge 26,11 % (acc_norm, 0-shot).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidad especial: no dispone de modo thinking, vision ni audio. El tokenizador anade `<|bos|>` (id 0) por defecto y las puntuaciones mejoran cuando se incluye. El modelo no implementa cache KV, por lo que `generate()` de `transformers` no esta cableado y la generacion debe hacerse con un bucle manual.

## Casos de uso

- Investigacion academica sobre recetas de entrenamiento: permite reproducir y comparar una receta completa de 20B de tokens en menos de 9 horas de H100, con logs, ablaciones y JSON de evaluacion publicados en el repositorio de GitHub.
- Educacion y ensenanza de fundamentos de LLM: el modelo es autosuficiente (codigo de modelo, tokenizador propio y checkpoint en el mismo repositorio) y permite estudiar desde la inicializacion hasta la evaluacion sin depender de pesos preentrenados de terceros.
- Prototipado de pipelines de evaluacion: su contexto de 1.024 tokens y sus pesos fp32 lo hacen util como objeto de prueba para validar integraciones con lm-evaluation-harness 0.4.13, comparando resultados con el coche de referencia.
- Experimentos de arquitectura: las conexiones U-Net, el valor residual ResFormer y el logit softcap facilitan estudios de ablacion sobre componentes no estandar en un presupuesto de computo muy bajo.
- Generacion de texto continuo en entornos de bajo consumo: al caber en memoria de una GPU de consumo y admitir ejecucion en CPU, sirve para demos locales de continuacion de texto y generacion determinista con argmax.
- Base para ajuste fino de bajo presupuesto: al ser un modelo base de 50M parametros bajo Apache 2.0, se puede ajustar con LoRA o fine-tuning completo en una unica GPU para tareas de dominio estrecho, como clasificacion o continuacion especializada.
- Analisis de eficiencia de optimizadores: la combinacion Muon + AdamW y el calendario warmup-stable-decay documentados ofrecen un punto de referencia para comparar tecnicas de optimizacion en escalas pequenas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| HellaSwag | acc_norm (0-shot) | 31,87 ± 0,47 |
| ARC-Easy | acc_norm / acc (0-shot) | 47,85 ± 1,03 / 55,18 ± 1,02 |
| ARC-Challenge | acc_norm / acc (0-shot) | 26,11 ± 1,28 / 22,10 ± 1,21 |
| PIQA | acc_norm / acc (0-shot) | 60,28 ± 1,14 / 61,92 ± 1,13 |
| WinoGrande | acc (0-shot) | 51,62 ± 1,40 |
| ArithMark-3.0 | acc_norm / acc (0-shot) | 40,20 ± 1,55 / 40,20 |
| ArithMark-2.0 | acc (0-shot) | 36,80 ± 0,96 |
| WikiText-103 (test) | perplejidad por palabra | 39,42 |

Los resultados declarados por el autor proceden de lm-evaluation-harness 0.4.13 con `add_bos_token=True` y autocast en bf16. El autor indica que una ejecucion estandar en fp32 con `lm_eval --model hf` sobre este repositorio reproduce las cifras en un margen de 0,25 puntos (HellaSwag 31,89, ARC-E 47,85, ARC-C 26,19, PIQA 60,45 acc_norm). Todas las metricas del model-index figuran como no verificadas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 200 MB para 49,8M de parametros, mas activaciones; el repositorio completo ocupa 0,4 GB.
- En cuantizacion a 8 bits o 4 bits el modelo descenderia a decenas de MB, aunque el autor no publica pesos cuantizados ni resultados con esa configuracion.
- Cabe holgadamente en cualquier GPU de consumo, desde tarjetas de 4 GB hasta RTX 4090, y tambien en CPU.
- No requiere GPU de centro de datos: una A100 o H100 es innecesaria para inferencia, solo se usaron para el entrenamiento (8,58 H100-horas).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (unico metodo documentado), bucle manual de muestreo o `scripts/demo.py` del repositorio de GitHub. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; al no implementar cache KV, `generate()` no esta operativo.
- Latencia y throughput estimados: no disponible. El contexto de 1.024 tokens limita la longitud de las secuencias generadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| gibc-v2-lm | 49,8M | 1.024 tokens | Apache 2.0 | Entrenado desde cero en 20B tokens; solo ingles; sin cache KV |
| Modelos de 50M tipo GPT-2 pequeno | ~124M (GPT-2 small) | 1.024 tokens | MIT (GPT-2) | No disponible en la informacion proporcionada una comparativa de rendimiento con este modelo |
| SmolLM-135M | 135M | no disponible | Apache 2.0 | Alternativa de la misma categoria de modelo pequeno; datos de comparativa no disponibles |

No se dispone de datos comparativos publicados en la informacion proporcionada que enfrenten gibc-v2-lm con alternativas de su mismo rango de parametros en los mismos benchmarks; la comparativa se limita a tamano, contexto y licencia.

## Limitaciones y advertencias

- Es un modelo base sin ajuste a instrucciones: no responde a peticiones, no sigue instrucciones y no mantiene conversaciones de chat.
- Rendimiento bajo en tareas de sentido comun y conocimiento general (HellaSwag 31,87 %, ARC-Challenge 26,11 %), muy por debajo de modelos preentrenados de tamano similar con mayores presupuestos de computo.
- Riesgo alto de alucinacion: al ser un modelo de 50M parametros con 20B tokens de entrenamiento y sin RLHF ni DPO, la generacion puede ser incoherente fuera de continuaciones cortas y frecuentes.
- Solo admite ingles; no hay soporte multilingue.
- Contexto de 1.024 tokens: insuficiente para documentos largos, conversaciones multi-turno extensas o tareas de recuperacion con muchos pasajes.
- Sin cache KV ni `generate()` cableado: la inferencia debe implementarse con un bucle manual, lo que limita la productividad y el soporte en frameworks estandar.
- No se documentan cuantizaciones oficiales ni compatibilidad con motores de inferencia optimizados (vLLM, llama.cpp, TGI).
- Las metricas del model-index estan marcadas como no verificadas por el autor; la descontaminacion de ArithMark no se midio (es sintetico y no se filtro).
- Licencia Apache 2.0: permite uso comercial con atribucion y conservando avisos de licencia, pero el modelo se publica como experimento de investigacion y el autor no ofrece garantias de idoneidad para produccion.
- Requiere `trust_remote_code=True` para cargar el codigo de modelo incluido en el repositorio, lo que implica ejecutar codigo de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/Unluckyexe__gibc-v2-lm
- Repositorio del autor con pesos: https://huggingface.co/Unluckyexe/gibc-v2-lm
- Codigo, logs de entrenamiento, ablaciones y evaluaciones: https://github.com/Unluckyathecking/gibc-v2-lm
- Convocatoria Global Innovation Build Challenge V2: https://gibc-v2.devpost.com/
- Datasets citados: HuggingFaceFW/fineweb-edu, mlfoundations/dclm-baseline-1.0-parquet, HuggingFaceTB/finemath, HuggingFaceFW/finepdfs, wikimedia/wikipedia
- Benchmarks utilizados por el autor: Rowan/hellaswag, allenai/ai2_arc, ybisk/piqa, AxiomicLabs/ArithMark-3.0
