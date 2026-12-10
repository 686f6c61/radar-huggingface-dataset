# NihalGazi/IsoLM-WT103-HybridLex32-4L

## Resumen
IsoLM-WT103-HybridLex32-4L es un modelo de lenguaje de pequeno tamano (16,7 millones de parametros entrenables) desarrollado por NihalGazi. Su propuesta central, denominada IsoLM (Isotropic Language Model), consiste en sustituir las matrices de embedding de vocabulario aprendidas (V x d) y las matrices de proyeccion del softmax por una variedad contrastiva compartida y blanqueada mediante ZCA, derivada de las representaciones congeladas de google/embeddinggemma-2. Se trata, por tanto, de un experimento de investigacion sobre representaciones isotropicas y vocabulario zero-shot mas que de un modelo de produccion.

La variante HybridLex32 combina una cabeza de manifold ZCA con un residuo lexico de rango 32, y se entrena sobre WikiText-103 (10 millones de tokens, vocabulario de 30.000 palabras). La arquitectura es un transformer denso de 4 capas con d_model=512, 8 cabezas de atencion, d_ff=1408, RoPE, SwiGLU y RMSNorm.

Es relevante ahora por su enfoque poco habitual: al no aprender una matriz de embedding por token, el modelo pretende habilitar expansion de vocabulario zero-shot (OOV) mediante la transformacion ZCA guardada, y reducir el numero de parametros dedicados a la capa de vocabulario. Los resultados reportados, sin embargo, son modestos (perplejidad de validacion 48,73), lo que lo situa como una prueba de concepto academica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (4 capas, d_model=512, n_heads=8, d_ff=1408, RoPE + SwiGLU + RMSNorm) con cabeza de manifold ZCA y residuo lexico de rango 32 |
| Parametros totales | 16.657.025 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento
El modelo es un transformer denso de 4 capas con atencion multi-cabeza (8 cabezas), dimension de modelo 512 y feed-forward de 1408, usando RoPE para codificacion posicional, activacion SwiGLU y normalizacion RMSNorm. La innovacion principal reside en la capa de entrada y salida: en lugar de una matriz de embedding V x d aprendida y una matriz de softmax independiente, IsoLM emplea una variedad contrastiva compartida y blanqueada con ZCA, construida a partir de representaciones congeladas de google/embeddinggemma-2. La variante hybrid_lex anade un residuo lexico de rango 32 sobre esa representacion para recuperar informacion especifica de token.

El entrenamiento se realizo sobre WikiText-103 con 10 millones de tokens y un vocabulario de 30.000 palabras. Segun las metricas reportadas por el autor, el entrenamiento consumio 2.180,5 segundos con un pico de VRAM de 2,19 GB. No se especifica en la informacion disponible el numero exacto de pasos, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO; por el tipo de modelo y tamano, es razonable asumir un entrenamiento de modelado de lenguaje autorregresivo supervisado, pero este extremo no se confirma en la model card.

## Capacidades
- Generacion de texto autorregresiva a nivel de palabra (tokenizacion por palabras, no subword), segun el ejemplo de quickstart de la model card.
- Modelado de lenguaje y calculo de perplejidad sobre corpus tipo WikiText.
- Prediccion de siguiente token con metricas reportadas de top-1 (32,87) y top-5 (54,86) de acierto.
- Expansion de vocabulario zero-shot (OOV) mediante la transformacion ZCA guardada en el objeto geom, segun declara el autor.
- Representaciones isotropicas derivadas de embeddinggemma-2, lo que en teoria facilita la comparacion semantica entre tokens.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso
- Investigacion sobre embeddings isotropicos: sirve como banco de pruebas para estudiar como afecta sustituir la matriz de embedding aprendida por una variedad ZCA derivada de un modelo de embeddings congelado, comparando perplejidad y precision top-k frente a baselines clasicos.
- Experimentos de expansion de vocabulario zero-shot: el objeto geom permite mapear palabras fuera del vocabulario de 30.000 a la variedad y evaluar si el modelo generaliza a tokens no vistos durante el entrenamiento.
- Docencia y divulgacion: por su tamano (16,7 M de parametros) y su coste de entrenamiento (unos 36 minutos y 2,19 GB de VRAM pico), es adecuado para reproducir experimentos en una unica GPU de consumo.
- Generacion de texto de baja latencia en entornos con recursos muy limitados, como demos educativas o pruebas de concepto en CPU, dado el reducido numero de parametros.
- Estudio de eficiencia de parametros: permite analizar el ahorro de parametros al eliminar la matriz V x d aprendida y su impacto en la calidad del modelo.
- Base para ablaciones controladas: la variante hybrid_lex con residuo de rango 32 facilita comparar el efecto del rango del residuo lexico en la perplejidad y en la precision top-k.
- Prototipado de tokenizacion a nivel de palabra: util para pipelines donde se quiere operar con unidades lexicas completas en lugar de subwords.

## Benchmarks y rendimiento
Los unicos datos disponibles son las metricas de validacion reportadas por el autor en la model card, sin comparacion con otros modelos:

| Metrica | Valor |
|---|---|
| val_loss | 3,8863 |
| Perplejidad (ppl) | 48,73 |
| Perplejidad solo tokens vistos (seen_only_ppl) | 52,18 |
| Perplejidad tokens raros (rare_ppl) | 17.472,26 |
| Precision top-1 | 32,87 |
| Precision top-5 | 54,86 |
| Parametros | 16.657.026 |
| VRAM pico de entrenamiento | 2,19 GB |
| Tiempo de entrenamiento | 2.180,5 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM de inferencia: muy reducida por el tamano del modelo (16,7 M de parametros); en fp32 los pesos ocupan aproximadamente 67 MB, por lo que cabe holgadamente en cualquier GPU de consumo e incluso en CPU.
- VRAM de entrenamiento reportada: 2,19 GB de pico, lo que permite reentrenar en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- GPUs recomendadas: cualquier GPU con al menos 4 GB de VRAM para entrenamiento; para inferencia basta con CPU o GPUs integradas.
- Opciones de despliegue: la model card solo documenta uso mediante la libreria propia isolm (IsoLM.from_pretrained) con PyTorch. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors junto con la capa ZCA personalizada probablemente requiera el codigo del autor.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares
No se dispone de datos de benchmarks comparativos en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas de tamano similar, marcando como no disponible lo que no se conoce:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| IsoLM-WT103-HybridLex32-4L | 16,7 M | no disponible | MIT | Embeddings isotropicos ZCA, vocabulario zero-shot |
| GPT-2 small | 124 M | 1.024 tokens | MIT | Transformer denso clasico con embedding aprendido |
| TinyLlama-1.1B | 1.100 M | 2.048 tokens | Apache 2.0 | Transformer denso con tokenizacion subword |
| Pythia-14M | 14 M | 2.048 tokens | Apache 2.0 | Transformer denso con tokenizacion subword |

La comparacion de rendimiento con estos modelos no esta disponible en la informacion proporcionada; las diferencias de tokenizacion (palabra frente a subword) y de corpus de entrenamiento hacen ademas que las perplejidades no sean directamente comparables.

## Limitaciones y advertencias
- Perplejidad de validacion elevada (48,73) y perplejidad muy alta en tokens raros (17.472,26), lo que indica un mal comportamiento en vocabulario poco frecuente.
- Precision top-1 de solo 32,87, insuficiente para la mayoria de aplicaciones de generacion de texto en produccion.
- Tokenizacion a nivel de palabra: no maneja subwords, lo que limita el tratamiento de morfologia, palabras compuestas y errores ortograficos; el quickstart mapea tokens desconocidos al indice 0, lo que puede degradar la generacion.
- Vocabulario limitado a 30.000 palabras y entrenamiento sobre un unico corpus (WikiText-103, 10 millones de tokens), lo que reduce la cobertura tematica y de dominio.
- Idiomas soportados no documentados; por el corpus de entrenamiento es probable que el comportamiento fuera del ingles sea deficiente, aunque este extremo no se confirma.
- Longitud de contexto no documentada, lo que impide planificar su uso en tareas de contexto largo.
- Riesgo de alucinacion alto por el reducido tamano y la baja calidad de las predicciones; no debe usarse como fuente de hechos.
- Sesgos no evaluados: no se documenta ninguna evaluacion de sesgo, toxicidad o seguridad.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo depende de representaciones derivadas de google/embeddinggemma-2, cuyos terminos de uso conviene revisar por separado.
- Requiere la libreria isolm y el objeto geom (transformacion ZCA) para funcionar correctamente; no es un checkpoint estandar de transformers y su integracion en pipelines convencionales exige trabajo adicional.
- Sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/NihalGazi/IsoLM-WT103-HybridLex32-4L
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
