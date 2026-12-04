# velkatomka/Axapaxa.Model-Ferrum-1.1-Base

## Resumen

Ferrum 1.1 Base es un modelo de lenguaje decoder-only de aproximadamente 107 millones de parámetros desarrollado por el usuario velkatomka bajo la denominación Guru1. Se trata de un checkpoint de *continued pretraining*: no es un modelo entrenado desde cero, sino la continuación del entrenamiento de Ferrum 1, que partía de 5.000 pasos y se extendió hasta los 10.000 pasos totales. Está especializado en checo, con soporte secundario de eslovaco y polaco.

El modelo emplea una arquitectura transformer con RoPE, GQA, RMSNorm, SwiGLU y QK-norm, con una ventana de contexto de 1.024 tokens y un vocabulario que combina 32.000 tokens textuales con 8.192 códigos de imagen codificados mediante VQ-VAE. Esta integración de tokens visuales en el mismo vocabulario permite, según el autor, generar imágenes además de texto, lo que lo convierte en un modelo multimodal de pequeño tamaño.

Es relevante como ejemplo de experimento de investigación abierto sobre modelos pequeños en lenguas eslavas occidentales, pero conviene subrayar que es exclusivamente un modelo base de predicción de siguiente token: no sigue instrucciones, no mantiene diálogo y sus continuaciones son con frecuencia incoherentes. El autor lo presenta explícitamente como un modelo de pretrain con limitaciones conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE, GQA, RMSNorm, SwiGLU y QK-norm |
| Parametros totales | ~107 millones (preset `small`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | checo (cs), eslovaco (sk), polaco (pl) |
| Licencia | other (temporal; los datos incluyen fuentes CC BY-NC) |
| Formato de pesos | `.pt` (PyTorch) con configuración y metadatos embebidos; tokenizer SentencePiece (`tok.model`) |
| Vocabulario | 32.000 tokens de texto + 8.192 códigos de imagen (VQ-VAE) |
| Precision de pesos | bf16 |
| Pasos de entrenamiento | 10.000 totales (5.000 en Ferrum 1 + 5.000 adicionales) |
| Tokens de entrenamiento | ~1,31 mil millones totales (~0,66 mil millones adicionales) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT con atención por grupos (GQA), normalización RMSNorm, activación SwiGLU, normalización de queries y claves (QK-norm) y embeddings posicionales rotatorios (RoPE). El vocabulario unificado de 40.192 entradas mezcla tokens de texto y tokens de imagen producidos por un codificador VQ-VAE, lo que técnicamente habilita la generación de imágenes como secuencias de tokens del mismo espacio que el texto.

El entrenamiento consistió en 5.000 pasos adicionales sobre los pesos de Ferrum 1 (que ya había completado 5.000 pasos), alcanzando 10.000 pasos totales y aproximadamente 1,31 mil millones de tokens vistos, con un tamaño de lote efectivo de 131.072 tokens por paso. La arquitectura y el tokenizer son idénticos a los de Ferrum 1; solo cambian los pesos. No se documenta el uso de RLHF, DPO ni ajuste por instrucciones: es un objetivo puro de modelado de lenguaje (predicción del siguiente token). Los datos de entrenamiento incluyen fuentes con licencia CC BY-NC, como ctu-aic y alpaca_czech_taco, según indica el autor.

## Capacidades

- Generación de texto por continuación de *prompt* (next-token prediction) en checo, eslovaco y polaco.
- Generación de imágenes mediante tokens VQ-VAE integrados en el vocabulario, según declara el autor (no se aportan ejemplos ni métricas de calidad de imagen).
- Modelado de lenguaje base: útil para experimentos de perplejidad y evaluación de tokenizers.
- No soporta *tool calling* ni *function calling*.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No soporta modo de razonamiento explícito ni etiquetas think.
- No soporta instrucciones ni diálogo multi-turno: es un modelo exclusivamente de pretrain.
- Capacidad multilingüe limitada a las tres lenguas eslavas declaradas; no se documenta rendimiento en otras lenguas.

## Casos de uso

- Investigación sobre modelos pequeños en checo: sirve como checkpoint de referencia para estudiar el efecto del *continued pretraining* (5.000 pasos extra) sobre la perplejidad en texto checo held-out, con una mejora documentada del 13,3 %.
- Evaluación de tokenizers y pipelines de datos: al compartir tokenizer con Ferrum 1, permite comparar directamente el impacto de más datos frente a cambios de vocabulario en un entorno controlado.
- Generación de texto experimental en checo: continuación de fragmentos literarios o periodísticos con `temperature` 0,7 y `repetition_penalty` 1,15–1,2, siempre con revisión humana por la incoherencia de las salidas.
- Reproducción de experimentos académicos: el repositorio incluye `compare_ferrum.py` y `compare_gui.py` para replicar la comparación de perplejidad y distinct-3 sobre un corpus held-out propio.
- Pruebas de concepto de multimodalidad de bajo coste: experimentar con la generación de imágenes como secuencias de tokens VQ-VAE en un modelo de 107 M de parámetros que cabe en CPU o en una GPU de consumo.
- Docencia y formación: ejemplo didáctico de arquitectura transformer moderna (GQA, RoPE, SwiGLU, QK-norm) en un tamaño manejable, con código de inferencia incluido en la carpeta `guru/`.
- Despliegue en Inference Endpoints: el repositorio incluye `handler.py` y un ejemplo de llamada vía API REST con curl para servir el modelo como endpoint de generación de texto.

## Benchmarks y rendimiento

El autor publica una comparación interna (no estándar) entre Ferrum 1 y Ferrum 1.1 sobre un corpus held-out checo de 40 párrafos escritos a mano, con los mismos prompts, semillas y parámetros de generación:

| Metrica | Ferrum 1 (5k pasos) | Ferrum 1.1 (10k pasos) |
|---|---|---|
| Perplejidad (held-out cs, menor es mejor) | 50,21 | 43,54 |
| Distinct-3 (mayor es menos repetición) | 0,997 | 0,928 |

La perplejidad mejora un 13,3 %, pero la diversidad léxica (distinct-3) empeora, lo que indica mayor tendencia a la repetición. El autor advierte que el corpus de evaluación es corto y no es un benchmark estándar, por lo que los resultados no son comparables con otros modelos. No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks convencionales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,25 GB en bf16 para los pesos (~107 M de parámetros), más el *overhead* del runtime y la caché KV para 1.024 tokens; en la práctica, menos de 1 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia interactiva.
- GPU profesionales (A100, H100) innecesarias para este tamaño; solo tendrían sentido para entrenamiento o evaluación por lotes a gran escala.
- Opciones de despliegue: el código propio del repositorio (`guru/`) con PyTorch en CUDA o CPU, y `handler.py` para Hugging Face Inference Endpoints. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato `.pt` no es directamente cargable por esas herramientas sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Ferrum 1.1 Base (este) | ~107 M | 1.024 | cs, sk, pl | other (revisar fuentes CC BY-NC) | `.pt` (PyTorch) |
| Ferrum 1 Base | ~107 M | 1.024 | cs, sk, pl | other | `.pt` (PyTorch) |
| Alternativas comparables de ~100 M en lenguas eslavas | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con su predecesor Ferrum 1, del mismo autor y con idéntica arquitectura y tokenizer. No se dispone de datos sobre otros modelos de tamaño similar entrenados específicamente para checo, eslovaco y polaco en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de pretrain puro: no entiende instrucciones, no responde preguntas de forma fiable y tiende a continuar el texto en lugar de contestar.
- Las continuaciones son a menudo incoherentes y contienen hechos falsos, según reconoce el propio autor.
- Tendencia a la repetición: el distinct-3 bajó de 0,997 a 0,928; se recomienda `repetition_penalty` entre 1,15 y 1,2 y revisión manual de las salidas.
- La gramática y la veracidad factual no son fiables; duplicar los pasos de entrenamiento no elimina estas limitaciones.
- Contexto muy corto (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno.
- Sesgos: no documentados explícitamente, pero probables en un modelo entrenado con corpus web y datasets como alpaca_czech_taco y ctu-aic.
- Licencia `other` de carácter temporal: los datos de entrenamiento incluyen fuentes CC BY-NC, por lo que el uso comercial requiere verificar la licencia de cada fuente antes de emplear el modelo en producción.
- El formato de pesos `.pt` con código de inferencia propio limita la integración con ecosistemas estándar (Transformers, vLLM, llama.cpp) sin trabajo adicional de conversión.
- La capacidad de generación de imágenes se declara en la model card, pero no se aportan ejemplos, métricas ni evaluación de calidad.
- Cero descargas y cero *likes* en el momento de la consulta: no hay validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/velkatomka/Axapaxa.Model-Ferrum-1.1-Base
- Modelo base (Ferrum 1): https://huggingface.co/velkatomka/Axapaxa.Model-Ferrum-1-Base
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
