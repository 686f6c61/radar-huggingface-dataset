# OSAILABS/model1-quality-classifier-v1

## Resumen

`OSAILABS/model1-quality-classifier-v1` es un clasificador compacto de calidad y "aprendibilidad" de corpus, desarrollado por OSAI Labs para filtrar, deduplicar y estratificar datos de preentrenamiento destinados a su familia de modelos Model 1. Con 29,47 millones de parametros, actua como un colador rapido y de grano grueso que separa documentos de alta densidad informativa (Tier S y Tier A) de boilerplate, spam SEO y ruido incompresible, sin entrar a juzgar el estilo fino del texto.

El modelo combina una representacion de entrada con embeddings hasheados duales y un stem convolucional multi-escala, seguido de un transformer bidireccional de 6 capas con RoPE, Value Residual Mixing y Headwise Gated Attention. Su salida no es una unica etiqueta: emite curvas locales por parche de 8 tokens, siete metricas globales de compresibilidad, una clasificacion de regimen de aprendibilidad en cuatro clases, una puntuacion continua de sustancia educativa y un cabezal de calidad/trivia.

Su relevancia radica en el rendimiento declarado: procesa mas de 5 millones de tokens por segundo en GPUs Blackwell de consumo y mas de 20 millones en una RTX PRO 6000 Blackwell en `bfloat16`, lo que lo convierte en una pieza practica para pipelines de curacion de datos a escala de billones de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional de 6 capas (`d_model = 320`, 5 cabezas, RoPE, Value Residual Mixing, Headwise Gated Attention, MLP ReLU²) con stem convolucional multi-escala |
| Parametros totales | 29.471.001 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (128 parches de 8 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 117,89 MB) |

## Arquitectura y entrenamiento

La entrada se representa mediante embeddings de tokens hasheados duales con 65.536 cubetas y 320 dimensiones totales (224 + 96). Un stem convolucional multi-escala con kernels de tamano 3, 7 y 15 y strides 2 y 4 reduce la secuencia a 128 parches de 8 tokens, con una longitud maxima de 1024 tokens. El backbone es un transformer bidireccional de 6 capas con `d_model = 320`, 5 cabezas de atencion, RoPE, Value Residual Mixing, Headwise Gated Attention, MLP con activacion ReLU² y una ruta rapida de FlashAttention SDPA.

El modelo produce cinco tipos de salida: curvas locales densas por parche (NLL y entropia predichas, usadas para calcular la fraccion de parches de boilerplate `boil_patch_frac`); siete metricas globales de compresibilidad (`nll`, `ic_drop`, `ent_mean`, `ent_std`, `dec_frac`, `exe_frac`, `mass16`); una clasificacion de regimen de aprendibilidad en cuatro clases (`Boilerplate`, `Goldilocks`, `Incompressible`, `Standard`); una puntuacion continua de sustancia educativa o tecnica en el rango 0-5; y un cabezal de calidad/trivia que combina `p_trivia` con un escalar compuesto `data_value`.

Los detalles sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion de los datos y si se aplico RLHF, DPO u otro ajuste posterior no estan disponibles en la informacion proporcionada. La model card indica que el tokenizador (`tiktoken.model` y `tokenizer_config.json`) se redistribuye bajo Apache-2.0 desde `Qwen/Qwen4-35B-A3B`, con aviso en el archivo `NOTICE`.

## Capacidades

- Clasificacion de calidad de documentos de texto para curacion de corpus de preentrenamiento.
- Prediccion de metricas de compresibilidad (NLL, entropia, caida de NLL en contexto, fraccion de tokens decodificables y ejecutables).
- Clasificacion del regimen de aprendibilidad en cuatro categorias: `Boilerplate`, `Goldilocks`, `Incompressible` y `Standard`.
- Puntuacion continua de sustancia educativa o tecnica (0-5) calibrada para densidad informativa de preentrenamiento.
- Deteccion de trivia y boilerplate mediante el cabezal `p_trivia`.
- Analisis por parche de 8 tokens para localizar fragmentos de boilerplate dentro de un documento.
- Soporte de texto en ingles y multilingue.
- Inferencia en `bfloat16` con ruta rapida de FlashAttention SDPA.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes: es un modelo exclusivamente discriminativo de clasificacion.

## Casos de uso

- Filtrado de corpus web a escala: el modelo actua como primera etapa de un pipeline de curacion, descartando documentos con `p_trivia` alto o regimen `Boilerplate` antes de pasar a filtros mas costosos, a mas de 5 millones de tokens por segundo en GPUs Blackwell de consumo.
- Construccion de mezclas de preentrenamiento estratificadas: la puntuacion `data_value` y la clase de aprendibilidad permiten asignar documentos a tiers (S, A, etc.) y ajustar proporciones en la mezcla final de entrenamiento.
- Deteccion de spam SEO y contenido generado de baja calidad: el cabezal de trivia/boilerplate, con un F1 declarado del 97,44%, identifica paginas de relleno y texto repetitivo antes de que contaminen el corpus.
- Analisis de densidad informativa por documento: las siete metricas globales de compresibilidad y la puntuacion `edu` permiten ordenar documentos por valor educativo o tecnico sin necesidad de anotacion humana.
- Localizacion de boilerplate dentro de documentos largos: las curvas por parche de 8 tokens permiten recortar secciones de relleno (cabeceras, avisos legales, menus) manteniendo el cuerpo sustantivo del documento.
- Auditoria de datasets existentes: dado su bajo coste computacional, el modelo puede ejecutarse sobre corpus ya recopilados para estimar la fraccion de ruido y decidir si merece la pena reprocesarlos.
- Deduplicacion asistida por calidad: combinado con hashes o embeddings, el clasificador prioriza que copia de un documento duplicado conservar en funcion de su `data_value`.
- Monitorizacion de pipelines de datos en produccion: al ser un modelo de 29,5 M de parametros y 117,89 MB en safetensors, puede desplegarse como servicio ligero que audita lotes entrantes de datos en tiempo casi real.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| NLL global: R² / Pearson r / MAE | 0,9232 / 0,9612 / 0,0867 |
| Caida de NLL en contexto (`ic_drop`): R² / Pearson r | 0,7491 / 0,8676 |
| Sustancia educativa (`edu`): R² / Spearman rho / MAE | 0,9146 / 0,9669 / 0,1767 |
| Precision Top-20% Goldilocks | 97,64% |
| Tasa de basura Top-20% | 0,00% |
| F1 de trivia / boilerplate | 97,44% |
| Precision de regimen de aprendibilidad (4 clases) | 81,32% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es generativo sino un clasificador de curacion de datos. Las metricas anteriores son las reportadas por el autor en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 29,47 M de parametros en `bfloat16` (unos 59 MB de pesos) mas activaciones y buffers, el modelo cabe holgadamente en cualquier GPU con al menos 1-2 GB de VRAM libre.
- GPU recomendadas: el autor cita GPUs Blackwell de consumo (5M+ tokens/s) y RTX PRO 6000 Blackwell (20M+ tokens/s) en `bfloat16`.
- Cabe en GPU de consumo: si, con gran margen; cualquier GPU moderna con soporte de `bfloat16` o `float16` es suficiente.
- Opciones de despliegue: el quickstart oficial usa PyTorch con `huggingface_hub` y carga el codigo `modeling_quality_classifier.py` desde el repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: mas de 5 millones de tokens por segundo en Blackwell de consumo y mas de 20 millones en RTX PRO 6000 Blackwell, segun el autor.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables de clasificacion de calidad de corpus con especificaciones publicadas que permitan una comparativa cuantitativa fiable. La tabla siguiente recoge unicamente los datos disponibles del modelo evaluado.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| OSAILABS/model1-quality-classifier-v1 | 29,47 M | 1024 tokens | Clasificacion de calidad de corpus | Apache-2.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ventana de contexto limitada a 1024 tokens: documentos mas largos deben trocearse o procesarse por ventanas, lo que puede perder informacion global del documento.
- El modelo esta disenado como filtro grueso de calidad; no evalua estilo, correccion factual ni adecuacion tematica fina, por lo que no debe usarse como unico criterio de seleccion.
- La precision de la clasificacion de regimen de aprendibilidad en cuatro clases es del 81,32%, lo que implica un margen de error apreciable en esa tarea concreta.
- Riesgo de sesgo hacia el ingles: aunque se declara soporte multilingue, la documentacion y las metricas de validacion se presentan en ingles y no se detalla el rendimiento por idioma.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si existe riesgo de falsos positivos o negativos en la clasificacion de calidad, especialmente en dominios especializados poco representados en los datos de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el tokenizador redistribuido desde `Qwen/Qwen4-35B-A3B` mantiene su propia atribucion bajo Apache-2.0, recogida en el archivo `NOTICE`.
- No se documentan procesos de calibracion especificos para dominios distintos del corpus web general de preentrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OSAILABS/model1-quality-classifier-v1
- Repositorio de codigo: https://github.com/osailabs/model1-recipe
- Tokenizador de origen (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
