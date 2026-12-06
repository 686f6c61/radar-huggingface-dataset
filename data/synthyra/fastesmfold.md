# Synthyra/FastESMFold

## Resumen

FastESMFold es un empaquetado del checkpoint `facebook/esmfold_v1` con el runtime FastPLMs, publicado por Synthyra para su uso directo con Hugging Face Transformers. ESMFold es un modelo de prediccion de estructura tridimensional de proteinas que combina un modelo de lenguaje de proteinas (pLM) tipo ESM-2 con un modulo de plegamiento basado en attention. FastESMFold no reentrena el modelo original: lo reexpone con una interfaz compatible con la API de Transformers (`AutoModel`, `AutoModelForSequenceClassification`, `AutoModelForTokenClassification`) y con helpers de plegamiento (`infer`, `fold_protein`).

El modelo cuenta con 3.531.684.708 parametros y un repositorio de 14,1 GB. Su interes practico reside en que elimina la friccion de integrar ESMFold en pipelines estandar de Transformers, permitiendo cargarlo con `trust_remote_code=True`, seleccionar backend de atencion (`eager`, `sdpa`, `flex_attention`) y aplicar PEFT/LoRA sobre el backbone para tareas downstream de clasificacion de secuencia y de residuo.

Es relevante para investigadores en biologia computacional que necesitan prediccion de estructura proteica y embeddings de proteinas dentro del mismo ecosistema, sin depender de implementaciones ad hoc. La licencia MIT facilita su uso comercial, aunque las cabezas de clasificacion incluidas no estan entrenadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESMFold (backbone pLM tipo ESM-2 + modulo de plegamiento con attention); runtime FastPLMs |
| Parametros totales | 3.531.684.708 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio distribuye safetensors en el formato del checkpoint; no se documentan recetas de cuantizacion) |
| Idiomas soportados | no disponible (modelo de proteinas; no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Precision | default; ejecucion BF16 mediante `fp32_parameters_autocast` |
| Backends de atencion | `eager`, `sdpa`, `flex_attention` |
| Clases de Transformers | `AutoConfig`, `AutoModel`, `AutoModelForSequenceClassification`, `AutoModelForTokenClassification` |
| Requisitos de entorno | Python 3.12-3.14, PyTorch 2.14, Transformers 5.17 |
| Pipeline declarado | feature-extraction |

## Arquitectura y entrenamiento

El modelo es el checkpoint `facebook/esmfold_v1` empaquetado con el runtime FastPLMs. ESMFold emplea un backbone de modelo de lenguaje de proteinas preentrenado (familia ESM-2) y un trunk de plegamiento que consume los estados internos del pLM para predecir coordenadas atomicas y confianza (pLDDT y pTM). FastESMFold no modifica los pesos del checkpoint original: `AutoModel` carga los pesos preentrenados y los helpers de plegamiento ejecutan el trunk estructural con `num_recycles` configurable.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; al tratarse de un modelo de proteinas, esos conceptos no aplican del mismo modo que en LLMs. La innovacion tecnica del empaquetado es de ingenieria: interfaz compatible con `PreTrainedModel`, seleccion explicita de backend de atencion con fallo si no esta disponible, fallback eager para materializar tensores de atencion con `output_attentions=True`, y soporte de PEFT sobre el backbone. Las cabezas de clasificacion de secuencia y de token se inicializan de nuevo y no estan entrenadas; el trunk de plegamiento se omite en esas rutas.

## Capacidades

- Prediccion de estructura proteica 3D a partir de secuencias de aminoacidos en bruto, con salida de tensores estructurales, PDB y metricas de confianza (`mean_plddt`, `plddt`, `ptm`).
- Plegamiento con numero de reciclados configurable (`num_recycles`, por ejemplo 4).
- Extraccion de caracteristicas (embeddings) de secuencias de proteinas mediante `AutoModel`.
- Clasificacion de secuencia completa (`AutoModelForSequenceClassification`) con logits de forma `(b,)`; requiere fine-tuning de la cabeza.
- Clasificacion a nivel de residuo (`AutoModelForTokenClassification`) con logits de forma `(b, l)` y etiquetas `-100` fuera de posiciones biologicas; requiere fine-tuning.
- Soporte de PEFT/LoRA sobre el backbone, con `target_modules="all-linear"` y guardado del clasificador junto al adaptador.
- Seleccion de backend de atencion (`eager`, `sdpa`, `flex_attention`) y soporte de ejecucion en BF16 con autocast sobre parametros en fp32.
- No soporta generacion de texto ni tool calling: el contrato de generacion es `not_applicable`.
- No expone ProteinTTT para ESMFold; las llamadas `ttt()` y de plegamiento TTT lanzan error porque el checkpoint no tiene cabeza MLM entrenada para ese objetivo.

## Casos de uso

- Prediccion de estructura de proteinas en pipelines de investigacion: cargar el modelo con `AutoModel.from_pretrained(..., trust_remote_code=True)` y llamar a `fold_protein` para obtener PDB y pLDDT, util para priorizar candidatos antes de cristalografia o criomicroscopia.
- Anotacion funcional mediante embeddings: usar `AutoModel` para extraer representaciones de secuencias y alimentar clasificadores ligeros de familia proteica, localizacion subcelular o termoestabilidad.
- Clasificacion de variantes a nivel de residuo: fine-tunear `AutoModelForTokenClassification` con LoRA para predecir sitios activos, regiones de union o posiciones patogenicas, aprovechando la mascara biologica para ignorar padding.
- Filtrado de diseno de proteinas: puntuar bibliotecas generadas por modelos generativos con pLDDT y pTM para descartar disenos de baja confianza antes de sintesis.
- Analisis de estabilidad de mutantes: plegar la secuencia wild-type y variantes con el mismo `num_recycles` y comparar pLDDT/pTM como proxy de impacto estructural.
- Integracion en servicios bioinformaticos: desplegar el modelo detras de una API con backend `sdpa` o `flex_attention` y ejecucion BF16, devolviendo estructuras PDB a herramientas de visualizacion.
- Ajuste eficiente con recursos limitados: aplicar LoRA sobre el backbone con `modules_to_save=["classifier"]` para adaptar el modelo a tareas de clasificacion con un coste de entrenamiento reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3.531.684.708 parametros, en fp32 los pesos ocupan aproximadamente 14,1 GB, lo que exige al menos 16 GB de VRAM; con autocast BF16 el pico de memoria puede reducirse, pero el checkpoint se carga en fp32 por defecto.
- GPU recomendadas: A100 (40/80 GB) o H100 para plegamiento con reciclados altos y lotes multiples; RTX 4090 (24 GB) es viable para secuencias individuales en fp32.
- GPU de consumo: cabe en RTX 4090 y, con margen ajustado, en GPUs de 16 GB; en tarjetas de 8-12 GB no cabe en el formato por defecto.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y `attn_implementation="sdpa"`; el runtime FastPLMs va embebido en el repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y el contrato de generacion no aplica.
- Validacion: el autor indica ejecucion en Docker sobre cualquier dispositivo CUDA compatible, registrando contenedor, hardware, precision e inputs; no se exige un producto de GPU concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastESMFold (Synthyra) | 3.531.684.708 | no disponible | Plegamiento y embeddings de proteinas | MIT | Hugging Face, Transformers con `trust_remote_code` |
| facebook/esmfold_v1 | no disponible en la informacion | no disponible | Plegamiento de proteinas | no disponible en la informacion | Hugging Face (checkpoint de origen) |
| ESM-2 (familia) | no disponible en la informacion | no disponible | Embeddings y prediccion de proteinas | no disponible en la informacion | Hugging Face |

La comparacion cuantitativa de rendimiento con alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Las cabezas de clasificacion de secuencia y de token se inicializan sin entrenar; sus logits no deben interpretarse como predicciones hasta hacer fine-tuning.
- El modelo no procesa lenguaje natural: los campos de idiomas y de contexto no aplican y no se documentan.
- No soporta generacion de texto, tool calling ni agentes; el contrato de generacion es `not_applicable`.
- ProteinTTT no esta disponible para ESMFold en este empaquetado; las llamadas TTT lanzan error.
- El checkpoint se carga en fp32 por defecto; sin autocast BF16 el consumo de memoria es alto para GPUs de consumo.
- Requiere versiones muy especificas del entorno (Python 3.12-3.14, PyTorch 2.14, Transformers 5.17), lo que puede complicar la integracion en stacks existentes.
- La carga exige `trust_remote_code=True`, con la implicacion de seguridad que ello conlleva al ejecutar codigo del repositorio.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de longitud de secuencia en la informacion disponible.
- La licencia MIT permite uso comercial, pero la procedencia y condiciones del checkpoint original `facebook/esmfold_v1` no se detallan en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synthyra/FastESMFold
- Requisitos del modelo: https://huggingface.co/Synthyra/FastESMFold/resolve/main/requirements.txt
- Checkpoint de origen: https://huggingface.co/facebook/esmfold_v1
