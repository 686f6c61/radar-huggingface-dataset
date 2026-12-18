# netprojects/Clef-2-GGUF

## Resumen

Clef-2-GGUF es la version cuantizada en formato GGUF de Clef-2, un modelo de decision desarrollado originalmente por Cloudflare. Se trata de un modelo especializado en tareas de clasificacion de texto: responde preguntas de si/no, eleccion multiple y puntuacion (scoring) en una sola peticion, devolviendo probabilidades calibradas para cada opcion. El modelo base tiene 55.627 millones de parametros totales y emplea una arquitectura MoE (Mixture of Experts) segun las etiquetas de la model card.

La relevancia de esta publicacion radica en que permite ejecutar Clef-2 localmente con llama.cpp (version 1.2.0 o superior) sin necesidad de un sidecar en Python ni parches personalizados. Cada archivo GGUF incluye la cabeza de decision en precision original, lo que facilita su integracion en pipelines de clasificacion y enrutamiento. La cuantizacion la ha realizado NetProjects, que no esta afiliada a Cloudflare.

El repositorio ofrece multiples niveles de cuantizacion (desde IQ2_M de 26,87 GB hasta Q6_K_XL de 43,83 GB) y un proyector de vision opcional en BF16 para entrada de imagenes con el archivo Q4_K_M. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun etiquetas de la model card; detalles internos no disponibles |
| Parametros totales | 55.627.241.604 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_M, IQ3_XXS, Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_XL, Q6_K_XL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision BF16 en GGUF |

## Arquitectura y entrenamiento

La model card indica que el modelo base es Cloudflare/clef-2 y que la arquitectura es MoE, aunque no se detallan el numero de expertos, los parametros activos por token ni la composicion del dataset de entrenamiento. El modelo esta disenado como "decision model": en lugar de generar texto libre, produce respuestas estructuradas (eleccion, si/no, puntuacion) con probabilidades asociadas a traves de una cabeza de decision.

La cuantizacion se realizo con imatrix y se verifico la cabeza de decision contra la cabeza original de Cloudflare en PyTorch usando los mismos estados ocultos. Segun la model card, no se ejecuto el modelo completo en PyTorch; la referencia utilizada fue una ejecucion en MLX BF16 sobre un Mac, capa por capa. No se dispone de informacion sobre el numero de tokens de entrenamiento, el uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Clasificacion de texto mediante preguntas de si/no, eleccion multiple y puntuacion en una sola peticion.
- Devolucion de probabilidades calibradas para cada opcion (campo `probabilities`).
- Enrutamiento de mensajes (por ejemplo, asignar un mensaje a un equipo segun criterios definidos).
- Entrada de imagenes opcional mediante el proyector de vision BF16 (mmproj) con el archivo Q4_K_M.
- Ejecucion local con llama.cpp v1.2.0 o superior, sin sidecar en Python ni parches.
- Compatibilidad con endpoints (`endpoints_compatible` segun etiquetas).
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, tool calling ni agentes multi-paso.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de criterios (por ejemplo, "billing" o "shipping") y devuelve la opcion seleccionada junto con las probabilidades, lo que permite automatizar la asignacion a equipos.
- Clasificacion de correos o mensajes en categorias: con preguntas de eleccion multiple se puede etiquetar cada mensaje y usar las probabilidades para derivar los casos de baja confianza a revision humana.
- Moderacion de contenido: preguntas de si/no con puntuacion permiten decidir si un texto cumple una politica, usando el umbral de probabilidad como criterio de escalado.
- Verificacion de imagenes simples: con el proyector de vision BF16 y Q4_K_M se pueden clasificar imagenes (por ejemplo, detectar el color dominante) en entornos locales.
- Pipeline de decision en produccion: al ejecutarse con llama-server y exponer el endpoint `/v1/systemone`, se integra en servicios HTTP que necesitan decisiones estructuradas sin generar texto.
- Evaluacion de calidad y scoring: el modelo puede puntuar respuestas o documentos frente a criterios definidos, util en sistemas de ranking o filtrado.
- Despliegue en Apple Silicon: existe una variante MLX de 4 bits (Clef-2-LayerFit-MLX-4bit) que incluye los pesos de vision, adecuada para entornos Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de concordancia entre cuantizaciones y la referencia MLX BF16 sobre 37 decisiones de texto, que mide acuerdo entre ejecuciones, no precision en tarea:

| Archivo | Descarga | Coincidencias con MLX BF16 | Diferencia media de probabilidad maxima |
|---|---:|---:|---:|
| IQ2_M | 26,87 GB | 35/37 | 0,0299 |
| IQ3_XXS | 28,47 GB | 35/37 | 0,0323 |
| Q3_K_XL | 30,61 GB | 36/37 | 0,0153 |
| Q4_K_M | 37,37 GB | 36/37 | 0,0182 |
| Q4_K_XL | 38,42 GB | 35/37 | 0,0237 |
| Q5_K_XL | 41,43 GB | 37/37 | 0,0127 |
| Q6_K_XL | 43,83 GB | 37/37 | 0,0108 |

## Requisitos de hardware

- VRAM estimada para inferencia: los tamanos de descarga van de 26,87 GB (IQ2_M) a 43,83 GB (Q6_K_XL); la RAM necesaria sera igual o superior al tamano del archivo mas el overhead del runtime.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, las cuantizaciones de 26-44 GB requieren GPUs con al menos 32-48 GB de VRAM (por ejemplo, A100 40/80 GB, H100, o configuraciones multi-GPU consumer).
- Cabe en consumer GPU: las cuantizaciones mas grandes no caben en GPUs consumer de 24 GB; IQ2_M (26,87 GB) queda por encima de 24 GB, por lo que se necesitan GPUs de gama profesional o configuraciones con memoria unificada (Apple Silicon).
- Opciones de despliegue: llama.cpp v1.2.0 o superior (llama-server), con `--lazy-mode on`; proyector de vision BF16 (903 MB) opcional con `--mmproj`; variante MLX para Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de Clef-2 ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Clef-2-GGUF | 55,6 B totales (MoE) | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Cloudflare/clef-2 | no disponible | no disponible | Apache 2.0 | Modelo base en Hugging Face |
| Clef-2-LayerFit-MLX-4bit | no disponible | no disponible | no disponible | MLX en Hugging Face |

## Limitaciones y advertencias

- El modelo esta disenado para decisiones estructuradas (si/no, eleccion, scoring), no para generacion de texto libre; usarlo fuera de ese proposito puede dar resultados pobres.
- La concordancia entre cuantizaciones y la referencia MLX BF16 se midio sobre solo 37 decisiones de texto; el acuerdo no equivale a precision en tarea.
- Las diferencias entre cuantizaciones pueden provenir tanto del runtime como de la cuantizacion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto.
- La verificacion de la entrada de imagenes se limito a imagenes PNG de 384 x 384 con colores solidos; no se ha evaluado la precision general en vision. Imagenes mas grandes pueden superar el presupuesto de tokens de imagen del servidor.
- La cuantizacion la realiza NetProjects, no afiliada a Cloudflare; conviene revisar LICENSE y NOTICE del repositorio.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribucion y aviso.
- El repositorio ocupa 585,9 GB en total; descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Clef-2-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Variante MLX: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-4bit
- Proyector de vision BF16: https://huggingface.co/netprojects/Clef-2-GGUF/blob/main/mmproj-Clef-2-BF16.gguf
- Archivo Q4_K_M: https://huggingface.co/netprojects/Clef-2-GGUF/blob/main/Clef-2-Q4_K_M.gguf
- Sitio de NetProjects: https://netprojects.com
