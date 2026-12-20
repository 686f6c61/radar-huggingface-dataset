# tahamajs/bert-comp-hybridkv-compressor-sst2

## Resumen

`bert-comp-hybridkv-compressor-sst2` es un checkpoint de clasificacion de sentimiento en ingles derivado de `google-bert/bert-base-uncased`, fine-tuneado sobre GLUE SST-2 y comprimido fisicamente con el motor `hybridkv_compressor` (clase `HybridKVCompressor`, familia `kv_cache`) de la libreria NeuralOps, desarrollada por tahamajs. El modelo reduce el numero de parametros de 109.483.778 a 95.332.610 (−12,93 %, ratio de compresion fisica 1,148x) y aplica un proceso de recuperacion con LoRA de rango 8 para mitigar la perdida de precision.

La relevancia practica esta en el metodo: el compresor clasifica las cabezas de proyeccion en estaticas y dinamicas y acopla instancias de cache KV hibrida a las capas de atencion sin modificar los pesos originales, lo que permite evaluar un compromiso entre tamano del artefacto y accuracy downstream. El checkpoint publicado corresponde al rango `k=128` del barrido Pareto (k=256, 128, 64, 32) y alcanza un 89,68 % de accuracy en la particion de validacion de SST-2 (872 muestras), frente al 91,63 % del modelo profesor sin comprimir.

Es un modelo pequeno (repositorio de 0,2 GB, pesos de 182,9 MB), de licencia MIT y solo para ingles, pensado como pieza de referencia dentro de un zoo de modelos comprimidos mas que como un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), 12 capas, dimension oculta 768; compresion HybridKV sobre cabezas de proyeccion |
| Parametros totales | 95.332.610 (comprimido); base original 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en `pytorch_model.bin` (float, sin cuantizacion declarada) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado, requiere reconstruir la topologia comprimida antes de cargar) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (12 capas, D=768) con una cabeza de clasificacion de secuencia de 2 clases. Sobre esa base se aplica `HybridKVCompressor`: la herramienta clasifica las cabezas de proyeccion en estaticas y dinamicas y adjunta instancias de `HybridKVCache` a las capas de atencion sin alterar los pesos del modelo, lo que produce la reduccion fisica de parametros. La reconstruccion en inferencia exige invocar `compress_model` con `{"method": "hybridkv_compressor", "rank": 128}` antes de cargar el state dict con `strict=False`.

El ajuste se realizo sobre GLUE SST-2. Cuando la compresion zero-shot degradaba la accuracy mas de 2,0 puntos con una reduccion superior a 1,10x, NeuralOps aplicaba un "healing" con LoRA de rango 8 durante 50 pasos, con tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos. En el rango k=128 la accuracy zero-shot fue del 84,40 % y tras el healing subio al 89,68 %, lo que deja una brecha de 1,95 puntos respecto al profesor (91,63 %). El barrido completo, evaluado fisicamente en una NVIDIA GeForce RTX 3090 de 24 GB, muestra que rangos mas agresivos degradan rapidamente: k=64 llega a 85,09 % tras healing y k=32 a 79,93 %.

## Capacidades

- Clasificacion de sentimiento binaria (positivo/negativo) en ingles sobre textos cortos, formato SST-2.
- Extraccion de representaciones contextuales propias de BERT-base (utilizable como encoder para tareas derivadas).
- No dispone de generacion de texto, razonamiento multi-paso, codigo ni matematicas: es un modelo discriminativo.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni planificacion.
- Multilingue: no; solo ingles.
- Sin modo de razonamiento extendido, vision ni audio.
- Requiere la libreria NeuralOps para reconstruir la topologia comprimida; no es cargable directamente con `AutoModelForSequenceClassification.from_pretrained` sobre el repositorio.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve dos logits (negativo/positivo) y puede desplegarse en un pipeline de clasificacion por lotes; su tamano de 182,9 MB permite ejecutarlo en CPU con latencias de milisegundos por muestra.
- Filtrado de retroalimentacion en soporte tecnico: clasificar tickets o mensajes entrantes como positivos o negativos para priorizar escalados, usando el checkpoint como primera capa de triaje antes de un modelo mayor.
- Monitorizacion de reputacion en redes sociales: procesar volumen alto de menciones en ingles con un modelo de 95 millones de parametros, donde el ahorro de un 12,9 % en parametros reduce coste de memoria y de almacenamiento del artefacto.
- Linea base de investigacion en compresion de modelos: el repositorio incluye `compression_summary.json` con telemetria de los rangos 256, 128, 64 y 32, lo que permite reproducir el barrido Pareto y comparar tecnicas de compresion sobre una tarea estandar.
- Evaluacion de tecnicas de recuperacion con LoRA: sirve como caso de estudio reproducible del efecto del healing (de 84,40 % a 89,68 % en k=128) para calibrar presupuestos de ajuste en modelos comprimidos.
- Componente de un zoo interno de modelos comprimidos: al estar integrado en `COMPRESSOR_REGISTRY` de NeuralOps, puede registrarse y servirse junto a otros checkpoints con la misma API de carga (`load_surgeried_model`).

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2, validacion, accuracy | 89,68 % |
| Profesor sin comprimir (`bert-base-uncased` fine-tuneado) | 91,63 % |
| Zero-shot tras compresion k=128 | 84,40 % |
| Brecha frente al profesor | −1,95 puntos |

Barrido Pareto declarado por el autor (validacion SST-2, 872 muestras, RTX 3090):

| Rango (k) | Ratio fisico | Parametros comprimidos | Zero-shot | Tras LoRA | Brecha vs profesor |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,15x | 95.332.610 (−12,9 %) | 84,40 % | 89,68 % | −1,95 |
| 128 | 1,15x | 95.332.610 (−12,9 %) | 84,40 % | 89,68 % | −1,95 |
| 64 | 1,19x | 91.791.362 (−16,2 %) | 72,59 % | 85,09 % | −6,54 |
| 32 | 1,22x | 90.020.738 (−17,8 %) | 56,31 % | 79,93 % | −11,70 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (95,3 millones de parametros, unos 380 MB en float32 mas activaciones); el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor evaluo en una NVIDIA GeForce RTX 3090 de 24 GB, pero el modelo cabe holgadamente en tarjetas de 4 GB o menos.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 4060 y similares; tambien en CPU.
- Opciones de despliegue: la carga requiere la libreria NeuralOps para reconstruir la topologia (`compress_model` con `hybridkv_compressor` y rango 128) antes de cargar el state dict; no hay exportacion declarada a GGUF, ONNX ni TensorRT, por lo que llama.cpp, Ollama y vLLM no estan soportados sin conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor menciona un presupuesto de 45 segundos para el paso de healing con LoRA, no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-hybridkv-compressor-sst2` (k=128) | 95,3 M (comprimido) | no disponible | 89,68 % (declarado) | MIT | Hugging Face, requiere NeuralOps |
| `google-bert/bert-base-uncased` (profesor fine-tuneado SST-2) | 109,5 M | 512 tokens (estandar BERT) | 91,63 % (declarado por el autor) | Apache 2.0 | Hugging Face, transformers |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens (estandar) | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, transformers |

La comparativa con DistilBERT se ofrece solo como referencia de categoria (encoder pequeno para SST-2); no se dispone de cifras de accuracy verificadas para incluir en la tabla.

## Limitaciones y advertencias

- Solo ingles: cualquier texto en otro idioma produce predicciones sin garantia.
- Tarea unica: clasificacion binaria de sentimiento; no generaliza a otras tareas sin reentrenamiento de la cabeza.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas en textos sarcasticos, negaciones complejas o dominios alejados de SST-2.
- La accuracy declarada (89,68 %) no esta verificada (`verified: false` en el model-index) y procede del propio autor.
- Brecha de 1,95 puntos frente al profesor: en produccion con requisitos estrictos de precision puede ser preferible el modelo sin comprimir.
- Dependencia de la libreria NeuralOps y de un paso de reconstruccion de topologia: no es un checkpoint estandar de `transformers`, lo que complica el despliegue en infraestructuras que solo soportan safetensors/GGUF.
- El codigo de ejemplo de la model card referencia el repositorio `Hooshaai/bert-comp-hybridkv-compressor-sst2`, distinto del ID publicado (`tahamajs/bert-comp-hybridkv-compressor-sst2`); conviene verificar la ruta antes de usarlo.
- La licencia MIT del modelo remite al LICENSE del repositorio NeuralOps; el modelo base `bert-base-uncased` tiene licencia Apache 2.0, por lo que deben respetarse ambas.
- El checkpoint se distribuye como `pytorch_model.bin`, formato que requiere `torch.load` y no es compatible con cargadores restringidos a safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-hybridkv-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/kv_cache/hybridkv_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
