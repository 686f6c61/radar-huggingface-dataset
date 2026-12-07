# YangYangGirl/ParVL-2B

## Resumen

ParVL-2B es un checkpoint multimodal de escala 2B publicado por YangYangGirl dentro del trabajo *ParVL: Parallel Scaling and Expandable Compute Allocation for Multimodal LLMs*. El modelo parte del backbone InternVL3.5-2B-Pretrained y lo reorganiza en dos ramas de vision y dos ramas de lenguaje que comparten los mismos pesos del backbone, diferenciandose mediante prefijos KV especificos por rama y agregandose con MLPs aprendidos a nivel de token. El resultado es un modelo vision-lenguaje que mantiene el coste de parametros del backbone pero incrementa el computo efectivo por inferencia.

La relevancia tecnica esta en la propuesta de escalado paralelo: en lugar de aumentar el numero de parametros, ParVL multiplica las rutas de computo sobre un tronco comun. Esto permite explorar mejoras de rendimiento en tareas multimodales sin disparar el tamano del modelo, aunque a costa de mayor memoria de activaciones y de cache KV.

El paquete publicado es un checkpoint completo en BF16 (no un adaptador), con 2.373.784.580 parametros reales reportados en safetensors y un fichero de pesos de 4,7 GB. Esta afinado con un schedule de SFT de una epoca sobre un submuestreo (1/20) de la coleccion de SFT de InternVL3.5, aproximadamente 13B de tokens y 4,6M de instancias, y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de InternVL3.5, con escalado paralelo 2:2 (dos ramas de vision, dos de lenguaje) sobre backbone compartido y agregacion token-wise por MLP |
| Parametros totales | 2.373.784.580 (safetensors); fichero de pesos de 4.747.664.208 bytes |
| Parametros activos | no disponible (no es MoE; el escalado paralelo comparte pesos entre ramas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (publicado en BF16; sin GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un unico fichero, dtype BF16, 769 tensores) |

## Arquitectura y entrenamiento

ParVL-2B reutiliza un unico backbone InternVL3.5-2B compartido entre dos ramas de vision y dos ramas de lenguaje (configuracion 2:2). Las ramas se diferencian mediante prefijos KV especificos: 96 tokens de prefijo para vision y 48 para lenguaje. Las salidas de las ramas se agregan con MLPs aprendidos a nivel de token, lo que permite al modelo ponderar dinamicamente la contribucion de cada ruta de computo. El backbone incorpora componentes de Qwen3, segun indica la model card.

El entrenamiento consistio en un SFT de parametros completos de una epoca sobre un submuestreo del 1/20 de la coleccion de SFT de InternVL3.5 (aproximadamente 13B de tokens y 4,6M de instancias). El checkpoint publicado corresponde al step 7000 (epoca 0,7801). No se documentan en la informacion disponible fases de RLHF o DPO, ni la composicion detallada del dataset mas alla del submuestreo citado. La innovacion principal es el escalado paralelo con asignacion de computo expandible: se incrementa el numero de rutas de procesamiento sin duplicar los parametros del backbone.

## Capacidades

- Generacion de texto e imagen-a-texto (pipeline `image-text-to-text`) con soporte conversacional multi-turno.
- Razonamiento multimodal: la evaluacion cubre MMMU, MathVista, MathVision, LogicVista y WeMath.
- Comprension de documentos y OCR: evaluado en ChartQA, TextVQA, DocVQA y OCRBench.
- Extraccion de caracteristicas (`feature-extraction`) ademas de generacion.
- Soporte bilingue en ingles y chino.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes o modos de razonamiento extendido.
- No se documentan capacidades de audio ni de video.

## Casos de uso

- Analisis de documentos escaneados: el modelo obtiene 88,1 en DocVQA y 81,5 en OCRBench, por lo que es adecuado para extraer texto y estructura de facturas, formularios o informes en pipelines de digitalizacion.
- Lectura de graficos y tablas: con 78,0 en ChartQA puede emplearse para responder preguntas sobre visualizaciones en herramientas de business intelligence o generacion de resumenes de dashboards.
- Descripcion de imagenes en aplicaciones de accesibilidad: la rama de vision y el pipeline image-text-to-text permiten generar descripciones de contenido visual para lectores de pantalla, con la ventaja de un modelo de 2B desplegable en hardware modesto.
- Asistencia educativa en matematicas visuales: sus resultados en MathVista (53,6) lo hacen util para tutoria sobre problemas con figuras geometricas o diagramas, siempre con supervision humana dada la tasa de error en MathVision (18,4).
- Moderacion y etiquetado de contenido visual a escala: al ser un modelo pequeno con licencia Apache-2.0, puede desplegarse en flotas de GPUs consumer para clasificar y anotar lotes de imagenes.
- Prototipado de asistentes multimodales bilingues (en/zh): su soporte de ambos idiomas permite construir demos de atencion al cliente con entrada de imagenes en mercados angloparlantes y sinofonos.
- Investigacion en escalado paralelo: sirve como referencia reproducible para estudiar el equilibrio entre computo por inferencia y calidad, ya que el repositorio incluye logs de entrenamiento saneados.

## Benchmarks y rendimiento

Resultados obtenidos con VLMEvalKit bajo el protocolo de nueve benchmarks del paper:

| Benchmark | ParVL-2B |
|---|---:|
| MMMU | 46,1 |
| MathVista | 53,6 |
| MathVision | 18,4 |
| LogicVista | 31,8 |
| WeMath | 18,5 |
| ChartQA | 78,0 |
| TextVQA | 76,6 |
| DocVQA | 88,1 |
| OCRBench | 81,5 |
| General (media) | 46,1 |
| Math (media) | 30,6 |
| OCR (media) | 81,1 |
| All (media de los nueve) | 54,7 |

No se han publicado en la informacion disponible resultados comparativos directos frente a otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,8 GB solo para pesos, mas activaciones y cache KV de las dos ramas. El coste de activaciones y KV es superior al de un InternVL3.5-2B estandar por el escalado paralelo, aunque los parametros se compartan.
- GPU recomendadas: A100 o H100 para lotes grandes y despliegue en produccion; RTX 4090 (24 GB) para inferencia con margen amplio.
- Cabe en GPUs consumer: si, previsiblemente en RTX 3090/4090 y en tarjetas con 12-16 GB si se aplica cuantizacion (no se distribuyen cuantizaciones oficiales; habria que generarlas).
- Opciones de despliegue: transformers (entorno de referencia con PyTorch 2.6 y Transformers 4.55.0), con FlashAttention opcional. No se documenta soporte verificado para vLLM, llama.cpp, Ollama o TGI, y el tag `custom_code` obliga a confiar en codigo remoto o a portar la arquitectura.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---:|---|---|---|---|
| ParVL-2B | 2,37B | no disponible | Apache-2.0 | en, zh | Escalado paralelo 2:2 sobre InternVL3.5-2B; All 54,7 en protocolo de nueve benchmarks |
| InternVL3.5-2B (base) | no disponible | no disponible | Apache-2.0 (segun modelo base) | en, zh | Backbone del que deriva ParVL-2B; sin resultados comparativos publicados en la informacion disponible |
| Otros VLM de escala 2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Riesgo de alucinacion reconocido por el autor; el modelo puede generar respuestas incorrectas o inseguras.
- Hereda sesgos del modelo base InternVL3.5 y de los datos de SFT empleados.
- No validado para toma de decisiones de alto riesgo (ambito medico, legal o financiero).
- La inferencia multi-rama incrementa el computo y la memoria de activaciones y de cache KV aunque los parametros del backbone se compartan; el coste real por peticion es mayor que el de un 2B convencional.
- Cobertura linguistica limitada a ingles y chino; el rendimiento en castellano no esta documentado.
- Los resultados de benchmarks son especificos del protocolo reportado (VLMEvalKit, nueve benchmarks) y no son directamente comparables con evaluaciones de otros modelos bajo protocolos distintos.
- El tag `custom_code` implica dependencia de codigo remoto de la arquitectura; conviene auditar antes de desplegar en produccion.
- No se distribuyen cuantizaciones oficiales ni se documenta el soporte en frameworks de inferencia de alto rendimiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: se trata de una publicacion reciente y sin validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YangYangGirl/ParVL-2B
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-2B-Pretrained
- Repositorio del proyecto ParVL: https://github.com/YangYangGirl/ParVL
- Logs de entrenamiento del checkpoint: https://github.com/YangYangGirl/ParVL/tree/main/training_logs/ParVL-2B/
- VLMEvalKit: https://github.com/open-compass/VLMEvalKit
