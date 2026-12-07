# OpenSML/OpenSML-Base-175M

## Resumen

OpenSML-Base-175M es un modelo de lenguaje causal en ingles de 175.611.648 parametros, entrenado desde inicializacion aleatoria por William Zebrowski bajo el sello OpenSML. Es un modelo base (pretrained) pensado para completar texto y servir como punto de partida para ajuste fino posterior; de hecho, es el ancestro del modelo instruido OpenSML-JSONLite-175M-Instruct. Resuelve el problema de disponer de un modelo pequeno, totalmente reproducible y entrenado desde cero sobre texto educativo, con pesos abiertos y un runner nativo incluido.

La arquitectura es un transformer decoder-only de 24 capas con anchura oculta de 768, FFN de 2.048, atencion GQA (12 cabezas de consulta y 4 de clave/valor), RMSNorm, normalizacion de Q/K, RoPE con base 10.000, MLP SwiGLU y embeddings atados. La longitud de contexto es de 2.048 tokens y el vocabulario es un BPE byte-level congelado de 32.000 tokens. Los pesos publicados estan en BF16 sin cuantizar en safetensors, y la libreria de referencia es MLX, con runtime verificado en Apple Silicon macOS.

Su relevancia actual es doble: por un lado, documenta con detalle inusual el proceso de entrenamiento (17.300.111.360 posiciones de token procesadas, mezcla de corpus con pesos explicitos, curva de perdida y evaluacion por fuente); por otro, demuestra pretraining distribuido en un cluster de cinco Mac Apple Silicon con Thunderbolt/RDMA, un escenario poco habitual en la literatura. No obstante, es un modelo base sin alineacion, sin plantilla de chat y con soporte unicamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con GQA, RMSNorm, Q/K normalization, RoPE (base 10.000), SwiGLU y embeddings atados |
| Parametros totales | 175.611.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible; los pesos publicados son BF16 sin cuantizar y no se han validado exportaciones cuantizadas |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, unico archivo `model.safetensors`); libreria MLX |
| Capas | 24 |
| Anchura oculta / FFN | 768 / 2.048 |
| Cabezas de atencion | 12 query / 4 KV, dimension de cabeza 64 |
| Vocabulario | 32.000 tokens, BPE byte-level congelado |
| Tokens de pretraining | 17.300.111.360 posiciones de token |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only clasica con varias decisiones modernas: atencion con query grouping (GQA) de 12 cabezas de consulta y 4 de clave/valor con dimension de cabeza 64, normalizacion RMSNorm y normalizacion adicional de Q/K, codificacion posicional RoPE con base 10.000, MLP SwiGLU, sesgos lineales desactivados y embeddings de entrada/salida atados. El tokenizador es un BPE byte-level congelado de 32.000 tokens reutilizado del tokenizador OpenSML anterior; sus IDs estructurales son pad 0, fin de documento 1, inicio de turno 2 y fin de turno 3, aunque el runner base trabaja con texto crudo sin plantilla. Los pesos de OpenSML-150M no se usaron para inicializar este modelo.

El pretraining se realizo desde inicializacion aleatoria con prediccion de siguiente token sobre una mezcla configurada de corpus educativos: FineWeb-Edu (50%), DCLM-Edu (18%), English FineWiki (13%), Cosmopedia v2 (9%) y un espejo de texto educativo de Python (10%). Estos porcentajes son pesos de muestreo de tokens, no cuotas de documentos unicos. El entrenamiento se ejecuto en un cluster de cinco Mac Apple Silicon con Thunderbolt/RDMA, usando AdamW con betas (0,9, 0,95), epsilon 1e-8, weight decay 0,1, gradient clipping 1,0 y pesos maestros y momentos en FP32. El LR pico nominal fue 3e-4, con un controlador de meseta adaptativo que lo limita; en el checkpoint seleccionado la tasa efectiva es 3,221225472e-5 tras nueve reducciones. La validacion se midio cada 50M tokens con paciencia de 12 evaluaciones, cooldown de 10 y delta minimo de 0,002. El checkpoint publicado procesa 17,30B posiciones; la model card aclara explicitamente que no se reclama una ejecucion completa de 30B.

## Capacidades

- Generacion de texto por completado de prefijo: el runner nativo recibe un prefijo en texto crudo y devuelve su continuacion, sin plantilla de chat.
- Decodificacion greedy por defecto y muestreo opcional con temperatura y semilla (`--temperature 0.7 --seed 42`).
- Salida en formato JSON maquina-legible mediante `--prompt-file prompt.txt --json`.
- Capacidad de ajuste fino: al ser un modelo base, esta pensado como punto de partida para SFT, adaptadores o entrenamiento adicional.
- Razonamiento basico y conocimiento factual derivado del corpus educativo, Wikipedia y Cosmopedia, sin alineacion ni modo de pensamiento.
- Generacion de codigo Python limitada, fruto del 10% de texto educativo de Python en la mezcla; no es un modelo especializado en codigo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el modelo solo declara ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Completado de texto educativo: dado un prefijo como "Plants need sunlight because", el modelo genera continuaciones coherentes gracias a su entrenamiento mayoritario sobre FineWeb-Edu y DCLM-Edu; util para prototipos de asistentes de estudio.
- Punto de partida para ajuste fino supervisado: equipos que quieran entrenar un modelo pequeno de dominio especifico pueden partir de estos pesos BF16 e introducir su propio SFT, como hizo el autor con OpenSML-JSONLite-175M-Instruct.
- Experimentacion academica en Apple Silicon: el runner nativo y el soporte MLX permiten reproducir inferencia en un Mac sin GPU dedicada, lo que facilita docencia e investigacion sobre modelos pequenos.
- Generacion de texto en pipelines offline: el runner funciona sin conexion tras descargar artefactos y dependencias, adecuado para entornos aislados o con requisitos de privacidad.
- Estudio de dinamicas de pretraining: la documentacion de curvas de perdida, pesos de mezcla y controlador de LR lo convierte en una referencia para investigar recetas de entrenamiento a pequena escala.
- Generacion de borradores de codigo Python simple: por su componente de Python educativo, puede completar fragmentos o docstrings en prototipos, siempre con revision humana y sin expectativas de calidad de produccion.
- Evaluacion comparativa de tokenizadores y arquitecturas: su vocabulario congelado de 32.000 tokens y su configuracion GQA permiten estudios controlados frente a otros modelos pequenos.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks downstream verificados para este hash de pesos. Si publica metricas de perdida y perplejidad sobre un panel fijo de validacion:

| Metrica | Valor |
|---|---|
| Perdida de validacion de documento fija | 2,5563359552 |
| Perplejidad | 12,8885 |
| Perdida FineWeb-Edu | 2,9417 |
| Perdida DCLM-Edu | 2,9943 |
| Perdida FineWiki | 1,9878 |
| Perdida Cosmopedia | 1,7874 |
| Perdida Python | 1,2725 |

El panel fijo consta de 32 lotes por fuente, tamano de lote 2, cinco fuentes y secuencias de 2.048 tokens; la perdida agregada sigue la mezcla de entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, y el autor advierte que las puntuaciones de otros checkpoints OpenSML no deben atribuirse a este artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 175,6M parametros en BF16, los pesos ocupan aproximadamente 0,35 GB; con cache KV para 2.048 tokens el consumo es de pocos cientos de MB adicionales. En cuantizaciones de 8 o 4 bits el peso bajaria a unos 0,18 GB o 0,09 GB, pero no se han validado exportaciones cuantizadas.
- GPU recomendadas: el runtime verificado es Apple Silicon macOS con MLX 0.32.3 y Python 3.11; no se ha validado CUDA ni CPU-only.
- Cabe en GPU de consumo: si, en cualquier GPU moderna por capacidad de memoria, aunque el soporte oficial solo cubre Apple Silicon; en Mac equivale a cualquier chip de la familia M.
- Opciones de despliegue: runner nativo incluido (`inference.py`) sobre MLX; no es compatible con `transformers.AutoModel` ni con `mlx_lm.load` por su arquitectura personalizada, por lo que vLLM, llama.cpp, Ollama y TGI no estan soportados segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OpenSML-Base-175M | 175,6M | 2.048 | no disponible | Hugging Face, MLX | Base sin alinear, solo ingles, runner nativo |
| SmolLM-135M (HuggingFaceTB) | 135M | 2.048 | Apache 2.0 | Hugging Face, transformers | Modelo pequeno ampliamente adoptado, ecosistema estandar |
| SmolLM2-135M (HuggingFaceTB) | 135M | 8.192 | Apache 2.0 | Hugging Face, transformers | Sucesor con contexto mayor y mejoras de entrenamiento |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Hugging Face, transformers | Mayor tamano y contexto, multilingue |

La comparacion con SmolLM y SmolLM2 es la mas directa por tamano y por compartir parte del corpus (smollm-corpus). OpenSML-Base-175M ofrece menor contexto (2.048 frente a 8.192 de SmolLM2) y un ecosistema de despliegue mucho mas restringido (solo MLX), a cambio de una documentacion de entrenamiento excepcionalmente detallada. No se dispone de comparaciones de rendimiento downstream verificadas.

## Limitaciones y advertencias

- Es un modelo base sin alineacion: no sigue instrucciones, no tiene plantilla de chat y no debe usarse directamente como asistente conversacional.
- Solo soporta ingles; el rendimiento en otros idiomas no esta validado y previsiblemente sera deficiente.
- Contexto limitado a 2.048 tokens; las peticiones que excedan ese presupuesto se rechazan sin truncado silencioso.
- Riesgo de alucinacion alto en conocimiento factual, propio de un modelo de este tamano entrenado principalmente con prediccion de siguiente token.
- Sesgos potenciales heredados de FineWeb-Edu, DCLM-Edu, Wikipedia y Cosmopedia, sin filtrado de alineacion documentado.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- El runtime solo esta validado en Apple Silicon macOS con MLX 0.32.3; CUDA, CPU-only, cuantizacion y exportaciones convertidas no han sido validadas.
- La arquitectura es personalizada y no carga con `transformers.AutoModel` ni `mlx_lm.load`, lo que limita la integracion con el ecosistema habitual.
- El checkpoint publicado cubre 17,30B posiciones de token, no el objetivo original de 30B; el autor lo indica explicitamente.
- El modelo tiene 56 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/OpenSML/OpenSML-Base-175M
- Modelo instruido derivado: https://huggingface.co/OpenSML/OpenSML-JSONLite-175M
- Guia de ejecucion local: RUN_GUIDE.md (incluida en el repositorio)
- Informe tecnico: TECHNICAL_REPORT.md (incluido en el repositorio)
- Resultados de evaluacion: EVALUATION_RESULTS.json (incluido en el repositorio)
- Procedencia del checkpoint: checkpoint_provenance.json (incluido en el repositorio)
- Configuracion del corpus: corpus.json (incluido en el repositorio)
- Metadatos del optimizador y scheduler: checkpoint_metadata.json (incluido en el repositorio)
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset DCLM-Edu: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- Dataset FineWiki: https://huggingface.co/datasets/HuggingFaceFW/finewiki
- Dataset Python educativo: https://huggingface.co/datasets/Avelina/python-edu-cleaned
