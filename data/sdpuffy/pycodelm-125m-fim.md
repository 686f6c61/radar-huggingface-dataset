# sdpuffy/pycodelm-125m-fim

## Resumen

pycodelm-125m-fim es un modelo de lenguaje para código Python de 124,3 millones de parámetros, entrenado desde cero por el usuario sdpuffy sobre The Stack v2 (deduplicado) con soporte de relleno intermedio (*fill-in-the-middle*, FIM). Es un transformer decoder-only de 14 capas, anchura 768, 12 cabezas de atención y una ventana de contexto de 2.048 tokens, con RoPE, RMSNorm, SwiGLU, sin sesgos y con los embeddings de entrada y salida atados.

Se trata de una línea base de investigación de un proyecto tipo hackatón, no de un asistente de programación: resuelve entre el 3,05 % y el 2,10 % de HumanEval según el modo de muestreo (pass@1) y rellena correctamente una única línea ausente aproximadamente una de cada tres veces (27,5 % de coincidencia exacta). Su interés actual reside en que demuestra, a escala muy pequeña y con presupuesto de 2 GPU T4, cómo el preentrenamiento continuado con huecos alineados a línea mejora drásticamente la infiltración de una o varias líneas (de 16,2 % a 27,5 % de coincidencia exacta en huecos de una línea).

El modelo se publica en Hugging Face con licencia Apache 2.0, pesos en `safetensors` a fp16 (249 MB, cabecera de salida atada y no almacenada) y tokenizador BPE a nivel de byte de 32.768 tokens. Dado su tamaño, es desplegable en GPU de consumo y en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE, RMSNorm y SwiGLU, sin sesgos, embeddings de entrada y salida atados |
| Parametros totales | 124.278.528 (124,3 M; 99,1 M sin embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en fp16; la model card no detalla cuantizaciones soportadas) |
| Idiomas soportados | Código (Python) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (fp16, 249 MB), más `config.json` y `tokenizer.json` (BPE byte-level, 32.768 tokens) |
| Capas / anchura / cabezas | 14 capas, 768 de anchura, 12 cabezas de atención |
| Contexto de entrenamiento | 2.048 tokens |
| Descargas (metadatos Hub) | 30 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 14 capas con anchura 768, 12 cabezas de atención, RoPE como codificación posicional, RMSNorm en lugar de LayerNorm, activación SwiGLU en el MLP y sin términos de sesgo en las proyecciones. Los embeddings de entrada y la cabecera de salida están atados, por lo que el fichero `model.safetensors` (249 MB en fp16) no almacena la cabecera. La tokenización usa un BPE a nivel de byte de 32.768 tokens en formato `tokenizers` de Hugging Face. La arquitectura es personalizada, de modo que la carga debe hacerse con el código del repositorio (`pip install -e .`), no con `transformers`.

Los datos provienen de ficheros Python de The Stack v2 (deduplicado), solo con licencias permisivas, con un tope de 20 GB de contenido bruto. Se filtraron errores de sintaxis, código autogenerado y vendorizado, exportaciones de cuadernos, longitudes de línea extremas y ratios de comentarios anómalos; se eliminaron duplicados exactos y casi-duplicados por MinHash. Además, se descontaminó el conjunto eliminando 289 ficheros que compartían un 13-grama con HumanEval o MBPP. La partición se hizo por repositorio (80/10/10), resultando en 2,72 M de ficheros de entrenamiento y 3,44 B de tokens.

El entrenamiento consta de dos fases. Primero, un preentrenamiento de 2,0 B de tokens (3.814 pasos de 524.288 tokens) con AdamW, LR máximo 6e-4 con decaimiento coseno, fp16 sobre 2×T4 y unas 21,5 horas de sesiones de Kaggle; la mitad de los documentos se transformaron con FIM en posiciones de carácter aleatorias. Después, un preentrenamiento continuado de 1,4 B de tokens adicionales (2.670 pasos) sobre todos los ficheros de entrenamiento, con LR re-elevado a 3e-4 y decaído hasta 3e-5, unas 13 horas sobre 2×T4; de nuevo la mitad de los documentos se transformaron con FIM, y el 70 % de esos huecos se alinearon a línea (una línea o un bloque de 2 a 15 líneas), para que el modelo aprenda a detenerse tras un hueco corto. El formato FIM es PSM: `<|fim_prefix|>{prefix}<|fim_suffix|>{suffix}<|fim_middle|>`, terminando el hueco en `<|endoftext|>`. La versión previa del repositorio era el modelo preentrenado más un ajuste FIM de 250 M de tokens.

## Capacidades

- Generación de código Python: continuación de `def`, clases y funciones a partir de un prefijo.
- Relleno intermedio (FIM) en formato PSM, con huecos de una línea o de varias líneas alineadas a nueva línea.
- Detención correcta tras un hueco corto: el 86 % de sus rellenos de una línea emiten exactamente una línea.
- Rendimiento evaluado en HumanEval (pass@1 greedy 3,05 %) y MBPP (pass@1 muestreado 0,66 %).
- Sin soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Monolingüe en código Python: la model card indica explícitamente que es «Python only».
- No es un asistente conversacional ni sigue instrucciones; la evaluación no incluye tareas de chat ni de seguimiento de instrucciones.

## Casos de uso

- Relleno de líneas plausibles en editores y scripts de migración: dado un hueco de una línea en una función Python (por ejemplo, inicializar `self.items` en un `__init__`), el modelo genera una candidatura correcta aproximadamente el 27,5 % de las veces y detiene la generación tras una línea en el 86 % de los casos, lo que lo hace útil como sugerencia automática de bajo coste.
- Generación de huecos de bloque (2-15 líneas) en plantillas: con el formato PSM y un prefijo terminado en nueva línea, produce bloques de código cortos (8,2 % de pass@1 en infiltración multilínea de HumanEval) adecuados como borrador inicial en herramientas de edición.
- Benchmark reproducible de investigación: permite estudiar el efecto del preentrenamiento continuado con datos FIM alineados a línea frente a huecos aleatorios de carácter, con un presupuesto de 2×T4 y ~35 horas totales de entrenamiento.
- Línea base de ablaciones en tamaño: al ser un modelo de 124,3 M con arquitectura y tokenizador conocidos y la receta documentada, sirve como punto de partida para experimentos de scaling en código y para comparar variantes de tokenización o de filtrado de datos.
- Pruebas de infraestructura de inferencia: por su tamaño (249 MB en fp16), permite validar pipelines de tokenización, prompts FIM y evaluación de HumanEval/MBPP en entornos sin GPUs de alta gama.
- Enseñanza y demostración del formato FIM: su código de inferencia (`complete` e `infill`) y la definición de tokens especiales (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`, `<|endoftext|>`) sirven como ejemplo funcional de cómo se construye y consume un formato de infiltración.

## Benchmarks y rendimiento

Evaluación sobre particiones de validación y test disjuntas, con repositorios retenidos (65,5 M de tokens cada una). La pérdida se mide en nats por token y los bits por byte sobre fuente UTF-8. El muestreo usa T=0,8 y n=20.

| Metrica | Base (preentrenado) | Version previa (ajuste FIM) | Este modelo |
|---|---|---|---|
| Val loss / bits per byte | 1,337 / 0,541 | 1,333 / 0,539 | 1,286 / 0,520 |
| Test loss / bits per byte | 1,335 / 0,540 | No medido | 1,283 / 0,520 |
| HumanEval pass@1 greedy | 3,66 % (6/164) | 3,05 % (5/164) | 3,05 % (5/164) |
| HumanEval pass@1 / pass@10 (muestreado) | 1,65 % / 5,82 % | 1,62 % / 5,98 % | 2,10 % / 7,57 % |
| MBPP pass@1 / pass@10 (muestreado) | 0,49 % / 4,27 % | 0,39 % / 3,07 % | 0,66 % / 4,82 % |
| HumanEval infiltración de una linea, exacto / pass@1 | 0,10 % / 0,58 % | 16,2 % / 19,8 % | 27,5 % / 35,0 % |
| HumanEval infiltración multilinea, exacto / pass@1 | 0,02 % / 0,12 % | 3,1 % / 4,4 % | 5,5 % / 8,2 % |
| HumanEval infiltración de tramo aleatorio, pass@1 | 0 % | 0 % | 1,2 % |

No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,25 GB de pesos en fp16 (más el estado de la caché KV; con 2.048 tokens de contexto y 14 capas, la caché adicional es de decenas de megabytes). En fp32 los pesos ocuparían unos 0,5 GB.
- GPU recomendadas para entrenamiento: 2×NVIDIA T4, configuración con la que se entrenó (fp16, unas 21,5 h para el preentrenamiento y 13 h para el continuado).
- GPU para inferencia: cabe holgadamente en cualquier GPU de consumo con fp16, desde una GTX 16xx o RTX 2060 en adelante; también funciona en CPU en fp32 (la carga automática usa GPU en fp16 si está disponible, si no CPU en fp32).
- Opciones de despliegue: al ser una arquitectura personalizada, no se carga con `transformers`; hay que usar el código del repositorio (`pip install -e .` y `python -m lm.infer`, o la API `load`, `complete`, `infill`). No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la documentación.

## Comparativa con modelos similares

No se han publicado comparativas con modelos equivalentes en la información disponible. Por tamaño y temática (modelos de código Python de ~100-200 M de parámetros entrenados sobre The Stack), los candidatos naturales serían líneas base pequeñas de código de la familia CodeParrot o CodeGen-350M, pero la model card no提供 datos de comparación y no se dispone de cifras verificables en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pycodelm-125m-fim | 124,3 M | 2.048 | Apache 2.0 | Hugging Face (sdpuffy/pycodelm-125m-fim) |
| Alternativas de ~100-200 M para código | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo pequeño entrenado sobre 3,4 B de tokens: la mayoría de las funciones generadas son incorrectas (pass@1 greedy de 3,05 % en HumanEval) y la generación greedy cae a menudo en bucles de repetición.
- Solo Python: no se ha entrenado con otros lenguajes de programación.
- Entrenado con código público de GitHub, por lo que puede reproducir sus errores, patrones inseguros y APIs obsoletas; no hay que ejecutar su salida sin revisarla.
- La infiltración de tramos aleatorios (huecos que empiezan o terminan a mitad de línea) falla casi siempre (1,2 % de pass@1); solo funciona bien con huecos de una o varias líneas completas y prefijos que terminan en nueva línea.
- El código generado puede parecerse a ficheros de entrenamiento, que conservan sus propias licencias y condiciones de uso de The Stack v2; el usuario es responsable de comprobar la procedencia.
- Sin soporte de tool calling, agentes, seguimiento de instrucciones ni capacidades multimodales; no es apto como asistente conversacional.
- Debe cargarse con el código del repositorio, ya que la arquitectura no es compatible con `transformers`; esto implica fricción operativa y un rango de compatibilidad reducido.
- El tiempo de generación puede alargarse con bucles de repetición si no se aplican paradas explícitas (la model card recomienda parar en `\ndef ` o en `<|endoftext|>` según el caso).
- Licencia Apache 2.0 para los pesos y el código del repositorio, pero no necesariamente para el código generado ni para los ficheros fuente de los que este se derive.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdpuffy/pycodelm-125m-fim
- Repositorio de código, datos e informe: https://github.com/sdpuffy/LM-python
- Conjunto de datos: https://huggingface.co/datasets/bigcode/the-stack-v2-dedup
