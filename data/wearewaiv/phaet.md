# wearewaiv/phaet

## Resumen

PHAET es un modelo de extraccion de caracteristicas de imagenes (image-feature-extraction) especializado en patologia digital, desarrollado por wearewaiv como fine-tuning del modelo base owkin/phikon-v2. Con 303.351.808 parametros, se distribuye en formato safetensors con codigo personalizado y arquitectura de encoder, lo que lo situa en la categoria de modelos vision de tamano medio orientados a representaciones de alta calidad para imagenes histopatologicas.

El modelo resuelve el problema de obtener embeddings utiles y especificos de dominio para tejidos patologicos, una tarea critica en pipelines de analisis clinico asistido por IA (deteccion de tumores, clasificacion de subtipos, recuperacion de imagenes similares). Al partir de phikon-v2, hereda un preentrenamiento en imagenes de patologia y anade un ajuste fino supervisado, lo que lo hace relevante para equipos que construyen sistemas de analisis de laminas whole-slide sin reentrenar desde cero.

Su disponibilidad es restringida (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. En el momento de redaccion cuenta con 97 descargas y 2 likes, con una licencia de tipo "other" que conviene revisar antes de cualquier uso en produccion o comercial. No se dispone de informacion publica sobre idiomas soportados ni sobre resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de vision (fine-tuning de owkin/phikon-v2), custom_code |
| Parametros totales | 303.351.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision sin contexto textual declarado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PHAET se basa en owkin/phikon-v2, un encoder de vision preentrenado para patologia digital, y ha sido sometido a un proceso de fine-tuning supervisado (tag finetuned_encoder) por parte de wearewaiv. El pipeline declarado es image-feature-extraction, lo que indica que el modelo produce representaciones vectoriales de imagenes en lugar de etiquetas directas; su uso tipico es como backbone congelado o ajustable en tareas posteriores.

El modelo requiere cargar codigo personalizado (custom_code) en transformers, lo que implica que no funciona con una configuracion estandar sin confiar en el codigo remoto del repositorio. No se especifica en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion del dataset de patologia, ni si se emplearon tecnicas como RLHF, DPO o aprendizaje contrastivo en el ajuste. Tampoco hay datos sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) al tratarse de un encoder de vision.

## Capacidades

- Extraccion de caracteristicas (embeddings) de imagenes histopatologicas para tareas de clasificacion, recuperacion y clustering.
- Clasificacion de tejidos y deteccion de patrones patologicos a traves de cabezales posteriores entrenados sobre los embeddings.
- Recuperacion de imagenes similares (image retrieval) en bases de datos de laminas.
- Aprendizaje por transferencia en tareas medicas con pocos datos etiquetados, al reutilizar representaciones ya ajustadas al dominio.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No dispone de capacidades de generacion de texto, tool calling, agentes, vision generativa ni multilingues, por ser un encoder de vision puro.

## Casos de uso

- Clasificacion de subtipos tumorales: usar los embeddings del modelo como entrada para un clasificador ligero entrenado con etiquetas histopatologicas, aprovechando que el backbone ya esta ajustado al dominio.
- Recuperacion de casos similares en un sistema de apoyo diagnostico: indexar los vectores generados por PHAET en una base vectorial y buscar casos historicamente parecidos ante una nueva lamina.
- Control de calidad de imagenes de patologia: detectar laminas atipicas o artefactos comparando sus embeddings frente a la distribucion de referencia del corpus.
- Construccion de pipelines de investigacion traslacional: generar representaciones de grandes conjuntos de imagenes para estudios de asociacion genotipo-fenotipo sin reentrenar un encoder desde cero.
- Preetiquetado para anotacion asistida: agrupar laminas por similitud para priorizar la revision manual de patologos en conjuntos masivos.
- Integracion en endpoints de inferencia: desplegar el modelo como servicio de extraccion de features en Hugging Face Endpoints para alimentar aplicaciones web de analisis.
- Base para modelos multimodal bajo supervision debil: combinar los embeddings con datos clinicos tabulares para tareas de pronostico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB solo de pesos (303 M de parametros), mas activaciones; con batch pequeno cabe comodamente en GPUs de 8 GB.
- En fp16/bf16: en torno a 0,6 GB de pesos, apto para GPUs consumer como RTX 3060, RTX 4060 o superiores; tambien en RTX 4090, A100 y H100 para lotes grandes.
- Cabe en GPU consumer de gama media (8 GB o mas) y en CPU para inferencia puntual, aunque con mayor latencia.
- Opciones de despliegue: transformers (con trust_remote_code por el uso de custom_code), Hugging Face Inference Endpoints (tag endpoints_compatible); no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wearewaiv/phaet | 303.351.808 | no disponible | no disponible | other | gated |
| owkin/phikon-v2 (modelo base) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |
| Otras alternativas de patologia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa numerica con alternativas de la misma categoria.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones; esto limita la reproducibilidad y la automatizacion de descargas.
- Licencia "other": las condiciones de uso comercial no estan detalladas en la informacion disponible y deben revisarse antes de integrar el modelo en productos.
- Requiere codigo personalizado (custom_code): la carga con transformers exige confiar en el codigo remoto del repositorio, lo que introduce un riesgo de seguridad si no se audita.
- Es un encoder de vision sin capacidades generativas: no debe esperarse generacion de texto, razonamiento simbolico ni tool calling.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos en clasificacion clinica derivados de sesgos del dataset de fine-tuning.
- No hay informacion publica sobre sesgos, cobertura de subpoblaciones, dominios de tejido cubiertos ni validacion externa; el uso en contexto clinico requiere evaluacion adicional.
- No se especifican tipos de cuantizacion ni formatos adicionales a safetensors, lo que puede complicar el despliegue en entornos con restricciones de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/wearewaiv/phaet
- Modelo base: https://huggingface.co/owkin/phikon-v2
- Paper referenciado (arxiv:2607.22861): https://arxiv.org/abs/2607.22861
