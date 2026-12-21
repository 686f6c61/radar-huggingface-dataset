# tahamajs/bert-comp-zerokv-neo-compressor-sst2

## Resumen

`tahamajs/bert-comp-zerokv-neo-compressor-sst2` es un checkpoint experimental de clasificacion de sentimiento derivado de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta 768) y ajustado sobre GLUE SST-2. El modelo aplica el compresor `zerokv_neo_compressor` (clase `ZeroKVNeoCompressor`, familia `kv_cache`) de la libreria NeuralOps, un mecanismo de poda no estructurada por norma L2 que preserva attention sinks y heavy hitters. El checkpoint publicado corresponde al rango Pareto `k=32`.

El resultado es un caso de fracaso documentado de forma explicita por el propio autor: con una huella de parametros identica a la del modelo base (ratio de compresion 1,00x, reduccion del 0,0%), la precision en la particion de validacion de SST-2 cae del 91,63% del profesor al 49,08%, practicamente el azar en una tarea binaria. El autor lo conserva como checkpoint de diagnostico empirico, no como modelo listo para produccion.

Su relevancia es metodologica: sirve como referencia negativa para investigar por que la poda L2 no estructurada degrada por completo un encoder BERT pequeno cuando no se acompana de reduccion fisica real ni de recuperacion LoRA efectiva (en este caso `LoRA Recovery Applied: False`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, D=768 |
| Parametros totales | 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (modelo base BERT-base-uncased: 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch) |
| Modelo base | `google-bert/bert-base-uncased` |
| Compresor | `zerokv_neo_compressor` (`ZeroKVNeoCompressor`, familia `kv_cache`) |
| Rango de compresion (`k`) | 32 |
| Ratio de compresion fisico | 1,00x (reduccion del 0,0%) |
| Libreria | `neuralops` |
| Tamano del repositorio | 0,5 GB |
| Pipeline | `text-classification` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 768 dimensiones de ocultacion con atencion bidireccional completa, preentrenado con objetivos de masked language modeling y next sentence prediction. Sobre esa base se realizo un ajuste supervisado para clasificacion binaria de sentimiento en GLUE SST-2, tarea que produce dos logits (negativo/positivo).

La innovacion tecnica del checkpoint es la aplicacion del compresor `zerokv_neo_compressor` de NeuralOps, descrito por el autor como una poda de pesos por norma L2 que preserva attention sinks y heavy hitters, orientada a la familia de compresion de KV cache. En la evaluacion multi-rango sobre `k=256, 128, 64 y 32` con 872 muestras de validacion en una RTX 3090, todos los rangos producen el mismo recuento de parametros (109.483.778) y la misma precision (49,08%), lo que indica que la poda no llego a materializarse como reduccion fisica y que el modelo colapso a una prediccion degenerada. La recuperacion LoRA (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s) no se aplico en el checkpoint serializado. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Clasificacion de texto binaria de sentimiento (negativo/positivo) en ingles, disenada para GLUE SST-2.
- Inferencia con la API estandar de `transformers` (`BertForSequenceClassification`) tras reconstruir la topologia NeuralOps con `compress_model`.
- No soporta generacion de texto, razonamiento multi-paso, codigo ni matematicas: es un encoder de clasificacion.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Capacidad multilingue limitada al ingles (`en`).
- No dispone de modo thinking, vision ni audio.
- El checkpoint se distribuye como artefacto de diagnostico/fracaso empirico, no como modelo funcional de sentimiento.

## Casos de uso

- Referencia negativa en experimentos de compresion: usar este checkpoint como linea base de "poda fallida" al comparar tecnicas de pruning, cuantizacion o destilacion sobre BERT-base en SST-2, midiendo si una tecnica propuesta evita el colapso al 49,08%.
- Auditoria de pipelines de compresion: reproducir el flujo `compress_model` con `zerokv_neo_compressor` y `rank=32` para verificar que la reduccion de parametros reportada (0,0%) coincide con la esperada, detectando fallos de materializacion de la poda antes de desplegar.
- Validacion de arneses de evaluacion: emplear el modelo para comprobar que un script de evaluacion sobre GLUE SST-2 (872 muestras de validacion) detecta correctamente una caida de 42,55 puntos frente al profesor del 91,63%.
- Estudio de attention sinks y heavy hitters: analizar las matrices de atencion del checkpoint para investigar como la preservacion de esos elementos interactua con la poda L2 en encoders BERT pequenos.
- Docencia e investigacion en compresion de modelos: ilustrar en un curso o articulo por que una poda no estructurada sin reduccion fisica ni recuperacion LoRA efectiva degrada la precision hasta el azar en una tarea binaria.
- Pruebas de integracion de la libreria NeuralOps: ejercitar la carga de `pytorch_model.bin` con `strict=False`, la descarga via `hf_hub_download` y la reconstruccion de topologia en entornos de CI, sin esperar calidad predictiva.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Accuracy | GLUE SST-2 (`nyu-mll/glue`, config `sst2`) | validation | 49,08% |

Evaluacion multi-rango reportada por el autor en RTX 3090 (24 GB), 872 muestras de validacion:

| Rango (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy healed | Delta vs profesor (91,63%) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,00x | 109.483.778 (-0,0%) | 49,08% | 49,08% | -42,55% |
| 128 | 1,00x | 109.483.778 (-0,0%) | 49,08% | 49,08% | -42,55% |
| 64 | 1,00x | 109.483.778 (-0,0%) | 49,08% | 49,08% | -42,55% |
| 32 (publicado) | 1,00x | 109.483.778 (-0,0%) | 49,08% | 49,08% | -42,55% |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,44 GB en FP32 para los 109,48 M de parametros (mas overhead de activaciones y tokenizador); el repositorio ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el autor evaluo en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: inferencia via `transformers` con `BertForSequenceClassification` tras reconstruir la topologia con `neuralops.core.compression_pipeline.compress_model`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 val accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-zerokv-neo-compressor-sst2` | 109,48 M | No disponible (base: 512) | 49,08% | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor citado por el autor) | 109,48 M | 512 | 91,63% (segun el autor) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,48 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,96 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa relevante es frente al propio profesor: mismo recuento de parametros (109.483.778) y misma arquitectura, pero una caida de 42,55 puntos de precision en SST-2. Frente a alternativas de la misma categoria (encoders BERT ajustados a SST-2), este checkpoint no es competitivo por su colapso predictivo.

## Limitaciones y advertencias

- Precision en SST-2 del 49,08%, equivalente al azar en una clasificacion binaria: el modelo no es util para prediccion real de sentimiento.
- Checkpoint de diagnostico/fracaso empirico declarado por el autor; no debe desplegarse en produccion.
- La poda L2 no estructurada no produjo reduccion fisica de parametros (ratio 1,00x, 0,0% de ahorro), por lo que no aporta beneficio de tamano ni de latencia.
- La recuperacion LoRA no se aplico en el checkpoint serializado (`LoRA Recovery Applied: False`), por lo que no hay mitigacion del colapso.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo colapsado, sus predicciones son degeneradas y no fiables.
- Riesgo de alucinacion: no aplica en sentido generativo, pero las salidas de clasificacion son incorrectas de forma sistematica.
- Limitacion de idioma: solo ingles (`en`).
- Restricciones de licencia: MIT, permite uso comercial, pero el estado del modelo lo desaconseja tecnicamente.
- Caveat de produccion: requiere reconstruir la topologia NeuralOps con `compress_model` y cargar el state dict con `strict=False`; no es un checkpoint `transformers` estandar cargable directamente.
- La model card incluye un `repo_id` de ejemplo (`Hooshaai/bert-comp-zerokv-neo-compressor-sst2`) distinto del ID real del repositorio (`tahamajs/bert-comp-zerokv-neo-compressor-sst2`), lo que puede provocar errores al copiar el codigo de ejemplo.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-zerokv-neo-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Libreria NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/kv_cache/zerokv_neo_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
