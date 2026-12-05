# VillanovaAI/Villanova2-15B-A3B-VL-GGUF

## Resumen

Villanova2-15B-A3B-VL-GGUF es la version cuantizada en formato GGUF del modelo multimodal Villanova2-15B-A3B-VL, desarrollado por VillanovaAI. Se trata de un modelo de lenguaje y vision (image-text-to-text) con arquitectura de mezcla de expertos (MoE), disenado especificamente para tareas de comprension de documentos y OCR, y orientado al mercado europeo por su cobertura de cinco idiomas: ingles, italiano, aleman, espanol y frances.

El modelo cuenta con 15.496.439.744 parametros totales, de los cuales aproximadamente 3.000 millones estan activos por token (la nomenclatura A3B indica 3B activos), lo que permite un equilibrio entre capacidad y eficiencia computacional en inferencia. Esta version GGUF esta pensada para despliegue en entornos con recursos limitados, incluyendo CPU y GPUs de consumo, mediante herramientas como llama.cpp u Ollama.

La relevancia de esta ficha radica en que el modelo esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial, y su enfoque en comprension documental multilingue europea lo posiciona como alternativa a modelos propietarios en flujos de digitalizacion y extraccion de informacion. El acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal vision-lenguaje (image-text-to-text) |
| Parametros totales | 15.496.439.744 |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (multiples niveles de cuantizacion; niveles concretos no disponibles) |
| Idiomas soportados | Ingles (en), italiano (it), aleman (de), espanol (es), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 111,3 GB); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible confirma que se trata de un modelo de mezcla de expertos (MoE) con capacidad multimodal de entrada imagen-texto. La nomenclatura "15B-A3B" indica 15.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. El modelo incorpora un codificador visual para procesar imagenes, si bien no se detalla en la informacion proporcionada ni el tipo de codificador, ni la resolucion de imagen soportada, ni la estrategia de fusion de modalidades.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se especifica la innovacion tecnica concreta en atencion o decodificacion. El modelo base es VillanovaAI/Villanova2-15B-A3B-VL, y esta version GGUF es una conversion cuantizada del mismo, por lo que hereda sus caracteristicas de entrenamiento.

## Capacidades

- Generacion de texto conversacional en cinco idiomas: ingles, italiano, aleman, espanol y frances.
- Comprension de imagenes y texto combinados (image-text-to-text), con enfasis declarado en comprension de documentos y OCR.
- Extraccion de texto a partir de imagenes de documentos (OCR), segun los tags del repositorio.
- Razonamiento multimodal: respuesta a preguntas sobre el contenido de imagenes y documentos.
- Soporte conversacional multi-turno (tag "conversational").
- Compatibilidad con endpoints de inferencia (tag "endpoints_compatible").
- No se especifica soporte de tool calling, function calling ni capacidades de agente en la informacion disponible.
- No se mencionan modos de razonamiento extendido (thinking mode) ni capacidades de audio.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo puede recibir la imagen de un documento y extraer campos estructurados (importes, fechas, emisores) en cualquiera de los cinco idiomas soportados, aprovechando su enfoque declarado en document understanding.
- OCR multilingue en administracion publica europea: procesamiento de formularios y documentos oficiales en espanol, frances, aleman, italiano e ingles sin necesidad de pipelines separados por idioma.
- Atencion al cliente con soporte de imagenes: gestion de conversaciones multi-turno donde el usuario adjunta capturas o fotos de productos o documentos, gracias a la entrada combinada imagen-texto.
- Extraccion de datos de contratos y polizas: analisis de documentos escaneados para poblar bases de datos o sistemas de gestion documental, con la ventaja de la licencia Apache 2.0 para integracion comercial.
- Moderacion de contenido visual con contexto textual: clasificacion de imagenes acompanadas de descripciones o preguntas en entornos multilingues.
- Asistentes de accesibilidad: descripcion de imagenes y lectura de documentos en voz alta o en texto para usuarios, desplegable en local mediante GGUF con llama.cpp.
- Procesamiento en el borde (edge) o en entornos sin GPU dedicada: al estar cuantizado en GGUF, puede ejecutarse en CPU o GPUs de consumo para tareas de OCR y comprension documental en oficinas o dispositivos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo MoE de 15B en cuantizacion de 4 bits requiere del orden de 8-10 GB de almacenamiento, y la VRAM necesaria depende del nivel de cuantizacion y de si los expertos se descargan dinamicamente; no se confirma ningun valor concreto en la informacion proporcionada.
- GPU recomendadas: no disponibles. Por el perfil del modelo (MoE con 3B activos y formato GGUF), es plausible su ejecucion en GPUs de consumo, pero no se confirma en la documentacion disponible.
- Cabe en GPU de consumo: no confirmado oficialmente; el formato GGUF sugiere que si es viable en configuraciones con suficiente memoria, pero se desconoce el nivel de cuantizacion minimo.
- Opciones de despliegue: llama.cpp y Ollama son las herramientas habituales para GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia gestionados. No se detallan integraciones con vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo entrenado con datos web, es previsible que herede sesgos de esos datos, pero no se confirma.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, puede producir texto plausible pero incorrecto, especialmente en OCR de documentos de baja calidad.
- Limitaciones de contexto: la longitud de contexto no esta disponible, lo que impide evaluar su idoneidad para documentos extensos o conversaciones largas.
- Cobertura idiomatica limitada a cinco idiomas (en, it, de, es, fr); no se garantiza el rendimiento en otras lenguas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones adicionales del acceso gated y las obligaciones de atribucion.
- Al ser una cuantizacion GGUF, puede haber una perdida de precision respecto al modelo base en tareas sensibles, especialmente en OCR de caracteres poco frecuentes.
- No se dispone de informacion sobre el codificador visual, la resolucion de imagen soportada ni el preprocesado requerido, lo que dificulta la planificacion de produccion.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/VillanovaAI/Villanova2-15B-A3B-VL-GGUF
- Modelo base: https://huggingface.co/VillanovaAI/Villanova2-15B-A3B-VL
