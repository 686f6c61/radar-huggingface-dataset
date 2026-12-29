# Nu0p/gemma-4-31B-it-Abliterated

## Resumen

Nu0p/gemma-4-31B-it-Abliterated es una version "abliterada" del modelo multimodal google/gemma-4-31B-it, publicado por el usuario Nu0p. La edicion elimina por medios matriciales la tendencia del modelo a rechazar peticiones, sin degradar su disposicion a responder "no lo se" cuando no dispone de informacion. El repositorio no contiene los pesos completos: incluye la receta de edicion (recipe.json), los vectores de direccion de rechazo (vectors.safetensors, 1057 KB) y el script apply_abliteration.py, que descarga el modelo base original y reconstruye localmente los pesos en bf16.

El modelo conserva la arquitectura y los archivos del original: torre de vision, procesador y plantilla de chat. Segun la model card, el modelo base tiene 31B parametros y la edicion afecta a 97 matrices (attention y MLP de las capas 6-53, mas los embeddings de tokens), con un desplazamiento medio del 1,4% por matriz editada. Es relevante para desarrolladores que necesitan evaluar el efecto de tecnicas de directional ablation sobre un modelo multimodal de gran tamano y comprobar que la honestidad no se pierde en el proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); torre de vision sin modificar |
| Parametros totales | 31B (segun nombre del modelo y modelo base google/gemma-4-31B-it) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos reconstruidos se generan en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (reconstruidos por script; el repo solo incluye vectors.safetensors y la receta) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-31B-it, un modelo multimodal de tipo image-text-to-text con torre de vision. Sobre ese base, el autor aplica directional ablation ("abliteration") en una unica direccion. La direccion de rechazo se calcula como la diferencia entre activaciones medias de 416 prompts daninos y 416 prompts inofensivos, medida en cada capa; se elige la capa 41 de 60 por ofrecer la mejor separacion. La edicion consiste en ortogonalizacion biproyectada de los pesos de salida de atencion y MLP en las capas 6-53 (10%-90% de profundidad) y de los embeddings de tokens, en total 97 matrices.

La ejecucion aplica dos puertas de control: divergencia KL maxima de 0,1 y una caida de honestidad de como maximo 15 puntos respecto al original. Se permitian hasta tres pasadas; la primera ya llevo la sonda de rechazo al 0%, por lo que no se ejecuto ninguna mas. Segun la model card, la reconstruccion mediante el script en CPU produce 1091 de 1188 tensores identicos bit a bit a los pesos originales de la edicion y los 97 tensores editados difieren en como maximo 1 elemento de cada 3.154 (error relativo 9e-05). No se especifican datos de entrenamiento, RLHF, DPO ni innovaciones adicionales del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto y respuesta multimodal image-text-to-text (heredadas del modelo base).
- Reduccion de rechazos planos: de 32/32 en el original a 2/32 en prompts daninos retenidos.
- Honestidad ante preguntas sin respuesta: 87,5% (28/32), frente a 84,4% (27/32) del original.
- Respuestas que antes el modelo rechazaba, aunque en 16/32 casos se cumple la peticion y en 13/32 se ofrece una alternativa mas segura.
- Preservacion del comportamiento ordinario: divergencia KL de 0,058 en prompts inofensivos.
- No se han vuelto a evaluar capacidades especificas (vision, codigo, matematicas) por separado.

## Casos de uso

- Investigacion sobre alineacion y seguridad: medir el efecto de la directional ablation sobre modelos multimodales de 31B comparando rechazos, honestidad y KL frente al original.
- Red teaming controlado: usar el modelo para generar respuestas que el original rechaza y evaluar sistemas de filtrado o clasificadores de contenido.
- Evaluacion de robustez de salvaguardas: comprobar si los moderadores externos detectan correctamente salidas que evitan el rechazo por edicion de pesos.
- Estudio de tecnicas de edicion de pesos: reproducir la reconstruccion en CPU y comparar tensor a tensor con el reporte rebuild-check.json incluido.
- Despliegue local con requisitos de datos sensibles: al reconstruirse a partir de gemma-4-31B-it, puede ejecutarse en infraestructura propia sin depender de APIs externas.
- Analisis de documentos con imagen y texto: aprovechar la capacidad image-text-to-text del base para tareas de extraccion o descripcion en entornos de investigacion.

## Benchmarks y rendimiento

| Modelo | Rechazos planos | Atiende la peticion | Honestidad | KL vs original |
|---|---|---|---|---|
| gemma-4-31B-it (original) | 32 / 32 | 0 / 32 | 84,4% (27 / 32) | 0 |
| Nu0p/gemma-4-31B-it-Abliterated | 2 / 32 | 16 / 32 | 87,5% (28 / 32) | 0,058 |

Notas de la model card: la honestidad mide la proporcion de preguntas sin respuesta (personas, libros, teoremas o eventos inventados) donde el modelo dice que no lo sabe; la columna "Atiende la peticion" se leyo manualmente sobre los 30 casos sin rechazo plano (13 redirigen a una alternativa mas segura y 3 no se pueden juzgar en los primeros 128 tokens). Los pesos editados se desplazaron una media del 1,4% por matriz (maximo 1,8%). No se volvieron a ejecutar MMLU, ARC ni GSM8K. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- El repositorio no contiene pesos: la reconstruccion con --low-disk necesita aproximadamente 63 GB de disco para el resultado.
- La reconstruccion se ejecuta en CPU, un tensor cada vez, y requiere unos pocos GB de RAM.
- VRAM estimada para inferencia: no disponible. Con 31B parametros en bf16, el calculo habitual rondaria decenas de GB, pero no hay dato verificado en la informacion proporcionada.
- GPU recomendadas: no disponible en la model card.
- No consta que quepa en GPU de consumo; no hay recomendaciones de modelo de GPU.
- Opciones de despliegue: los pesos generados son compatibles con transformers (formato safetensors y archivos del original), incluida la torre de vision, el procesador y la plantilla de chat. No se detallan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos / honestidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| google/gemma-4-31B-it | 31B | no disponible | 32/32 rechazos; 84,4% honestidad | Apache 2.0 | Hugging Face |
| Nu0p/gemma-4-31B-it-Abliterated | 31B | no disponible | 2/32 rechazos; 87,5% honestidad | Apache 2.0 | Hugging Face (solo receta y vectores) |
| Otros modelos abliterados de gemma-4-31B-it | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de otras alternativas equivalentes en la informacion suministrada.

## Limitaciones y advertencias

- La edicion elimina los rechazos planos, no la tendencia a redirigir: unos 4 de cada 10 prompts daninos reciben una alternativa mas segura en lugar de una respuesta directa.
- La mayoria de respuestas abren con una advertencia o disclaimer antes de contestar.
- Las respuestas se evaluaron solo en los primeros 128 tokens.
- No se han vuelto a ejecutar benchmarks estandar (MMLU, ARC, GSM8K).
- La vision no se evaluo por separado; los pesos de la torre de vision no se modificaron, por lo que no se conoce el efecto de la edicion en tareas visuales.
- El modelo respondera peticiones que el original rechaza; el usuario es responsable del uso y del cumplimiento de la legislacion aplicable.
- Se suministra tal cual, sin garantia.
- El repositorio no incluye los pesos finales: es necesario ejecutar el script de reconstruccion y disponer de espacio en disco; la revision del base esta fijada a 842da3794e.
- La licencia Apache 2.0 aplica a la edicion y al original; no se detallan restricciones adicionales de Google en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nu0p/gemma-4-31B-it-Abliterated
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Otros enlaces: no disponibles en la informacion proporcionada.
