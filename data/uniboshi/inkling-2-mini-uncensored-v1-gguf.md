# Uniboshi/Inkling-2-Mini-Uncensored-V1-GGUF

## Resumen

Inkling-2-Mini-Uncensored-V1-GGUF es una cuantización en formato GGUF del modelo multimodal Inkling-2-Mini-Uncensored-V1, desarrollado por el usuario Uniboshi y publicado en Hugging Face. Se trata de un modelo de arquitectura MoE (mixture of experts) de aproximadamente 26.070 millones de parámetros totales, orientado a tareas conversacionales e image-text-to-text, es decir, con capacidad de procesar imágenes y texto de entrada. Su rasgo diferencial es haber sido sometido a un proceso de "abliteration" y "chiraliteration", técnicas de modificación de pesos que buscan eliminar o atenuar los mecanismos de rechazo y censura incorporados en el modelo base, dando lugar a una variante "uncensored".

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, y está empaquetado en formato GGUF con cuantizaciones generadas mediante imatrix, lo que facilita su despliegue en entornos de inferencia local como llama.cpp u Ollama. El repositorio ocupa 15,5 GB y cuenta con un número reducido de descargas (141 en el momento de la consulta), lo que sugiere un modelo de nicho y reciente creación.

Es relevante ahora porque combina tres tendencias del ecosistema open source: la popularización de arquitecturas MoE eficientes en parámetros activos, la demanda de modelos multimodales ligeros desplegables en hardware de consumo y el interés de una parte de la comunidad por variantes sin censura para investigación y experimentación. No obstante, la información pública disponible es escasa: no se detallan idiomas soportados, composición del dataset ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; detalles de capas y expertos no disponibles |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix; niveles concretos (Q4_K_M, Q5_K_M, etc.) no disponibles en la informacion proporcionada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo derivado); el modelo base en safetensors |
| Modalidad | image-text-to-text (multimodal vision-lenguaje) |
| Modelo base | Uniboshi/Inkling-2-Mini-Uncensored-V1 |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamano del repo | 15,5 GB |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo emplea una arquitectura MoE con 26.070 millones de parametros totales, aunque no se especifica el numero de parametros activos por token, el numero de expertos, la profundidad de la red ni la dimension de las capas. El pipeline declarado es image-text-to-text, lo que implica la presencia de un codificador visual o proyector multimodal que permite al modelo procesar imagenes junto con texto. No se dispone de informacion sobre la longitud de contexto nativa ni sobre el tokenizador.

El modelo base es Uniboshi/Inkling-2-Mini-Uncensored-V1, que a su vez parece derivar de un modelo previo (no identificado en la informacion proporcionada) al que se le aplicaron tecnicas de abliteration y chiraliteration. La abliteration consiste en identificar y restar la direccion en el espacio de activaciones asociada al rechazo de peticiones, mientras que la chiraliteration es una variante menos documentada que busca preservar capacidades mientras se eliminan comportamientos de negativa. No se detalla el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a dialogos abiertos.
- Procesamiento de imagenes junto con texto (image-text-to-text), permitiendo preguntas y respuestas sobre contenido visual.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo de 26 mil millones de parametros, aunque no verificadas con benchmarks.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles; no se especifican idiomas.
- Modo "uncensored": el proceso de abliteration elimina o reduce los rechazos ante peticiones que el modelo base declinaria.
- Etiquetas think: no se mencionan en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del modelo base, analizando que comportamientos se eliminan y cuales se preservan.
- Experimentacion con modelos multimodales en local: gracias al formato GGUF, puede desplegarse en estaciones de trabajo con GPU de consumo para probar flujos image-text-to-text sin depender de APIs.
- Generacion de descripciones y analisis de imagenes en prototipos: el pipeline image-text-to-text permite construir demos de captioning, VQA o extraccion de informacion visual en entornos controlados.
- Desarrollo de asistentes conversacionales sin filtros: util para investigar estilos de respuesta, roleplay o generacion creativa donde los rechazos del modelo base resultan limitantes.
- Evaluacion de cuantizaciones GGUF: el repositorio sirve como caso de estudio para medir la degradacion de calidad entre el modelo en safetensors y sus versiones cuantizadas con imatrix.
- Fine-tuning y destilacion sobre una base sin censura: investigadores pueden partir de esta variante para experimentos de adaptacion con LoRA, evitando que el modelo rechace dominios sensibles durante el entrenamiento.
- Pruebas de red teaming: util para generar respuestas adversarias y evaluar la robustez de clasificadores y filtros de seguridad en pipelines de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~26 mil millones de parametros, una cuantizacion Q4 requiere aproximadamente 14-16 GB de VRAM; Q5 en torno a 18-19 GB; Q8 cerca de 28 GB. Estas cifras son estimaciones basadas en el tamano de parametros, no en datos publicados por el autor.
- GPU recomendadas: para cuantizaciones altas, A100 40 GB, H100 80 GB o RTX 6000 Ada. Para Q4, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede alojar el modelo completo en VRAM.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4/Q5; en GPUs de 16 GB (RTX 4080, 4070 Ti Super) seria necesario descargar parte de las capas a CPU o usar cuantizaciones mas agresivas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints tipo TGI o vLLM, aunque para GGUF el soporte de vLLM es limitado.
- Latencia y throughput estimados: no disponibles. Dependeran del numero de parametros activos del MoE, dato no publicado.

## Comparativa con modelos similares

No se dispone de informacion suficiente sobre el modelo base original ni sobre sus parametros activos para establecer una comparativa rigurosa. Se ofrece una comparacion orientativa con alternativas de tamano y categoria similares, marcando los datos no verificados.

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-V1-GGUF | ~26,07 B (MoE) | no disponible | Apache 2.0 | GGUF | Multimodal, uncensored, acceso gated |
| Mixtral 8x7B | ~46,7 B (MoE, 12,9 B activos) | 32 K | Apache 2.0 | safetensors, GGUF | Referencia MoE open source, solo texto |
| Qwen2.5-VL-32B | ~32 B | 128 K | Apache 2.0 | safetensors, GGUF | Multimodal, contexto largo, benchmarks publicados |
| Llama 3.1 8B | ~8 B | 128 K | Llama 3.1 Community | safetensors, GGUF | Menor tamano, solo texto, ampliamente desplegado |

La comparativa es meramente estructural: no se dispone de resultados de benchmarks del modelo de Uniboshi que permitan contrastar calidad, razonamiento o capacidades multimodales frente a estas alternativas.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible verificar la calidad del modelo en tareas estandar (MMLU, HumanEval, GSM8K, VQA, etc.).
- Proceso de abliteration: la eliminacion de mecanismos de rechazo puede degradar capacidades de razonamiento y coherencia, y aumenta el riesgo de generar contenido danino, ilegal o sexualmente explicito. No es apto para despliegues de produccion sin filtros externos.
- Riesgo de alucinacion: sin datos de evaluacion, se desconoce la tasa de alucinacion; en modelos pequenos y modificados suele ser elevada.
- Idiomas no documentados: no se especifica que lenguas soporta ni su calidad en castellano.
- Contexto desconocido: no se publica la longitud de ventana, lo que impide planificar casos de uso con documentos largos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a la integracion automatizada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el origen de los datos de entrenamiento ni sobre posibles reclamaciones de terceros derivadas del modelo base.
- Comunidad muy reducida: 141 descargas y 0 likes en el momento de la consulta; no hay issues, discusiones ni soporte documentado.
- Parametros activos desconocidos: impide estimar con precision el coste computacional real por token en inferencia.
- Fecha de creacion futura (2026-11-22) en los metadatos: inconsistencia que sugiere posible error de registro o naturaleza experimental del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Uniboshi/Inkling-2-Mini-Uncensored-V1-GGUF
- Modelo base: https://huggingface.co/Uniboshi/Inkling-2-Mini-Uncensored-V1
- Perfil del autor: https://huggingface.co/Uniboshi
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
