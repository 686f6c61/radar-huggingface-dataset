# tahamajs/bert-block-transformer-hiba-sst2

## Resumen

`tahamajs/bert-block-transformer-hiba-sst2` es un checkpoint experimental publicado por Taha Majlesi dentro del proyecto NeuralOps, un "zoo" de mecanismos de atencion subcuadratica aplicados sobre arquitecturas transformer estandar. El modelo parte de `bert-base-uncased` (110M parametros, encoder de 12 capas) y sustituye los bloques de atencion softmax cuadratica por el mecanismo `block_transformer_hiba`, con complejidad efectiva O(N) u O(N log N) en lugar de O(N^2). El checkpoint se ha afinado y evaluado sobre la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles).

El interes del modelo no reside en su rendimiento predictivo, sino en su valor como prueba de concepto metodologica: demuestra un protocolo de destilacion con cache offline de representaciones del profesor (sin asignar VRAM al teacher durante el entrenamiento) y una serializacion modular que publica unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), reconstruyendo el backbone congelado desde el modelo base original. El entrenamiento completo se ejecuto en 47,3 segundos sobre una RTX 3090.

Es importante subrayar que el modelo **no supera el baseline**: alcanza un 50,92% de accuracy en SST-2 frente al 91,63% del profesor BERT-base, es decir, practicamente el nivel de azar en una tarea binaria. Se trata de un artefacto de investigacion sobre eficiencia arquitectonica, no de un clasificador listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atencion `block_transformer_hiba` (subcuadratica) en las 12 capas |
| Parametros totales | 110M (heredados de `bert-base-uncased`); checkpoint publicado ~55 MB en FP16 (solo atencion + cabeza) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT acepta 512 tokens; la model card no especifica el contexto del mecanismo Hiba) |
| Tipos de cuantizacion | FP16 en el checkpoint publicado; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16), con shim de codigo remoto `modeling_neuralops_bert.py`; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo mantiene la topologia de `bert-base-uncased` (12 capas, 768 de hidden, 12 cabezas) pero reemplaza la atencion multi-cabeza estandar por `block_transformer_hiba`, un mecanismo del catalogo NeuralOps que promete escalado subcuadratico O(N) u O(N log N). El backbone base permanece congelado y se reconstruye dinamicamente desde el Hub; el repositorio solo almacena los pesos de atencion destilados y la cabeza de clasificacion SST-2 en FP16.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": una primera etapa de alineamiento de subespacio oculto y una segunda etapa con KL sobre logits mas entropia cruzada de la tarea. La innovacion declarada es que las representaciones del profesor se cachean offline, de modo que el teacher no ocupa VRAM durante el ajuste (pico de 8.487 MB, todo del estudiante). Se ejecutaron 235 pasos en 47,3 s sobre una RTX 3090, con un throughput efectivo de 40.738 tokens/s. No se detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset mas alla de GLUE/SST-2.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre texto en ingles, unica tarea para la que fue ajustado.
- Inferencia via `AutoModelForSequenceClassification` de Transformers con `trust_remote_code=True`, o mediante la API `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.
- Carga modular de pesos de atencion sobre el backbone BERT congelado.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, agentes, vision ni audio.
- Capacidad multilingue: no disponible (solo ingles).
- No se documenta modo "thinking" ni etiquetas think.

## Casos de uso

- **Investigacion en atencion subcuadratica**: servir como punto de partida reproducible para comparar `block_transformer_hiba` con MHA estandar en tareas de clasificacion corta, reutilizando el protocolo de destilacion con cache offline.
- **Prototipado de destilacion sin VRAM de teacher**: el esquema de representaciones cacheadas permite experimentar con destilacion en GPUs de consumo (RTX 3090) sin cargar simultaneamente profesor y estudiante.
- **Banco de pruebas de serializacion modular**: util para validar flujos que publican solo pesos de atencion (~55 MB) y reconstruyen el backbone desde el Hub, reduciendo el almacenamiento de checkpoints.
- **Docencia y formacion**: ejemplo didactico de sustitucion de mecanismo de atencion en un transformer conocido y de evaluacion sobre GLUE SST-2.
- **Ingenieria de pipelines de evaluacion**: integrar el modelo en un harness de benchmarks GLUE para medir el coste real (accuracy, cross-entropy) de mecanismos de atencion alternativos.
- **Analisis de calibracion**: la cross-entropy de validacion reportada (0,7219) frente a la accuracy cercana al azar lo hace util para estudiar descalibracion en estudiantes subcuadraticos.
- No es adecuado como clasificador de sentimiento en produccion ni para analisis de opinion real.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras binarias), segun la model card:

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Estudiante post-KD | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63% | 50,92% | 50,92% | +0,00% |
| Cross-entropy de validacion | 0,2428 | no calibrada | 0,7219 | convergida |

Telemetria de entrenamiento: RTX 3090 24 GB, 47,3 s, 235 pasos, 40.738,1 tokens/s, pico de VRAM 8.487 MB.

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- **VRAM de inferencia**: el checkpoint publicado ocupa ~55 MB, pero al reconstruir el backbone BERT-base completo el consumo en FP32 ronda 0,5-1 GB; en FP16 en torno a 0,3-0,5 GB, mas activaciones segun longitud de secuencia.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor entreno en una RTX 3090 (24 GB), pero el modelo cabe sobradamente en GPUs de consumo como RTX 3060, RTX 4060 o incluso iGPU con suficiente memoria compartida.
- **Cabe en GPU de consumo**: si, con margen amplio.
- **Opciones de despliegue**: Transformers con `trust_remote_code=True`, API de NeuralOps (`neuralops.hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al ser un clasificador BERT, la integracion habitual seria via Transformers o TorchServe.
- **Latencia y throughput**: no se publican cifras de inferencia; el throughput de entrenamiento reportado es de 40.738 tokens/s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-block-transformer-hiba-sst2` | 110M (checkpoint 55 MB) | no disponible | 50,92% | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 110M | 512 tokens | 91,63% (segun la propia model card) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` (referencia habitual) | 110M | 512 tokens | ~92% en SST-2 (cifra habitual en la literatura, no verificada en esta ficha) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66M | 512 tokens | ~91% en SST-2 (cifra habitual en la literatura, no verificada en esta ficha) | Apache 2.0 | Hugging Face |

La comparativa deja claro que el modelo Hiba queda muy por debajo de cualquier alternativa BERT afinada para SST-2 en terminos de accuracy, y que su ventaja teorica es la complejidad asintotica del mecanismo de atencion, no el rendimiento en la tarea.

## Limitaciones y advertencias

- **Rendimiento practicamente aleatorio**: 50,92% de accuracy en una tarea binaria equivale a un clasificador trivial; no debe usarse para decisiones reales.
- **Destilacion sin mejora**: el paso post-KD no aporta ganancia (delta +0,00%), lo que sugiere un fallo de convergencia o de capacidad del mecanismo en esta configuracion.
- **Solo ingles y solo SST-2**: no hay evidencia de generalizacion a otras tareas GLUE ni a otros idiomas.
- **Dependencia de codigo remoto**: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar `modeling_neuralops_bert.py` antes de usarlo en entornos sensibles.
- **Serializacion modular**: el checkpoint no es autocontenido; necesita descargar `bert-base-uncased` para reconstruir el backbone, lo que anade dependencia de red y de versiones.
- **Sin datos de sesgo ni evaluacion de robustez**: no se documentan sesgos conocidos, tasas de alucinacion (no aplica a clasificacion) ni analisis de dominio.
- **Licencia MIT**: permite uso comercial, pero el estado experimental del modelo hace desaconsejable cualquier despliegue productivo.
- **Fecha de creacion futura en los metadatos** (2026-11-09): conviene verificar la procedencia y vigencia del repositorio antes de confiar en el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-block-transformer-hiba-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del proyecto NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
