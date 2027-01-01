# tensorwire/granite-guardian-4.1-8b-int5k32

## Resumen

`tensorwire/granite-guardian-4.1-8b-int5k32` es una cuantización a 5 bits del modelo de seguridad `ibm-granite/granite-guardian-4.1-8b` de IBM, publicada por el usuario tensorwire el 29 de diciembre de 2026. El modelo base es un "guardian" o juez de seguridad: no es un modelo conversacional, sino un clasificador que responde sí o no a un único criterio de evaluación de contenido, siguiendo la plantilla de chat del modelo original.

La relevancia de esta versión radica en el formato propietario `int5k32`, que reduce el repositorio a 6,94 GB (6,9 GB según el contador de Hugging Face) con 281 tensores cuantizados a 5 bits y 82 tensores en FP16. La cuantización emplea una estructura de bloques inspirada en Q5_K de llama.cpp (grupos de 256 pesos divididos en 8 bloques de 32, con escala y mínimo de 6 bits por bloque), logrando unos 5,5 bits por peso.

El punto crítico es que estos pesos solo son utilizables con el motor Tensorwire: no son GGUF y no pueden cargarse con transformers ni vLLM. Para esos entornos debe utilizarse el repositorio original de IBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (granite-guardian-4.1), 40 capas segun el layout de archivos |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no debe inferirse el tamano de los pesos a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int5k32 (5,5 bits por peso), FP16 para embeddings y normas |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors por capas (`L00000.safetensors` a `L00039.safetensors`) mas `skeleton.safetensors`; formato propietario Tensorwire, no GGUF |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura de la familia granite-guardian de IBM. El repositorio cuantizado organiza los pesos en 40 archivos de capa individuales (`L00000.safetensors` a `L00039.safetensors`) más un `skeleton.safetensors` con los tensores que no pertenecen a ninguna capa (embedding y cabeza de salida). Las capas lineales y la cabeza de salida usan el formato `int5k32`; el embedding y las normas permanecen en FP16.

La cuantización introduce varios cambios respecto al modelo original: los pesos del embedding se multiplicaron por `embedding_multiplier` (12), los de `o_proj` y `down_proj` por `residual_multiplier` (0,22) y la cabeza de salida por 1/`logits_scaling` (1/16) antes de cuantizar. Además, el embedding y la cabeza de salida, que en el original comparten matriz, aquí son tensores separados: el embedding queda en FP16 y la cabeza, cuantizada. Los valores BF16 de los tensores que pasan a FP16 se truncaron a FP16. No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Evaluación de seguridad como juez binario: responde sí o no a un único criterio en la plantilla que describe la model card original.
- Clasificación de contenido con un criterio configurable en el prompt, según el formato del modelo original.
- Generación de texto dentro de la plantilla de chat, orientada a la tarea de juicio.
- No está diseñado para conversación general: fuera de la plantilla prescrita su salida no es util.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible o no aplicable según la model card.

## Casos de uso

- Moderación de contenido en pipelines de producción: el modelo actúa como juez binario sobre un criterio concreto (por ejemplo, toxicidad o contenido prohibido) y su salida se integra como filtro previo o posterior a un chatbot.
- Validación de prompts de entrada en sistemas de atención al cliente: se evalúa cada mensaje del usuario contra criterios de política antes de pasar al modelo generador.
- Clasificación de salidas de modelos LLM: se utiliza para comprobar si la respuesta generada cumple una política antes de mostrarla, en una arquitectura de doble capa generador-guardian.
- Revisión de contenido generado en plataformas UGC: integrado en colas de moderación para marcar textos candidatos a revisión humana.
- Evaluación de datos de entrenamiento: filtrado de datasets mediante criterios de seguridad antes de incorporarlos a un entrenamiento.
- Investigación en seguridad de LLM: comparación de medidas de seguridad y evaluación de robustez de clasificadores de contenido, siempre que se ejecute con el motor Tensorwire.
- Despliegue en entornos con memoria limitada: la cuantización a 5 bits reduce la huella respecto al modelo original en BF16, útil en nodos de inferencia con restricciones de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte explícitamente de que las puntuaciones del modelo original corresponden a los pesos originales en el software de IBM, no a esta versión cuantizada.

## Requisitos de hardware

- Motor obligatorio: los archivos requieren el motor Tensorwire; no son compatibles con transformers ni vLLM. No son GGUF, por lo que tampoco se cargan en llama.cpp.
- Tamaño en disco: 6,94 GB en el repositorio (5,76 GB de tensores int5k32 y 0,82 GB de tensores FP16, según el desglose de la model card).
- VRAM estimada: no disponible de forma precisa en la información proporcionada; debe calcularse a partir del tamaño real de los tensores (6,9 GB de pesos) más la memoria de activaciones y contexto del motor.
- GPU recomendadas: no disponibles en la información proporcionada; con 6,9 GB de pesos cabe en GPUs de consumo con 8 GB o más de VRAM, aunque este dato no está confirmado por el autor.
- Opciones de despliegue: únicamente Tensorwire para estos archivos; para llama.cpp, vLLM u Ollama debe usarse el modelo original.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Formato | Licencia | Compatibilidad | Notas |
|---|---|---|---|---|---|
| tensorwire/granite-guardian-4.1-8b-int5k32 | int5k32 (5,5 bits) | safetensors propietario Tensorwire | Apache-2.0 | Solo motor Tensorwire | 6,9 GB; cambios en pesos y layout |
| ibm-granite/granite-guardian-4.1-8b | BF16 original | safetensors | Apache-2.0 | transformers, vLLM | Modelo base de IBM; referencia para benchmarks |
| Otros guardianes de la familia granite-guardian | No disponible | No disponible | Apache-2.0 | No disponible | No hay datos en la informacion proporcionada |

No se dispone de información sobre otros modelos comparables en la búsqueda realizada. Para evaluar rendimiento, la referencia válida son los benchmarks del repositorio original de IBM.

## Limitaciones y advertencias

- El modelo es un juez, no un chatbot: solo responde sí o no a un criterio único con la plantilla del modelo original; con cualquier otro texto su salida no es útil.
- Su respuesta es una estimación, no una prueba de que un texto sea seguro.
- Los pesos de 5 bits son cercanos a los originales pero no iguales; las respuestas pueden diferir del modelo base.
- `config.json` conserva los tres multiplicadores originales (`embedding_multiplier`, `residual_multiplier`, `logits_scaling`), pero los pesos ya los incorporan: el software no debe volver a aplicarlos. Sí debe aplicarse `attention_multiplier`.
- El truncamiento de BF16 a FP16 introduce pérdida de precisión en valores muy pequeños.
- Incompatibilidad total con transformers, vLLM, llama.cpp y Ollama: los archivos son de uso exclusivo en Tensorwire.
- Los benchmarks del modelo original no aplican a esta cuantización.
- Licencia Apache-2.0: permite uso comercial; sin embargo, la model card indica que este trabajo es de Tensorwire y IBM no lo ha revisado.
- Se recomienda verificar la integridad de los archivos con `md5sum -c MANIFEST.md5`.
- Sesgos y riesgos específicos del modelo base: no detallados en la información disponible; aplican las advertencias de la model card original de IBM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tensorwire/granite-guardian-4.1-8b-int5k32
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-guardian-4.1-8b
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Revisión del modelo base referenciada: `ab01ccca5dcfb80246369a086a4a87a29198f5af`
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada.
