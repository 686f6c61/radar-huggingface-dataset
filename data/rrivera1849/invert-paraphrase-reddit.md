# rrivera1849/invert-paraphrase-reddit

## Resumen

`invert-paraphrase-reddit` es un checkpoint de generacion de texto derivado de Mistral-7B-v0.3, desarrollado por Rafael Alberto Rivera Soto (usuario `rrivera1849`) en el marco de una investigacion academica publicada en Findings of ACL 2025. El modelo implementa una tarea concreta: la inversion de parafrasis. Dado un texto parafraseado, reconstruye una version anterior plausible del pasaje, orientada especificamente a respuestas de estilo Reddit en ingles.

La motivacion es la deteccion de texto generado por maquina. Los ataques de parafrasis pueden evadir detectores de texto sintetico reescribiendo una respuesta generada por IA; la inversion de parafrasis busca mitigar ese ataque reconstruyendo el texto previo a la reescritura. El modelo no clasifica autores ni decide si un texto es sintetico: solo devuelve una reconstruccion de texto.

Se trata de un modelo de 7.248 millones de parametros con arquitectura transformer densa, ventana de contexto de 32.768 tokens heredada de Mistral-7B-v0.3, licencia MIT en metadatos del Hub (con la licencia Apache 2.0 del modelo base aplicable) y pesos en safetensors FP16 en tres shards, con un tamano de repositorio de 14,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral-7B-v0.3) |
| Parametros totales | 7.248.023.552 (7,25 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Mistral-7B-v0.3, 32.768 tokens segun la arquitectura base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en FP16 |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT (metadatos del Hub); aplica tambien la licencia Apache 2.0 del modelo base y avisos upstream |
| Formato de pesos | safetensors (tres shards FP16) + tokenizer |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (fine-tuning) completo de Mistral-7B-v0.3, un transformer denso con atencion por ventana deslizante y atencion completa, 32 capas y dimension de modelo de 4.096. La tarea de ajuste es la inversion de parafrasis: se entreno sobre pares de pasajes donde la entrada es la parafrasis y el objetivo es el texto anterior. El conjunto de datos concreto, su composicion y el numero de tokens de entrenamiento no estan disponibles en la informacion proporcionada.

La model card indica una discrepancia relevante: la configuracion almacenada y el trainer identifican Mistral-7B-v0.3, mientras que el paper nombra la variante Instruct. Ademas, los ficheros de division originales no estan disponibles para verificacion. El prompt de inferencia emplea el formato de chat de Mistral con etiquetas de instruccion y una secuencia de parada `\n#####\n`; la generacion es greedy y el cargador aplica el prompt de inversion de forma automatica. El repositorio de implementacion ofrece ademas un ranking opcional con LUAR para muestrear varias inversiones y seleccionar la mas alejada estilisticamente.

## Capacidades

- Generacion de texto en ingles orientada a la reconstruccion de pasajes parafraseados.
- Inversion de parafrasis sobre respuestas de estilo Reddit: dado un texto reescrito, produce una version anterior plausible.
- Generacion greedy de una unica salida por llamada mediante el cargador `paraphrase_inversion.Inverter`.
- Muestreo multiple con seleccion por ranking LUAR (opcional, en el repositorio de implementacion).
- Capacidad de seguir el formato de prompt de chat de Mistral con etiquetas de instruccion.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido segun la informacion disponible.
- No realiza clasificacion ni deteccion: no identifica si un texto es generado por IA ni clasifica al autor.

## Casos de uso

- Investigacion en deteccion de texto generado por maquina: el modelo se usa como componente de un pipeline de mitigacion de ataques de parafrasis, reconstruyendo el texto previo a la reescritura para alimentar detectores.
- Evaluacion de robustez de detectores: generar inversiones de parafrasis para construir conjuntos de prueba que midan la resistencia de clasificadores de texto sintetico.
- Analisis de estilo en foros: dada una respuesta parafraseada de Reddit, obtener una reconstruccion plausible del texto original para estudiar cambios de estilo entre versiones.
- Experimentos academicos reproducibles: el checkpoint y el repositorio `inversion` permiten reproducir la metodologia del paper ACL 2025 con revision fijada (`18bffa8138ad3409d8fe890f3d2bb39678cad95f`).
- Adaptacion a nuevos dominios: el repositorio incluye una guia de entrenamiento (`TRAINING.md`) para reentrenar el metodo con pares de textos propios de otros foros o plataformas.
- Generacion de datos sinteticos controlados: producir variantes de texto para aumentar datasets de entrenamiento en tareas de parafrasis o deteccion, siempre con revision humana por el riesgo de invencion de detalles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 14,5 GB de pesos, mas overhead de activaciones y cache KV; se recomienda al menos 16-24 GB de VRAM para ejecucion comoda.
- GPU recomendadas: A100, H100, L40S o similares de centro de datos; en consumer, RTX 4090 (24 GB) permite FP16; RTX 3090 (24 GB) es viable.
- Cuantizacion: no se publican ficheros GGUF ni cuantizaciones oficiales; con cuantizacion externa a 4 bits el modelo podria caber en GPUs de 8-12 GB, aunque no esta soportado oficialmente en el repositorio.
- Opciones de despliegue: `transformers` con el cargador `paraphrase_inversion.Inverter`; el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints de inferencia, aunque no se detalla configuracion.
- El autor recomienda CUDA; la inferencia basica funciona en local.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| invert-paraphrase-reddit | 7,25 mil millones | no disponible en la ficha (base 32.768) | Inversion de parafrasis (Reddit, ingles) | MIT + Apache 2.0 base | Hugging Face, 0 descargas |
| Mistral-7B-v0.3 (base) | 7,25 mil millones | 32.768 | Generacion de texto general | Apache 2.0 | Hugging Face |
| Mistral-7B-Instruct-v0.3 | 7,25 mil millones | 32.768 | Chat e instrucciones | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de otros checkpoints de inversion de parafrasis en la informacion proporcionada. El autor publica una guia de seleccion entre varios checkpoints en su repositorio, pero no se detallan sus nombres ni metricas.

## Limitaciones y advertencias

- La reconstruccion puede cambiar el significado, copiar la entrada, reproducir estereotipos o inventar detalles; hay que revisar especialmente detalles personales o consejos anadidos.
- El texto generado no describe necesariamente la experiencia de una persona real y no debe usarse como evidencia de mala conducta.
- El modelo no clasifica autores ni determina si un pasaje es generado por IA; no garantiza la recuperacion de las palabras originales.
- Solo soporta ingles y el dominio especifico de respuestas estilo Reddit.
- Discrepancia documentada entre la configuracion (Mistral-7B-v0.3) y el paper (variante Instruct); los ficheros de division originales no estan disponibles para verificacion.
- Restricciones de licencia: los metadatos del Hub indican MIT, pero se aplican tambien la licencia Apache 2.0 del modelo base y los avisos upstream correspondientes; conviene revisar ambos antes de uso comercial.
- El checkpoint tiene 0 descargas y 0 likes en el Hub, sin validacion comunitaria ni benchmarks publicados.
- El prompt historico usa la misma redaccion para ambos tipos de fuente, lo que puede limitar la precision en dominios distintos al de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/rrivera1849/invert-paraphrase-reddit
- Repositorio de implementacion: https://github.com/rrivera1849/inversion
- Guia de entrenamiento: https://github.com/rrivera1849/inversion/blob/main/TRAINING.md
- Paper ACL Anthology: https://aclanthology.org/2025.findings-acl.227/
- arXiv: https://arxiv.org/abs/2410.21637
- DOI: https://doi.org/10.18653/v1/2025.findings-acl.227
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
