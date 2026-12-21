# tahamajs/bert-comp-residual-svd-compressor-sst2

## Resumen

`bert-comp-residual-svd-compressor-sst2` es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`) fine-tuneado para clasificacion de sentimiento en GLUE SST-2 y posteriormente comprimido fisicamente mediante la tecnica `ResidualSVDCompressor` (Res-SVD / Spectral Residual LoRA) del proyecto NeuralOps, un framework de compresion de modelos de codigo abierto mantenido por el autor tahamajs.

El modelo parte de los 109.483.778 parametros del BERT-Base original y, tras aplicar una descomposicion SVD residual con rango `k=256`, queda reducido a 68.343.554 parametros, lo que supone una reduccion del 37,58 % y una ratio de compresion fisica de 1,60x. Sobre el modelo comprimido se aplica un proceso de "LoRA healing" (adaptadores LoRA de rango 8 entrenados durante 50 pasos) para recuperar parte de la precision perdida por la compresion.

Es relevante porque documenta de forma reproducible el compromiso entre ratio de compresion y precision en un modelo de clasificacion de texto pequeno y ampliamente conocido, con evaluacion pareto a cuatro rangos (`k=256, 128, 64, 32`) y artefactos serializados listos para cargar. Su licencia MIT y su tamano (0,1 GB de repositorio) lo hacen util como referencia de investigacion en compresion de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas, D=768) con modulo de compresion `ResidualSVDCompressor` |
| Parametros totales | 68.343.554 (comprimido, `k=256`); modelo base original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT-Base soporta 512 tokens, pero el checkpoint no lo declara explicitamente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch) |

Datos adicionales de compresion:

| Propiedad | Valor |
|---|---|
| Metodo de compresion | `residual_svd_compressor` (`ResidualSVDCompressor`, familia `svd`) |
| Rango showcase (`k`) | 256 |
| Ratio de compresion fisica | 1,60x (-37,58 % parametros) |
| LoRA healing | aplicado (r=8, 50 pasos, lr=2e-4, presupuesto de 45 s) |
| Tamano del repositorio | 0,1 GB |
| Libreria | neuralops |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con dimension oculta 768 y 109.483.778 parametros, fine-tuneado sobre GLUE SST-2 (clasificacion binaria de sentimiento en ingles). Sobre ese checkpoint se aplica `ResidualSVDCompressor`, un operador de compresion de NeuralOps que realiza una descomposicion en valores singulares residual sobre las matrices de peso, sustituyendo cada matriz por factores de bajo rango y un residuo espectral. El rango elegido para el checkpoint publicado es `k=256`, que reduce los parametros a 68.343.554.

Cuando la compresion zero-shot degrada la precision en mas de 2,0 puntos porcentuales con una reduccion superior a 1,10x, NeuralOps aplica un "LoRA healing": adaptadores LoRA de rango 8 entrenados durante 50 pasos con learning rate 2e-4 y un presupuesto de 45 segundos. En este checkpoint el healing se aplico y elevo la precision zero-shot del 60,32 % al 80,39 %.

La evaluacion pareto se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de GLUE SST-2 (872 muestras), con cuatro rangos evaluados (`k=256, 128, 64, 32`). La reconstruccion del modelo requiere cargar primero el BERT-Base original, aplicar `compress_model` con `residual_svd_compressor` en el rango correspondiente y luego cargar el state dict con `strict=False`.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (0 = negativo, 1 = positivo) sobre textos de opinion.
- Generacion de logits por secuencia para la tarea SST-2.
- Inferencia en modo evaluacion (`model.eval()`) sobre entradas tokenizadas con el vocabulario `bert-base-uncased`.
- Compatibilidad con la API universal de NeuralOps Hub (`load_surgeried_model`) para carga en una linea desde Hugging Face.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking: es un clasificador de texto puro.

## Casos de uso

- Analisis de sentimiento en resenas de producto: el modelo clasifica texto de opinion en positivo o negativo con un coste de inferencia reducido (68 M de parametros frente a 109 M del BERT-Base), adecuado para procesar lotes grandes de resenas en pipelines offline.
- Moderacion de contenido basada en polaridad: puede usarse como primera etapa de filtrado para detectar comentarios negativos en foros o redes sociales antes de enviarlos a un modelo mayor.
- Extraccion de senal en encuestas abiertas: clasificar respuestas de texto libre de encuestas NPS o de satisfaccion para agregar polaridad por segmento.
- Clasificacion de incidencias de soporte: etiquetar tickets o correos de cliente como queja o satisfaccion para enrutado automatico en un helpdesk.
- Baseline de investigacion en compresion de modelos: sirve como punto de comparacion reproducible para experimentos de SVD residual, LoRA healing y evaluacion pareto frente al BERT-Base original.
- Prototipado en entornos con recursos limitados: al ocupar 0,1 GB y 68 M de parametros, cabe en GPU consumer y en CPU para pruebas de integracion y demos.
- Filtrado previo en pipelines de analisis de opinion a mayor escala: usar el modelo comprimido como clasificador rapido y reservar un modelo mayor solo para los casos de baja confianza.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (GLUE SST-2, split validation, 872 muestras, RTX 3090):

| Modelo / variante | Ratio fisico | Parametros | Zero-shot Acc | Acc tras LoRA healing | Diferencia vs teacher |
|---|---:|---:|---:|---:|---:|
| Teacher (`bert-base-uncased` SST-2) | 1,00x | 109.483.778 | 91,63 % | 91,63 % | 0,00 |
| `k=256` (checkpoint publicado) | 1,60x | 68.343.554 (-37,6 %) | 60,32 % | 80,39 % | -11,24 |
| `k=128` | 2,32x | 47.109.890 (-57,0 %) | 52,75 % | 77,52 % | -14,11 |
| `k=64` | 3,00x | 36.493.058 (-66,7 %) | 51,03 % | 75,23 % | -16,40 |
| `k=32` | 3,51x | 31.184.642 (-71,5 %) | 51,15 % | 71,33 % | -20,30 |

La metrica declarada en el model-index (`accuracy = 80.39`, `verified: false`) corresponde al checkpoint `k=256` tras LoRA healing. El autor no declara resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 68 M de parametros en fp32 el modelo ocupa aproximadamente 273 MB de pesos, y en fp16 aproximadamente 137 MB, mas overhead de activaciones.
- GPU recomendadas: el autor evaluo en NVIDIA GeForce RTX 3090 (24 GB); por tamano, el modelo cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1 GB de VRAM libre.
- Opciones de despliegue: la model card solo documenta carga via `transformers` + `neuralops` (reconstruccion con `compress_model` y `load_state_dict(strict=False)`); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, y el formato `pytorch_model.bin` con topologia comprimida no es directamente compatible con esos motores sin reconstruir el grafo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor solo indica un presupuesto de 45 s para el entrenamiento LoRA healing, no metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `tahamajs/bert-comp-residual-svd-compressor-sst2` (k=256) | 68,3 M | no disponible | 80,39 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (teacher SST-2) | 109,5 M | 512 tokens (segun BERT-Base) | 91,63 % | Apache 2.0 | Hugging Face |
| Variantes comprimidas del mismo autor (k=128, 64, 32) | 47,1 M / 36,5 M / 31,2 M | no disponible | 77,52 % / 75,23 % / 71,33 % | MIT | Hugging Face |
| DistilBERT-base-uncased fine-tuneado en SST-2 | ~66 M | 512 tokens | no disponible en la informacion | Apache 2.0 | Hugging Face |

La comparativa con DistilBERT se incluye por similitud de tamano (66 M frente a 68 M), pero no se dispone de su resultado SST-2 en la informacion proporcionada. El checkpoint comprimido sacrifica 11,24 puntos de precision frente al teacher a cambio de una reduccion del 37,6 % de parametros.

## Limitaciones y advertencias

- La precision cae 11,24 puntos porcentuales respecto al teacher (80,39 % frente a 91,63 %), lo que puede ser inaceptable en produccion si se requiere alta exactitud.
- El modelo solo soporta ingles y solo la tarea de clasificacion binaria SST-2; no es un modelo generativo ni multilingue.
- La carga requiere reconstruir primero la topologia comprimida con `neuralops` y cargar el state dict con `strict=False`; no es un checkpoint estandar de `transformers` y puede fallar si la version de NeuralOps no coincide con la usada al serializar.
- La metrica de accuracy declarada en el model-index tiene `verified: false`: es un resultado autoinformado por el autor, no verificado de forma independiente.
- La evaluacion se realizo sobre el split de validacion de GLUE SST-2 (872 muestras), no sobre test; puede haber sobreajuste al conjunto de validacion por el proceso de seleccion de rango y healing.
- Riesgo de sesgo y alucinacion: no disponible de forma especifica en la informacion proporcionada; al ser un clasificador de sentimiento, el riesgo de alucinacion se limita a etiquetas erroneas en textos ambiguos o de dominio fuera de resenas.
- La licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` tiene licencia Apache 2.0; conviene revisar la compatibilidad de ambas al redistribuir.
- No se documentan cuantizaciones ni exportaciones a GGUF/ONNX, lo que limita su despliegue en motores de inferencia estandar sin trabajo adicional.
- El repositorio tiene 45 descargas y 0 likes en el momento de la consulta: es un artefacto de investigacion con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-residual-svd-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/residual_svd_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
