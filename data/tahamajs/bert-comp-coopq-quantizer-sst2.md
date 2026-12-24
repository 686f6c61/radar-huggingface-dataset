# tahamajs/bert-comp-coopq-quantizer-sst2

## Resumen
`bert-comp-coopq-quantizer-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado para clasificacion de sentimiento sobre GLUE SST-2 y procesado con el motor de compresion `coopq_quantizer` (`coopq_factory`) de la libreria NeuralOps, publicado por el usuario `tahamajs`. El modelo resuelve una tarea concreta de clasificacion binaria de texto en ingles (0 = negativo, 1 = positivo) y se distribuye como ejemplo de referencia del zoo de compresion "Compressed & LoRA-Healed Model Zoo" del proyecto NeuralOps.

El checkpoint empaquetado corresponde al rank Pareto `k=32` y declara una accuracy de 91.63 % en el split de validacion de GLUE SST-2, identica al baseline del profesor. Cabe destacar que las cifras publicadas indican una ratio de compresion fisica de 1.00x y una reduccion de parametros del 0.00 % (109.483.778 parametros efectivos), es decir, en este punto de la configuracion no se observa ahorro real de parametros; el interes del repositorio es mas metodologico (evaluacion multi-rank y telemetria reproducible) que de eficiencia final.

La arquitectura subyacente es BERT-base (12 capas, dimension oculta 768, encoder transformer bidireccional) en su variante uncased, con vocabulario estandar de `bert-base-uncased`. El modelo se publica bajo licencia MIT y esta orientado a desarrolladores e investigadores que evaluen tecnicas de cuantizacion y compresion sobre modelos de clasificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (encoder transformer bidireccional, 12 capas, D=768) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (BERT-base estandar, normalmente 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | coopq_quantizer (compresor de cuantizacion de NeuralOps), rank k=32 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | pytorch_model.bin (state dict de PyTorch); sin GGUF ni safetensors |

## Arquitectura y entrenamiento
El modelo parte de `google-bert/bert-base-uncased` y se afina para clasificacion de secuencias con `num_labels=2` sobre GLUE SST-2. Sobre esa base, NeuralOps aplica el compresor `coopq_quantizer` (clase `coopq_factory`, familia de cuantizacion) con un rank de evaluacion Pareto `k=32`. La carga requiere reconstruir la topologia comprimida mediante `compress_model` antes de inyectar el state dict serializado.

Segun la model card, se evaluaron cuatro ranks (256, 128, 64 y 32) sobre el split de validacion de SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 de 24 GB. En todos los ranks la ratio fisica fue de 1.00x y la accuracy se mantuvo en 91.63 %, con un delta de paridad de +0.00 % frente al profesor. La model card indica que NeuralOps activa "LoRA healing" (r=8, 50 pasos, lr=2e-4, presupuesto de 45 s) cuando la compresion zero-shot degrada la accuracy mas de 2.0 % con una reduccion superior a 1.10x; en este caso concreto, el healing figura como no aplicado (`LoRA Recovery Applied: False`) porque no se observo degradacion.

## Capacidades
- Clasificacion de texto binaria (sentimiento positivo/negativo) en ingles.
- Inferencia sobre textos cortos y medios, con la tokenizacion estandar de `bert-base-uncased`.
- Extraccion de logits para dos clases (0 = negativo, 1 = positivo), apta para umbralizacion personalizada.
- Integracion con el pipeline `text-classification` de Hugging Face y con la API `load_surgeried_model` de NeuralOps Hub.
- Reconstruccion programatica de la topologia comprimida mediante `neuralops.core.compression_pipeline.compress_model`.
- Telemetria reproducible de compresion (`compression_summary.json`) con resultados multi-rank.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso
- Analisis de sentimiento en resenas de producto o reseñas de servicios en ingles: el modelo clasifica cada texto en positivo o negativo con una accuracy declarada del 91.63 % en SST-2, adecuado para pipelines de moderacion o monitorizacion de opinion.
- Clasificacion de comentarios en redes sociales o foros: al ser un encoder ligero (109 M de parametros) se puede desplegar en CPU o GPU de gama media para procesar volumenes medios de mensajes en lote.
- Filtrado previo en sistemas de atencion al cliente: etiquetar tickets o mensajes entrantes por polaridad antes de enrutarlos a un agente humano o a un bot.
- Investigacion en compresion de modelos: el repositorio sirve como caso de estudio reproducible para comparar `coopq_quantizer` frente a otros metodos (cuantizacion estandar, pruning, LoRA) en una tarea estandar como SST-2.
- Evaluacion de pipelines de compresion en entornos academicos: la telemetria `compression_summary.json` y los cuatro ranks evaluados permiten reproducir las curvas Pareto sin reentrenar.
- Prototipado de clasificadores personalizados: al cargar el checkpoint y sustituir la cabeza de clasificacion se puede reutilizar como base para otras tareas binarias de sentimiento o deteccion de toxicidad en ingles.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card:

| Tarea | Dataset | Split | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| Sentiment Classification | GLUE SST-2 | validation | Accuracy | 91.63 | No |

Evaluacion multi-rank publicada en la model card (RTX 3090, 872 muestras de validacion):

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con healing |
|---|---|---|---|---|
| 256 | 1.00x | 109.483.778 (-0.0 %) | 91.63 % | 91.63 % |
| 128 | 1.00x | 109.483.778 (-0.0 %) | 91.63 % | 91.63 % |
| 64 | 1.00x | 109.483.778 (-0.0 %) | 91.63 % | 91.63 % |
| 32 (checkpoint publicado) | 1.00x | 109.483.778 (-0.0 %) | 91.63 % | 91.63 % |

No se han publicado resultados adicionales de benchmarks (por ejemplo, MMLU, HumanEval o GSM8K) en la informacion disponible; dichos benchmarks no aplican a un clasificador de sentimiento.

## Requisitos de hardware
- VRAM estimada: el state dict pesa aproximadamente 208,9 MB en `pytorch_model.bin`; en inferencia con precision FP32 se requieren del orden de 0,5-1 GB de VRAM, y en FP16 alrededor de 0,45 GB, asumiendo un tamano de lote pequeno (estimacion orientativa basada en el tamano del checkpoint y el conteo de parametros, no publicada en la model card).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; la model card documenta evaluacion en NVIDIA GeForce RTX 3090 (24 GB).
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con al menos 2 GB de memoria disponible; tambien en CPU.
- Opciones de despliegue: no es compatible con `llama.cpp`, Ollama ni vLLM en sentido estricto (no es un modelo generativo ni usa GGUF); el despliegue documentado es mediante PyTorch y Transformers (`BertForSequenceClassification`) mas el pipeline `compress_model` de NeuralOps, o la API `load_surgeried_model` de NeuralOps Hub. Tambien es posible exportar a ONNX o TorchScript por cuenta del usuario, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles. La model card cita un presupuesto de 45 s para el procedimiento de LoRA healing, no la latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-coopq-quantizer-sst2 (este) | 109.483.778 | no disponible | 91.63 % (validacion, declarado por el autor) | MIT | Hugging Face, via NeuralOps |
| google-bert/bert-base-uncased + cabeza SST-2 | 109.483.778 | 512 tokens | ~91-93 % en SST-2 (depende del afinado) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | ~66 M | 512 tokens | ~91.3 % en SST-2 (referencia publica) | Apache 2.0 | Hugging Face |

La comparativa se basa en cifras ampliamente publicadas para los modelos de referencia; el unico valor reportado en la model card de este repositorio es el 91.63 % de SST-2. No se dispone de datos publicados para variantes cuantizadas comparables dentro de la misma busqueda.

## Limitaciones y advertencias
- Sesgo de dominio: afinado exclusivamente sobre SST-2 (resenas de peliculas) y en ingles; el rendimiento fuera de ese dominio o en otros idiomas no esta medido.
- Ingles unicamente: la model card declara `language: en`; no se garantiza calidad en castellano ni otros idiomas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede producir clasificaciones erroneas en textos sarcasticos, ambiguos o con negaciones complejas.
- La compresion declarada es de 1.00x (0 % de ahorro de parametros), por lo que este checkpoint no ofrece ventajas de memoria o velocidad frente al BERT-base original; su interes es de evaluacion del metodo, no de eficiencia.
- La model card no ha sido verificada (`verified: false` en el model-index); los 91.63 % son datos declarados por el autor.
- Requiere reconstruir la topologia comprimida con NeuralOps (`compress_model`) antes de cargar el state dict; no es un checkpoint que se pueda cargar directamente con `from_pretrained` estandar.
- La licencia MIT se remite al `LICENSE` del repositorio GitHub de NeuralOps; conviene verificar el contenido exacto antes de uso comercial.
- El repositorio tiene un unico autor y sin validacion comunitaria aparente (0 likes, 42 descargas a la fecha de la ficha); no hay garantia de mantenimiento.
- No se documenta la longitud de contexto real del checkpoint tras la cuantizacion; asumir 512 tokens como en BERT-base hasta confirmacion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-coopq-quantizer-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor `coopq_quantizer`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/coopq_quantizer.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
