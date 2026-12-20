# Pavelonia/Huihui-Qwen3.5-4B-abliterated-GGUF

## Resumen

Huihui-Qwen3.5-4B-abliterated-GGUF es la version cuantizada en formato GGUF del modelo huihui-ai/Huihui-Qwen3.5-4B-abliterated, un derivado del Qwen3.5-4B de Qwen. El modelo ha sido sometido a una tecnica de "abliteracion" que elimina o reduce los mecanismos de rechazo del modelo original, produciendo una variante sin censura orientada a generacion de texto conversacional. La cuantizacion GGUF la ha realizado mradermacher, mientras que el repositorio Pavelonia actua como espejo o redistribucion del paquete de cuantizaciones.

El modelo cuenta con aproximadamente 4.205 millones de parametros (4,2B) y se distribuye bajo licencia Apache 2.0. El repositorio incluye un amplio abanico de cuantizaciones estaticas (desde Q2_K hasta f16), ademas de ficheros mmproj para capacidades multimodales, lo que indica que el modelo base Qwen3.5-4B soporta entrada de imagenes. Por su tamano, es un modelo disenado para ejecutarse en hardware de consumo, siendo relevante para desarrolladores que necesitan un asistente local sin filtros de contenido y con requisitos de VRAM moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (segun metadatos del Hub y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.5-4B, mas alla de que se trata de un transformer de aproximadamente 4,2B de parametros. El proceso de "abliteracion" aplicado por huihui-ai consiste en una modificacion de los pesos orientada a suprimir la direccion de rechazo en el espacio de activaciones, lo que permite al modelo responder a peticiones que el modelo original rechazaria. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La cuantizacion GGUF realizada por mradermacher utiliza cuantizaciones estaticas (no imatrix en este repositorio; las versiones ponderadas/imatrix estan en un repositorio separado). La presencia de ficheros mmproj (multi-modal projection) sugiere que el modelo base conserva capacidades de vision, aunque la model card no lo detalla explicitamente. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o attention linear.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Respuestas sin censura gracias a la abliteracion, lo que permite tratar temas que el modelo original rechazaria.
- Capacidad multimodal probable (entrada de imagenes) por la presencia de ficheros mmproj, aunque no se documenta explicitamente en la model card.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible, pero esperable en un modelo de la familia Qwen3.5.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo "thinking" o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo puede ejecutarse en un portatil con GPU de consumo (por ejemplo, con la cuantizacion Q4_K_M de 2,8 GB) para mantener conversaciones multi-turno en ingles sin restricciones de contenido, util para investigacion sobre seguridad de modelos o para aplicaciones donde la censura del modelo base resulta limitante.
- Investigacion sobre abliteracion y alineacion: el modelo sirve como objeto de estudio para comparar el comportamiento del Qwen3.5-4B original frente a la version abliterada, evaluando cambios en tasas de rechazo, calidad de respuestas y sesgos.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o contenido editorial en ingles donde el modelo original aplicaria filtros, aprovechando la ventana de contexto del modelo base (longitud no disponible).
- Prototipado rapido en entornos con recursos limitados: al caber en GPUs de consumo con cuantizaciones Q4 o Q5, permite desplegar un asistente conversacional en estaciones de trabajo sin GPU de datacenter.
- Analisis de imagenes (si se confirma la capacidad multimodal): los ficheros mmproj permiten cargar el modelo en llama.cpp con soporte de vision para tareas de descripcion o extraccion de informacion de imagenes en local.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantizacion, lo que permite medir el impacto de la cuantizacion en calidad (perplejidad) y velocidad para decidir el punto de equilibrio en produccion.
- Fine-tuning o destilacion sobre el modelo base: al estar bajo Apache 2.0 y en formato transformers en el modelo base, se puede partir de el para ajustes especificos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2 GB (Q2_K, 1,9 GB de pesos) y 8,5 GB (f16). La cuantizacion recomendada Q4_K_M ocupa 2,8 GB de pesos, por lo que con overhead de contexto se situa en torno a 4-5 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para Q4_K_M; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o superiores permiten cuantizaciones mayores (Q6_K, Q8_0) y contextos mas largos. GPUs de datacenter como A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM usando cuantizaciones Q4 o inferiores; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se dispone del formato original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-4B-abliterated-GGUF (este) | 4,2B | No disponible | Apache 2.0 | GGUF | Version sin censura, solo ingles |
| Qwen3.5-4B (original) | 4,2B | No disponible | Apache 2.0 | safetensors / GGUF | Modelo base con alineacion y filtros de seguridad |
| Huihui-Qwen3.5-4B-abliterated (base) | 4,2B | No disponible | Apache 2.0 | safetensors | Version abliterada sin cuantizar, en transformers |
| Huihui-Qwen3.5-4B-abliterated-i1-GGUF | 4,2B | No disponible | Apache 2.0 | GGUF (imatrix) | Cuantizaciones ponderadas/imatrix de mayor calidad |

No se dispone de datos de benchmarks para comparar el rendimiento numerico frente a alternativas.

## Limitaciones y advertencias

- La abliteracion elimina o reduce los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado; no es apta para despliegues de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: como cualquier modelo de 4B, la precision factual es limitada y puede inventar informacion, especialmente en tareas de conocimiento.
- Idiomas: solo ingles segun los metadatos; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificar la configuracion del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el uso de una variante abliterada puede conllevar riesgos legales o reputacionales segun la jurisdiccion y el caso de uso.
- La cuantizacion Q3_K_M esta marcada como "lower quality" por el autor; las cuantizaciones por debajo de Q4 pueden degradar notablemente la coherencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una redistribucion reciente sin validacion comunitaria.
- No se documenta soporte de tool calling ni modo de razonamiento, por lo que no se recomienda para pipelines de agentes sin verificacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pavelonia/Huihui-Qwen3.5-4B-abliterated-GGUF
- Modelo base (abliterado): https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- Repositorio original de cuantizaciones (mradermacher): https://huggingface.co/mradermacher/Huihui-Qwen3.5-4B-abliterated-GGUF
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Huihui-Qwen3.5-4B-abliterated-i1-GGUF
- Modelo Qwen3.5-4B original y licencia: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Pagina de solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
