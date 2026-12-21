# tahamajs/bert-comp-tomoe-compressor-sst2

## Resumen

`bert-comp-tomoe-compressor-sst2` es un checkpoint de clasificacion de sentimiento en ingles derivado de `google-bert/bert-base-uncased` (109,5 M de parametros, 12 capas, dimension oculta 768) y ajustado sobre GLUE SST-2. El autor, `tahamajs`, lo publica como pieza demostrativa de la libreria NeuralOps y de su motor de compresion `tomoe_compressor` (`ToMoECompressor`), que sustituye capas densas de feed-forward y proyeccion por equivalentes con estructura MoE de bajo rango.

El checkpoint serializado corresponde al rango `k=128`, con 77.965.346 parametros tras la compresion (reduccion del 28,79 %, ratio fisico 1,404x) y un adaptador LoRA de curacion (`r=8`, 50 pasos, `lr=2e-4`) aplicado para recuperar precision. Su relevancia es metodologica mas que de rendimiento: documenta una evaluacion Pareto multi-rango (`k=256, 128, 64, 32`) sobre la particion de validacion de SST-2 (872 muestras) en una RTX 3090, mostrando el coste en precision de la compresion agresiva.

El resultado final es una precision de 52,41 % en SST-2 frente al 91,63 % del modelo profesor, es decir, una caida de 39,22 puntos. Se trata, por tanto, de un artefacto de investigacion sobre compresion de modelos, no de un clasificador listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, D=768) con capas densas reemplazadas por equivalentes MoE de bajo rango via `ToMoECompressor` |
| Parametros totales | 77.965.346 (comprimido, k=128); base original 109.483.778 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de BERT-base: 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante en `pytorch_model.bin`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch con factores de bajo rango y adaptadores LoRA integrados) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 768 dimensiones de ocultacion con 109.483.778 parametros, preentrenado de forma enmascarada y afinado posteriormente sobre GLUE SST-2 (clasificacion binaria de sentimiento). Sobre esa base, NeuralOps aplica `ToMoECompressor`, un compresor de la familia `low_rank` que reemplaza dinamicamente capas densas de feed-forward y proyeccion por una version "MoE-ificada" equivalente, con rango `k` configurable.

La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre las 872 muestras de validacion de SST-2. Cuando la compresion zero-shot degradaba la precision mas de 2,0 puntos con una reduccion superior a 1,10x, se aplicaba curacion con LoRA (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 segundos). Los resultados por rango fueron: `k=256` (99.816.482 parametros, -8,8 %, 49,08 % de precision), `k=128` (77.965.346 parametros, -28,8 %, 52,41 % tras LoRA), `k=64` (51.423.266 parametros, -53,0 %, 49,20 % tras LoRA) y `k=32` (38.152.226 parametros, -65,2 %, 49,08 % tras LoRA). El checkpoint publicado es el de `k=128`.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre textos de resena.
- Inferencia de un unico paso sobre secuencias tokenizadas con el vocabulario `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`).
- Carga mediante reconstruccion del grafo comprimido: es necesario instanciar `BertForSequenceClassification`, aplicar `compress_model` con `tomoe_compressor` y rango 128, y cargar el state dict con `strict=False`.
- Carga simplificada mediante la API `load_surgeried_model` de `neuralops.hub`.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada al ingles, heredada del modelo base uncased.

## Casos de uso

- Investigacion sobre compresion de modelos: el checkpoint sirve como referencia reproducible para comparar el ratio de compresion frente a la caida de precision en clasificacion de texto, con telemetria completa en `compression_summary.json` para los rangos 256, 128, 64 y 32.
- Validacion de pipelines de NeuralOps: permite verificar de extremo a extremo el flujo de compresion, curacion LoRA y serializacion antes de aplicar la tecnica a modelos mayores o tareas mas exigentes.
- Docencia y experimentacion academica: ilustra de forma cuantitativa el compromiso entre eficiencia de parametros y rendimiento downstream, con una caida documentada de 39,22 puntos respecto al profesor.
- Analisis de sentimiento exploratorio en prototipos internos: puede ejecutarse en CPU o en GPU consumer para pruebas de concepto sobre resenas en ingles, siempre que se acepte una precision cercana al azar.
- Benchmarking de infraestructura de inferencia: al ocupar 151,5 MB de pesos, es util para medir latencia y throughput de frameworks sobre un modelo pequeno antes de escalar a otros checkpoints.
- Estudio de tecnicas de curacion con LoRA: la comparativa entre precision zero-shot (49,08 %) y tras curacion (52,41 % en k=128) permite evaluar la eficacia del presupuesto de ajuste de 45 segundos.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| GLUE SST-2, validacion, accuracy (checkpoint k=128 con LoRA) | 52,41 % |
| GLUE SST-2, validacion, accuracy zero-shot (k=128 sin curar) | 49,08 % |
| GLUE SST-2, validacion, accuracy del profesor (`bert-base-uncased` afinado) | 91,63 % |
| Diferencia respecto al profesor | -39,22 % |

Evaluacion multi-rango declarada por el autor (872 muestras de validacion de SST-2, RTX 3090):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy curada |
|---|---|---|---|---|
| 256 | 1,10x | 99.816.482 (-8,8 %) | 49,08 % | 49,08 % |
| 128 | 1,40x | 77.965.346 (-28,8 %) | 49,08 % | 52,41 % (LoRA) |
| 64 | 2,13x | 51.423.266 (-53,0 %) | 49,08 % | 49,20 % (LoRA) |
| 32 | 2,87x | 38.152.226 (-65,2 %) | 49,08 % | 49,08 % (LoRA) |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,6 GB en precision de 32 bits para los 77,97 M de parametros, mas las activaciones de una secuencia de hasta 512 tokens; el repositorio ocupa 0,2 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor realizo las evaluaciones en una NVIDIA GeForce RTX 3090 (24 GB), aunque el modelo es sobradamente pequeno para GPUs de gama media.
- Cabe en GPU consumer: si, incluidas GTX 1060, RTX 2060, RTX 3060 y superiores.
- Opciones de despliegue: la carga requiere la libreria `neuralops` para reconstruir la topologia comprimida (`compress_model` con `tomoe_compressor`, rango 128) antes de cargar el state dict con `strict=False`; tambien existe la API `load_surgeried_model` de `neuralops.hub`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-tomoe-compressor-sst2` (k=128) | 77,97 M | no disponible (base: 512) | 52,41 % | MIT | Hugging Face, requiere `neuralops` |
| `google-bert/bert-base-uncased` afinado en SST-2 (profesor) | 109,48 M | 512 | 91,63 % (segun el autor) | Apache 2.0 | Hugging Face, `transformers` |
| `google-bert/bert-base-uncased` sin afinar | 109,48 M | 512 | no disponible | Apache 2.0 | Hugging Face, `transformers` |

El checkpoint comprimido reduce un 28,8 % los parametros pero pierde 39,22 puntos de precision frente al profesor, por lo que no es una alternativa competitiva en calidad sino una demostracion del compromiso entre tamano y rendimiento.

## Limitaciones y advertencias

- Precision de 52,41 % en SST-2, apenas por encima del azar (50 %) en una tarea binaria: el modelo no es apto para uso en produccion.
- La evaluacion se declara no verificada (`verified: false`) y procede exclusivamente del autor.
- La carga no es directa con `AutoModelForSequenceClassification.from_pretrained`: exige reconstruir la topologia con `neuralops` y cargar el state dict con `strict=False`, lo que anade dependencia de una libreria externa y riesgo de desajustes silenciosos.
- Solo soporta ingles; cualquier texto en otro idioma producira predicciones sin sentido.
- La licencia MIT se aplica al artefacto, pero el modelo base `google-bert/bert-base-uncased` se distribuye bajo Apache 2.0; conviene revisar ambas condiciones en uso comercial.
- No se documentan sesgos especificos del checkpoint comprimido; los sesgos del modelo base en datos en ingles siguen siendo aplicables.
- Riesgo de alucinacion no aplicable al ser un clasificador, pero la salida de dos clases sobre textos fuera de dominio (no resenas) es poco fiable.
- El repositorio tiene 40 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-tomoe-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Libreria NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/tomoe_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
