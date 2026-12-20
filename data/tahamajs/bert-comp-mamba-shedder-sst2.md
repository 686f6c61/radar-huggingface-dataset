# tahamajs/bert-comp-mamba-shedder-sst2

## Resumen
`bert-comp-mamba-shedder-sst2` es un checkpoint comprimido de `google-bert/bert-base-uncased` afinado para clasificacion de sentimiento binaria en GLUE SST-2. Lo publica el autor `tahamajs` dentro de su proyecto NeuralOps ("Compressor Zoo"), una libreria de compresion de modelos que combina poda estructurada basada en sensibilidad (`mamba_shedder_factory`) con "LoRA healing" para recuperar precision tras la poda. El checkpoint serializado corresponde al rango `k=32` de una evaluacion Pareto multi-rango (`k=256, 128, 64, 32`).

El modelo resultante tiene 92.445.206 parametros frente a los 109.483.778 del BERT-base original, es decir, una reduccion del 15,56 % y una ratio de compresion fisica de 1,184x. La arquitectura subyacente sigue siendo un transformer encoder BERT-base de 12 capas y dimension oculta 768, con 2 etiquetas de salida (negativo/positivo). Declara una precision de 83,03 % en la particion de validacion de SST-2 (872 muestras), frente al 91,63 % del profesor sin comprimir.

Su relevancia es metodologica mas que de rendimiento: documenta de forma reproducible el compromiso entre ratio de compresion y precision en un modelo pequeno de clasificacion, e incluye telemetria (`compression_summary.json`) y recetas de reconstruccion. Es un artefacto de investigacion, no un clasificador de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base), 12 capas, dimension oculta 768 |
| Parametros totales | 92.445.206 (comprimido); 109.483.778 en el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de `bert-base-uncased`; no se explicita en la model card) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en `pytorch_model.bin`; la model card menciona "quantization buffers" sin detallar) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch) |
| Libreria | `neuralops` (reconstruccion via `compress_model`); compatible con `transformers` tras reconstruir la topologia |
| Pipeline | `text-classification` |
| Dataset de evaluacion | GLUE SST-2, split validation (872 muestras) |
| Ratio de compresion | 1,184x (-15,56 % de parametros) |
| Tamano del repositorio | 0,2 GB (pesos ~176,9 MB) |

## Arquitectura y entrenamiento
La arquitectura es un BERT-base estandar (`google-bert/bert-base-uncased`) con cabeza de clasificacion de secuencia para 2 clases. Sobre ese modelo afinado en SST-2 se aplica el compresor `mamba_shedder` de NeuralOps, descrito en la model card como una fabrica de poda estructurada y "layer shedding" que identifica canales lineales no criticos mediante informacion de Fisher empirica y elimina capas de bajo residual. El resultado fisico es un checkpoint de 92.445.206 parametros con factores de bajo rango integrados.

Tras la poda, cuando la caida zero-shot supera el 2,0 % de precision con una reduccion mayor de 1,10x, NeuralOps aplica "LoRA healing": adaptadores LoRA de rango `r=8`, 50 pasos, tasa de aprendizaje `2e-4` y un presupuesto de 45 segundos. En este checkpoint el healing eleva la precision de 79,93 % (zero-shot) a 83,03 %. La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 de 24 GB. No se detalla el numero de tokens de entrenamiento, la composicion del dataset de afinado ni si hubo RLHF o DPO (en clasificacion de sentimiento no seria esperable).

## Capacidades
- Clasificacion de sentimiento binaria en ingles (negativo/positivo) sobre texto corto, en el dominio de resenas de SST-2.
- Generacion de logits y etiquetas mediante `BertForSequenceClassification`.
- Inferencia con el tokenizador estandar `bert-base-uncased` (vocabulario WordPiece en minusculas).
- Reconstruccion programatica de la topologia comprimida mediante la API de NeuralOps (`compress_model` con `method: "mamba_shedder"`, `rank: 32`).
- Carga directa desde el Hub con `load_surgeried_model` de NeuralOps.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles.

## Casos de uso
- Clasificacion de resenas de producto o pelicula en ingles: el modelo asigna una etiqueta binaria a cada texto; es adecuado para prototipos de analisis de sentimiento donde el coste de inferencia importa mas que la precision maxima.
- Investigacion en compresion de modelos: sirve como punto de referencia reproducible para comparar tecnicas de poda estructurada y LoRA healing sobre BERT-base con la misma receta y el mismo split de SST-2.
- Evaluacion de pipelines de despliegue ligero: al ocupar ~176,9 MB en disco, permite probar flujos de carga y reconstruccion con la libreria NeuralOps en entornos con recursos limitados.
- Filtrado de comentarios en una cola de moderacion: puede actuar como primera pasada para separar comentarios negativos de positivos antes de una revision humana, dado su coste bajo por inferencia.
- Benchmark interno de cuantizacion y poda: util como caso de prueba para medir el efecto de distintas cuantizaciones sobre un modelo ya comprimido.
- Docencia y demostraciones de tecnicas de compresion: la model card incluye telemetria multi-rango (`k=256, 128, 64, 32`) y scripts de reconstruccion, lo que facilita explicar el compromiso precision/compresion con datos concretos.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| GLUE SST-2 Validation Accuracy (modelo final) | 83,03 % | Declarado por el autor, no verificado (`verified: false`) |
| GLUE SST-2 Validation Accuracy (zero-shot tras poda) | 79,93 % | Antes de LoRA healing |
| GLUE SST-2 Validation Accuracy (profesor BERT-base) | 91,63 % | Baseline sin comprimir |
| Parity delta vs profesor | -8,60 % | Diferencia absoluta de precision |
| Ratio de compresion fisica | 1,184x | Reduccion de parametros del 15,56 % |
| Parametros comprimidos | 92.445.206 | Frente a 109.483.778 del base |
| Muestras de evaluacion | 872 | Split validation de SST-2 |
| Hardware de evaluacion | NVIDIA GeForce RTX 3090 (24 GB) | Segun la model card |

La tabla multi-rango de la model card muestra resultados identicos para `k=256, 128, 64 y 32` (mismo recuento de parametros, misma precision zero-shot y misma precision tras healing), lo que sugiere que el rango `k` no produjo variacion efectiva en esta configuracion.

## Requisitos de hardware
- VRAM estimada para inferencia: menos de 1 GB en precision completa (92,4 M de parametros en FP32, ~370 MB de pesos mas activaciones); en FP16 o cuantizado baja a unos 200 MB o menos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evaluo en una RTX 3090 de 24 GB, pero el modelo es sobradamente pequeno para GPUs de gama media.
- Cabe en GPU de consumo: si, en cualquier tarjeta consumer moderna (RTX 3060, RTX 4090, incluso iGPU con suficiente memoria compartida).
- Opciones de despliegue: la carga documentada es mediante la libreria `neuralops` (reconstruccion de topologia con `compress_model` y carga del state dict) o `load_surgeried_model`; no se documenta exportacion a ONNX, GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-mamba-shedder-sst2` | 92,4 M (comprimido) | 512 tokens | 83,03 % (no verificado) | MIT | Hugging Face, requiere NeuralOps para reconstruir |
| `google-bert/bert-base-uncased` (profesor) | 109,5 M | 512 tokens | 91,63 % segun la model card | Apache 2.0 | Hugging Face, transformers |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 tokens | No disponible en la informacion | Apache 2.0 | Hugging Face, transformers |

El modelo comprimido ocupa mas parametros que DistilBERT pero rinde por debajo del profesor BERT-base en SST-2; su ventaja es la trazabilidad del proceso de compresion y la telemetria asociada, no la eficiencia frente a alternativas ya destiladas.

## Limitaciones y advertencias
- La precision declarada (83,03 %) no esta verificada (`verified: false`) y procede del propio autor.
- La caida de precision frente al profesor es de 8,60 puntos porcentuales, considerable para una tarea de clasificacion binaria.
- El modelo esta afinado exclusivamente para SST-2 y en ingles; no generaliza a otros dominios ni idiomas sin reentrenamiento.
- La carga no es directa con `transformers`: hay que reconstruir la topologia comprimida con NeuralOps antes de cargar el state dict, lo que anade una dependencia externa y fragilidad en produccion.
- La model card menciona "quantization buffers" en el state dict sin especificar el esquema de cuantizacion, lo que dificulta reproducir el entorno exacto de inferencia.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas en textos ambiguos, sarcasticos o fuera de dominio.
- La licencia MIT permite uso comercial, pero conviene revisar la licencia del modelo base (`bert-base-uncased`, Apache 2.0) y la del repositorio NeuralOps.
- El repositorio tiene 65 descargas y 0 likes; no hay evidencia de uso comunitario ni de validacion independiente.
- Los resultados multi-rango son identicos para `k=256, 128, 64 y 32`, lo que plantea dudas sobre si el parametro `k` tuvo efecto real en esta configuracion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-mamba-shedder-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor `mamba_shedder`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/mamba_shedder.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
