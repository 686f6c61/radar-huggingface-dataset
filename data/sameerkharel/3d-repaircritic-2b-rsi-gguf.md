# sameerkharel/3D-RepairCritic-2B-RSI-GGUF

## Resumen

3D-RepairCritic-2B-RSI-GGUF es la distribucion cuantizada en formato GGUF del modelo sameerkharel/3D-RepairCritic-2B-RSI, un critico multimodal especializado en evaluar y guiar reparaciones de geometria 3D, con enfasis en flujos de trabajo de Blender. Lo publica el usuario sameerkharel en Hugging Face bajo licencia Apache 2.0, y esta construido sobre una base de la familia Qwen 3.5 de aproximadamente 1.942 millones de parametros de pesos completos segun los metadatos del Hub. El suffijo RSI remite a un proceso de refinamiento por refuerzo auto-supervisado (self-improvement) sobre el modelo base, segun la nomenclatura del autor; no hay documentacion tecnica adicional disponible en la informacion proporcionada.

El modelo resuelve un nicho concreto: actuar como critico local de reparaciones en mallas y escenas 3D, emitiendo evaluaciones y correcciones sobre el estado de una geometria a partir de imagenes o de contexto textual. La relevancia practica de esta version GGUF radica en que permite ejecutar el critico en local con llama.cpp u Ollama, incluyendo el proyector de vision BF16 (mmproj) necesario para entrada de imagen, con una huella combinada de aproximadamente 1,99 GB en Q4_K_M mas proyector, lo que lo hace viable en equipos de consumo y en entornos sin GPU dedicada.

La familia de la que forma parte incluye tres tamanos (0,8B, 2B y 4B) y el autor presenta el 2B como el punto de equilibrio entre huella de memoria y precision, con cifras de evaluacion interna propias que se recogen mas abajo. La model card no publica datos de arquitectura, contexto, idiomas ni entrenamiento mas alla de la referencia al modelo base y a las etiquetas de la familia Qwen 3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta de familia: qwen3_5; multimodal con proyector de vision) |
| Parametros totales | 1.942.653.248 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits) y Q8_0 (8 bits), mas proyector de vision BF16 (mmproj) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama y llama-server) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Las etiquetas del repositorio y de la model card lo asocian a la familia Qwen 3.5, y la presencia de un fichero Qwen3.5-2B.BF16-mmproj.gguf, descrito como proyector de vision obligatorio, confirma que se trata de un modelo multimodal que combina un codificador visual con un modelo de lenguaje y un proyector entrenado para alinear ambos espacios. El identificador del modelo base (3D-RepairCritic-2B-RSI) y la etiqueta rsi apuntan a un ajuste especifico para la tarea de critica de reparaciones 3D, con un esquema de mejora por refuerzo auto-supervisado; no se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

La innovacion practica de esta publicacion es la cadena de cuantizacion: se ofrecen dos precisiones (Q4_K_M recomendada y Q8_0) y un proyector de vision en BF16 que debe cargarse junto al modelo para que la entrada de imagen funcione. La model card indica que el servidor puede lanzarse directamente desde el Hub con llama-server y el sufijo de cuantizacion, lo que simplifica el despliegue local. No se documentan tecnicas de decodificacion especulativa, atencion lineal ni otras optimizaciones adicionales.

## Capacidades

- Evaluacion critica de reparaciones de geometria 3D, orientada a escenas y mallas trabajadas en Blender.
- Entrada multimodal de imagen mediante el proyector de vision BF16, que el autor marca como requisito para el modo de imagen.
- Conversacion multi-turno (etiqueta conversational en el Hub).
- Compatibilidad con endpoints y despliegue en llama.cpp, Ollama y llama-server.
- Generacion de texto y razonamiento general heredada de la base Qwen 3.5, sin detalle publicado.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento tipo thinking: no disponible (la model card no menciona etiquetas think).

## Casos de uso

- Revision automatica de mallas en pipelines de produccion 3D: el modelo actua como critico que evalua si una reparacion (cierre de huecos, correcion de normales, eliminacion de geometria no manifold) ha tenido exito, antes de que la malla pase a la siguiente etapa del pipeline.
- Copiloto local en Blender: integrado mediante Ollama o llama-server, el usuario puede enviar capturas del viewport junto con una consulta y recibir una valoracion de la reparacion propuesta, sin enviar datos a la nube.
- Control de calidad en activos de videojuegos: dado que el autor reporta un 87,1% de acierto en su prueba "Proc 200 Full" (con texto e imagen), el modelo puede usarse como filtro de primera pasada sobre lotes de 200 activos para detectar reparaciones defectuosas.
- Entornos con hardware limitado o sin red: con unos 1,99 GB de huella combinada en Q4_K_M, es desplegable en portatiles y estaciones de trabajo ofimaticas, lo que permite criticar reparaciones en estudios pequenos o en entornos aislados.
- Investigacion sobre criticos de refuerzo en 3D: la variante RSI permite experimentar con bucles en los que un critico local genera senales de recompensa para un generador de reparaciones, comparando el 2B contra el 0,8B y el 4B de la misma familia.
- Clasificacion y diagnostico de errores geometricos: con la entrada de imagen, el modelo puede distinguir entre tipos de defecto (agujeros, intersecciones, caras invertidas) y documentar el diagnostico en lenguaje natural para informes de reparacion.
- Evaluacion comparativa de versiones de una malla: el modelo puede recibir el antes y el despues de una reparacion y proponer cual de las dos versiones es preferible, como critico de seleccion en un proceso de generacion con candidatos multiples.

## Benchmarks y rendimiento

Los unicos datos cuantitativos publicados provienen de la evaluacion interna del autor en la model card. Son porcentajes propios, sin detalle de conjunto de prueba ni metodologia, referidos a la familia de tres tamanos. La fila del modelo de esta ficha es la de 2B, que comprende aproximadamente 1,99 GB en Q4 mas proyector (1,32 GB de Q4_K_M y 671 MB de mmproj).

| Modelo | Huella Q4 + mmproj | Real+Cloth solo imagen | Real+Cloth completo | Proc 200 solo imagen | Proc 200 completo |
|---|---|---|---|---|---|
| 3D-RepairCritic-0.8B-RSI | 702 MB | 67,5% | 93,8% | 64,3% | 77,2% |
| 3D-RepairCritic-2B-RSI | 1,99 GB (1,32 GB Q4 + 671 MB mmproj) | 68,8% | 92,1% | 79,0% | 87,1% |
| 3D-RepairCritic-4B-v2.0-GSPO | 3,50 GB | 97,5% | 100,0% | 94,2% | 98,2% |

No se publican resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de la tabla no deben interpretarse como comparables con terceros, ya que los conjuntos de evaluacion no estan descritos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,32 GB de pesos en Q4_K_M, ~1,6-1,8 GB en Q8_0 y ~3,9-4 GB en BF16 para 1.942 millones de parametros, mas 671 MB adicionales para el proyector de vision. El total practico con imagen ronda los 2,0-2,6 GB en Q4 y los 2,3-2,9 GB en Q8_0.
- Cabe en GPU de consumo: si, con holgura en tarjetas de 4 GB o mas (RTX 3050 4 GB, GTX 1650 4 GB, RTX 4060 8 GB) y tambien en Apple Silicon con memoria unificada de 8 GB.
- GPU de centro de datos: innecesarias para el tamano del modelo; A100, H100 o L40S sobran y no aportan ventaja relevante salvo por concurrencia alta.
- CPU: ejecutable en CPU con llama.cpp; el autor posiciona la variante 0,8B (702 MB) como opcion de borde en CPU, mientras que el 2B es la opcion equilibrada con mayor necesidad de memoria.
- Opciones de despliegue: llama-server con descarga directa desde el Hub (`llama-server -hf sameerkharel/3D-RepairCritic-2B-RSI-GGUF:Q4_K_M --port 8080`), llama.cpp y Ollama. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles; la model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado por el autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3D-RepairCritic-2B-RSI-GGUF (esta ficha) | 1.942 millones | No disponible | 68,8% / 92,1% / 79,0% / 87,1% | Apache 2.0 | GGUF en Hugging Face |
| 3D-RepairCritic-0.8B-RSI | No disponible | No disponible | 67,5% / 93,8% / 64,3% / 77,2% | No disponible en la informacion dada | Enlace a Hugging Face en la model card |
| 3D-RepairCritic-4B-v2.0-GSPO | No disponible | No disponible | 97,5% / 100,0% / 94,2% / 98,2% | No disponible en la informacion dada | Enlace a Hugging Face en la model card |
| Otros criticos 3D multimodales comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

Las columnas de rendimiento se corresponden, en el mismo orden que la tabla de benchmarks, con: Real+Cloth solo imagen, Real+Cloth completo, Proc 200 solo imagen y Proc 200 completo. La comparativa con modelos ajenos a la familia no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el modelo hereda los de su base Qwen 3.5, que no se detallan en la ficha.
- Riesgo de alucinacion: propio de un modelo de 2B para tareas de juicio tecnico. La model card no reporta tasas de error ni de falsos positivos, por lo que las evaluaciones deben tratarse como orientativas.
- La model card esta practicamente sin documentar: no hay contexto, idiomas, datos de entrenamiento ni metodologia de los porcentajes publicados. Los benchmarks del autor no son verificables.
- Los datos de evaluacion del 2B son inferiores a los del 4B-v2.0-GSPO en las cuatro metricas; el autor lo presenta como equilibrio de memoria, no como mejor precision.
- El proyector de vision (mmproj, BF16, 671 MB) es obligatorio para el modo de imagen; cargar solo el GGUF de lenguaje desactiva esa capacidad y podria pasar inadvertido.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia, pero conviene revisar la licencia del modelo base Qwen 3.5 y los terminos de los datos de entrenamiento no documentados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con un tamano de 8,1 GB para un modelo de menos de 2.000 millones de parametros; esto sugiere ficheros redundantes o pesos sin cuantizar que conviene inspeccionar antes de descargar todo.
- En produccion, conviene validar el modelo contra evaluaciones propias con el mismo flujo de Blender que se vaya a usar, y no sobre la tabla del autor.

## Enlaces

- Hugging Face (esta version GGUF): https://huggingface.co/sameerkharel/3D-RepairCritic-2B-RSI-GGUF
- Modelo base: https://huggingface.co/sameerkharel/3D-RepairCritic-2B-RSI
- Variante pequena: https://huggingface.co/sameerkharel/3D-RepairCritic-0.8B-RSI
- Variante grande: https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v2.0-GSPO
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
