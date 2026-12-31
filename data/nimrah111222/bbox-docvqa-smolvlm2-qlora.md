# Nimrah111222/bbox-docvqa-smolvlm2-qlora

## Resumen

`Nimrah111222/bbox-docvqa-smolvlm2-qlora` es un adaptador LoRA (PEFT) publicado por el usuario Nimrah111222 y entrenado sobre el modelo base `HuggingFaceTB/SmolVLM2-2.2B-Instruct` de Hugging Face. El nombre del repositorio sugiere que el ajuste se orienta a una tarea de preguntas y respuestas sobre documentos con localizacion de cajas delimitadoras (DocVQA con bounding boxes), aunque la model card no documenta la tarea ni el conjunto de datos empleados.

El artefacto no contiene pesos completos, sino un adaptador cuantizado en formato PEFT/safetensors de aproximadamente 0,2 GB, que debe cargarse junto al modelo base de 2,2 millones de parametros? (2,2 B) para funcionar. La etiqueta de pipeline declarada es `text-generation`, coherente con el bloque de vision-lenguaje subyacente.

Su relevancia es limitada pero util para desarrolladores que quieran reproducir o extender ajustes de bajo coste de un VLM pequeno sobre tareas documentales. La informacion publicada es escasa (sin licencia, idiomas, hiperparametros ni evaluacion), por lo que la ficha recoge los datos disponibles y marca explicitamente los no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo multimodal base HuggingFaceTB/SmolVLM2-2.2B-Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base declara 2,2 B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el nombre del repo indica entrenamiento QLoRA, sin detalle de bits) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT), tamano de repo 0,2 GB |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador entrenado con la libreria PEFT (version de framework declarada: PEFT 0.21.2) sobre el modelo base `SmolVLM2-2.2B-Instruct`, un modelo de vision-lenguaje de la familia SmolVLM de Hugging Face. La nomenclatura del repositorio (`bbox-docvqa-smolvlm2-qlora`) apunta a un ajuste mediante QLoRA orientado a DocVQA con salida de cajas delimitadoras.

No obstante, la model card no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, los hiperparametros (rango LoRA, alpha, modulos objetivo, precision), ni si se aplico RLHF, DPO u otra fase de alineamiento. Tampoco se documenta ninguna innovacion tecnica especifica mas alla del propio ajuste LoRA sobre el VLM base. Todos estos datos se consideran no disponibles.

## Capacidades

- Generacion de texto condicionada a imagen, heredada del modelo base SmolVLM2-2.2B-Instruct.
- El proposito declarado en el nombre del repositorio es la respuesta a preguntas sobre documentos con localizacion de regiones (bounding boxes); no hay documentacion que confirme el formato de salida.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta soporte multilingue especifico.
- No se declaran capacidades especiales de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Extraccion de campos de facturas y albaranes: el adaptador, si funciona como indica su nombre, permitiria devolver la region (bounding box) y el texto asociado a un campo consultado en una imagen de documento; encaja en pipelines de digitalizacion contable.
- Automatizacion de revision documental sobre formularios escaneados: integrar el adaptador sobre la base SmolVLM2 permitiria responder preguntas acotadas por region, aprovechando el bajo coste del modelo de 2,2 B.
- Prototipado de sistemas de atencion al cliente que adjuntan capturas o documentos: las capacidades del modelo base permiten describir imagenes, aunque el adaptador pueda degradar tareas fuera de DocVQA.
- Extraccion de citas y referencias de papers en formato PDF convertido a imagen: el ajuste orientado a localizacion facilitaria identificar fragmentos relevantes y sus coordenadas.
- Validacion de campo en pipelines de RPA documental: usar el adaptador como verificador que localiza un dato concreto en un documento antes de registrarlo en un sistema.
- Experimentacion academica con QLoRA sobre VLM pequenos: el repositorio sirve como ejemplo reutilizable de adaptador PEFT de 0,2 GB para entrenar en GPU de consumo, complementando al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB; la VRAM relevante la determina el modelo base SmolVLM2-2.2B-Instruct.
- Inferencia del base 2,2 B en bf16: aproximadamente 4,4 GB de pesos mas activaciones y cache de atencion; cabe en GPU de 8-12 GB como RTX 3060/4060 o superiores.
- El modelo base en 4 bits (cuantizacion QLoRA) reduce los pesos a alrededor de 1,5-2 GB; cabe en GPUs consumer de 6-8 GB (RTX 2060, RTX 3070, RTX 4060).
- Entrenamiento del adaptador: con QLoRA es viable en una GPU de 16-24 GB (RTX 4090, A5000, A100). No hay datos publicados de tiempo de entrenamiento ni throughput.
- Opciones de despliegue: transformers con PEFT (carga nativa del adaptador); llama.cpp/Ollama no estan documentados para este adaptador; vLLM y TGI no especificados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Naturaleza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nimrah111222/bbox-docvqa-smolvlm2-qlora | Adaptador sobre base 2,2 B | No disponible | Adaptador PEFT LoRA | No disponible | Hugging Face |
| HuggingFaceTB/SmolVLM2-2.2B-Instruct | 2,2 B | No disponible en esta ficha (segun documentacion del modelo base) | VLM completo | No disponible en esta ficha | Hugging Face |
| Adaptadores DocVQA sobre VLMs de ~2 B (p. ej. Donut, SmolDocling) | No disponible | No disponible | Adaptadores sobre VLM | Variable | Hugging Face |

La informacion proporcionada no incluye datos de contexto, rendimiento ni licencia de estos modelos comparables, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La model card no documenta licencia; no puede asumirse uso comercial sin aclaracion del autor y del modelo base.
- No se especifican idiomas soportados ni contexto; el rendimiento en castellano o en documentos de multiples paginas no esta verificado.
- Los adaptadores QLoRA pueden degradar capacidades generales del modelo base fuera de la tarea de ajuste; no se han publicado evaluaciones que lo descarten.
- Riesgo de alucinacion en extraccion documental: sin benchmarks, no hay evidencia de precision en coordenadas ni en textos devueltos.
- El pipeline declarado es `text-generation`, pese a ser un adaptador sobre un VLM; la integracion requiere cargar el modelo base y el adaptador de forma manual con transformers + PEFT.
- Repositorio con 0 descargas y 1 like: no hay senales de uso comunitario ni validacion externa; tratar como experimento no verificado.
- No se documenta la semilla, hardware ni dataset de entrenamiento, lo que impide reproducir el ajuste.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nimrah111222/bbox-docvqa-smolvlm2-qlora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct
- Paper PEFT (referenciado en tags): https://arxiv.org/abs/1910.09700
