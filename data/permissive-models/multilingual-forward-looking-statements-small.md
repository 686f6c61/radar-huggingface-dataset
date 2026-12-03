# permissive-models/multilingual-forward-looking-statements-small

## Resumen

`multilingual-forward-looking-statements-small` es un clasificador de texto multilingüe especializado en detectar y tipificar *forward-looking statements* (FLS) en comunicados de empresas y noticias financieras. El modelo lee una frase y la etiqueta en una de tres clases: `specific_fls` (habla del futuro y aporta una cifra, fecha o acción concreta), `non_specific_fls` (habla del futuro sin nada verificable) o `not_fls` (no trata del futuro). Lo desarrolla el colectivo `permissive-models`, que publica modelos con licencia Apache-2.0 para uso comercial sin restricciones.

Es un fine-tune del encoder `jhu-clsp/mmBERT-small`, con 140.642.691 parámetros totales (unos 140M). Se distribuye en formato safetensors y ONNX, y cubre ocho idiomas: inglés, alemán, francés, español, italiano, portugués, neerlandés y japonés. La relevancia práctica está en el ámbito financiero: identificar automáticamente las afirmaciones prospectivas de un comunicado es una tarea habitual en análisis de riesgos, cumplimiento normativo y extracción de señales para modelos de inversión, y hacerlo en varios idiomas con un modelo pequeño y de licencia permisiva reduce costes de despliegue.

Frente a alternativas como FinBERT-FLS, este modelo amplía la cobertura idiomática y añade una distinción entre FLS específicos y no específicos, útil para priorizar qué afirmaciones son verificables. Su tamaño contenido permite ejecutarlo en CPU o en GPU de consumo, lo que facilita integrarlo en pipelines de procesamiento masivo de documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, fine-tune de jhu-clsp/mmBERT-small) |
| Parametros totales | 140.642.691 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen safetensors y ONNX) |
| Idiomas soportados | en, de, fr, es, it, pt, nl, ja (japonés solo con datos sintéticos de entrenamiento y sin conjunto de test) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT, concretamente un fine-tune de `jhu-clsp/mmBERT-small`, adaptado a una tarea de clasificación de secuencias con tres etiquetas. La arquitectura base ModernBERT incorpora atención lineal y otras optimizaciones de eficiencia, aunque la model card no detalla configuraciones específicas de capas, dimensiones ocultas ni ventana de contexto.

El entrenamiento se realizó sobre frases de comunicados de empresas y noticias financieras en siete idiomas con texto real (inglés, alemán, francés, español, italiano, portugués y neerlandés); el japonés solo cuenta con frases sintéticas y carece de conjunto de test. Las etiquetas de entrenamiento se obtuvieron a partir de las predicciones de dos modelos open-weight en las que ambos coincidían, y la model card indica que también se usaron las etiquetas de un modelo cerrado de pago. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO (no aplicables habitualmente a clasificadores). Las definiciones de las clases difieren de las de `yiyanghkust/finbert-fls`, por lo que la model card advierte de que hay que mapear por significado y no por índice.

## Capacidades

- Clasificación de frases financieras en tres clases: `specific_fls`, `non_specific_fls` y `not_fls`.
- Detección de afirmaciones prospectivas con elementos verificables (cifras, fechas, acciones nombradas) frente a afirmaciones genéricas sobre el futuro.
- Procesamiento multilingüe en inglés, alemán, francés, español, italiano, portugués, neerlandés y japonés (este último con limitaciones por falta de datos reales y de test).
- Clasificación a nivel de frase, pensada para procesar documentos completos frase a frase.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente: es un clasificador discriminativo.
- No dispone de modo de razonamiento explícito ni de etiquetas think.
- No incluye capacidades de visión ni de audio.

## Casos de uso

- Análisis de riesgos en comunicados de resultados: procesar cada frase de un informe trimestral y marcar las que contienen FLS específicos con cifras o fechas, para que los analistas revisen primero las afirmaciones más verificables.
- Cumplimiento normativo y *disclosure*: detectar automáticamente afirmaciones prospectivas en comunicados en varios idiomas para comprobar que van acompañadas de las advertencias legales exigidas.
- Extracción de señales para modelos cuantitativos: generar una variable binaria o categórica por frase que indique presencia de FLS y su especificidad, para alimentar modelos de *sentiment* o de predicción de volatilidad.
- Monitorización de noticias financieras multilingües: clasificar en tiempo casi real titulares y párrafos de agencias en siete idiomas y filtrar los que contienen previsiones de la dirección.
- Enriquecimiento de bases de datos documentales: etiquetar corpus históricos de comunicados para construir índices de búsqueda por tipo de afirmación (prospectiva específica, prospectiva genérica, factual).
- Preprocesamiento en pipelines de *due diligence*: separar las afirmaciones sobre el futuro de las descriptivas en memorandos y prospectos, reduciendo el volumen de texto que revisa un equipo legal.
- Filtrado previo en sistemas de resumen automático: descartar o priorizar frases según su carácter prospectivo antes de pasarlas a un modelo generativo, ahorrando contexto y coste.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). El conjunto de test son documentos retenidos de la misma fuente que los datos de entrenamiento, con etiquetas en las que coinciden dos modelos open-weight.

| Idioma | Accuracy | Macro F1 |
|---|---|---|
| Global (7 idiomas) | 0,9447 | 0,9040 |
| Alemán (de) | 0,9474 | 0,8825 |
| Inglés (en) | 0,9665 | 0,9301 |
| Español (es) | 0,8863 | 0,8524 |
| Francés (fr) | 0,9442 | 0,9145 |
| Italiano (it) | 0,9385 | 0,8849 |
| Neerlandés (nl) | 0,9622 | 0,9169 |
| Portugués (pt) | 0,9059 | 0,8926 |

No se han publicado resultados de benchmarks en la información disponible para el japonés, ni comparaciones directas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB solo para pesos; en fp16 unos 0,3 GB. Con overhead de activaciones y batch, un despliegue típico requiere menos de 2 GB de VRAM.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes moderados.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir muchos documentos por segundo; para uso puntual basta una GPU integrada o CPU.
- Opciones de despliegue: `transformers` (librería nativa), ONNX Runtime (hay pesos ONNX en el repo), Text Embeddings Inference (el tag `text-embeddings-inference` aparece en el modelo) y servidores compatibles con *endpoints*.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder de 140M, se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| multilingual-forward-looking-statements-small | 140,6M | 8 (ja limitado) | no disponible | Apache-2.0 | Tres clases, FLS específico/no específico |
| permissive-models/multilingual-forward-looking-statements-base | no disponible | no disponible | no disponible | Apache-2.0 (según repo) | Versión mayor del mismo autor |
| yiyanghkust/finbert-fls | no disponible | principalmente inglés | no disponible | no disponible en la información | Tres clases con definiciones distintas; referencia en la tarea |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no es posible una comparación cuantitativa.

## Limitaciones y advertencias

- El conjunto de test procede de la misma fuente que los datos de entrenamiento, por lo que las métricas pueden estar sobreestimadas respecto a documentos de dominios o formatos distintos.
- Las etiquetas de entrenamiento se derivan de las predicciones de dos modelos open-weight (y de un modelo cerrado de pago), de modo que el clasificador hereda sus sesgos y errores sistemáticos.
- El japonés solo tiene frases sintéticas de entrenamiento y ningún conjunto de test: su rendimiento real no está validado.
- Las definiciones de las clases difieren de las de FinBERT-FLS; reutilizar etiquetas entre ambos modelos sin remapear por significado produce errores.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos y negativos en frases ambiguas o irónicas; la clasificación es a nivel de frase y pierde contexto del párrafo.
- No se especifican sesgos demográficos o sectoriales conocidos; al entrenarse con comunicados corporativos, puede tener peor comportamiento en textos informales o de otros dominios.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución sin pedir permiso ni pagar, según la model card.
- La model card menciona el uso de etiquetas de un modelo cerrado de pago en el entrenamiento; conviene revisar las condiciones de ese proveedor si se redistribuye el modelo en productos comerciales.
- No hay información sobre la longitud máxima de secuencia soportada, lo que impide garantizar el comportamiento con frases muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/permissive-models/multilingual-forward-looking-statements-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Versión mayor del mismo autor: https://huggingface.co/permissive-models/multilingual-forward-looking-statements-base
- Referencia de la tarea (FinBERT-FLS): https://huggingface.co/yiyanghkust/finbert-fls
