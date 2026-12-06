# tahamajs/bert-comp-cur-moe-compressor-sst2

## Resumen

`bert-comp-cur-moe-compressor-sst2` es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`) afinado en GLUE SST-2 y posteriormente comprimido mediante la tecnica `cur_moe_compressor` de la libreria NeuralOps, desarrollada por el usuario tahamajs. El modelo no introduce una arquitectura nueva: es un BERT de 12 capas y dimension oculta 768 que conserva la cabeza de clasificacion de sentimiento binaria (positivo/negativo) y al que se le han aplicado factores de bajo rango para reducir el numero de parametros fisicos.

El checkpoint serializado corresponde al rango Pareto `k=32`, que rebaja el modelo de 109.483.778 a 103.250.882 parametros (una reduccion del 5,69 %, ratio de compresion fisica de 1,06x). La precision declarada en la validacion de SST-2 es del 80,39 %, frente al 91,63 % del modelo profesor sin comprimir, lo que supone una perdida de 11,24 puntos porcentuales. En este rango concreto no se aplico el proceso de recuperacion con LoRA que si aparece en otros rangos del barrido.

Su relevancia es fundamentalmente metodologica: sirve como ejemplo reproducible del flujo de compresion de NeuralOps y como referencia de los compromisos entre ratio de compresion y precision en tareas de clasificacion de texto. No esta pensado como un modelo de produccion generalista, sino como un artefacto de investigacion sobre compresion de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas, D=768) con compresion CUR-MoE de bajo rango |
| Parametros totales | 103.250.882 (comprimido); 109.483.778 en el modelo base original |
| Parametros activos | no disponible (no es un MoE disperso en inferencia; la etiqueta `moe` hace referencia al motor de compresion) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT admite 512 tokens) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin` en coma flotante) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`) con `config.json`, `compression_summary.json` y activos de tokenizer de `bert-base-uncased` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder estilo BERT-Base con 12 capas, 768 dimensiones ocultas y atencion bidireccional completa, sobre el que se anade una cabeza de clasificacion de dos clases. El modelo parte de `google-bert/bert-base-uncased` ya afinado en GLUE SST-2 (el profesor alcanza 91,63 % de precision en validacion), y sobre ese checkpoint se aplica el compresor `cur_moe_compressor` (familia `low_rank`, implementado en `neuralops/compression/low_rank/cur_moe_compressor.py`). La compresion descompone pesos en factores de bajo rango con rango `k`, generando una topologia fisicamente distinta que debe reconstruirse antes de cargar el state dict.

El barrido de rangos evaluado sobre la particion de validacion de SST-2 (872 muestras) en una RTX 3090 muestra un comportamiento no monotonico: `k=256` y `k=128` reducen entre el 28 % y el 40 % de parametros pero hunden la precision al 61 % en zero-shot, y el proceso de recuperacion con LoRA (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s) empeora aun mas el resultado en esos rangos (50,92 % y 54,47 %). `k=64` baja al 53,67 % en zero-shot pero se recupera hasta el 75,00 % con LoRA. El checkpoint publicado (`k=32`) es el unico que conserva una precision razonable (80,39 %) sin necesidad de recuperacion, a costa de una compresion modesta (5,7 %). No se documentan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el ajuste se limita a la tarea SST-2.

## Capacidades

- Clasificacion de sentimiento binaria en ingles (positivo/negativo) sobre textos cortos, heredada del ajuste en GLUE SST-2.
- Codificacion contextual bidireccional reutilizable como extractor de caracteristicas para tareas descendentes en ingles, siempre que se reconstruya la topologia comprimida.
- Inferencia por lotes en CPU o GPU con el pipeline estandar de `transformers` tras cargar el state dict con `strict=False`.
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso ni modo thinking: es un encoder de clasificacion, no un modelo generativo.
- No tiene capacidades multimodales (vision, audio) ni soporte multilingue mas alla del vocabulario `bert-base-uncased` en ingles.
- Integracion con la API `neuralops.hub.load_surgeried_model` para carga en una linea desde el Hub.

## Casos de uso

- Clasificacion de resenas de producto o peliculas en ingles: el modelo devuelve una etiqueta binaria de sentimiento directamente utilizable en un pipeline de analisis de opinion, con la ventaja de un checkpoint de solo 197 MB que cabe en cualquier entorno.
- Filtrado previo de comentarios en foros o redes: al ser un encoder pequeno, permite procesar grandes volumenes de texto corto en CPU con latencia baja, descartando contenido negativo antes de un analisis mas costoso.
- Baseline de investigacion en compresion de modelos: sirve como referencia reproducible para comparar tecnicas de bajo rango (CUR-MoE frente a poda o cuantizacion) sobre una tarea estandar como SST-2.
- Docencia y experimentacion: el flujo de reconstruccion con `compress_model` y `load_state_dict(strict=False)` ilustra de forma practica como se serializa y recupera un modelo comprimido.
- Deteccion de deriva en sistemas de monitorizacion: al tener una precision de referencia conocida (80,39 %), puede usarse para validar que un pipeline de inferencia reconstruye correctamente los pesos comprimidos.
- Prototipado rapido de clasificadores de texto en entornos con recursos limitados: el checkpoint de 0,2 GB de repositorio se descarga y ejecuta en portatiles sin GPU dedicada.
- No es adecuado para tareas generativas, de dialogo, de codigo ni multilingues; para esos escenarios habria que recurrir a otros modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| GLUE SST-2 (validation, 872 muestras) | Accuracy | 80,39 % |

Barrido multi-rango declarado en la model card (RTX 3090, validacion SST-2):

| Rango (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con LoRA | Diferencia vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,40x | 78.026.498 (-28,7 %) | 61,24 % | 50,92 % | -40,71 % |
| 128 | 1,67x | 65.582.850 (-40,1 %) | 61,81 % | 54,47 % | -37,16 % |
| 64 | 1,70x | 64.542.978 (-41,0 %) | 53,67 % | 75,00 % | -16,63 % |
| 32 (publicado) | 1,06x | 103.250.882 (-5,7 %) | 80,39 % | 80,39 % | -11,24 % |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (103 M de parametros, unos 413 MB de pesos mas activaciones); en FP16 alrededor de 210 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evaluo en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo es sobredimensionado para esa tarjeta.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060, RTX 4090, e incluso en CPU con `torch` estandar.
- Opciones de despliegue: `transformers` con `BertForSequenceClassification` tras reconstruir la topologia con `neuralops.core.compression_pipeline.compress_model`; la API `neuralops.hub.load_surgeried_model` simplifica la carga. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no existir pesos GGUF no es directamente compatible con llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor menciona un presupuesto de 45 s para el proceso de recuperacion LoRA, no para inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-cur-moe-compressor-sst2` (k=32) | 103,25 M (comprimido) | no disponible | 80,39 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` afinado en SST-2 (profesor) | 109,48 M | 512 tokens | 91,63 % | Apache 2.0 (modelo base) | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,96 M | 512 tokens | ~91 % (referencia habitual de la comunidad) | Apache 2.0 | Hugging Face |
| `roberta-base` afinado en SST-2 | 124,6 M | 514 tokens | ~94-95 % (referencia habitual de la comunidad) | MIT | Hugging Face |

La comparativa muestra que el checkpoint comprimido pierde mas de 11 puntos frente a su profesor y no supera a alternativas mas ligeras como DistilBERT, que ofrece mayor precision con menos parametros. Su interes es demostrativo del metodo de compresion, no competitivo en precision.

## Limitaciones y advertencias

- Precision muy inferior al profesor (-11,24 puntos en SST-2); no es recomendable para produccion con requisitos de exactitud altos.
- El barrido multi-rango muestra que la recuperacion con LoRA empeora la precision en `k=256` y `k=128`, lo que sugiere inestabilidad del proceso de healing en esos regimenes.
- Solo soporta ingles; cualquier uso en castellano u otros idiomas producira resultados degradados.
- Es un modelo de clasificacion binaria: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de clasificaciones erroneas en textos con ironia, sarcasmo o dominio alejado de resenas de peliculas.
- Sesgos inheridos de `bert-base-uncased` y del corpus SST-2 (resenas de cine en ingles), con posible sesgo de dominio y demografico.
- La carga requiere reconstruir la topologia comprimida antes de aplicar el state dict con `strict=False`; un uso ingenuo con `from_pretrained` estandar fallara o cargara pesos incompletos.
- La licencia MIT permite uso comercial, pero el modelo base BERT tiene su propia licencia Apache 2.0 que conviene revisar.
- El checkpoint se distribuye en `pytorch_model.bin` (pickle), lo que implica riesgos de seguridad al cargar archivos de terceros; se recomienda `torch.load` con `weights_only=True` cuando sea posible.
- No hay resultados de benchmarks verificados de forma independiente; todos los datos provienen del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-cur-moe-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/cur_moe_compressor.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
