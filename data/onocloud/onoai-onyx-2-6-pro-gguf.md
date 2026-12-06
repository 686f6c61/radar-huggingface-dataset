# onocloud/onoai-onyx-2.6-pro-GGUF

## Resumen

Onoai Onyx 2.6 Pro es un modelo multimodal de tipo image-text-to-text desarrollado por Onocloud, distribuido en formato GGUF y publicado bajo la licencia propietaria onocloud-sovereign-license. Con 7.615.616.512 parámetros totales (aproximadamente 7,6 mil millones), se posiciona en el segmento de modelos compactos con capacidades de visión, lo que permite desplegarlo en hardware de gama media sin renunciar al procesamiento de imágenes junto con texto.

El modelo se presenta bajo la etiqueta "sovereign-ai", lo que sugiere un enfoque orientado a despliegues con control de datos y soberanía tecnológica, probablemente dirigido a entornos empresariales o institucionales que requieren ejecución local. Soporta los idiomas árabe e inglés, una combinación poco habitual que lo hace relevante para mercados de Oriente Medio y aplicaciones bilingües específicas.

La relevancia actual del modelo radica en su formato GGUF, que facilita la inferencia en CPU y GPU de consumo mediante llama.cpp y herramientas compatibles, así como su pipeline image-text-to-text para tareas de descripción de imágenes, VQA y conversación multimodal. El acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text) |
| Parametros totales | 7.615.616.512 (~7,6 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio distribuye pesos cuantizados en formato GGUF; niveles concretos no disponibles) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | onocloud-sovereign-license (licencia propietaria, acceso restringido) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Por el pipeline declarado (image-text-to-text) y el tamano de parametros, se trata de un modelo multimodal que combina un codificador de vision con un modelo de lenguaje, pero no se especifica si emplea un transformer denso, una arquitectura híbrida o un esquema MoE, ni el numero de capas, dimensiones ocultas o mecanismo de atencion.

Tampoco se han publicado datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). Toda esta informacion debe considerarse no disponible a partir de los datos accesibles.

## Capacidades

- Generacion de texto conversacional en ingles y arabe.
- Procesamiento de imagenes junto con texto (image-text-to-text): descripcion de imagenes, respuesta a preguntas sobre imagenes (VQA) y conversacion multimodal.
- Soporte de conversaciones multi-turno (etiqueta conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que sugiere integracion con infraestructuras de inferencia tipo API.
- Capacidades de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking explicito: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Descripcion automatica de imagenes en ingles y arabe: el modelo puede generar descripciones textuales de imagenes para accesibilidad, catalogacion o generacion de metadatos, aprovechando su pipeline image-text-to-text.
- Atencion al cliente bilingue (ar/en): permite gestionar conversaciones multi-turno con clientes que alternan entre arabe e ingles, con soporte para adjuntar imagenes (capturas, productos, documentos) y obtener respuestas contextualizadas.
- Analisis de documentos escaneados: extraccion y explicacion de contenido visual en facturas, formularios o capturas, combinando vision y generacion de texto en un solo modelo.
- Asistentes virtuales para mercados de Oriente Medio: despliegue local en infraestructura propia gracias al formato GGUF y a la licencia de soberania de datos, evitando enviar informacion sensible a servicios en la nube.
- Moderacion de contenido multimodal: clasificacion y descripcion de imagenes subidas por usuarios junto con texto para detectar contenido inapropiado o generar informes.
- Prototipado rapido en entornos con GPU de consumo: al distribuirse en GGUF y tener ~7,6 mil millones de parametros, permite experimentar con llama.cpp u Ollama en estaciones de trabajo sin necesidad de clusters dedicados.
- Educacion y tutoria bilingue: responder preguntas sobre diagramas, graficos o imagenes de libros de texto en arabe o ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de ~7,6 mil millones de parametros en GGUF, una cuantizacion de 4 bits requeriria aproximadamente 5-6 GB de VRAM, y una de 8 bits en torno a 8-9 GB, aunque estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponibles. Por tamano, cabria esperar funcionamiento en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) con cuantizaciones adecuadas, ademas de A100/H100 para despliegues de mayor throughput.
- Compatibilidad con GPU de consumo: probable segun el tamano, pero no confirmada por el autor.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; la etiqueta endpoints_compatible sugiere integracion con plataformas de inferencia tipo API.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Onoai Onyx 2.6 Pro | ~7,6 mil millones | no disponible | Si (image-text-to-text) | onocloud-sovereign-license (propietaria) | Gated en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente sobre modelos comparables de la misma categoria y tamano con capacidades multimodales y soporte de arabe para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al no publicarse informacion sobre el dataset de entrenamiento, no es posible evaluar sesgos linguisticos, culturales o de representacion visual.
- Riesgo de alucinacion: inherente a los modelos generativos; sin benchmarks publicados no se puede cuantificar su fiabilidad en tareas de VQA o generacion de texto.
- Limitaciones de contexto e idioma: solo se declaran arabe e ingles; el rendimiento en otros idiomas (incluido el castellano) no esta garantizado. La longitud de contexto no esta documentada.
- Restricciones de licencia: la licencia onocloud-sovereign-license es propietaria y el acceso es restringido (gated); es imprescindible revisar las condiciones antes de cualquier uso comercial o redistribucion.
- Caveat para produccion: la ausencia de benchmarks, de documentacion sobre entrenamiento y de datos de latencia/throughput dificulta la evaluacion previa a un despliegue en produccion; se recomienda validacion empirica propia.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/onocloud/onoai-onyx-2.6-pro-GGUF
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
