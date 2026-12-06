# VillanovaAI/Villanova2-2B-VL-GGUF

## Resumen

Villanova2-2B-VL-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Villanova2-2B-VL, desarrollado por VillanovaAI. Se trata de un modelo vision-language de 2.411.205.632 parametros (aproximadamente 2,4 mil millones) disenado especificamente para comprension de documentos y OCR, con orientacion declarada al mercado europeo y soporte para cinco idiomas: ingles, italiano, aleman, espanol y frances.

El modelo resuelve el problema de procesar imagenes y texto de forma conjunta en entornos con recursos limitados, al ofrecer un tamano compacto que permite su despliegue en hardware de consumo mediante cuantizacion GGUF. Su enfasis en document understanding y OCR lo posiciona como alternativa ligera a modelos multimodales de mayor escala para tareas de extraccion de informacion, digitalizacion y analisis de documentos.

La relevancia actual del modelo radica en la combinacion de tres factores: licencia Apache 2.0 (permisiva para uso comercial), soporte multilingue europeo y formato GGUF que facilita la inferencia en CPU y GPU de gama media a traves de herramientas como llama.cpp u Ollama. El acceso al repositorio esta restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (image-text-to-text); detalles especificos no disponibles |
| Parametros totales | 2.411.205.632 (aproximadamente 2,4 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (multiples variantes de cuantizacion; niveles especificos no disponibles) |
| Idiomas soportados | Ingles, italiano, aleman, espanol, frances |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en safetensors: VillanovaAI/Villanova2-2B-VL) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de su naturaleza vision-language de tipo image-text-to-text. Se trata de un transformer multimodal que combina un codificador de vision con un decodificador de lenguaje, orientado a la comprension conjunta de imagenes y texto. El modelo base es VillanovaAI/Villanova2-2B-VL, del que esta version GGUF es una cuantizacion.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones tecnicas destacables como decodificacion especulativa o atencion lineal. La orientacion declarada hacia document understanding y OCR sugiere un entrenamiento con datos de documentos escaneados y pares imagen-texto, pero esta afirmacion no puede confirmarse con los datos proporcionados.

## Capacidades

- Generacion de texto e inferencia multimodal: procesa imagenes junto con prompts de texto para generar respuestas descriptivas o extractivas.
- Comprension de documentos: lectura y extraccion de informacion de documentos escaneados o fotografias de documentos.
- OCR (reconocimiento optico de caracteres): extraccion de texto contenido en imagenes.
- Conversacion multi-turno: etiquetado como "conversational", lo que indica soporte para dialogos.
- Capacidades multilingues: ingles, italiano, aleman, espanol y frances.
- Compatibilidad con endpoints: etiqueta "endpoints_compatible", lo que sugiere integracion con infraestructura de inferencia gestionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, audio, vision avanzada): vision confirmada; el resto no disponible.

## Casos de uso

- Digitalizacion de documentos administrativos: el modelo puede procesar imagenes de formularios, facturas o expedientes y extraer el texto y los campos relevantes, aprovechando su especializacion en document understanding y OCR. Adecuado por su tamano compacto y soporte de los principales idiomas europeos.
- Atencion al cliente con entrada visual: gestion de conversaciones multi-turno en las que el usuario adjunta capturas de pantalla, recibos o documentos, y el modelo responde en el idioma del cliente (espanol, frances, aleman, italiano o ingles).
- Extraccion de datos de facturas y recibos: integracion en pipelines de contabilidad para leer importes, fechas y conceptos desde imagenes, reduciendo la introduccion manual de datos.
- Procesamiento de documentacion en entornos con recursos limitados: despliegue en servidores sin GPU dedicada o con GPU de gama media gracias a la cuantizacion GGUF, lo que permite ejecutar OCR y comprension documental en infraestructura economica.
- Analisis de imagenes en aplicaciones moviles o de escritorio: al ser un modelo de 2,4 mil millones de parametros en GGUF, puede integrarse en aplicaciones locales que requieran describir o interpretar imagenes sin depender de la nube.
- Traduccion asistida por imagen: lectura de texto en una imagen en un idioma y generacion de una respuesta o traduccion en otro de los cinco idiomas soportados, util en entornos multilingues europeos.
- Moderacion y clasificacion de contenido visual: analisis de imagenes para detectar texto o contenido relevante en flujos de moderacion, con la ventaja de un modelo ligero que puede ejecutarse a escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 2,4 mil millones de parametros, las necesidades son moderadas. En cuantizacion de 4 bits se estima un uso de entre 1,5 y 2,5 GB de VRAM (estimacion orientativa; no confirmada en la informacion disponible). En cuantizaciones de mayor precision (8 bits o superiores) el requisito aumenta proporcionalmente.
- GPU recomendadas: el modelo puede ejecutarse en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores. Para despliegues de mayor throughput, GPU profesionales como A100 o H100 ofrecerian margen sobrado, aunque el modelo no las requiere.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de GPU con 4 GB o mas de VRAM en cuantizaciones bajas, y en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. La etiqueta "endpoints_compatible" sugiere compatibilidad con infraestructura de endpoints gestionados. vLLM y TGI no se confirman para este formato en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Villanova2-2B-VL-GGUF | 2,4 mil millones | No disponible | en, it, de, es, fr | Apache 2.0 | GGUF |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos sobre modelos comparables de la misma categoria (vision-language de aproximadamente 2-3 mil millones de parametros orientados a document understanding) que permitan una comparacion rigurosa de rendimiento. No se inventan cifras.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated; es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede afectar a la automatizacion de despliegues.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; como todo modelo entrenado con datos web y de documentos, es probable que herede sesgos de sus fuentes, pero no puede confirmarse sin la model card completa.
- Riesgo de alucinacion: los modelos de 2,4 mil millones de parametros tienen mayor propension a generar contenido inexacto que modelos de mayor escala, especialmente en tareas de razonamiento complejo o extraccion de texto denso.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible; el soporte se limita a cinco idiomas (en, it, de, es, fr), sin cobertura de otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, al ser una cuantizacion de un modelo base, conviene verificar las condiciones del modelo original.
- Caveat para produccion: al no disponer de benchmarks publicados, el rendimiento real en tareas de OCR y document understanding debe validarse empiricamente antes de un despliegue en produccion.
- La cuantizacion GGUF puede degradar ligeramente la precision respecto al modelo base en safetensors, especialmente en cuantizaciones agresivas.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/VillanovaAI/Villanova2-2B-VL-GGUF
- Modelo base: https://huggingface.co/VillanovaAI/Villanova2-2B-VL
- Perfil del autor: https://huggingface.co/VillanovaAI
