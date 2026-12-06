# the-dev-kumar/d1-2B-pretrain-filter-int8

## Resumen

d1-2B-pretrain-filter-int8 es un checkpoint cuantizado en INT8 del modelo the-dev-kumar/d1-2B-pretrain-filter, un clasificador de calidad de documentos de preentrenamiento que asigna a cada texto una de tres etiquetas: KEEP (conservar), FIX (reparar) o DROP (descartar). El modelo deriva de LiquidAI/d1-2B mediante un ajuste fino realizado por el autor the-dev-kumar, y esta version INT8 reduce el peso del repositorio de 3,84 GB (fp16) a 1,99 GB, manteniendo una equivalencia practicamente total con la cuantizacion realizada en tiempo de carga.

La relevancia de este checkpoint es operativa: los pipelines de filtrado de datos de preentrenamiento procesan volumenes masivos de documentos, por lo que el coste de inferencia y el tiempo de carga del modelo son factores criticos. Al ofrecer pesos INT8 listos para usar junto con un motor de inferencia propio (d1-engine), el autor busca acelerar el despliegue en GPUs con tensor cores INT8 (Turing o superior) sin necesidad de ejecutar la cuantizacion en cada arranque.

El modelo conserva la torre de vision del modelo original pero no la incluye en este checkpoint: esta version solo procesa texto. La arquitectura subyacente corresponde a la familia LFM de LiquidAI, aunque la informacion disponible no detalla el numero exacto de parametros totales ni la longitud de contexto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lfm3_vl) en el modelo base; este checkpoint contiene solo la ruta de texto |
| Parametros totales | no disponible (el nombre indica 2B, sin confirmacion en la informacion) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (se mencionan ventanas de 3.700 tokens empaquetadas en lotes de 4.096 tokens en las pruebas de velocidad) |
| Tipos de cuantizacion | INT8 W8A8 (pesos por canal de salida con escalas fp32; activaciones cuantizadas por token en tiempo de ejecucion); embeddings, normas y convoluciones en fp16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | checkpoint propio para d1-engine (no es un checkpoint de Transformers); tamano del repositorio 2,0 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia lfm3_vl de LiquidAI, ajustado por the-dev-kumar para la tarea de filtrado de calidad de documentos de preentrenamiento. La tarea consiste en clasificar cada documento con una de tres etiquetas (KEEP, FIX, DROP) mediante una regla de decision definida en la model card del modelo original. La informacion disponible no especifica el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica de este checkpoint es la cuantizacion: cada capa lineal almacena pesos INT8 por canal de salida con escalas fp32, mientras que las activaciones se cuantizan por token en tiempo de ejecucion (esquema W8A8). Segun el autor, el resultado es identico a aplicar `int8=True` sobre el modelo fp16 en d1-engine: en una prueba con 237 documentos no hubo diferencias de etiqueta y la brecha de probabilidad fue cero. La torre de vision y el proyector del modelo base no se incluyen, de modo que el checkpoint solo clasifica texto.

## Capacidades

- Clasificacion de texto en tres clases (KEEP, FIX, DROP) para documentos de preentrenamiento.
- Evaluacion de calidad de datos a escala de corpus, con procesamiento por lotes de documentos.
- Inferencia con pesos INT8 sobre GPUs NVIDIA con tensor cores INT8 (Turing/sm75 o superior).
- Deteccion automatica de cuantizacion INT8 al cargar el checkpoint en d1-engine.
- Despliegue multi-GPU dentro de d1-engine (parametro `devices`: "all", un numero o una lista de indices).
- No soporta vision: la torre visual y el proyector estan excluidos de este checkpoint.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues en la informacion disponible.

## Casos de uso

- Filtrado de corpus de preentrenamiento a gran escala: el modelo clasifica cada documento como KEEP, FIX o DROP, lo que permite descartar automaticamente contenido de baja calidad antes de entrenar un LLM. Su throughput de unos 11 documentos/s en una T4 lo hace viable para lotes grandes en hardware modesto.
- Limpieza de datasets web rastreados: en pipelines de curación de datos, el clasificador puede separar paginas con boilerplate o texto corrupto (DROP) de documentos que requieren reparacion (FIX), reduciendo el ruido del corpus final.
- Preprocesamiento en entornos con GPU de gama baja: al ocupar 1,99 GB y ejecutarse en una Tesla T4, el checkpoint cabe en GPUs de consumo y de centros de datos con poca memoria, lo que abarata el filtrado en equipos de investigacion con recursos limitados.
- Clasificacion por lotes en notebooks de Kaggle: el autor documenta pruebas en configuracion 2xT4 de Kaggle con 22 documentos/s, un escenario realista para experimentos academicos sin infraestructura dedicada.
- Control de calidad en pipelines de datos multilingues (si el modelo base lo soporta): el filtro puede integrarse como etapa previa al tokenizador para eliminar documentos degenerados antes de la tokenizacion, aunque la cobertura de idiomas no esta documentada.
- Evaluacion comparativa de estrategias de cuantizacion: al ser identico a la cuantizacion en carga, sirve como referencia para medir el coste de precision de INT8 frente a fp16 en tareas de clasificacion, segun las mediciones publicadas en el README de d1-engine.
- Servicio de clasificacion de documentos en produccion: con d1-engine y deteccion automatica de INT8, se puede desplegar como microservicio de filtrado que procesa ventanas de 3.700 tokens empaquetadas en lotes de 4.096 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta mediciones de velocidad y equivalencia de cuantizacion:

| Metrica | Valor |
|---|---|
| Throughput en 1x Tesla T4 | ~11 documentos/s |
| Throughput en 2x Tesla T4 (Kaggle) | ~22 documentos/s |
| Equivalencia INT8 vs fp16 | 237 documentos, 0 diferencias de etiqueta, brecha de probabilidad 0 |
| Tamano del checkpoint | 1,99 GB (INT8) frente a 3,84 GB (fp16) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa 1,99 GB, por lo que se necesita al menos esa cantidad mas el overhead de activaciones y el runtime de d1-engine.
- GPU recomendadas: NVIDIA con tensor cores INT8 (Turing/sm75 o superior); el autor valida Tesla T4 y configuraciones 2xT4.
- Cabe en GPU de consumo: si, en tarjetas Turing o posteriores con memoria suficiente (el modelo base se denomina 2B, lo que sugiere un requisito moderado, aunque no se confirma).
- Opciones de despliegue: exclusivamente d1-engine (no es un checkpoint de Transformers); requiere instalar el paquete desde el repositorio GitLab y, en T4, Triton 3.2.x.
- Latencia y throughput: ~11 documentos/s en una T4 y ~22 documentos/s en dos T4, con ventanas de 3.700 tokens empaquetadas en lotes de 4.096 tokens.
- Se requiere una GPU NVIDIA; no se documenta soporte para CPU ni para otras aceleradoras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros clasificadores de calidad de datos de preentrenamiento ni resultados comparativos que permitan una tabla fiable.

## Limitaciones y advertencias

- Solo clasifica texto: la torre de vision y el proyector del modelo base no estan incluidos, por lo que no puede procesar imagenes.
- No es un checkpoint de Transformers: solo carga en d1-engine, lo que limita la portabilidad a otros frameworks (vLLM, TGI, llama.cpp, Ollama).
- Requiere GPU NVIDIA con tensor cores INT8 (Turing/sm75 o superior); no hay soporte documentado para CPU.
- Precision: el propio autor advierte de que INT8 pierde algo de precision frente a fp16; las mediciones concretas estan en la seccion INT8 del README de d1-engine, no en esta ficha.
- Idiomas soportados no documentados: el rendimiento en idiomas distintos del ingles es desconocido.
- Licencia LFM Open License v1.0: es una licencia "other" con posibles restricciones para uso comercial; deben revisarse los archivos LICENSE y NOTICE antes de un despliegue en produccion.
- Riesgo de clasificacion erronea: al ser un clasificador de tres clases, los falsos KEEP o falsos DROP afectan directamente a la calidad del corpus filtrado; conviene validar con una muestra etiquetada manualmente.
- Modelo con 0 descargas y 0 likes en Hugging Face en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.
- La fecha de creacion del repositorio (2026-12-06) no permite contrastar su madurez con el ecosistema actual.

## Enlaces

- Hugging Face: https://huggingface.co/the-dev-kumar/d1-2B-pretrain-filter-int8
- Modelo base: https://huggingface.co/the-dev-kumar/d1-2B-pretrain-filter
- Motor de inferencia d1-engine: https://gitlab.com/theorionic/d1-engine
- Licencia LFM Open License v1.0: https://huggingface.co/the-dev-kumar/d1-2B-pretrain-filter-int8/blob/main/LICENSE
