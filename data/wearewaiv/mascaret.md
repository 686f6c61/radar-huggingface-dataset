# wearewaiv/mascaret

## Resumen

Mascaret es un codificador de imagenes (encoder) especializado en patologia digital, desarrollado por wearewaiv y publicado en Hugging Face bajo acceso restringido. No es un modelo generativo: se trata de un modelo de extraccion de caracteristicas visuales (`image-feature-extraction`) afinado a partir del checkpoint `kaiko-ai/midnight`, un fundacional de patologia computacional. Su funcion es transformar imagenes de portaobjetos completos (whole-slide images) o parches de tejido en representaciones vectoriales utiles para tareas downstream como clasificacion de tumores, deteccion de metastasis o recuperacion de casos similares.

El modelo cuenta con aproximadamente 1.136 millones de parametros en pesos completos, se distribuye en formato safetensors dentro de un repositorio de 4,6 GB y requiere codigo personalizado (`custom_code`), lo que implica cargar el modelo con `trust_remote_code=True`. Su relevancia actual radica en que los encoders de patologia se han convertido en la pieza central de los pipelines de diagnostico asistido y de analisis histologico a gran escala, donde extraer embeddings de calidad de millones de parches es el cuello de botella computacional.

La ficha se elabora a partir de los metadatos publicados en el Hub: no se dispone de model card detallada, por lo que varios apartados tecnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de vision con codigo personalizado (`custom_code`); arquitectura interna no disponible |
| Parametros totales | 1.136.480.768 (~1,14 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision; no se especifica resolucion de entrada) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas descritas) |
| Licencia | Other (licencia personalizada; requiere aceptar condiciones en el Hub) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Los metadatos describen un modelo de tipo `finetuned_encoder` orientado a `image-feature-extraction`, afinado sobre `kaiko-ai/midnight`. El campo `base_model` confirma la relacion de fine-tuning respecto a ese checkpoint base de patologia, y la etiqueta `custom_code` indica que la implementacion de la arquitectura no esta incluida en la libreria `transformers` estandar, sino que se distribuye junto con los pesos y se ejecuta mediante `trust_remote_code=True`.

No se ha publicado informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset histologico, el esquema de aumento de datos, ni si hubo etapas de ajuste supervisado o por preferencias (RLHF/DPO no aplican de forma habitual a este tipo de encoders, pero no hay dato explicito). Tampoco se detalla ninguna innovacion tecnica concreta (atencion lineal, destilacion, preentrenamiento contrastivo, etc.). Todo ello debe considerarse no disponible en la informacion proporcionada.

## Capacidades

- Extraccion de embeddings de imagenes histologicas para recuperacion, clustering y clasificacion downstream.
- Procesamiento de parches de tejido procedentes de whole-slide images en pipelines de patologia digital.
- Generacion de representaciones vectoriales reutilizables para entrenar cabezales ligeros (regresion, clasificacion multiclase, segmentacion a nivel de parche).
- Integracion con la libreria `transformers` mediante `AutoModel` y `trust_remote_code`.
- Compatibilidad con endpoints de inferencia de Hugging Face (`endpoints_compatible`).
- Capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes o multilingues: no disponibles; el modelo es exclusivamente de vision y extraccion de caracteristicas.

## Casos de uso

- Recuperacion de casos histologicos similares: el encoder transforma cada parche en un vector que se indexa en una base vectorial, permitiendo buscar tejidos morfologicamente parecidos a un caso de referencia para apoyo al diagnostico o formacion.
- Clasificacion de subtipos tumorales: se extraen embeddings de parches anotados y se entrena un clasificador ligero (regresion logistica o MLP) que consume los vectores en lugar de las imagenes crudas, reduciendo drasticamente el coste de entrenamiento.
- Deteccion de metastasis en ganglio linfatico: un pipeline por parches en el que el encoder puntua cada region y un cabezal binario identifica areas sospechosas, con agregacion a nivel de portaobjetos.
- Control de calidad de preparaciones: los embeddings permiten detectar artefactos, tejido fuera de foco o tinciones anomalas agrupando parches por similitud y comparandolos con una distribucion de referencia.
- Investigacion traslacional y mineria de datos: procesar cohortes completas de biopsias para construir matrices de caracteristicas que alimenten estudios de correlacion genotipo-fenotipo o analisis de supervivencia.
- Construccion de conjuntos de datos para moda/offline labeling: usar la similitud entre embeddings para agrupar parches no etiquetados y priorizar la revision por patologos, acelerando el etiquetado.
- Indexado de biobancos digitales: generar un vector por muestra para habilitar busquedas por similitud sobre miles de portaobjetos sin necesidad de reetiquetar cada caso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 4,5 GB solo para pesos, mas memoria de activaciones, lo que situa el consumo realista en torno a 6-10 GB segun el tamano de lote y la resolucion de los parches.
- En fp16/bf16: aproximadamente 2,3 GB de pesos, con consumo total tipico de 4-6 GB segun lote.
- Cuantizacion: no se han publicado variantes GGUF, AWQ ni GPTQ; la cuantizacion a 8 bits o 4 bits requeriria convertir los pesos manualmente.
- GPU recomendadas para produccion: A100 (40/80 GB) o H100 para procesar lotes grandes de parches y whole-slide images con alto throughput; L4 o A10G son suficientes para inferencia por lotes moderados.
- GPU de consumo: cabe en tarjetas con 8-12 GB (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070) en fp16 con lotes pequenos; en fp32 queda ajustado en 8 GB.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; servidores de inferencia compatibles con modelos de vision (Triton, TorchServe, Ray Serve); vLLM, llama.cpp y Ollama no estan orientados a este tipo de encoder de vision y no se documenta soporte.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mascaret (wearewaiv) | ~1,14 B | No disponible | Other (gated) | Hugging Face, acceso restringido | Encoder de patologia afinado sobre Midnight |
| kaiko-ai/midnight | No disponible | No disponible | No disponible | Hugging Face | Modelo base del que deriva Mascaret |
| Otros encoders de patologia (p. ej. UNI, Virchow, Prov-GigaPath) | No disponibles en la informacion proporcionada | No disponible | No disponible | No disponible | No se aportan datos comparativos en la informacion disponible |

No se dispone de datos de rendimiento comparado entre Mascaret y sus alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face antes de descargar los pesos; no es posible su uso inmediato sin aprobacion.
- Licencia "other": las condiciones no se detallan en los metadatos; es imprescindible revisar el texto de la licencia antes de cualquier uso comercial o clinico.
- Codigo personalizado: la carga requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del repositorio; conviene auditar dicho codigo en entornos de produccion.
- Ausencia de model card detallada: no hay informacion sobre datos de entrenamiento, sesgos, resolucion de entrada ni protocolo de evaluacion, lo que dificulta la reproducibilidad.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos o negativos en clasificaciones downstream si los cabezales se entrenan con datos sesgados o poco representativos.
- Dominio acotado: el modelo esta entrenado para imagenes de patologia; su uso fuera de ese dominio no esta garantizado.
- Uso clinico: no se documenta validacion regulatoria (CE, FDA) ni estudios prospectivos; no debe emplearse como dispositivo medico sin las certificaciones oportunas.
- Sin datos de benchmarks publicos que respalden su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/wearewaiv/mascaret
- Modelo base: https://huggingface.co/kaiko-ai/midnight
- Paper referenciado en los tags (arXiv:2607.22861): https://arxiv.org/abs/2607.22861
