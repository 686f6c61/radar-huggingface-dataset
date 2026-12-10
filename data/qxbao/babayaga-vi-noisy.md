# qxbao/babayaga-vi-noisy

## Resumen

babayaga-vi-noisy es un adaptador LoRA de rango 16 (alpha 32) sobre el modelo base convaiinnovations/laya-multilingual, un modelo de decisión multilingüe orientado a clasificación de texto. Lo desarrolla el usuario qxbao y su propósito es muy concreto: hacer que el modelo base responda de forma fiable a un conjunto fijo de ocho preguntas en vietnamita real, incluyendo texto sin diacríticos, teencode, abreviaturas y jerga de redes sociales. El adaptador pesa 13,5 MB y se distribuye en formato safetensors junto con su configuración LoRA y temperaturas de calibración.

El problema que resuelve es la fragilidad del modelo base ante la escritura informal vietnamita: según la model card, el modelo base cae a 0,237 de precisión en texto sin diacríticos, mientras que este adaptador alcanza 0,800 en la misma condición. Está diseñado para el servidor de inferencia babayaga, escrito en Rust, y funciona tanto en CPU con cuantización q8_0 como en GPU con fp16.

Es relevante ahora porque aborda una tarea práctica de moderación y comprensión de contenido generado por usuarios en un idioma con escasa cobertura de herramientas robustas, y lo hace con un adaptador pequeño que se puede desplegar sobre un modelo base ya existente. La licencia es de solo investigación, lo que limita su uso comercial directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (modelo base convaiinnovations/laya-multilingual) |
| Parametros totales | no disponible (adaptador de 13,5 MB; el modelo base no se especifica en detalle) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0 (CPU) y fp16 (GPU) |
| Idiomas soportados | vietnamita (limpio, teencode, sin diacríticos) |
| Licencia | research-only (solo investigación) |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 aplicado a las 22 capas del modelo base, en los módulos attn.Wqkv, attn.Wo, mlp.Wi y mlp.Wo. Se entrena sobre convaiinnovations/laya-multilingual, un modelo de decisión multilingüe, y se acompaña de un escalado de temperatura por tipo de pregunta para el idioma vi, incluido en adapter_config.json. El resultado es un adaptador calibrado que responde a ocho preguntas fijas: intención, emoción, tema, negación, petición, si es pregunta, lenguaje ofensivo y urgencia.

Los datos de entrenamiento no se detallan en la información disponible más allá de los conjuntos citados en las etiquetas: uitnlp/vihsd, tarudesu/ViOCD, tarudesu/ViCTSD y opendatalab/WanJuan-Vietnamese. La evaluación se realizó sobre 1.001 publicaciones reales de redes sociales nunca usadas en entrenamiento, cada una en tres estilos de escritura (3.003 entradas, ocho preguntas cada una). No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de intención del autor del texto entre seis categorías (consulta, petición, queja, agradecimiento, anuncio, opinión).
- Detección de emoción o actitud (negativa, neutra, positiva).
- Clasificación temática en siete categorías (comercio, tecnología, estudio y trabajo, salud, entretenimiento, sociedad, vida cotidiana).
- Detección de negación, petición explícita y formulación de pregunta como valores booleanos.
- Detección de lenguaje ofensivo o vulgar.
- Puntuación de urgencia en una escala de 0 a 3.
- Robustez ante texto sin diacríticos, teencode, abreviaturas y jerga de redes sociales.
- Calibración de confianza por tipo de pregunta, con umbral recomendado de 0,863 para aproximadamente 95 % de precisión.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un clasificador de preguntas fijas.

## Casos de uso

- Moderación de contenido en foros y redes sociales vietnamitas: el adaptador detecta lenguaje ofensivo y urgencia sobre texto informal, lo que permite priorizar revisiones humanas en publicaciones con xuc_pham o khan_cap altos.
- Enrutamiento de atención al cliente: clasificar la intención (queja, petición, consulta) de mensajes escritos sin diacríticos o con teencode permite dirigir cada caso al equipo adecuado sin normalizar previamente el texto.
- Análisis de sentimiento de reseñas y comentarios: la pregunta cam_xuc ofrece una lectura de actitud que funciona incluso con escritura descuidada, útil para paneles de reputación de producto.
- Detección de peticiones de ayuda urgentes: la escala khan_cap permite filtrar mensajes que requieren respuesta inmediata en canales de soporte o comunidades.
- Etiquetado automático de grandes volúmenes de texto generado por usuarios: al ser un adaptador pequeño que corre en CPU con q8_0, se puede aplicar por lotes sobre corpus de redes sociales para construir datasets anotados.
- Clasificación temática para segmentación de contenidos: la pregunta chu_de permite agrupar publicaciones por tema en agregadores o sistemas de recomendación.
- Investigación lingüística sobre vietnamita informal: la calibración y los informes de evaluación permiten estudiar el comportamiento del modelo por estilo de escritura y por clase rara.

## Benchmarks y rendimiento

Precisión frente a etiquetas de referencia sobre 1.001 publicaciones reservadas, en tres estilos de escritura:

| Modelo | Limpio | Teencode | Sin diacríticos |
|---|---|---|---|
| Modelo base | 0,506 | 0,438 | 0,237 |
| Adaptador autodestilado (sin etiquetas) | 0,522 | 0,520 | 0,520 |
| Este adaptador | 0,849 | 0,832 | 0,800 |

Precisión por pregunta (misma muestra de 1.001 publicaciones; "mayoría" es la precisión de dar siempre la respuesta más común):

| Pregunta | Mayoría | Limpio | Teencode | Sin diacríticos |
|---|---|---|---|---|
| y_dinh | 0,386 | 0,698 | 0,667 | 0,572 |
| cam_xuc | 0,486 | 0,654 | 0,631 | 0,571 |
| chu_de | 0,455 | 0,742 | 0,705 | 0,633 |
| phu_dinh | 0,744 | 0,902 | 0,895 | 0,881 |
| yeu_cau | 0,843 | 0,915 | 0,898 | 0,896 |
| la_cau_hoi | 0,792 | 0,957 | 0,942 | 0,934 |
| xuc_pham | 0,971 | 0,970 | 0,969 | 0,964 |
| khan_cap | 0,952 | 0,952 | 0,951 | 0,949 |
| Todas | | 0,849 | 0,832 | 0,800 |

Clases raras con entrada teencode (calidad de ranking y recuperación en la decisión por defecto):

| Etiqueta | Positivos en evaluación | AUC | Recall | Precisión |
|---|---|---|---|---|
| xuc_pham = true | 29 | 0,86 | 0,28 | 0,44 |
| y_dinh = phan_nan | 36 | 0,89 | 0,53 | 0,37 |
| y_dinh = khen_cam_on | 39 | no disponible | 0,69 | 0,35 |
| khan_cap ≥ 1 (P ≥ 0,5) | 48 | 0,66 | 0,08 | 0,57 |

Tras la calibración, un umbral min_confidence de 0,863 responde al 63 % de las preguntas con un 95 % de precisión.

## Requisitos de hardware

- El adaptador pesa 13,5 MB; el requisito real de VRAM o RAM depende del modelo base laya-multilingual, cuyas dimensiones no se detallan en la información disponible.
- Funciona en CPU con cuantización q8_0 y en GPU con fp16, según la model card.
- No se especifican GPU concretas recomendadas (A100, H100, RTX 4090, etc.) en la información disponible.
- Despliegue previsto mediante el servidor babayaga, con los comandos babayaga serve y recarga de adaptadores vía /v1/adapters/reload.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- No se publican cifras de latencia ni de throughput; la model card menciona mediciones en CPU y GPU, pero el contenido disponible se corta antes de mostrar los resultados.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Precisión en vietnamita ruidoso |
|---|---|---|---|---|---|
| babayaga-vi-noisy | LoRA sobre laya-multilingual | vi | no disponible | research-only | 0,800 (sin diacríticos) |
| laya-multilingual (base) | Modelo de decisión multilingüe | multilingüe | no disponible | Apache-2.0 | 0,237 (sin diacríticos) |
| Adaptador autodestilado sin etiquetas | LoRA sobre laya-multilingual | vi | no disponible | no disponible | 0,520 (sin diacríticos) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia research-only: no permite uso comercial sin autorización expresa del autor.
- El adaptador solo responde correctamente a las ocho preguntas exactas definidas en questions.json; reformular una pregunta altera el comportamiento e invalida la calibración.
- Es necesario enviar "lang": "vi" para que se apliquen las temperaturas calibradas.
- El rendimiento en clases raras es bajo: xuc_pham = true tiene un recall de 0,28 con una precisión de 0,44, y khan_cap ≥ 1 apenas alcanza un recall de 0,08 en la decisión por defecto.
- La pregunta khan_cap tiene un AUC de 0,66, cercano al azar, por lo que su utilidad para priorizar urgencias es limitada.
- Riesgo de alucinación y de respuestas erróneas fuera del dominio de redes sociales vietnamitas; no hay datos de evaluación en otros dominios.
- Solo cubre vietnamita; no se ha evaluado su comportamiento en otros idiomas.
- El modelo base es un modelo de decisión con preguntas fijas, no un generador de texto libre; no debe usarse para generación abierta.
- La información disponible no detalla sesgos específicos del adaptador ni del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/qxbao/babayaga-vi-noisy
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Repositorio del servidor babayaga: https://github.com/qxbao/babayaga
- Repositorio de Laya: https://github.com/NandhaKishorM/laya
- Dataset uitnlp/vihsd: https://huggingface.co/datasets/uitnlp/vihsd
- Dataset tarudesu/ViOCD: https://huggingface.co/datasets/tarudesu/ViOCD
- Dataset tarudesu/ViCTSD: https://huggingface.co/datasets/tarudesu/ViCTSD
- Dataset opendatalab/WanJuan-Vietnamese: https://huggingface.co/datasets/opendatalab/WanJuan-Vietnamese
- Paper arxiv:2103.11528: https://arxiv.org/abs/2103.11528
- Paper arxiv:2103.10069: https://arxiv.org/abs/2103.10069
- Paper arxiv:2104.11969: https://arxiv.org/abs/2104.11969
