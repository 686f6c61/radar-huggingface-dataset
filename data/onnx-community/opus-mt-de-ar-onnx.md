# onnx-community/opus-mt-de-ar-ONNX

## Resumen

opus-mt-de-ar-ONNX es la conversión a formato ONNX del modelo de traducción automática Helsinki-NLP/opus-mt-de-ar, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo traduce texto del alemán al árabe y forma parte de la familia Marian, una arquitectura transformer encoder-decoder específicamente diseñada para traducción automática neuronal. Esta versión ONNX la publica la comunidad onnx-community para su uso con Transformers.js, lo que permite ejecutar la traducción directamente en el navegador o en entornos JavaScript sin necesidad de un backend Python.

El modelo resuelve el problema de la traducción automática alemán-árabe en contextos donde el despliegue ligero es prioritario: aplicaciones web, extensiones de navegador o servicios edge. Al estar basado en Marian y no en un modelo generativo de gran escala, su huella computacional es reducida en comparación con LLM multilingües, a costa de una capacidad limitada a la tarea de traducción y a un par de idiomas concreto.

Es relevante ahora porque el ecosistema Transformers.js y ONNX Runtime Web permiten ofrecer traducción neuronal en el cliente sin enviar datos a servidores externos, lo que resulta atractivo por privacidad y latencia. El modelo base se entrenó en 2020 y los pesos originales están disponibles públicamente bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, variante transformer-align) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de traducción por frases; sin ventana declarada) |
| Tipos de cuantizacion | no disponible (repo ONNX; se desconoce si incluye variantes cuantizadas) |
| Idiomas soportados | alemán (de) como origen; árabe (ar) como destino, con variantes dialectales afb, apc, ara, arq, arz y transliteraciones Latn |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 4,4 GB); pesos originales en formato Marian descargables en zip |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder con atención multi-cabeza estándar, desarrollado por el equipo de Helsinki-NLP para el desafío Tatoeba. La variante concreta es transformer-align, que incorpora alineamiento durante el entrenamiento para mejorar la calidad de traducción en pares con datos limitados. El preprocesamiento combina normalización de texto con tokenización SentencePiece con vocabularios de 32 000 tokens para origen y destino (spm32k, spm32k).

El entrenamiento se realizó sobre datos del corpus OPUS, con fecha de entrenamiento del 3 de julio de 2020. El modelo requiere un token inicial de idioma destino con la forma `>>id<<` para indicar la variante árabe deseada, ya que el lado destino es multilingüe dentro del árabe (incluye variantes dialectales y transliteraciones). No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO, que no son habituales en esta familia de modelos de traducción. La conversión a ONNX se realizó de forma automática mediante un Space de Hugging Face.

## Capacidades

- Traducción automática de texto del alemán al árabe estándar y a variantes dialectales (afb, apc, arq, arz) mediante el token de idioma destino.
- Traducción de frases individuales o párrafos cortos, orientada a un uso por segmentos más que a documentos largos.
- Ejecución en navegador y en Node.js mediante Transformers.js con el pipeline de traducción.
- Inferencia en cliente con ONNX Runtime, sin dependencia de servidores Python.
- Soporte de transliteración al árabe en alfabeto latino (ara_Latn, arq_Latn, apc_Latn) según los constituyentes declarados.
- No dispone de tool calling, function calling, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada estrictamente al par alemán-árabe; no es un modelo generalista.

## Casos de uso

- Traducción en el navegador: integrar el pipeline de Transformers.js en una aplicación web para traducir contenido alemán a árabe sin enviar texto a un servidor, gracias a la ejecución ONNX en cliente.
- Extensiones de navegador: ofrecer traducción bajo demanda de páginas o fragmentos en alemán para usuarios arabófonos, con privacidad total al procesarse localmente.
- Atención al cliente en comercio electrónico: traducir mensajes de clientes germanoparlantes a árabe para agentes que trabajan en árabe, en un flujo por turnos donde la latencia de un modelo Marian pequeño es baja.
- Localización de contenidos breves: traducir descripciones de producto, titulares o notificaciones del alemán al árabe en pipelines de publicación automatizados.
- Procesamiento por lotes en entornos edge: desplegar el modelo ONNX en dispositivos con recursos limitados para traducir grandes volúmenes de frases cortas sin GPU dedicada.
- Preprocesamiento en sistemas de análisis: convertir texto alemán a árabe antes de aplicar herramientas de análisis de sentimiento o extracción de entidades en árabe.
- Aplicaciones educativas: asistir en el aprendizaje de vocabulario y frases entre alemán y árabe con traducción instantánea en el dispositivo.

## Benchmarks y rendimiento

| Testset | BLEU | chr-F |
|---|---|---|
| Tatoeba-test.deu.ara | 19,7 | 0,486 |

Estos son los únicos resultados publicados en la información disponible, correspondientes al conjunto de prueba Tatoeba (longitud de referencia de 6324 tokens, penalización por brevedad de 0,993). No se han publicado resultados comparativos adicionales en la información disponible.

## Requisitos de hardware

- El repositorio ONNX ocupa 4,4 GB, lo que sugiere que incluye varias precisiones o variantes; el tamaño efectivo de inferencia depende del archivo ONNX concreto que se cargue.
- Al tratarse de un modelo Marian de tamaño moderado, la inferencia en CPU es viable para frases cortas; una GPU no es imprescindible.
- Cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores si se carga la variante FP32 completa; con cuantización a int8 el consumo de memoria se reduce notablemente.
- Despliegue principal mediante Transformers.js y ONNX Runtime (Web o Node). También puede ejecutarse con ONNX Runtime nativo en Python, C++ o C#.
- No se dispone de datos de latencia ni throughput medidos en la información proporcionada.
- Para uso en navegador, conviene cargar la variante cuantizada para reducir el tiempo de descarga inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU Tatoeba deu-ara | Licencia | Formato |
|---|---|---|---|---|---|
| opus-mt-de-ar-ONNX | no disponible | no disponible | 19,7 | Apache 2.0 | ONNX |
| Helsinki-NLP/opus-mt-de-ar (original) | no disponible | no disponible | 19,7 | Apache 2.0 | PyTorch/safetensors |
| Modelos NLLB de Meta | no disponible en esta ficha | no disponible | no disponible | CC-BY-NC (variantes) | PyTorch |
| Modelos M2M-100 de Meta | no disponible en esta ficha | no disponible | no disponible | MIT (según variante) | PyTorch |

La comparación directa con NLLB o M2M-100 no puede cuantificarse con los datos disponibles; se citan como alternativas multilingües de mayor cobertura pero mayor coste computacional. El modelo original en PyTorch es funcionalmente idéntico a esta versión ONNX; la diferencia es el formato de despliegue.

## Limitaciones y advertencias

- Modelo entrenado en 2020: puede no reflejar vocabulario, nombres propios o expresiones recientes.
- Calidad limitada en textos largos o complejos; el BLEU de 19,7 en Tatoeba indica un rendimiento moderado incluso en frases de prueba.
- Requiere el token de idioma destino `>>id<<` para seleccionar la variante árabe; un uso incorrecto puede degradar la salida.
- Riesgo de alucinación y de traduccionesLiteralmente incorrectas en terminología técnica, jurídica o médica; no apto para traducción jurada sin revisión humana.
- Sesgos potenciales heredados de los corpus OPUS, con posible infrarrepresentación de ciertos registros o dialectos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los corpus de entrenamiento originales del proyecto OPUS.
- No es un modelo conversacional ni de razonamiento; no admite instrucciones ni tool calling.
- El repo ONNX no documenta qué variantes de cuantización incluye; hay que inspeccionar los archivos antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onnx-community/opus-mt-de-ar-ONNX
- Modelo base original: https://huggingface.co/Helsinki-NLP/opus-mt-de-ar
- Documentación del pipeline de traducción de Transformers.js: https://huggingface.co/docs/transformers.js/api/pipelines#module_pipelines.TranslationPipeline
- Space de conversión a ONNX: https://huggingface.co/spaces/onnx-community/convert-to-onnx
- README del par deu-ara en Tatoeba-Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/deu-ara/README.md
- Pesos originales: https://object.pouta.csc.fi/Tatoeba-MT-models/deu-ara/opus-2020-07-03.zip
- Traducciones de test: https://object.pouta.csc.fi/Tatoeba-MT-models/deu-ara/opus-2020-07-03.test.txt
- Puntuaciones de test: https://object.pouta.csc.fi/Tatoeba-MT-models/deu-ara/opus-2020-07-03.eval.txt
