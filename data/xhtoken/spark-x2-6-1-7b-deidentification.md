# XHToken/Spark-X2.6-1.7B-deidentification

## Resumen

Spark X2.6 1.7B deidentification es un adaptador LoRA con cabecera de deteccion de spans para desidentificacion de texto en chino. Lo publica XHToken sobre el modelo base Spark X2.6 1.7B (disponible en versiones Transformers y GGUF) y esta especializado en reconocer entidades sensibles (datos personales, identificadores financieros, referencias legales) y devolver sus posiciones exactas en caracteres dentro del documento original.

La propuesta tecnica se aparta del enfoque generativo habitual: en lugar de pedir al modelo que emita JSON autoregresivo, congela el backbone, entrena adaptadores LoRA con inicializacion EVA y anade una cabecera BiGRU + EfficientGlobalPointer que puntua directamente las posiciones de inicio y fin de diez tipos de entidad. El autor reporta una mejora sustancial en documentos largos, donde la generacion JSON cae al 55,19 % de F1 de entidad frente al 83,77 % de la cabecera de spans.

Es relevante porque ataca un cuello de botella real en el cumplimiento normativo (anonimizacion de contratos, informes financieros y documentos de licitacion) con inferencia en dispositivo: el autor declara 3,12 s de latencia media por documento en un portatil Windows con graficos Intel Iris Xe usando GGUF en BF16 y Vulkan. La licencia Apache 2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer congelado (Spark X2.6 1.7B) + adaptadores LoRA + cabecera de spans BiGRU + EfficientGlobalPointer |
| Parametros totales | No disponible (el identificador indica 1.7B para el modelo base; el recuento de parametros del adaptador no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de inferencia de hasta 2.000 code points por fragmento, con solapamiento de 200 code points entre ventanas |
| Tipos de cuantizacion | BF16 (GGUF nativo en BF16); el repositorio incluye LoRA en safetensors y en GGUF f32 |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA y cabecera de entidades), GGUF (adaptador convertido para inferencia nativa) |

## Arquitectura y entrenamiento

El entrenamiento sigue una estrategia de ajuste eficiente por etapas con el backbone Spark congelado en todo momento. Primero, Explained Variance Adaptation (EVA) inicializa los adaptadores LoRA a partir de las distribuciones de activacion que producen los datos de entrenamiento en cada capa. Despues, un ajuste supervisado generativo ensena reconocimiento contextual de entidades sensibles y prediccion de tipo. A continuacion se introduce la cabecera de spans de caracteres (BiGRU + EfficientGlobalPointer) y se optimizan conjuntamente LoRA y cabecera con las anotaciones de tipo de entidad y los offsets de inicio y fin. El entrenamiento continuado conserva los pesos emparejados, mezcla documentos largos de dominio con muestras de replay de fases anteriores y actualiza los parametros con la perdida de localizacion de spans.

En inferencia, los offsets del tokenizador alinean los estados ocultos de la ultima capa (2.048 dimensiones por token) con los code points Unicode del texto original. Se anaden cuatro caracteristicas de posicion relativa al token, lo que produce una representacion de 2.052 dimensiones por caracter. La cabecera proyecta a 256 dimensiones, codifica el contexto de caracteres con una GRU bidireccional y aplica EfficientGlobalPointer con codificacion posicional rotatoria para puntuar inicios y fines de diez tipos de entidad. El umbral de decodificacion es 0,0 y una entidad predicha puede abarcar hasta 315 code points. El troceador de documentos largos prioriza saltos de linea o puntuacion de fin de frase cerca del final de la ventana, y las predicciones se remapean al documento completo eliminando duplicados exactos por tipo y offsets.

## Capacidades

- Reconocimiento de entidades nombradas (NER) en chino con diez tipos de entidad y salida de spans en code points sobre el documento original.
- Desidentificacion de texto: localizacion de entidades sensibles para su posterior redaccion o seudonimizacion.
- Localizacion precisa de limites de entidad (exact-span F1), con soporte de entidades de hasta 315 code points.
- Procesamiento de documentos largos mediante ventanas de 2.000 code points con solapamiento de 200 y remapeo de predicciones.
- Especializacion declarada en dominios legal, financiero y contable, incluyendo contratos, tablas de finanzas publicas, informes corporativos y pliegos de licitacion.
- Inferencia nativa en dispositivo con GGUF y Vulkan, sin dependencia de GPU de datacenter.
- No se documentan capacidades de generacion de texto libre, tool calling, agentes, vision ni audio: el pipeline declarado es token-classification.

## Casos de uso

- Anonimizacion de contratos legales: el modelo detecta partes, identificadores y referencias sensibles y devuelve offsets exactos, de modo que un pipeline posterior puede sustituir cada span por un marcador sin reescribir el resto del texto. Su F1 de entidad del 89,92 % en el conjunto mixto legal lo hace util como primera pasada con revision humana.
- Redaccion de informes financieros y contables: con F1 de entidad del 96,17 % en finanzas y 94,30 % en contabilidad, puede alimentar un gateway de privacidad que enmascare cuentas, importes identificativos y nombres de entidades antes de enviar documentos a servicios externos.
- Tramitacion de pliegos de licitacion: los documentos de concurso publico contienen datos de licitadores y referencias administrativas; el modelo los localiza por spans y permite generar versiones publicas redactadas.
- Cumplimiento de proteccion de datos en texto largo: en documentos de mas de 2.000 code points la cabecera de spans mantiene 83,77 % de F1 de entidad frente al 55,19 % de la generacion JSON, lo que la hace adecuada para expedientes y contratos extensos donde el enfoque generativo degrada.
- Procesamiento en dispositivo de documentos confidenciales: con 3,12 s de latencia media por documento en un portatil con Intel Iris Xe y GGUF BF16 sobre Vulkan (1,347 s en P50 y 7,662 s en P95), es viable desidentificar en local sin enviar el texto a la nube.
- Sustitucion de herramientas open source de redaccion: el autor reporta F1 de 95,26 % (precision 97,22 %, recall 93,38 %) en el benchmark directo de 9.000 documentos, por encima de Argus-Redact (69,14 %), Presidio (56,40 %) y pii-guard (36,07 %).
- Enriquecimiento de pipelines de token classification: al exponer spans y tipos de entidad, puede integrarse como paso previo a indexacion, busqueda o auditoria de documentos en un sistema documental.

## Benchmarks y rendimiento

Los datos proceden del benchmark del autor sobre 9.000 textos en chino y de conjuntos independientes por dominio. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Benchmark directo de 9.000 documentos | Precision de entidad | 97,22 % |
| Benchmark directo de 9.000 documentos | Recall de entidad | 93,38 % |
| Benchmark directo de 9.000 documentos | F1 de entidad | 95,26 % |
| Benchmark directo de 9.000 documentos | F1 exact-span | 92,76 % |
| Conjunto mixto independiente, legal | F1 de entidad | 89,92 % |
| Conjunto mixto independiente, finanzas | F1 de entidad | 96,17 % |
| Conjunto mixto independiente, contabilidad y reporting | F1 de entidad | 94,30 % |
| Contabilidad y reporting | F1 exact-span | 94,74 % |
| Consumo y viajes | F1 de entidad | 91,15 % |
| IT y seguridad de datos | F1 de entidad | 88,97 % |
| Documentos de hasta 1.000 code points | F1 de entidad | 98,31 % |
| Documentos de 1.001 a 2.000 code points | F1 de entidad | 94,76 % |
| Documentos de mas de 2.000 code points | F1 de entidad (cabecera de spans) | 83,77 % |
| Documentos de mas de 2.000 code points | F1 de entidad (generacion JSON con el mismo LoRA) | 55,19 % |
| Documentos de mas de 2.000 code points | F1 exact-span | 83,35 % |

Comparativa con herramientas open source de desidentificacion en el benchmark directo de 9.000 documentos, segun el autor:

| Herramienta | Resultado reportado |
|---|---|
| Spark X2.6 1.7B deidentification | 95,26 % F1 de entidad |
| Argus-Redact | 69,14 % |
| Presidio | 56,40 % |
| pii-guard | 36,07 % |

El autor indica que el modelo obtuvo el mayor F1 de entidad entre los seis sistemas evaluados (Spark, GPT 6.1 Terra, Gemini 3.8 Flash, DeepSeek V4.1 Flash 1017, DeepSeek V4 Flash 0731 y GPT 6 Luna) en finanzas, consumo y viajes, IT y seguridad de datos, y el mayor F1 exact-span en contabilidad y reporting y en documentos largos. No se publican en la informacion disponible las cifras individuales de esos cinco sistemas comparados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El identificador del modelo base indica 1,7B parametros, pero el recuento no esta verificado y el repositorio solo contiene el adaptador LoRA y la cabecera (tamano de repo de 0,1 GB). Los pesos base deben descargarse por separado.
- GPU recomendadas: no disponibles de forma explicita. El autor valida inferencia nativa en un portatil Windows con graficos integrados Intel Iris Xe mediante GGUF en BF16 y Vulkan.
- Cabe en GPU de consumo: si, segun la validacion del autor en Intel Iris Xe; no se detallan pruebas en GPUs dedicadas concretas como RTX 4090, A100 o H100.
- Opciones de despliegue: Spark Ace Harness (ruta PyTorch con los pesos Transformers del modelo base y ruta nativa con los pesos GGUF); el adaptador se distribuye tambien en GGUF f32 con manifiesto de sumas de comprobacion para inferencia nativa en dispositivo.
- Latencia y throughput estimados: en el portatil con Intel Iris Xe, tras carga y calentamiento, 3,12 s de latencia media por documento, 1,347 s en P50 y 7,662 s en P95 para 5.000 documentos. No se reporta throughput agregado ni latencias en GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark X2.6 1.7B deidentification | 1,7B en el base (no verificado); adaptador LoRA + cabecera | Ventana de 2.000 code points, solapamiento de 200 | 95,26 % F1 de entidad en benchmark directo de 9.000 documentos | Apache 2.0 | Hugging Face (adaptador) y ModelScope (base GGUF) |
| Argus-Redact | No disponible | No disponible | 69,14 % en el mismo benchmark segun el autor | No disponible | No disponible |
| Presidio | No disponible (herramienta basada en reglas y modelos ligeros) | No disponible | 56,40 % en el mismo benchmark segun el autor | No disponible | No disponible |
| pii-guard | No disponible | No disponible | 36,07 % en el mismo benchmark segun el autor | No disponible | No disponible |

No se dispone de datos publicados de parametros, contexto ni licencia de las tres herramientas comparadas en la informacion proporcionada. La comparativa con modelos generativos de proposito general (GPT 6.1 Terra, Gemini 3.8 Flash, DeepSeek V4.1 Flash 1017, DeepSeek V4 Flash 0731, GPT 6 Luna) se limita a la afirmacion del autor de que Spark obtuvo el mayor F1 en varias categorias, sin cifras individuales disponibles.

## Limitaciones y advertencias

- Cobertura linguistica limitada al chino: el modelo no esta entrenado ni evaluado para otros idiomas, por lo que no debe usarse en textos multilingues sin validacion previa.
- Riesgo de falso negativo en entidades sensibles: con un recall reportado del 93,38 %, aproximadamente 1 de cada 15 entidades puede no detectarse; en flujos de cumplimiento normativo conviene combinarlo con revision humana o reglas adicionales.
- Dependencia de dos artefactos: el adaptador LoRA y la cabecera de spans deben cargarse junto con los pesos base descargados por separado; un empaquetado incorrecto o una version distinta del base invalida las predicciones.
- Ventana de 2.000 code points: los documentos mas largos se trocean con solapamiento de 200 code points, de modo que entidades que crucen los limites de ventana pueden perderse o duplicarse; el propio autor reporta una caida de F1 de entidad del 98,31 % (hasta 1.000 code points) al 83,77 % (mas de 2.000 code points).
- Umbral de decodificacion fijado en 0,0 y longitud maxima de entidad de 315 code points: entidades mas largas que ese limite no se representan correctamente y el umbral fijo puede no ser optimo para dominios con distinta prevalencia de entidades.
- Datos de benchmarks autoinformados por el autor: las cifras de F1 y las comparativas con herramientas de terceros no han sido verificadas de forma independiente en la informacion disponible.
- Recuento de parametros sin verificar: el identificador sugiere 1,7B, pero no debe inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones de los pesos base y del runtime Spark Ace Harness, que se distribuyen por separado.
- El repositorio no incluye los pesos base: la disponibilidad del GGUF base se referencia en ModelScope, no en Hugging Face, lo que anade una dependencia externa al despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/XHToken/Spark-X2.6-1.7B-deidentification
- Modelo base Transformers: https://huggingface.co/XHToken/Spark-X2.6-1.7B
- Modelo base GGUF en ModelScope: https://www.modelscope.cn/models/XHToken/Spark-X2.6-1.7B-GGUF
- Modelo base GGUF en Hugging Face: https://huggingface.co/XHToken/Spark-X2.6-1.7B-GGUF
- Runtime Spark Ace Harness: https://github.com/XHToken/spark-ace-harness
- Documentacion de desidentificacion de texto: https://github.com/XHToken/spark-ace-harness/blob/HEAD/packages/privacy-gateway/README.md
