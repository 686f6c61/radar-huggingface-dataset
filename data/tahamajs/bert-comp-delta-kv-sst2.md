# tahamajs/bert-comp-delta-kv-sst2

## Resumen

`tahamajs/bert-comp-delta-kv-sst2` es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`, 109.483.778 parametros, 12 capas, dimension oculta 768) fine-tuneado en GLUE SST-2 y posteriormente comprimido mediante el motor `delta_kv` de la libreria NeuralOps, con un rango Pareto seleccionado de `k=128`. El resultado es un modelo fisicamente reducido a 45.782.786 parametros (-58,18%), lo que supone una ratio de compresion de 2,391x, y curado con LoRA de recuperacion (`r=8`, 50 pasos, `lr=2e-4`) para mitigar la degradacion de exactitud.

El modelo resuelve una tarea concreta y acotada: clasificacion binaria de sentimiento en ingles sobre el split de validacion de SST-2 (872 muestras), con una exactitud declarada de 76,26% frente al baseline del profesor (91,63%), es decir, una perdida de paridad de -15,37 puntos. Su interes no es el rendimiento absoluto, sino servir como demostracion reproducible de una tecnica de compresion de cache KV aplicada a un transformer encoder pequeno, empaquetada junto con telemetria de evaluacion multi-rango (`k=256, 128, 64, 32`) y artefactos de reconstruccion.

Se trata de un artefacto de investigacion de nicho (56 descargas, 0 likes, creado en noviembre de 2026), no de un modelo listo para produccion. Su utilidad principal es como referencia para ingenieros que evaluan metodos de compresion estructural y estrategias de recuperacion con adaptadores de bajo rango.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder bidireccional, 12 capas, D=768) con topologia comprimida `delta_kv` |
| Parametros totales | 45.782.786 (comprimidos); base original 109.483.778 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT-Base original: 512 tokens) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin` con factores de bajo rango y buffers de cuantizacion integrados, sin detalle de esquema) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`); sin version GGUF ni safetensors publicada |
| Tarea (pipeline) | text-classification (clasificacion binaria de sentimiento) |
| Ratio de compresion | 2,391x (-58,18% de parametros) con `k=128` |
| Libreria | neuralops |
| Tamano del repo | 0,1 GB (pesos reportados: 89,6 MB) |
| Modelo base | google-bert/bert-base-uncased (fine-tune sobre GLUE SST-2) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un BERT-Base estandar: encoder transformer de 12 capas con atencion bidireccional completa, dimension de modelo 768 y cabeza de clasificacion de secuencia con 2 etiquetas. Sobre ese modelo se aplica el compresor `delta_kv` (registrado en `COMPRESSOR_REGISTRY` como `delta_kv`, familia `kv_cache`, implementado en `neuralops/compression/kv_cache/delta_kv.py`), que reduce el numero de parametros fisicos mediante factores de bajo rango sobre las proyecciones de clave-valor. El checkpoint serializado corresponde al rango `k=128`.

El proceso de recuperacion combina dos fases. Primero se evalua la compresion en modo zero-shot; cuando la caida de exactitud supera el 2,0% junto con una reduccion superior a 1,10x, NeuralOps dispara un ajuste LoRA dirigido (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 segundos). Los adaptadores resultantes quedan integrados en el state dict final. La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre las 872 muestras de validacion de SST-2.

Los datos de entrenamiento corresponden al dataset GLUE SST-2 (`nyu-mll/glue`, configuracion `sst2`). No se especifica en la informacion disponible el numero de tokens de preentrenamiento, la composicion del corpus ni si hubo RLHF o DPO (en un encoder de clasificacion como este, el ajuste se limita a fine-tuning supervisado y al proceso de healing con LoRA).

## Capacidades

- Clasificacion binaria de sentimiento en ingles (0 = negativo, 1 = positivo) sobre texto corto tipo resena.
- Inferencia sobre textos tokenizados con el vocabulario estandar `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`).
- Reconstruccion programatica del modelo comprimido mediante `neuralops.core.compression_pipeline.compress_model` con la especificacion `{"method": "delta_kv", "rank": 128}`.
- Carga simplificada a traves de la API `neuralops.hub.load_surgeried_model`, que devuelve modelo y tokenizador en una sola llamada.
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue: no; el modelo esta etiquetado exclusivamente como `en`.

## Casos de uso

- Clasificacion de resenas de producto en ingles: el modelo asigna polaridad positiva o negativa a textos cortos; es adecuado para lotes de resenas de baja criticidad donde el ahorro de memoria (89,6 MB de pesos frente a los ~440 MB del BERT-Base completo) importa mas que la exactitud absoluta.
- Filtrado previo en pipelines de moderacion de contenido: como primera etapa de triaje para separar comentarios con carga emocional negativa antes de pasar a un modelo mayor, aprovechando su huella reducida y su baja latencia previsible en CPU.
- Investigacion en compresion de modelos: el checkpoint sirve como punto de partida reproducible para comparar el efecto de distintos rangos `k` sobre una tarea estandar, ya que el repo incluye `compression_summary.json` con telemetria de los cuatro rangos evaluados.
- Validacion de tecnicas de LoRA healing: util para ingenieros que quieran reproducir el protocolo de recuperacion (`r=8`, 50 pasos, `lr=2e-4`) y medir su impacto frente a la compresion zero-shot.
- Benchmark interno de despliegue en hardware limitado: permite medir throughput y consumo de memoria de un encoder comprimido en GPU consumer o incluso en CPU, sin necesidad de infraestructura de servidor.
- Docencia y formacion sobre cuantizacion y compresion estructural: ejemplo autocontenido de como se serializa un modelo comprimido con factores de bajo rango y adaptadores integrados en un unico state dict.
- Analisis de sentimiento en conjuntos de datos academicos de juguete: para prototipos sobre SST-2 o corpus de resenas cortas en ingles donde la perdida de 15 puntos de exactitud no invalida la conclusion experimental.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) sobre GLUE SST-2, split de validacion (872 muestras):

| Modelo / configuracion | Exactitud SST-2 | Paridad vs profesor |
|---|---:|---:|
| Profesor (`bert-base-uncased` fine-tuneado) | 91,63% | referencia |
| `delta_kv`, `k=256` (zero-shot) | 59,52% | -32,11% |
| `delta_kv`, `k=256` (LoRA healing) | 50,92% | -40,71% |
| `delta_kv`, `k=128` (zero-shot) | 52,41% | -39,22% |
| `delta_kv`, `k=128` (LoRA healing, checkpoint publicado) | **76,26%** | **-15,37%** |
| `delta_kv`, `k=64` (zero-shot) | 51,38% | -40,25% |
| `delta_kv`, `k=64` (LoRA healing) | 51,15% | -40,48% |
| `delta_kv`, `k=32` (zero-shot) | 50,11% | -41,52% |
| `delta_kv`, `k=32` (LoRA healing) | 65,71% | -25,92% |

Tabla de evaluacion multi-rango segun la model card:

| Rango (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Zero-shot | Healed | Paridad vs profesor |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.016.450 (-38,8%) | 59,52% | 50,92% (LoRA) | -40,71% |
| **128** | **2,39x** | **45.782.786 (-58,2%)** | 52,41% | **76,26% (LoRA)** | **-15,37%** |
| 64 | 3,11x | 35.165.954 (-67,9%) | 51,38% | 51,15% (LoRA) | -40,48% |
| 32 | 3,67x | 29.857.538 (-72,7%) | 50,11% | 65,71% (LoRA) | -25,92% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,1 GB y los pesos reportados son 89,6 MB; en precision FP32 el modelo comprimido (45,78 M de parametros) requiere aproximadamente 183 MB solo de pesos, mas activaciones y buffers de atencion. En la practica cabe holgadamente en cualquier GPU con 2 GB o mas de VRAM.
- GPU recomendadas: cualquier NVIDIA desde una GTX 1050 Ti o superior; la evaluacion del autor se realizo en una RTX 3090 (24 GB), pero el modelo no aprovecha esa capacidad.
- Cabe en GPU consumer: si, sin restricciones practicas. Tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: la carga documentada pasa por la libreria `neuralops` (`compress_model` + `load_state_dict`, o `neuralops.hub.load_surgeried_model`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al no existir version GGUF, llama.cpp y Ollama no son opciones directas sin conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `tahamajs/bert-comp-delta-kv-sst2` | 45,78 M (comprimido) | no disponible | 76,26% | MIT | Hugging Face, via NeuralOps |
| `google-bert/bert-base-uncased` (fine-tune SST-2) | 109,48 M | 512 tokens | 91,63% (profesor declarado) | Apache 2.0 (modelo base) | Hugging Face, transformers |
| `textattack/bert-base-uncased-SST-2` | ~109 M | 512 tokens | ~92,7% (referencia habitual en la literatura) | Apache 2.0 | Hugging Face, transformers |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 tokens | ~91,3% (referencia habitual) | Apache 2.0 | Hugging Face, transformers |

La comparativa muestra que la compresion `delta_kv` a `k=128` reduce el tamano por debajo de DistilBERT, pero a costa de una caida de exactitud de unos 15 puntos frente al profesor y de unos 16 puntos frente a DistilBERT fine-tuneado en la misma tarea. Los valores de los modelos alternativos son referencias de la literatura y no estan incluidos en la informacion proporcionada para este modelo concreto; deben verificarse antes de usarse en decisiones de despliegue.

## Limitaciones y advertencias

- Degradacion severa de exactitud: 76,26% frente al 91,63% del profesor, con una paridad de -15,37 puntos. No es adecuado para tareas donde la precision importe.
- El checkpoint publicado (`k=128`) es el unico con recuperacion LoRA efectiva; en `k=256` y `k=64` el healing empeora el resultado zero-shot (50,92% y 51,15% respectivamente), lo que sugiere inestabilidad del protocolo de recuperacion.
- Resultados no verificados: la metrica tiene `verified: false` en el model-index y proviene unicamente del autor.
- Dependencia de la libreria `neuralops`: la carga requiere reconstruir la topologia comprimida antes de aplicar el state dict con `strict=False`, por lo que no funciona con un `from_pretrained` estandar de transformers.
- Sin version GGUF ni safetensors: la integracion con ecosistemas de inferencia optimizada (llama.cpp, Ollama, vLLM) no esta soportada de forma documentada.
- Solo ingles: el modelo esta etiquetado como `en` y no se ha evaluado en otros idiomas.
- Tarea unica: clasificacion binaria de sentimiento; no sirve para generacion, razonamiento ni otras tareas de NLP.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas sistematicas en dominios distintos de SST-2 (resenas de pelicula) por falta de generalizacion del fine-tuning.
- Sesgos: no se documenta ninguna evaluacion de sesgos ni de robustez frente a texto adversarial o dominios fuera de distribucion.
- Licencia MIT: permisiva para uso comercial, pero el modelo base `google-bert/bert-base-uncased` esta bajo Apache 2.0, cuyos terminos deben respetarse igualmente.
- Artefacto de investigacion: 56 descargas y 0 likes; sin mantenimiento demostrado ni soporte de la comunidad.
- La busqueda web asociada no devolvio resultados relevantes (solo una pagina comercial de Cultura), por lo que no hay informacion externa que valide o amplie la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-delta-kv-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor `delta_kv`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/kv_cache/delta_kv.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
