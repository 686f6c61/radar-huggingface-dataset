# OrilinZ/Willow-4B

## Resumen

Willow-4B es un modelo multimodal de 4.547 millones de parámetros (4,55B) desarrollado por el usuario OrilinZ y publicado en Hugging Face. No es un modelo generativo de propósito general al uso: su función es responder preguntas tipadas sobre un estado compartido, ya sea texto o imagen, produciendo decisiones en una sola pasada forward. Los tipos de salida soportados incluyen elecciones entre opciones, valoraciones numéricas y cajas delimitadoras (bounding boxes), lo que lo sitúa en la categoría de modelos de decisión y grounding más que en la de chatbots.

La relevancia del modelo radica en su enfoque de evaluación: el autor publica un índice propio, el Decision Index Public v0.3, con puntuaciones de 70,31 en texto y 77,05 en visión, junto con un runner fijado y resultados reproducibles. El modelo se distribuye con código personalizado (etiqueta custom_code) y requiere un motor específico, `willow_engine:Willow64K`, para la inferencia. El perfil evaluado emplea 65.536 tokens compilados de contexto, aunque la configuración empaquetada por defecto baja a 16.384 tokens.

El checkpoint final proviene de una mezcla de pesos completos en proporción 75:25 y un ajuste fino posterior de 512 actualizaciones del optimizador sobre 2.048 ejemplos distintos (872 de texto y 1.176 multimodales). Solo se entrenaron las cabezas de decisión y grounding, las capas de lenguaje 16 a 31, los bloques de visión 16 a 23 y el fusionador visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con cabezas de decisión y grounding (detalles de la torre de visión y del fusionador no disponibles) |
| Parametros totales | 4.547.291.949 (4,55B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens en el perfil evaluado; 16.384 tokens por defecto en la configuración empaquetada |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible a nivel de pesos; el componente upstream identificado se cubre con Apache 2.0, pero un snapshot de pesos contribuyente no declara licencia |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible describe un modelo multimodal con dos torres diferenciadas: capas de lenguaje (se entrenaron de la 16 a la 31) y bloques de visión (del 16 al 23), unidas por un fusionador visual entrenable. Sobre esa base se montan cabezas de decisión y de grounding que generan las salidas tipadas (elecciones, valoraciones, cajas delimitadoras). No se especifica el número total de capas ni el tipo exacto de atención; el dato de que se entrenen capas concretas sugiere un transformer profundo con al menos 32 capas de lenguaje y 24 bloques de visión, pero es una inferencia, no un dato confirmado.

El entrenamiento final consistió en 512 actualizaciones del optimizador sobre 2.048 ejemplos distintos (872 de texto y 1.176 multimodales), partiendo de una mezcla de pesos completos 75:25 entre dos modelos padre. El autor declara que uno de los padres tuvo una etapa de entrenamiento con coincidencias exactas verificadas con 407 peticiones de texto y 410 de visión del conjunto público, y que una comprobación de coincidencia exacta sobre los 2.048 ejemplos finales frente a las 140.178 peticiones de texto y 12.210 de visión del panel público arrojó cero duplicados. Esa comprobación normaliza estados estructurados, ignora identificadores de pregunta y sustituye rutas de imagen por sus hashes, pero no mide casi-duplicados ni exposición en el preentrenamiento upstream. No se documenta el uso de RLHF, DPO ni el volumen de tokens de preentrenamiento.

## Capacidades

- Respuesta a preguntas tipadas sobre un estado compartido de texto o imagen en una sola pasada forward.
- Producción de decisiones discretas: selección entre opciones y valoraciones numéricas.
- Grounding visual mediante cajas delimitadoras sobre imágenes.
- Procesamiento multimodal con hasta 1.638.400 píxeles por imagen en el perfil evaluado.
- Manejo de múltiples preguntas y varias imágenes ordenadas sobre un mismo estado en una única petición.
- Probabilidades de decisión nativas a temperatura 1.0.
- No se documentan capacidades de generación libre de texto, tool calling, razonamiento multi-paso ni soporte multilingüe explícito.

## Casos de uso

- Moderación de contenido con criterios tipados: el modelo puede recibir un estado textual o una imagen y devolver una elección entre categorías predefinidas, aprovechando la salida de decisiones discretas en una sola pasada.
- Etiquetado y clasificación por lotes: al aceptar varias preguntas sobre un mismo estado, permite extraer múltiples etiquetas de un documento o imagen con una única inferencia, reduciendo coste frente a llamadas repetidas.
- Anotación de datasets visuales: la salida de bounding boxes lo hace adecuado para preetiquetar objetos en pipelines de anotación, con revisión humana posterior.
- Puntuación y ranking de candidatos: la capacidad de emitir valoraciones numéricas permite ordenar respuestas, productos o imágenes según criterios definidos en la pregunta.
- Verificación de estado en sistemas de decisión: integrado en un backend, puede evaluar condiciones sobre un estado estructurado y devolver la decisión correspondiente, útil en enrutamiento o control de calidad.
- Investigación en evaluación de modelos de decisión: la publicación de un índice propio con runner fijado y resultados reproducibles lo convierte en una referencia para estudiar metodologías de evaluación sobre paneles públicos de texto y visión.
- Extracción de atributos en documentos escaneados: combinando texto e imagen del mismo documento, puede responder preguntas sobre presencia, ubicación o valoración de elementos concretos.

## Benchmarks y rendimiento

| Benchmark | Texto | Vision |
|---|---:|---:|
| Decision Index Public v0.3 (índice) | 70,31 | 77,0516 |
| Peticiones exitosas | 140.178 / 140.178 | 12.210 / 12.210 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (safetensors, probablemente bf16/fp16): en torno a 9-10 GB solo para pesos, más overhead de activaciones y del fusionador visual; con contexto de 65.536 tokens el consumo de memoria KV puede crecer de forma significativa.
- GPU recomendadas: A100 40/80 GB o H100 para el perfil evaluado completo con contexto máximo; una RTX 4090 (24 GB) debería bastar para pesos en bf16 con contexto moderado, pero no hay datos confirmados.
- Cabe en GPU de consumo: probablemente sí en RTX 3090/4090 y GPUs con 16 GB o más si se reduce el contexto o se aplica cuantización, aunque no se distribuyen pesos cuantizados oficiales.
- Opciones de despliegue: el modelo requiere el motor `willow_engine:Willow64K` proporcionado junto con los resultados de evaluación; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la etiqueta custom_code implica código no estándar en transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (decisión multimodal con salidas tipadas y grounding), y las alternativas generativas multimodales de tamaño similar no son directamente equiparables en tarea ni en metodología de evaluación.

## Limitaciones y advertencias

- La licencia de los pesos no está declarada: solo el componente upstream identificado queda cubierto por Apache 2.0, y un snapshot de pesos contribuyente carece de licencia. El uso comercial es jurídicamente incierto.
- El modelo no es generativo de texto libre: está diseñado para responder preguntas tipadas, por lo que no sirve como chatbot ni para generación abierta.
- La comprobación anti-contaminación del autor no mide casi-duplicados ni exposición en el preentrenamiento upstream, de modo que los scores del Decision Index pueden estar inflados por solapamiento no detectado.
- El desarrollo usó las puntuaciones visibles del Decision Index para seleccionar el modelo, lo que introduce riesgo de sobreajuste al panel público.
- La configuración empaquetada (16.384 tokens) difiere del perfil evaluado (65.536 tokens); usar el valor por defecto puede degradar el rendimiento respecto a las cifras publicadas.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación; al emitir decisiones y valoraciones, los errores se manifestarán como clasificaciones o puntuaciones incorrectas, no como texto verificable.
- Dependencia de código personalizado y de un motor específico: la integración en producción exige validar el runner fijado y asumir mantenimiento del código no estándar.
- El número de descargas (31) y likes (1) es muy bajo, por lo que no existe validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrilinZ/Willow-4B
- Resultados del Decision Index y runner fijado: https://huggingface.co/datasets/OrilinZ/Willow-4B-Decision-Index-results/tree/aa09d894b5b7ab4c371e2933c59c3d52f2fade0d
- Texto de licencia Apache 2.0 incluido: licenses/Willow-Apache-2.0.txt (ruta dentro del repositorio del modelo)
