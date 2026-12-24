# tahamajs/bert-comp-astro-quantizer-sst2

## Resumen

`tahamajs/bert-comp-astro-quantizer-sst2` es un checkpoint de `google-bert/bert-base-uncased` fine-tuneado para clasificacion de sentimiento en GLUE SST-2 y procesado con el motor de compresion `astro_quantizer` de la libreria NeuralOps, en el rango Pareto seleccionado `k=32`. Lo publica el usuario `tahamajs` como parte de un "zoo" de modelos comprimidos y recuperados mediante LoRA. El modelo resuelve una tarea acotada de clasificacion binaria de texto en ingles (0 = negativo, 1 = positivo) con 109.483.778 parametros y una arquitectura transformer encoder clasica de 12 capas y dimension oculta 768.

La relevancia de esta ficha no esta en la tarea en si, sino en el metodo: sirve como referencia reproducible de un pipeline de cuantizacion min-max/simetrica con asignacion adaptativa de bits por canal guiada por la informacion de Fisher, sin reduccion fisica efectiva de parametros en este checkpoint concreto (ratio de compresion 1,00x). El autor declara 91,86 % de accuracy en la particion de validacion de SST-2 (872 muestras), frente a un 91,63 % de referencia del modelo profesor, es decir +0,23 puntos sin deterioro.

El repositorio ocupa 0,2 GB, se distribuye con licencia MIT y esta etiquetado para la libreria `neuralops`, no para `transformers` estandar, por lo que su carga requiere reconstruir primero la topologia comprimida con `neuralops.core.compression_pipeline` antes de aplicar el `state_dict`. A fecha de la ultima actualizacion del repositorio (19 de diciembre de 2026) acumula 37 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base) con cabecera de clasificacion de secuencias, 12 capas, D=768 |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base BERT-base: 512 tokens) |
| Tipos de cuantizacion | Cuantizacion uniforme min-max / simetrica con asignacion adaptativa de bits por canal de salida guiada por Fisher, rango de precision mixta [min_bits, max_bits]; configuracion concreta de bits no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch serializado, con factores de bajo rango, buffers de cuantizacion y adaptadores LoRA integrados); no se publican pesos en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta 768) y se fine-tunea sobre GLUE SST-2 para clasificacion binaria de sentimiento. Sobre ese checkpoint se aplica el compresor `astro_quantizer`, registrado como `AstroQuantizer` dentro de la familia de cuantizacion de NeuralOps (`neuralops/compression/quantization/astro_quantizer.py`). El motor implementa cuantizacion uniforme min-max y simetrica con asignacion adaptativa de bits por canal de salida mediante informacion de Fisher, soporta envoltorios `LoRALinear`, `nn.Linear` y `Conv1D` (GPT-2), dispone de un parametro `target_attention_only` para omitir FFN/MLP y preservar las cabeceras de clasificacion, y ofrece configuracion robusta del proceso.

En el checkpoint publicado con rango `k=32` no se aplico recuperacion LoRA (`LoRA Recovery Applied: False`) porque el proceso de cuantizacion no produjo perdida de precision relevante. El recuento de parametros comprimidos coincide con el original: 109.483.778 (`-0,00 %` de reduccion, ratio de compresion fisico 1,000x). El protocolo de evaluacion de NeuralOps contempla aplicar LoRA de recuperacion con rango `r=8`, 50 pasos y tasa de aprendizaje `2e-4` (presupuesto de 45 segundos) cuando la compresion zero-shot degrada la accuracy mas de 2,0 puntos porcentuales junto con una reduccion fisica superior a 1,10x; en las cuatro configuraciones evaluadas (`k=256, 128, 64, 32`) no se activo esa recuperacion. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion completa del dataset mas alla de GLUE SST-2.

## Capacidades

- Clasificacion de sentimiento binaria en ingles: devuelve logits para dos clases (0 = negativo, 1 = positivo).
- Inferencia sobre pares de texto/tokenizacion estandar de `bert-base-uncased` mediante `BertForSequenceClassification`.
- Extraccion de representaciones contextuales de secuencias de texto en ingles a traves del encoder BERT-base.
- Integracion en pipelines de inferencia PyTorch tras reconstruccion de la topologia comprimida con `neuralops`.
- No dispone de generacion de texto, tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Analisis de sentimiento de resenas de producto en ingles: el modelo clasifica cada resena en positiva o negativa con 91,86 % de accuracy en la validacion de SST-2, adecuado para monitorizacion agregada de opinion a escala de miles de documentos al dia.
- Triaje de comentarios en plataformas de atencion al cliente: permite enrutar automaticamente los mensajes negativos hacia agentes humanos y los positivos hacia respuestas automaticas, reduciendo el tiempo de primera respuesta.
- Senal auxiliar en sistemas de moderacion de contenido: la probabilidad de la clase negativa sirve como caracteristica adicional para priorizar revision de comentarios potencialmente conflictivos.
- Control de calidad de datos de entrenamiento: se puede usar para etiquetar automaticamente grandes volumenes de texto en ingles y filtrar muestras ruidosas antes de entrenar un modelo mayor.
- Investigacion en compresion de modelos: el checkpoint sirve como referencia reproducible del pipeline `astro_quantizer` de NeuralOps para comparar curvas de precision frente a ratio de compresion en rangos `k=256, 128, 64, 32`.
- Validacion de regresiones en pipelines MLOps: al estar empaquetado con `compression_summary.json` y metricas declaradas, se puede usar como caso de prueba para verificar que una version de la libreria de compresion reproduce la accuracy documentada (91,86 %).
- Clasificacion por lotes en entornos con restricciones de memoria: al ejecutarse en CPU o en GPU consumer con un modelo de 0,2 GB de artefactos, es viable para trabajos batch nocturnos de etiquetado.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en el `model-index` de la model card. La metrica de accuracy figura como `verified: false`.

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy (validacion) | GLUE SST-2, config `sst2`, split `validation` (872 muestras) | 91,86 |

Comparativa declarada por el autor frente al modelo profesor y entre rangos de compresion:

| Configuracion | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy curada | Diferencia vs profesor (91,63 %) |
|---|---|---|---|---|---|
| k=256 | 1,00x | 109.483.778 (-0,0 %) | 91,86 % | 91,86 % | +0,23 % |
| k=128 | 1,00x | 109.483.778 (-0,0 %) | 91,86 % | 91,86 % | +0,23 % |
| k=64 | 1,00x | 109.483.778 (-0,0 %) | 91,86 % | 91,86 % | +0,23 % |
| k=32 (checkpoint publicado) | 1,00x | 109.483.778 (-0,0 %) | 91,86 % | 91,86 % | +0,23 % |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.), ni evaluaciones en subconjuntos desagregados de SST-2 por longitud o dominio.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,44 GB de pesos mas activaciones (en torno a 0,5-1 GB total con lotes pequenos); en FP16 o cuantizado los pesos rondan los 0,22 GB.
- Evaluado por el autor en una NVIDIA GeForce RTX 3090 (24 GB), con margen amplio respecto a los requisitos reales del modelo.
- Cabe en cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090 y similares), asi como en Apple Silicon y en CPU.
- Opciones de despliegue: inferencia directa con PyTorch mas `neuralops` para reconstruir la topologia comprimida; no se publican artefactos GGUF ni configuraciones listas para vLLM, TGI, Ollama o llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/bert-comp-astro-quantizer-sst2 | 109.483.778 | no disponible (base BERT-base: 512) | 91,86 % (declarado, no verificado) | MIT | Hugging Face, libreria `neuralops`, 37 descargas |
| google-bert/bert-base-uncased (base sin fine-tune SST-2) | 109.483.778 | 512 | no disponible | Apache-2.0 | Hugging Face, `transformers` |
| DistilBERT-base-uncased-finetuned-sst-2-english | ~66 millones | 512 | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, `transformers` |
| RoBERTa-base fine-tuneado en SST-2 | ~125 millones | 512 | no disponible en la informacion proporcionada | MIT | Hugging Face, `transformers` |

La comparativa se limita a parametros, contexto, licencia y disponibilidad: en la informacion proporcionada solo figuran numeros de accuracy para el modelo principal y para su propio profesor (91,63 %). No hay datos de benchmarks de los modelos alternativos para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles: cualquier inferencia en castellano u otros idiomas carece de garantia de calidad.
- Tarea restringida a clasificacion binaria de sentimiento; no genera texto ni resuelve tareas fuera de ese dominio.
- Riesgo de alucinacion no aplicable como generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion, especialmente en textos sarcasticos, con negaciones complejas o de dominios distintos al de SST-2 (resenas de cine).
- La metrica de 91,86 % aparece marcada como `verified: false` en el `model-index`: no ha sido verificada por un tercero independiente.
- El checkpoint no es directamente compatible con `AutoModel.from_pretrained` de `transformers`: requiere reconstruir la topologia comprimida con `neuralops` y cargar el `state_dict` con `strict=False`, lo que puede ocultar claves no cargadas o inesperadas.
- No se publican pesos en safetensors ni GGUF, lo que complica la integracion en entornos con requisitos de formato o de despliegue sin PyTorch.
- En este checkpoint el ratio de compresion es 1,00x, es decir, no hay reduccion real de parametros; no debe presentarse como un modelo comprimido en terminos de ahorro de memoria o almacenamiento.
- Dependencia de una libreria externa (`neuralops`) y de su repositorio en GitHub; la estabilidad de la API y del codigo de reconstruccion no esta garantizada a largo plazo.
- Licencia MIT permite uso comercial, pero se recomienda revisar el `LICENSE` del repositorio NeuralOps enlazado en la model card por si impone condiciones adicionales sobre el codigo de compresion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-astro-quantizer-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion de AstroQuantizer: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/astro_quantizer.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE (nyu-mll): https://huggingface.co/datasets/nyu-mll/glue
