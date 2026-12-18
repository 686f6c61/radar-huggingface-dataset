# Younicorn/bge-small-en-v1.5-CT2

## Resumen

`bge-small-en-v1.5-CT2` es una conversion a CTranslate2 del modelo de embeddings `BAAI/bge-small-en-v1.5`, publicada por el usuario Younicorn. No es un modelo nuevo: es un empaquetado optimizado para inferencia de un encoder BERT pequeno (familia BGE v1.5) orientado a tareas de similitud de frases y recuperacion de informacion (retrieval), con pesos ya cuantizados a 8 bits y listos para cargarse en CTranslate2.

El repositorio incluye dos carpetas, `float16/` (68 MB) e `int8_float16/` (35 MB), cada una con su propio tipo de computo, y permite seleccionar en tiempo de carga otros tipos como `bfloat16`, `int8_bfloat16`, `int8_float32`, `int8`, `float32` o `int16` (este ultimo para CPUs Intel). Su relevancia practica es el rendimiento: segun el autor, alcanza mas de 5.000 consultas por segundo en una RTX 4070 Ti con un consumo de memoria de proceso de unos 281 MB, manteniendo una calidad de retrieval practicamente identica a la version float16.

Al estar basado en `BAAI/bge-small-en-v1.5`, hereda su proposito: generar embeddings densos de frases en ingles para busqueda semantica, RAG y clustering. El repo ocupa 0,1 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, familia BGE v1.5) |
| Parametros totales | no disponible (modelo base `bge-small-en-v1.5`; tamano de pesos 68 MB en float16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (Intel CPU) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `BAAI/bge-small-en-v1.5`: un encoder BERT de la familia BGE v1.5, disenado para producir embeddings de frases y documentos. Esta ficha no dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo original.

La innovacion de este repositorio no esta en el entrenamiento, sino en la conversion y el empaquetado: se ofrecen dos modelos almacenados en CTranslate2 (`float16/` e `int8_float16/`) y se permite elegir el tipo de computo en el momento de la carga. La carpeta `float16/` admite `float16`, `bfloat16`, `int8_float16`, `int8_bfloat16`, `int8_float32`, `int8`, `float32` e `int16`; la carpeta `int8_float16/` ocupa la mitad y solo admite los tipos int8. Segun el autor, la cuantizacion int8 no degrada de forma apreciable la calidad de retrieval.

## Capacidades

- Extraccion de caracteristicas (feature-extraction): genera embeddings densos de frases y documentos.
- Similitud de frases y busqueda semantica en ingles.
- Recuperacion de informacion (retrieval) para pipelines de RAG, con evaluacion en tareas tipo MTEB (`retrieval squad-en`, `retrieval bitext-fr-en`).
- Inferencia acelerada en GPU CUDA y en CPU mediante CTranslate2.
- Seleccion del tipo de computo en tiempo de carga para ajustar precision, velocidad y memoria.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es un modelo de embeddings, no un modelo generativo.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Busqueda semantica en produccion: indexar documentos en ingles con los embeddings del modelo y recuperar los mas relevantes por similitud coseno; el throughput de mas de 5.000 consultas por segundo en GPU permite servir busquedas de baja latencia.
- RAG (generacion aumentada por recuperacion): usar el modelo como retriever para seleccionar fragmentos de contexto antes de pasarlos a un LLM generativo, con una huella de memoria de proceso de unos 281 MB.
- Deduplicacion y clustering de textos: calcular embeddings de un corpus en ingles y agrupar o eliminar duplicados por distancia vectorial, aprovechando la cuantizacion int8 para reducir el coste de almacenamiento.
- Clasificacion zero-shot por similitud: comparar el embedding de una consulta con embeddings de etiquetas predefinidas para enrutar tickets o categorizar contenido sin entrenar un clasificador.
- Recomendacion de contenido: representar articulos, productos o preguntas y recuperar los mas similares a partir de la interaccion del usuario.
- Despliegue en CPU o entornos con poca memoria: la carpeta `int8_float16/` (35 MB) y el soporte de `int16` en CPUs Intel permiten ejecutar el modelo en servidores sin GPU.
- Evaluacion de calidad de retrieval en pipelines internos: reproducir las metricas nDCG@10 declaradas por el autor (72,43 % en bitext-fr-en y 81,82 % en squad-en con int8_float16) como referencia al integrar el modelo.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA:

| Carpeta | Tamano | Calidad (retrieval) | Velocidad | Memoria de proceso |
|---|---|---|---|---|
| `float16/` | 68 MB | bitext-fr-en nDCG@10 72,26 %; squad-en nDCG@10 82,04 % | 5.305,6 consultas/s (GPU) | 281 MB |
| `int8_float16/` | 35 MB | bitext-fr-en nDCG@10 72,43 %; squad-en nDCG@10 81,82 % | 5.705,0 consultas/s (GPU) | 281 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; el modelo es de embeddings y no aplica a esos benchmarks generativos.

## Requisitos de hardware

- VRAM estimada: el autor reporta unos 281 MB de memoria de proceso en carga ligera, tanto para `float16/` como para `int8_float16/`; lotes mayores incrementan el consumo.
- GPU recomendadas: cualquier GPU CUDA con al menos ~1 GB libre es suficiente; el autor midio en una RTX 4070 Ti (12 GB).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU NVIDIA moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090).
- Opciones de despliegue: CTranslate2 con backend CUDA o CPU; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5.305,6 consultas/s en `float16/` y 5.705,0 consultas/s en `int8_float16/` en GPU, segun el autor.
- CPU: soporte de ejecucion en CPU, incluido `int16` para CPUs Intel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/bge-small-en-v1.5-CT2` | no disponible (pesos 68 MB float16 / 35 MB int8) | no disponible | nDCG@10 72,43 % (bitext-fr-en) y 81,82 % (squad-en) en int8_float16 | MIT | Hugging Face, formato CTranslate2 |
| `BAAI/bge-small-en-v1.5` (modelo base) | no disponible en la informacion proporcionada | no disponible | no disponible | MIT | Hugging Face, formato original |
| Otras variantes cuantizadas de BGE small | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a la propia conversion; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para recuperacion o similitud en castellano u otros idiomas.
- Es un modelo de embeddings, no un modelo generativo: no responde preguntas ni genera texto.
- La longitud de contexto no esta disponible en la informacion proporcionada, por lo que debe consultarse en la model card del modelo base antes de usarlo con documentos largos.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero la calidad de la recuperacion depende de la distribucion de los datos y puede degradarse en dominios muy especializados.
- Los benchmarks reportados son escasos (dos tareas de retrieval) y provienen del propio autor; no hay evaluacion independiente.
- La cuantizacion int8 reduce ligeramente la calidad en squad-en (81,82 % frente a 82,04 % en float16), aunque mejora la velocidad.
- El repositorio tiene muy pocas descargas (68) y ningun like, por lo que no existe validacion comunitaria amplia.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y verificar la licencia del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/bge-small-en-v1.5-CT2
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
