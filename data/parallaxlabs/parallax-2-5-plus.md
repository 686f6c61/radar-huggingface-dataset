# parallaxlabs/parallax-2.5-plus

## Resumen
Parallax 2.5 Plus es un modelo de tipo image-text-to-text publicado por parallaxlabs el 18 de diciembre de 2026 en Hugging Face. Se trata de un ajuste fino (finetune) del modelo tvall43/Qwen3.6-14B-A3B-FableVibes, del que hereda la arquitectura base y las capacidades multimodales de entrada imagen y texto.

La model card es practicamente un marcador de posicion: su unico contenido es el texto "Coming soon!", por lo que no hay informacion publicada sobre datos de entrenamiento, innovaciones tecnicas ni resultados de evaluacion. La unica informacion tecnica disponible procede de las etiquetas del repositorio: arquitectura basada en Gated DeltaNet, pipeline de vision, idioma ingles y licencia Apache 2.0.

Es relevante por su caracter experimental y por la arquitectura Gated DeltaNet combinada con vision, pero a fecha de esta ficha no existen datos suficientes para recomendarlo en produccion. Las cifras de parametros, contexto y rendimiento que se indican a continuacion se marcan como no disponibles salvo cuando derivan directamente del identificador del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet (segun etiqueta `gateddeltanet`); modalidad image-text-to-text |
| Parametros totales | No disponible en la informacion proporcionada; el ID del modelo base (`Qwen3.6-14B-A3B-FableVibes`) sugiere 14 mil millones, pero no se confirma oficialmente |
| Parametros activos | No disponible en la informacion proporcionada; el sufijo `A3B` del base model sugiere unos 3 mil millones activos (MoE), sin confirmar |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (no se detalla en la model card) |

## Arquitectura y entrenamiento
La etiqueta `gateddeltanet` indica que el modelo usa capas de tipo Gated DeltaNet, un mecanismo de atencion lineal recurrente que reduce el coste computacional frente a la atencion cuadratica clasica. El pipeline `image-text-to-text` confirma que el modelo acepta imagenes y texto como entrada y genera texto.

El modelo deriva del ajuste fino de tvall43/Qwen3.6-14B-A3B-FableVibes, por lo que su entrenamiento principal corresponde al modelo base y no a esta publicacion. No se han publicado datos sobre numero de tokens, composicion del dataset, uso de RLHF, DPO ni ninguna otra innovacion tecnica. La unica informacion disponible sobre el repositorio es la fecha de creacion (18 de diciembre de 2026) y de ultima actualizacion (21 de diciembre de 2026).

## Capacidades
- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Comprension de conversaciones multilingues: solo se declara ingles.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no verificadas en esta ficha.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Cualquier capacidad especial (modo thinking, audio, video): no disponible.

## Casos de uso
No hay información suficiente sobre el rendimiento ni las capacidades verificadas del modelo como para proponer casos de uso concretos con garantías. Los siguientes escenarios son aplicables de forma generica a un modelo image-text-to-text de esta clase, siempre que el modelo base herede las capacidades esperadas:

- **Extraccion de informacion de documentos escaneados**: la entrada multimodal permite procesar facturas o albaranes y devolver texto estructurado; seria necesario validar la precision porque no hay benchmarks.
- **Generacion de codigo asistida por capturas**: enviar una captura de una interfaz o error para obtener codigo o explicaciones, aprovechando la entrada de imagen.
- **Preguntas y respuestas sobre imagenes**: descripcion de graficos o fotografias, util en asistentes tecnicos, aunque sin datos de evaluacion que confirmen la calidad.
- **Etiquetado y clasificacion multimodal**: preprocesado de contenido visual en un pipeline de catalogacion, pendiente de verificar el comportamiento en ingles y castellano.
- **Asistencia a desarrolladores en tareas de analisis visual**: detectar problemas en diagramas de arquitectura o capturas de paneles de monitorizacion.
- **Prototipado de agentes multimodales**: el modelo puede servir como base experimental en entornos de investigacion con la licencia permisiva Apache 2.0.

En todos los casos, la ausencia de benchmarks y de documentacion hace imprescindible una evaluacion propia antes de cualquier despliegue.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- **VRAM estimada**: no disponible en la informacion proporcionada. Por el ID del modelo base (14B, con unos 3B activos si se trata de MoE), cabria esperar un rango teorico de 10 a 30 GB en cuantizacion de 4 a 8 bits, pero es una estimacion no confirmada.
- **GPU recomendadas**: no disponible. Si se confirma la escala de 14B, seria razonable esperar ejecucion en tarjetas de 24 GB en cuantizacion y de 40-80 GB en precision completa, pero no hay datos oficiales.
- **Compatibilidad con GPU de consumo**: no disponible.
- **Opciones de despliegue**: no disponible; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares
No se dispone de datos suficientes para comparar el modelo con alternativas de forma cuantitativa. Se indican a continuacion los datos conocidos del modelo frente a su base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| parallaxlabs/parallax-2.5-plus | No disponible (base: 14B-A3B) | No disponible | Apache 2.0 | Repositorio Hugging Face, sin descargas registradas |
| tvall43/Qwen3.6-14B-A3B-FableVibes | No disponible | No disponible | No disponible | Modelo base declarado |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- **Informacion inexistente**: la model card no contiene documentacion tecnica; no hay datos sobre arquitectura completa, entrenamiento ni rendimiento.
- **Sesgos desconocidos**: no se han publicado evaluaciones de sesgo.
- **Riesgo de alucinacion**: no evaluado; en ausencia de benchmarks, debe asumirse un riesgo no cuantificado.
- **Idioma**: solo se declara ingles; no hay constancia de soporte de castellano.
- **Contexto**: longitud de contexto no disponible, lo que impide planificar usos que dependan de ventanas amplias.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de la licencia del modelo base, que no se documentan.
- **Madurez**: el repositorio se creo el 18 de diciembre de 2026, tiene 0 descargas y 0 likes, y su README indica "Coming soon!". No debe usarse en produccion sin una validacion exhaustiva.
- **Formato de pesos**: no especificado; es necesario inspeccionar los archivos del repositorio antes de intentar cargarlo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/parallaxlabs/parallax-2.5-plus
- Modelo base: https://huggingface.co/tvall43/Qwen3.6-14B-A3B-FableVibes
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
