# shivrajgurjar/Alok-500M

## Resumen

ALOK-500M es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de grano fino desarrollado por Wrythm AI (Project Alok), un esfuerzo de investigación open source independiente con sede en India. El objetivo declarado del proyecto es maximizar la capacidad de razonamiento, codigo, matematicas y comprension multilingue dentro de un presupuesto estricto de 500 millones de parametros totales, entrenado integramente desde inicializacion aleatoria, sin pesos preentrenados de un modelo profesor.

La arquitectura congelada, denominada M6-MOE-KD, combina un bloque MoE dropless con un experto compartido y ocho expertos enrutados (Top-2), atencion GQA con normalizacion RMS en Q/K y un vocabulario multilingue factorizado de 151.669 identificadores contiguos para 14 idiomas. El recuento real de parametros en safetensors es de 499.205.633, lo que respeta el limite autoimpuesto de 500M.

El modelo se encuentra en estado de preentrenamiento activo y vista previa de investigacion abierta, con licencia Apache-2.0. Es relevante para quienes estudian tecnicas de eficiencia en modelos pequenos: destilacion de rutas MoE, optimizadores Muon por experto, apilado progresivo de profundidad y codecs de compresion sin perdida. No obstante, al tratarse de una vista previa temprana (4 descargas y 1 like en el momento de la consulta), no debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de grano fino (M6-MOE-KD), dropless, con experto compartido y 8 expertos enrutados Top-2 |
| Parametros totales | 499.205.633 (490.791.168 unicos aprendidos + 168 buffers de balance) |
| Parametros activos | 243.065.256 por token (49,5% activos) |
| Longitud de contexto | 2.048 tokens en preentrenamiento; objetivo de 16.384 con YaRN (no confirmado en pesos publicados) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors) |
| Idiomas soportados | en, ar, bn, de, es, fr, hi, ja, ko, pt, ru, sw, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Otros datos tecnicos: profundidad L=21, dimension D=1024, atencion GQA con Hq=8, Hkv=2, dh=128, vocabulario factorizado y atado de 151.936 x 256 a 1024.

## Arquitectura y entrenamiento

El modelo emplea un transformer de 21 capas y anchura 1024, organizado con apilado progresivo de profundidad (G_stack: 7L, luego 14L, luego 21L). Cada bloque MoE contiene un experto compartido de dimension 1024 y ocho expertos enrutados de dimension 640 con enrutamiento Top-2, softmax en FP32 y pesos normalizados, sin descarte de tokens (dropless). La atencion es GQA con normalizacion RMS en Q y K, disenada para mantener una cache KV compacta en trayectorias agenticas de contexto largo. El vocabulario es factorizado y atado, con 151.669 identificadores contiguos que cubren los 14 idiomas y una cola no utilizada enmascarada.

El entrenamiento se realizo desde inicializacion aleatoria sobre un corpus base de 2.560 millones de tokens mas una fase de anneal de 256 millones de tokens de alta calidad, con limpieza uniforme de 13-gramas (263.117 n-gramas) contra GSM8K, MATH-500, MBPP, HumanEval, ARC-Challenge, MMLU y HellaSwag. Los datos se curaron de fuentes con licencias ODC-By 1.0, CC-BY-4.0 y Apache-2.0, con filtrado a nivel de metadatos y de contenido de codigo GPL/LGPL/AGPL/NC. Entre las innovaciones destacadas estan el optimizador Muon 2D por experto (con Newton-Schulz batcheado por forma), el uso de kernels agrupados para el backward del MoE, la cabeza LM fusionada de Liger y un codec sin perdida denominado AQ30. El autor reporta entrenamiento DDP bit-exacto en 8x H200 SXM (667,3k tok/s) y 8x H100 SXM (577,0k tok/s).

## Capacidades

- Generacion de texto en 14 idiomas con vocabulario multilingue factorizado.
- Razonamiento de multiples pasos y matemematicas (objetivo declarado, no validado con benchmarks publicos).
- Generacion de codigo (objetivo declarado del proyecto, sin evaluacion publica disponible).
- Soporte de tool calling y uso calibrado de herramientas (mencionado como objetivo, sin confirmacion empirica).
- Capacidades agenticas de contexto largo (hasta 2k tokens nativos, 16k con YaRN como objetivo).
- Modo de razonamiento explicito (tag "reasoning" en la model card, sin detalle de implementacion).
- Capacidades de compresion y modelado de lenguaje eficiente por su naturaleza MoE.
- No se declara soporte de vision ni audio.

## Casos de uso

- Investigacion academica sobre MoE de grano fino: util como banco de pruebas reproducible para estudiar enrutamiento Top-2, expertos compartidos y estabilidad del entrenamiento a escala sub-500M.
- Experimentacion con optimizadores Muon: el modelo sirve como referencia para validar implementaciones de Muon 2D por experto y comparar convergencia frente a AdamW.
- Prototipado de asistentes multilingues de bajo coste: sus 14 idiomas y su tamano permiten desplegar demos en entornos con recursos limitados, aunque la calidad real no esta validada.
- Educacion e investigacion en eficiencia: estudio de apilado progresivo de profundidad y su impacto en la curva de perdida frente a entrenamiento directo.
- Pruebas de pipelines de inferencia MoE: validacion de kernels agrupados, cuantizacion futura y despliegue en vLLM o llama.cpp una vez existan pesos convertidos.
- Analisis de contaminacion de datos: el harness de limpieza de 13-gramas puede reutilizarse como referencia metodologica en otros proyectos.
- No recomendado para produccion: la vista previa temprana y la ausencia de benchmarks publicados desaconsejan su uso en sistemas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta metricas internas de entrenamiento y sistemas:

| Metrica interna | Baseline | ALOK-500M |
|---|---|---|
| Optimizador (BPB, 64 MiB) | AdamW Split-LR: 2,3407 | Muon por experto: 1,9568 |
| Apilado de profundidad (val CE, 90 s) | 21L directo: 7,1706 | G_stack: 6,7165 |
| MoE vs denso (BPB, 300 s) | Denso: referencia | MoE: -0,1380 BPB con 44% menos FLOPs |
| Tokenizer multilingue (B/tok) | BPE 16k: 2,046 | Factorizado: 3,805 (+86%) |
| Cabeza LM fusionada (ms, 65k tok) | 251,9 | 158,1 (1,59x) |
| Muon NS5 batcheado (ms, 21L) | 89,3 | 64,8 (1,38x) |
| Backward MoE agrupado (tok/s) | 69,2k | 91,4k (+32,1%) |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,0 GB para los pesos (499M parametros), mas cache KV y overhead; en la practica, entre 1,5 y 2,5 GB.
- VRAM estimada en cuantizacion 8 bits: alrededor de 0,5-0,7 GB; en 4 bits, 0,3-0,5 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090) es suficiente; tambien cabe en GPUs de 8 GB e incluso integradas con cuantizacion.
- Para entrenamiento: el autor reporta uso de 8x H200 SXM y 8x H100 SXM en DDP.
- Opciones de despliegue: no hay pesos GGUF publicados, por lo que llama.cpp y Ollama no estan disponibles de forma nativa; seria necesario convertir los safetensors. vLLM y TGI podrian soportarlo con configuracion manual del MoE, aunque no esta verificado.
- Latencia y throughput: el autor reporta 667,3k tok/s en 8x H200 y 577,0k tok/s en 8x H100 durante entrenamiento DDP; no hay datos de inferencia publicados.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| ALOK-500M | 499M | 243M | 2k (16k objetivo) | Apache-2.0 | Vista previa de investigacion |
| Qwen2.5-0.5B | 494M | 494M (denso) | 32.768 | Apache-2.0 | Produccion, benchmarks publicos |
| SmolLM2-360M | 362M | 362M (denso) | 8.192 | Apache-2.0 | Produccion, benchmarks publicos |
| TinyLlama-1.1B | 1,1B | 1,1B (denso) | 2.048 | Apache-2.0 | Produccion, benchmarks publicos |

ALOK-500M se distingue por su arquitectura MoE con solo el 49,5% de parametros activos, lo que en teoria reduce FLOPs frente a densos equivalentes. Sin embargo, carece de benchmarks publicos y de ecosistema de despliegue, mientras que Qwen2.5-0.5B y SmolLM2-360M ofrecen resultados verificados y soporte en herramientas estandar. La comparacion de rendimiento real no es posible con la informacion disponible.

## Limitaciones y advertencias

- Modelo en fase de preentrenamiento activo: los pesos publicados pueden no representar la version final y el rendimiento puede cambiar.
- Ausencia total de benchmarks publicos estandar: no se puede verificar la calidad en razonamiento, codigo o matematicas.
- Contexto nativo limitado a 2.048 tokens; la extension a 16k con YaRN es solo un objetivo declarado.
- Riesgo elevado de alucinacion y de respuestas incoherentes por el reducido tamano y el estado temprano del entrenamiento.
- No hay datos sobre sesgos; se espera un sesgo derivado de las fuentes de datos curadas (ODC-By, CC-BY, Apache-2.0), no evaluado.
- Idiomas: aunque declara 14, no hay evaluacion de calidad por idioma; el espanol figura en la lista pero sin validacion.
- Licencia Apache-2.0 permite uso comercial, pero el estado de vista previa desaconseja produccion.
- No hay pesos cuantizados (GGUF, AWQ, GPTQ) publicados, lo que limita el despliegue en herramientas consumer.
- Ecosistema practicamente inexistente: 4 descargas y 1 like, sin comunidad ni soporte.
- Las metricas reportadas son internas de entrenamiento y sistemas, no comparables con benchmarks publicos de modelos establecidos.

## Enlaces

- Hugging Face: https://huggingface.co/shivrajgurjar/Alok-500M
- Repositorio del autor en Hugging Face: https://huggingface.co/shivrajgurjar
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados al modelo.
