# Xylolabs/hydra-1-flash-Uncensored-NVFP4

## Resumen

Hydra-1-flash-Uncensored-NVFP4 es una version cuantizada y modificada del modelo multimodal perplexity-ai/hydra-1-flash, publicada por el usuario Xylolabs en Hugging Face el 20 de diciembre de 2026. Se trata de un modelo de imagen-texto a texto (pipeline image-text-to-text) con arquitectura etiquetada como glm5_next, cuantizado en formato NVFP4 mediante ModelOpt y sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo (modelo "uncensored").

La relevancia de esta ficha radica en dos aspectos: por un lado, es una de las primeras publicaciones del ecosistema Hydra de Perplexity AI en formato NVFP4 (precision de 4 bits nativa para GPU Blackwell de NVIDIA); por otro, su acceso esta restringido (gated) y el repositorio ocupa 204,5 GB, lo que condiciona tanto su despliegue como su evaluacion. La licencia declarada es MIT. No hay informacion sobre idiomas soportados ni sobre el numero de parametros del modelo base.

Hay que advertir que la model card no publica especificaciones detalladas de arquitectura, datos de entrenamiento ni benchmarks, por lo que la mayor parte de los apartados siguientes se completan con "no disponible" o con inferencias explicitamente marcadas como tales a partir de los tags.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm5_next (familia Hydra de Perplexity AI); multimodal imagen-texto a texto |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, ModelOpt); el tag declara ademas "8-bit" sin detalle del esquema |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales del repositorio: tamano del repo 204,5 GB; 193 descargas; 0 likes; acceso restringido (gated); creado el 2026-12-20; actualizado el 2026-12-31; tags de compatibilidad con endpoints.

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es glm5_next, un identificador que apunta a una generacion de modelos de tipo transformer multimodal con capacidad de procesamiento conjunto de imagenes y texto (pipeline image-text-to-text). El modelo deriva de perplexity-ai/hydra-1-flash, del cual hereda tanto los pesos como el comportamiento base; Xylolabs aplica sobre esa base una cuantizacion NVFP4 realizada con ModelOpt y un proceso de abliteration orientado a suprimir los rechazos en la generacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del corpus, la existencia de fases de RLHF o DPO, ni sobre innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, atencion hibrida, etc.). La transformacion aplicada por Xylolabs tampoco documenta en la informacion disponible el metodo exacto de abliteration (direcciones de rechazo eliminadas, capas intervenidas, posible perdida de calidad asociada) ni el procedimiento de calibracion empleado para la cuantizacion NVFP4.

## Capacidades

- Generacion de texto conversacional (tag "conversational").
- Procesamiento multimodal de imagen y texto: el pipeline declarado es image-text-to-text, por lo que acepta imagenes como entrada junto a instrucciones de texto.
- Razonamiento y generacion de descripcion sobre contenido visual (inferido del pipeline; no hay ejemplos publicados).
- Comportamiento "uncensored/abliterated": el modelo esta modificado para reducir rechazos a peticiones; esto amplia la libertad de generacion pero no garantiza calidad en dominios sensibles.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que permite servirlo a traves de la infraestructura de Inference Endpoints de Hugging Face una vez aceptado el acceso.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles (sin lista de idiomas).
- Capacidades de audio o thinking mode: no disponibles.

## Casos de uso

- Analisis de documentos y capturas con salida de texto: al ser un modelo image-text-to-text, se puede emplear para extraer informacion estructurada de facturas, tickets o formularios escaneados, combinando el contexto textual del prompt con la imagen.
- Descripcion automatizada de contenidos visuales en plataformas de catalogo: generacion de descripciones y etiquetas a partir de imagenes de producto, con la ventaja de la cuantizacion NVFP4 para servir mayor volumen por GPU en hardware Blackwell.
- Asistentes conversacionales de dominio abierto sin filtros de refusals: casos en los que se necesita que el modelo responda a peticiones de redaccion o analisis que otros modelos alineados rechazan, asumiendo el coste de menor seguridad.
- Evaluacion de investigacion en seguridad y alineamiento: el modelo sirve como objeto de estudio para comparar el efecto de la abliteration frente a perplexity-ai/hydra-1-flash original en tareas controladas.
- Prototipado rápido con todo-en-uno multimodal: pipelines que necesitan describir, resumir o responder preguntas sobre imagenes y texto en un mismo modelo, usando transformers y safetensors sin conversiones intermedias.
- Despliegue en infraestructura propia con endpoints compatibles: al estar etiquetado como endpoints_compatible y con acceso restringido, es adecuado para entornos privados que acepten las condiciones de acceso en Hugging Face.
- Generacion de codigo a partir de capturas de pantalla o diagramas (inferido del pipeline multimodal): util para convertir mockups o pseudocodigos en imagen a borradores de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No hay puntuaciones de MMLU, HumanEval, GSM8K ni de benchmarks multimodales, ni datos de perplexity ni comparaciones con el modelo base sin cuantizar. Tampoco se reporta la degradacion provocada por la cuantizacion NVFP4 ni por la abliteration.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El repositorio ocupa 204,5 GB en safetensors, y la cuantizacion declarada es NVFP4 con un tag adicional de 8-bit; el dato exacto de pesos por parametro no esta verificado.
- GPU recomendadas: NVFP4 es un formato de precision de 4 bits compatible principalmente con GPU NVIDIA Blackwell (serie B200/GB200 y posteriores). En arquitecturas anteriores (Hopper H100, Ada RTX 4090) el soporte nativo de NVFP4 no esta disponible, por lo que requeriria conversiones o kernels especificos no documentados.
- Cabe en consumer GPU: no disponible; dado el tamano del repositorio no se puede confirmar que entre en GPU de consumo con un solo dispositivo.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles con Hugging Face; vLLM, llama.cpp, Ollama o TGI no aparecen documentados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en la pagina del modelo antes de descargar los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/hydra-1-flash-Uncensored-NVFP4 | no disponible | no disponible | Si (image-text-to-text) | MIT | Gated, Hugging Face |
| perplexity-ai/hydra-1-flash (base) | no disponible | no disponible | Si (segun modelo derivado) | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la informacion disponible datos de rendimiento que permitan establecer una comparativa cuantitativa con el modelo base ni con otros modelos multimodales de la misma franja.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo y puede degradar el comportamiento en tareas que requieren juicio de seguridad; el modelo puede producir contenido inapropiado y no es adecuado para productos orientados al publico general sin moderacion adicional.
- La cuantizacion NVFP4 introduce perdida de precision respecto al modelo base; no se documenta el impacto sobre calidad, y la coexistencia del tag "8-bit" con la etiqueta NVFP4 deja dudas sobre el esquema real de pesos.
- Riesgo de alucinacion: no cuantificado; en modelos multimodales cuantizados la descripcion de imagenes y la extraccion de datos es especialmente propensa a errores.
- Contexto maximo e idiomas no documentados: no es posible garantizar el comportamiento en conversaciones largas ni en idiomas distintos del ingles.
- Sin informacion de entrenamiento, alineamiento ni evaluacion: no hay forma de auditar la procedencia de los datos ni el metodo de modificacion aplicado.
- Acceso restringido (gated): el uso en produccion requiere cumplir las condiciones impuestas en Hugging Face y depende de la disponibilidad del repositorio.
- Licencia MIT: permite uso comercial con atribucion, pero esa licencia se aplica a esta publicacion; conviene verificar las condiciones del modelo base (perplexity-ai/hydra-1-flash), no disponibles en esta ficha.
- Tamano del repositorio muy elevado (204,5 GB): el almacenamiento y la transferencia son un cuello de botella relevante.
- Soporte de hardware limitado: NVFP4 requiere GPU Blackwell para aprovechar el formato de forma nativa; en otras GPU el rendimiento puede degradarse sustancialmente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-Uncensored-NVFP4
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- No se han encontrado en la informacion disponible papers, blogs, demos ni repositorios adicionales asociados a esta publicacion.
