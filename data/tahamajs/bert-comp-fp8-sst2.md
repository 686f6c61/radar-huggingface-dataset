# tahamajs/bert-comp-fp8-sst2

## Resumen

`tahamajs/bert-comp-fp8-sst2` es un checkpoint de clasificacion de sentimiento derivado de `google-bert/bert-base-uncased`, ajustado sobre GLUE SST-2 y comprimido mediante el compresor `FP8Compressor` de la libreria NeuralOps. Lo publica el usuario tahamajs dentro de su proyecto NeuralOps Compressed & LoRA-Healed Model Zoo, un banco de experimentos de compresion de modelos con cuantizacion y reparacion mediante LoRA.

El modelo mantiene los 109.483.778 parametros del BERT-Base original (12 capas, dimension oculta 768) y aplica cuantizacion FP8 en formato `e4m3` o `e5m2`, con escalado por tensor o por canal. El checkpoint serializado corresponde al rango Pareto `k=32`, que en este caso no produce reduccion fisica de parametros (ratio 1,00x), pero si cuantiza los pesos a 8 bits.

Su relevancia es metodologica mas que de rendimiento: sirve como referencia reproducible de un pipeline de compresion con cuantizacion FP8 y evaluacion multi-rango sobre un modelo pequeno y bien conocido, con una precision declarada de 91,86 % en la validacion de SST-2, ligeramente por encima del baseline del profesor (91,63 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder bidireccional, 12 capas, D=768) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (valor estandar de BERT-Base; no se especifica en la model card) |
| Tipos de cuantizacion | FP8 (`e4m3` o `e5m2`), escalado `per_tensor` o `per_channel`; usa `torch.float8_e4m3fn` nativo en SM >= 8.9 y emulacion en CPU o GPU antiguas |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado), mas `config.json`, `compression_summary.json` y assets del tokenizer de `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 768 dimensiones ocultas con 109.483.778 parametros, preentrenado de forma no supervisada (MLM y NSP) y ajustado posteriormente para clasificacion de secuencias con 2 etiquetas (negativo/positivo) sobre GLUE SST-2.

Sobre ese checkpoint se aplica el compresor `FP8Compressor` de NeuralOps, que realiza cuantizacion post-entrenamiento a FP8. La evaluacion se hizo en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de SST-2 (872 muestras), comparando cuatro rangos (`k=256, 128, 64, 32`). Cuando la compresion zero-shot degrada la precision mas de 2,0 puntos con una reduccion superior a 1,10x, NeuralOps activa un "healing" con LoRA de rango 8 (50 pasos, lr=2e-4, presupuesto de 45 s). En este checkpoint el healing no fue necesario (`LoRA Recovery Applied: False`) y el rango `k=32` no reduce parametros fisicamente, por lo que el beneficio es unicamente la cuantizacion a 8 bits.

## Capacidades

- Clasificacion de sentimiento binaria en ingles (0 = negativo, 1 = positivo) sobre textos cortos, tipico de resenas.
- Inferencia de texto con BERT-Base estandar: representaciones contextuales bidireccionales de hasta 512 tokens.
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso ni modo thinking.
- No tiene capacidades multimodales (ni vision ni audio).
- Multilingue: no; el vocabulario y el ajuste son exclusivamente en ingles (`bert-base-uncased`).
- Salida: logits de 2 clases; la prediccion se obtiene con `argmax`.

## Casos de uso

- Clasificacion de resenas de producto en ingles: el modelo devuelve directamente la polaridad de una resena en una sola pasada, con una ventana de 512 tokens suficiente para resenas tipicas.
- Moderacion de comentarios y deteccion de toxicidad basica: como filtro previo de sentimiento negativo en foros o secciones de comentarios en ingles.
- Analisis de encuestas abiertas (NPS, CSAT): agregacion de respuestas de texto libre en ingles clasificandolas como positivas o negativas para calcular metricas de satisfaccion.
- Monitorizacion de redes sociales: pipeline de clasificacion por lotes de menciones en ingles para detectar picos de sentimiento negativo.
- Referencia de benchmarking de compresion: util como baseline reproducible para comparar tecnicas de cuantizacion FP8 frente a BERT-Base sin comprimir sobre SST-2.
- Validacion de pipelines NeuralOps: el repositorio incluye `compression_summary.json` y scripts de carga, lo que permite verificar el flujo completo de reconstruccion del modelo comprimido en entornos de investigacion.
- Clasificacion en entornos con GPU SM >= 8.9: el uso de FP8 nativo reduce el ancho de banda de memoria de los pesos, adecuado para despliegues de baja latencia en tarjetas compatibles (por ejemplo RTX 4070 o superiores).

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Sentiment Classification | GLUE SST-2 | validation | Accuracy | 91,86 % |

Evaluacion multi-rango declarada en la model card (RTX 3090, 872 muestras de validacion):

| Rango (`k`) | Ratio fisico | Parametros comprimidos | Zero-Shot Acc | Healed Acc | Diferencia vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 1,00x | 109.483.778 (-0,0 %) | 91,86 % | 91,86 % | +0,23 % |
| 128 | 1,00x | 109.483.778 (-0,0 %) | 91,86 % | 91,86 % | +0,23 % |
| 64 | 1,00x | 109.483.778 (-0,0 %) | 91,86 % | 91,86 % | +0,23 % |
| 32 (checkpoint publicado) | 1,00x | 109.483.778 (-0,0 %) | 91,86 % | 91,86 % | +0,23 % |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint serializado ocupa 208,9 MB; con pesos FP8 el modelo cabe holgadamente en menos de 1 GB de VRAM, incluido el overhead de activaciones para secuencias de hasta 512 tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; para FP8 nativo se requiere SM >= 8.9 (RTX 4070 o superior, L4, H100). En GPUs anteriores (RTX 3090, A100) o en CPU se usa emulacion, con el coste asociado.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4090, etc.), y tambien en CPU.
- Opciones de despliegue: la model card solo documenta la carga via `neuralops.hub.load_surgeried_model` y la reconstruccion manual con `transformers` + `neuralops.core.compression_pipeline.compress_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato `pytorch_model.bin` con buffers FP8 no es directamente compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-fp8-sst2` | 109,5 M (FP8) | 512 (estandar BERT) | 91,86 % (declarado) | MIT | Hugging Face, libreria neuralops |
| `google-bert/bert-base-uncased` (profesor) | 109,5 M | 512 | 91,63 % (segun la model card) | Apache 2.0 | Hugging Face, transformers |
| BERT-Base ajustado en SST-2 (referencia habitual) | 109,5 M | 512 | en torno a 92-93 % en la literatura publica | Apache 2.0 | Hugging Face, transformers |

La comparativa se limita al modelo base y a variantes de BERT-Base ajustadas en SST-2; no se dispone de datos de otros modelos comprimidos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el tokenizer `bert-base-uncased` y el ajuste en SST-2 no garantizan un comportamiento correcto en otros idiomas.
- Tarea muy acotada: clasificacion binaria de sentimiento; no es un modelo generativo ni un asistente.
- Riesgo de alucinacion no aplicable en sentido estricto, pero si riesgo de clasificaciones erroneas en textos con sarcasmo, negaciones complejas o dominios alejados de resenas.
- La cuantizacion FP8 en GPUs sin SM >= 8.9 se emula por software, lo que puede incrementar la latencia y anadir pequenas diferencias numericas respecto al modelo en FP32/FP16.
- El checkpoint se serializa como `pytorch_model.bin`, no como `safetensors`; esto implica cargar con `torch.load`, con las precauciones de seguridad habituales.
- Aunque la licencia del repositorio es MIT, el modelo base `google-bert/bert-base-uncased` tiene licencia Apache 2.0; conviene revisar las condiciones de ambas antes de un uso comercial.
- El "healing" con LoRA no se aplico en este checkpoint (`LoRA Recovery Applied: False`), por lo que no hay adaptadores LoRA activos que puedan afectar la inferencia.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index).
- El repositorio tiene muy poca traccion (64 descargas, 0 likes) y la libreria `neuralops` es un proyecto personal; el soporte y la mantenibilidad a largo plazo no estan garantizados.
- La carga requiere reconstruir la topologia del modelo comprimido con `compress_model` antes de cargar el state dict; no es un `from_pretrained` estandar de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-fp8-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor FP8: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/fp8_compressor.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
