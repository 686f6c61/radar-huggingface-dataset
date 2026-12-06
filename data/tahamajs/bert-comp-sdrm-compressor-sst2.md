# tahamajs/bert-comp-sdrm-compressor-sst2

## Resumen

`bert-comp-sdrm-compressor-sst2` es un checkpoint comprimido y "curado" con LoRA de `google-bert/bert-base-uncased` (109,48 M de parametros, 12 capas, dimension oculta 768), afinado sobre GLUE SST-2 y comprimido con el motor `sdrm_compressor` de la libreria NeuralOps. El autor es `tahamajs` y el modelo se publica bajo licencia MIT. El objetivo declarado es servir como ejemplo del zoo de modelos comprimidos de NeuralOps, aplicando compresion de bajo rango seguida de un proceso de "healing" con LoRA cuando la precision cae mas de 2 puntos porcentuales.

El checkpoint serializado corresponde al rango `k=32`, con un ratio de compresion fisico de 1,157x y una reduccion de parametros del 13,61% (de 109.483.778 a 94.587.098 parametros). El modelo resultante alcanza un 50,92% de accuracy en la particion de validacion de GLUE SST-2, frente al 91,63% del modelo profesor original, lo que supone una perdida de 40,71 puntos porcentuales respecto al baseline. Es, por tanto, un artefacto de investigacion sobre compresion, no un modelo listo para produccion.

La relevancia actual es metodologica: documenta de forma transparente el comportamiento de la compresion de bajo rango en un transformer BERT clasico y expone los rangos `k=256`, `k=128` y `k=64` como fallos de ejecucion (`FAIL_CRASH`), lo que resulta util para quienes investigan limites practicos de compresion. El modelo solo soporta ingles y la tarea de clasificacion de sentimiento binaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, D=768), comprimido con `sdrm_compressor` de bajo rango |
| Parametros totales | 94.587.098 (comprimido); 109.483.778 en el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT acepta hasta 512 tokens, pero no se declara en la model card) |
| Tipos de cuantizacion | no disponible (solo se mencionan factores de bajo rango y buffers de cuantizacion en el state dict) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (PyTorch), mas `config.json`, `compression_summary.json` y assets del tokenizer BERT |
| Rango de compresion | k=32 (ratio fisico 1,157x, reduccion del 13,61%) |
| Libreria | `neuralops` |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con dimension oculta 768 y 109,48 M de parametros, afinado previamente sobre GLUE SST-2 (clasificacion de sentimiento binaria, etiquetas 0=negativo, 1=positivo). Sobre ese checkpoint se aplica el compresor `sdrm_compressor` (familia `low_rank`, implementado en `neuralops/compression/low_rank/sdrm_compressor.py`), que factoriza pesos en componentes de bajo rango y genera un state dict con factores y buffers asociados.

El proceso de "healing" con LoRA se activa de forma condicional: cuando la compresion zero-shot degrada la accuracy mas de 2,0 puntos y el ratio de compresion supera 1,10x, NeuralOps aplica adaptadores LoRA de rango `r=8` durante 50 pasos con `lr=2e-4` y un presupuesto de 45 segundos. En el rango `k=32`, la evaluacion zero-shot da 85,09% y tras el healing se queda en 50,92%, lo que indica que el ajuste LoRA no recupera la precision y de hecho la empeora en este caso concreto. Los rangos `k=256`, `k=128` y `k=64` fallan con `FAIL_CRASH` durante la evaluacion fisica en una RTX 3090 (24 GB) sobre las 872 muestras de validacion de SST-2. No se documentan tokens de entrenamiento, composicion del dataset ni tecnicas de RLHF/DPO en la informacion disponible.

## Capacidades

- Clasificacion de sentimiento binaria en ingles (SST-2): salida de logits para dos clases (negativo/positivo).
- Generacion de texto: no soportada (es un encoder de clasificacion, no un modelo causal).
- Razonamiento, codigo y matematicas: no soportados como tareas nativas.
- Vision y audio: no soportados.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: limitadas al ingles.
- Modo "thinking": no disponible.
- Etiquetas think: no aplicables.

## Casos de uso

- Investigacion sobre compresion de modelos: usar el checkpoint como referencia reproducible para medir el impacto de la compresion de bajo rango (`k=32`) en la precision de un BERT-base afinado en SST-2, comparando con el baseline del 91,63%.
- Docencia y divulgacion: ilustrar en un curso o articulo como un pipeline de compresion con healing LoRA puede degradar severamente la accuracy y por que conviene validar cada rango antes de desplegar.
- Benchmarking de motores de compresion: comparar `sdrm_compressor` con otras tecnicas de pruning o factorizacion sobre el mismo dataset y modelo base, usando las 872 muestras de validacion como conjunto de referencia.
- Pruebas de integracion de la libreria NeuralOps: validar la API `load_surgeried_model` y el flujo `compress_model` en un entorno controlado antes de aplicarlo a modelos mayores.
- Analisis de robustez de clasificadores de sentimiento: estudiar como se distribuyen los errores de un modelo comprimido al 50,92% de accuracy frente al profesor, para entender que clases y ejemplos se degradan primero.
- Reproduccion de experimentos academicos: servir como artefacto de partida para papers sobre limites teoricos de la compresion de bajo rango en transformers encoder.
- No se recomienda su uso en atencion al cliente, moderacion de contenido ni ningun pipeline de produccion real, dado el bajo rendimiento.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card:

| Metrica | Valor |
|---|---|
| GLUE SST-2, validacion, accuracy (checkpoint empaquetado, k=32) | 50,92% |
| GLUE SST-2, validacion, accuracy zero-shot (k=32, sin healing) | 85,09% |
| Teacher baseline (`google-bert/bert-base-uncased` afinado en SST-2) | 91,63% |
| Parity delta frente al teacher | -40,71 puntos |
| Ratio de compresion fisico | 1,157x |
| Reduccion de parametros | 13,61% |
| Muestras de evaluacion | 872 (split de validacion) |
| Hardware de evaluacion | NVIDIA GeForce RTX 3090 (24 GB) |

Rangos evaluados y resultado:

| Rank (k) | Ratio fisico | Parametros comprimidos | Zero-shot | Healed | Parity vs teacher |
|---|---|---|---|---|---|
| 256 | no disponible | no disponible | FAIL_CRASH | no disponible | no disponible |
| 128 | no disponible | no disponible | FAIL_CRASH | no disponible | no disponible |
| 64 | no disponible | no disponible | FAIL_CRASH | no disponible | no disponible |
| 32 | 1,16x | 94.587.098 (-13,6%) | 85,09% | 50,92% (LoRA) | -40,71% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; el checkpoint ocupa 180,8 MB en `pytorch_model.bin`, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o mas, e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna; el autor valido el pipeline en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo es tan pequeno que tambien funciona en RTX 3060, RTX 4060, T4 o incluso en CPU.
- Cabe en GPU consumer: si, sin problema, en todas las GPU consumer actuales.
- Opciones de despliegue: al ser un `pytorch_model.bin` con topologia no estandar (requiere reconstruir el modelo comprimido con `compress_model` de NeuralOps antes de cargar el state dict), no es compatible directamente con vLLM, llama.cpp, Ollama o TGI. El flujo documentado es via `transformers` + `neuralops` (carga manual o `load_surgeried_model`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-sdrm-compressor-sst2` (k=32) | 94,59 M (comprimido) | no disponible | 50,92% | MIT | Hugging Face, requiere `neuralops` |
| `google-bert/bert-base-uncased` afinado en SST-2 (teacher) | 109,48 M | 512 tokens | 91,63% | Apache 2.0 | Hugging Face, `transformers` estandar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | ~91% (referencia publica) | Apache 2.0 | Hugging Face, `transformers` estandar |
| `textattack/bert-base-uncased-SST-2` | 109,48 M | 512 tokens | ~92% (referencia publica) | Apache 2.0 | Hugging Face, `transformers` estandar |

La comparativa muestra que el checkpoint comprimido pierde mas de 40 puntos de accuracy frente al teacher y frente a alternativas destiladas o afinadas estandar, a cambio de una reduccion de parametros de solo el 13,61%. El ahorro de tamano no compensa la perdida de calidad en ningun escenario practico.

## Limitaciones y advertencias

- Rendimiento muy degradado: 50,92% de accuracy en SST-2 frente al 91,63% del teacher, lo que equivale a un clasificador practicamente aleatorio en una tarea binaria.
- El proceso de healing LoRA empeora el resultado en este rango (de 85,09% zero-shot a 50,92% tras el healing), lo que sugiere un problema en el pipeline de recuperacion para `k=32`.
- Los rangos `k=256`, `k=128` y `k=64` fallan con `FAIL_CRASH`, por lo que el unico checkpoint disponible es el de peor calidad.
- Solo soporta ingles; no se ha validado en otros idiomas.
- No es compatible con tooling estandar (`vLLM`, `llama.cpp`, `Ollama`, `TGI`) sin reconstruir la topologia comprimida con la libreria `neuralops`.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas sistematicas por la degradacion del modelo.
- Sesgos: no documentados en la model card; al derivar de `bert-base-uncased` y SST-2, hereda los sesgos del corpus original y del dataset de resenas de peliculas.
- Restricciones de licencia: MIT permite uso comercial, pero el estado del modelo hace inviable su uso en produccion.
- El checkpoint requiere `strict=False` al cargar el state dict, lo que puede enmascarar pesos no inicializados correctamente.
- No se documentan tokens de entrenamiento, composicion del dataset ni procesos de RLHF/DPO.
- La model card no incluye informacion sobre cuantizacion ni sobre latencia/throughput.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-sdrm-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/sdrm_compressor.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
