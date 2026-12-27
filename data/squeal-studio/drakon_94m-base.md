# Squeal-Studio/drakon_94m-base

## Resumen

drakon_94m-base es un modelo de lenguaje causal de aproximadamente 94,4 millones de parametros, entrenado desde cero por Squeal-Studio y publicado en Hugging Face. Su rasgo diferencial es la arquitectura Drakon, un diseno hibrido que combina convoluciones causales en profundidad, capas MinGRU y atencion causal completa con RoPE, intercalando un bloque de atencion cada tres bloques.

El modelo esta orientado al ruso como idioma principal, con aproximadamente un 10 % de tokens de entrenamiento en ingles, y se distribuye como modelo base (solo preentrenamiento), sin ajuste por instrucciones. Su relevancia radica en que es un punto de partida reproducible y de licencia permisiva (Apache 2.0) para investigacion en arquitecturas recurrentes-convolucionales alternativas al transformer puro en modelos pequenos.

Con 2048 tokens de contexto, un tokenizador BPE propio de 24.064 tokens y un coste de inferencia muy bajo, el modelo encaja en escenarios de prototipado, investigacion academica y experimentacion con arquitecturas hibridas, mas que en aplicaciones de produccion orientadas a calidad conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drakon: hibrida de Depthwise Causal Conv + MinGRU + atencion causal completa con RoPE (patron [ConvMinGRU, ConvMinGRU, Attention] x 11) |
| Parametros totales | 94.385.664 (~94 M) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 2048 tokens (max_position_embeddings) |
| Tipos de cuantizacion | No disponible de forma explicita (pesos en safetensors; el modelo es compatible con cuantizacion generica de transformers, pero la model card no documenta formatos concretos) |
| Idiomas soportados | Ruso (principal) e ingles (~10 % de los tokens de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB, con codigo personalizado `custom_code`) |

## Arquitectura y entrenamiento

La arquitectura Drakon organiza 33 capas en 11 repeticiones del patron ConvMinGRU, ConvMinGRU y Attention. En total hay 22 capas MinGRU, que aportan mezcla de informacion de tipo recurrente con coste lineal, y 11 capas de atencion causal completa con RoPE. Cada capa recurrente incorpora una convolucion causal en profundidad de kernel 4. El modelo usa hidden_size 576, 9 cabezas de atencion, ratio de FFN de 2,0, normalizacion RMSNorm en configuracion pre-norm, dropout 0,0 y un vocabulario BPE propio de 24.064 tokens.

El entrenamiento partio de cero sobre unos 6,32 millones de documentos, 19,2 mil millones de caracteres y 5,06 mil millones de tokens unicos, con 2 epocas y aproximadamente 10,1 mil millones de tokens totales, en secuencias de 2048 tokens. Las fuentes incluyen FineWeb2 en ruso (33,54 %), Wikipedia (27,93 %), FineWeb-Edu en ingles (10,15 %), Taiga prosa (9,53 %), Habr (9,47 %), noticias rusas (7,95 %) y OpenSubtitles (1,44 %). El preprocesado aplico normalizacion Unicode NFKC, filtrado por ratio de cirilico, filtrado de repeticiones degeneradas, filtrado por ratio de digitos y puntuacion, agrupacion de enunciados cortos, deduplicacion exacta con SHA-256 y deduplicacion aproximada con MinHash/LSH. El entrenamiento uso fp16 con autocast y GradScaler, batch efectivo de 128 secuencias en 2 GPU, learning rate 6e-4 con warmup lineal de 1000 pasos y decaimiento coseno hasta 6e-5, weight decay 0,1 y 38.643 pasos totales.

## Capacidades

- Generacion de texto autoregresiva en ruso, con soporte secundario de ingles.
- Modelo base sin ajuste por instrucciones: completa texto y continua prompts, pero no sigue instrucciones de forma fiable.
- No dispone de tool calling, function calling ni soporte documentado de agentes.
- No es un modelo multimodal: sin vision ni audio.
- Sin modo de razonamiento explicito (no hay etiquetas think ni cadenas de pensamiento entrenadas).
- Capacidad de rellenar, continuar y parafrasear textos breves dentro de la ventana de 2048 tokens.
- Decodificacion codiciosa acelerada mediante `fast_generate` con CUDA Graphs (solo CUDA).
- Codigo personalizado en el repo (`trust_remote_code=True`), con bloque `fast_generate` para inferencia rapida.

## Casos de uso

- Investigacion academica en arquitecturas hibridas: permite comparar el rendimiento de Conv + MinGRU + Attention frente a transformers puros del mismo tamano con un coste de entrenamiento e inferencia bajo.
- Experimentos de escalado y ablations: los 94 M de parametros y la configuracion abierta hacen viable entrenar variantes con presupuestos de computo modestos en 1-2 GPU.
- Generacion de texto en ruso de bajo coste: continuacion de articulos, titulos, resenas o descripciones en entornos con recursos muy limitados (CPU o GPU consumer).
- Base para ajuste fino (SFT/LoRA): el propio autor indica que la version SFT esta en progreso; el modelo puede servir como punto de partida para tareas de clasificacion, resumen o generacion controlada en ruso.
- Autocompletado en editores y herramientas de escritura: con 2048 tokens de contexto y una huella de 0,4 GB, puede desplegarse en local para sugerencias de continuacion.
- Extraccion de caracteristicas y embeddings: al ser un modelo base, sus estados ocultos sirven para tareas descendentes (clustering, similitud textual, clasificacion).
- Prototipado de inferencia con CUDA Graphs: el metodo `fast_generate` es util para validar pipelines de decodificacion codiciosa de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La evaluacion facilitada por el autor se limita a la curva de perdida y perplexidad durante el entrenamiento:

| Paso | Eval Loss | Perplexity |
|---|---|---|
| 5.000 | 3,0724 | 21,6 |
| 10.000 | 2,9164 | 18,5 |
| 15.000 | 2,8370 | 17,1 |
| 20.000 | 2,7813 | 16,1 |
| 25.000 | 2,7366 | 15,4 |
| 30.000 | 2,6969 | 14,8 |
| 35.000 | 2,6701 | 14,4 |
| 38.500 | 2,6612 | 14,3 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,4 GB para pesos (2 bytes x 94 M) mas memoria de activaciones y KV cache; en la practica, menos de 1-2 GB para secuencias de 2048 tokens.
- Cabe en cualquier GPU consumer: RTX 3050, RTX 3060, RTX 4060, RTX 4090 e incluso GPU integradas con suficiente memoria compartida.
- Tambien es viable en CPU: 94 M de parametros permiten inferencia en tiempo razonable para generacion de cientos de tokens.
- GPU recomendadas para entrenamiento o ajuste fino: cualquier GPU con al menos 16-24 GB; el autor entreno con 2 GPU en fp16 y batch efectivo de 128 secuencias.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada. llama.cpp, vLLM, TGI, Ollama y otros motores no estan documentados para este modelo, que depende de codigo personalizado.
- Latencia y throughput: no disponibles. El autor menciona `fast_generate` con CUDA Graphs para decodificacion codiciosa rapida en CUDA, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drakon_94m-base | 94,4 M | 2048 | Hibrida (Conv + MinGRU + Attention) | Apache 2.0 | Hugging Face, codigo personalizado |
| Modelos transformer pequenos de ~100 M en ruso (p. ej. variantes de ruGPT/RuBERT small) | ~100-200 M | 512-2048 | Transformer puro | Segun modelo | Hugging Face |
| Modelos MoE/SSM pequenos de investigacion (p. ej. variantes Mamba de ~100 M) | ~100 M | Variable | SSM/lineal | Segun modelo | Hugging Face |

La comparativa cuantitativa de rendimiento no es posible con los datos facilitados: drakon_94m-base no publica evaluaciones en benchmarks estandar ni cifras de perplexidad frente a modelos de referencia. No hay datos disponibles de comparaciones directas con alternativas.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde de forma fiable a preguntas ni sigue instrucciones directas; su uso requiere prompts de continuacion.
- Riesgo elevado de alucinacion y de generacion de contenido incoherente, inherente a un modelo de 94 M de parametros entrenado con ~10,1B de tokens.
- Cobertura linguistica limitada a ruso e ingles; el ruso domina el entrenamiento, con solo ~10 % de tokens en ingles, lo que reduce la calidad en ingles y en otros idiomas.
- Ventana de contexto corta (2048 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Sesgos presentes en los datos fuente (Wikipedia, FineWeb2, noticias, Habr, subtitulos) que pueden trasladarse a las generaciones.
- Dependencia de codigo personalizado (`trust_remote_code=True`): implica ejecutar codigo no estandar del repo y complica la integracion con motores de inferencia habituales.
- El estado de la version SFT esta marcado como "en progreso"; no hay version instructiva publicada.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas del modelo (calidad, alucinacion, contexto) restringen su viabilidad en produccion sin ajuste adicional.
- No hay datos de benchmarks estandar ni cifras de latencia o throughput que permitan evaluar su rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Squeal-Studio/drakon_94m-base
- Repositorio del modelo (README y codigo): https://huggingface.co/Squeal-Studio/drakon_94m-base/tree/main
- Perfil del autor: https://huggingface.co/Squeal-Studio
