# PlumeChe/gemma-3n-E2B-it-GGUF

## Resumen

Gemma 3n E2B IT es un modelo multimodal de Google DeepMind disenado para ejecucion eficiente en dispositivos de bajos recursos. Forma parte de la familia Gemma 3n, construida con la misma tecnologia de investigacion que los modelos Gemini, y se distribuye con pesos abiertos en variantes preentrenada e instruction-tuned. El modelo acepta entradas de texto, imagen, video y audio, y genera salidas de texto, con un contexto maximo de 32K tokens.

La caracteristica tecnica mas destacable es el uso de activacion selectiva de parametros (MatFormer), que permite al modelo operar con un tamano efectivo de 2B parametros pese a contener 4.455.632.480 parametros totales segun los safetensors publicados. Esta ficha corresponde a la cuantizacion GGUF publicada por PlumeChe, derivada del modelo original google/gemma-3n-E2B-it y generada con el soporte de Unsloth para Gemma 3n.

El interes de esta publicacion radica en que permite ejecutar un modelo multimodal de Google en hardware consumer mediante formatos GGUF, aunque la model card advierte que en el momento de la publicacion solo se soporta texto en esta distribucion concreta. El repositorio ocupa 81,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con activacion selectiva de parametros (MatFormer); familia Gemma 3n |
| Parametros totales | 4.455.632.480 |
| Parametros activos | Tamano efectivo de 2B (E2B) segun activacion selectiva |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | GGUF (varias cuantizaciones; la model card menciona Q4_K_XL y formatos de 4 y 16 bits en la coleccion de Unsloth) |
| Idiomas soportados | Entrenado con datos de mas de 140 idiomas hablados; la model card de esta publicacion declara solo "en" |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | GGUF (repo derivado); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

Gemma 3n emplea una arquitectura transformer multimodal con una innovacion central: la activacion selectiva de parametros, comercializada por Google como MatFormer. Esta tecnica permite que el modelo, pese a contener aproximadamente 4.455 millones de parametros, opere con un tamano efectivo de 2B parametros durante la inferencia, reduciendo los requisitos de memoria y computo. El modelo procesa imagenes normalizadas a 256x256, 512x512 o 768x768 pixeles, codificadas en 256 tokens cada una, y audio codificado a 6,25 tokens por segundo en un solo canal, con un contexto total de entrada de 32K tokens.

Segun la documentacion de Google, los modelos Gemma 3n fueron entrenados con datos en mas de 140 idiomas hablados. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset, ni especifica si se aplicaron tecnicas de RLHF o DPO en la variante instruction-tuned. Esta publicacion concreta es una cuantizacion GGUF realizada por PlumeChe con el soporte de Unsloth Dynamic 2.0, que segun el autor de la cuantizacion alcanza precision y rendimiento SOTA frente a otras cuantizaciones.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat propia de Gemma 3n.
- Procesamiento multimodal de entrada: texto, imagenes (256x256, 512x512, 768x768), video y audio, aunque la model card de esta publicacion GGUF advierte que actualmente solo se soporta texto.
- Codificacion de audio a 6,25 tokens por segundo para tareas de comprension de audio en el modelo base.
- Capacidades multilingues derivadas del entrenamiento en mas de 140 idiomas, si bien la model card de esta publicacion declara solo ingles.
- Soporte de cuantizacion GGUF para despliegue en CPU y GPU de bajos recursos.
- Compatibilidad con la libreria transformers y con el ecosistema Unsloth para fine-tuning.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modos de razonamiento extendido (thinking).

## Casos de uso

- Asistente conversacional en dispositivos de borde: el tamano efectivo de 2B parametros y las cuantizaciones GGUF permiten ejecutar el modelo en portatiles y mini-PC sin GPU dedicada, gestionando conversaciones multi-turno con hasta 32K tokens de contexto.
- Procesamiento de documentos largos en local: con 32K tokens de ventana, el modelo puede resumir y responder preguntas sobre informes, contratos o articulos sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Prototipado rapido de aplicaciones multimodales: el modelo base admite imagen, video y audio, lo que permite construir demos de captioning o comprension de audio antes de escalar a modelos mayores.
- Fine-tuning con Unsloth: la model card enlaza cuadernos de Colab para ajustar Gemma 3n (4B) con reduccion de memoria del 60 por ciento, adecuado para adaptar el modelo a dominios verticales con recursos limitados.
- Generacion de texto en ingles para tareas de redaccion y clasificacion: dado que esta publicacion declara solo ingles, es apropiado para pipelines de contenido en ese idioma.
- Educacion y experimentacion: al ser un modelo abierto con licencia Gemma, sirve para cursos y laboratorios donde se necesita un modelo multimodal pequeno y reproducible en hardware asequible.
- Inferencia en CPU mediante llama.cpp u Ollama: la model card indica el comando `ollama run hf.co/unsloth/gemma-3n-E4B-it-GGUF:Q4_K_XL` como referencia de despliegue sencillo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 4.455 millones de parametros, una cuantizacion de 4 bits requeriria del orden de 2,5-3 GB de memoria, y una de 16 bits alrededor de 9 GB, aunque estas cifras son estimaciones y no aparecen en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion; por tamano, el modelo deberia caber en GPU consumer como RTX 3060, RTX 4060 o superiores en cuantizaciones de 4 bits.
- Cabe en GPU consumer: previsiblemente si en cuantizaciones de 4 bits, segun el tamano de parametros, aunque no se confirma en la documentacion.
- Opciones de despliegue: llama.cpp, Ollama (comando indicado en la model card), transformers y el ecosistema Unsloth para fine-tuning.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 3n E2B IT (esta ficha) | 4.455 M totales, 2B efectivos | 32K | Si (texto, imagen, video, audio en el base; solo texto en este GGUF) | Gemma | Hugging Face, GGUF |
| Gemma 3 4B IT | No disponible en la informacion | No disponible | Si (vision) | Gemma | Hugging Face |
| Llama 3.2 3B | No disponible en la informacion | No disponible | No | Llama | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia cuando estan documentados.

## Limitaciones y advertencias

- La model card de esta publicacion GGUF advierte que actualmente solo se soporta texto, pese a que el modelo base es multimodal; las capacidades de imagen, video y audio no estarian disponibles en esta distribucion.
- La model card declara unicamente el idioma ingles, aunque el modelo base fue entrenado con mas de 140 idiomas; el rendimiento en otros idiomas no esta garantizado en esta cuantizacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de fidelidad para esta cuantizacion.
- Sesgos conocidos: no se detallan en la informacion disponible; se recomienda consultar el Responsible Generative AI Toolkit de Google.
- La licencia Gemma impone terminos de uso especificos de Google que deben revisarse antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre la calidad de esta cuantizacion concreta.
- El autor de la cuantizacion recomienda fijar temperatura 1.0, top_k 64, top_p 0.95 y min_p 0.0 para un funcionamiento correcto.
- El repositorio ocupa 81,2 GB, lo que implica un coste de almacenamiento considerable para descargar todas las cuantizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PlumeChe/gemma-3n-E2B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-3n-E2B-it
- Pagina oficial de Gemma 3n: https://ai.google.dev/gemma/docs/gemma-3n
- Parametros de Gemma 3n: https://ai.google.dev/gemma/docs/gemma-3n#parameters
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Responsible Generative AI Toolkit: https://ai.google.dev/responsible
- Gemma en Kaggle: https://www.kaggle.com/models/google/gemma-3n
- Coleccion de Gemma 3n en Hugging Face: https://huggingface.co/collections/google/gemma-3n-685065323f5984ef315c93f4
- Gemma en Vertex Model Garden: https://console.cloud.google.com/vertex-ai/publishers/google/model-garden/gemma3n
- Guia de Unsloth para Gemma 3n: https://docs.unsloth.ai/basics/gemma-3n
- Blog de Unsloth sobre Gemma 3n: https://unsloth.ai/blog/gemma-3n
- Cuantizaciones dinamicas de Unsloth: https://docs.unsloth.ai/basics/unsloth-dynamic-v2.0-gguf
- Coleccion de Unsloth para Gemma 3n: https://huggingface.co/collections/unsloth/gemma-3n-685d3874830e49e1c93f9339
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Cuadernos de Unsloth: https://docs.unsloth.ai/get-started/unsloth-notebooks
