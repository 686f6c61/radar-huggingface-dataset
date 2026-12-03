# pRxNeXuz/Huihui-Qwen3.5-4B-abliterated-GGUF

## Resumen

Huihui-Qwen3.5-4B-abliterated-GGUF es una distribucion en formato GGUF del modelo Huihui-Qwen3.5-4B-abliterated, un derivado "abliterated" (sin censura) del Qwen3.5-4B de Alibaba. El repositorio lo publica el usuario pRxNeXuz y las cuantizaciones estaticas fueron generadas por mradermacher, una de las figuras mas prolificas en la conversion de modelos a GGUF dentro del ecosistema de llama.cpp. El modelo base tiene 4.205.751.296 parametros (aproximadamente 4,2 mil millones) y esta pensado para ejecucion local en hardware de consumo.

La particularidad del modelo es el proceso de "abliteration": una tecnica de modificacion de pesos que elimina o atenua las direcciones de activacion asociadas a la negativa del modelo a responder ciertas peticiones, produciendo una variante "uncensored". Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, y esta etiquetado para ingles. El repositorio incluye un conjunto amplio de cuantizaciones (desde Q2_K hasta f16) y un componente multimodal mmproj, lo que sugiere que el modelo base Qwen3.5-4B incorpora capacidades de vision.

Es relevante ahora porque ofrece una via practica de desplegar un modelo de 4B sin las restricciones de alineamiento del modelo original, con opciones de cuantizacion que caben en GPUs de consumo e incluso en CPU, y con compatibilidad con el ecosistema llama.cpp/Ollama. La contrapartida es que la eliminacion de barreras de seguridad incrementa el riesgo de generar contenido danino, y la informacion tecnica publicada por el autor es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien transformers en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. El modelo base es Qwen3.5-4B, de la familia Qwen3.5 de Alibaba, y el derivado ha sido sometido a un proceso de abliteration por huihui-ai. La abliteration consiste en identificar las direcciones de activacion que median en el rechazo de peticiones y proyectar los pesos fuera de esas direcciones, lo que reduce la tendencia del modelo a negarse a responder. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La cuantizacion la realiza mradermacher con su pipeline habitual (convert_type hf, quantize_version 2, output_tensor_quantised 1), generando cuantizaciones estaticas y, en un repositorio separado, cuantizaciones ponderadas/imatrix. La presencia de ficheros mmproj indica que el modelo base incorpora un proyector multimodal, por lo que el modelo seria capaz de procesar imagenes ademas de texto, aunque la model card no lo detalla.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones (modelo de tipo chat/instruct, segun el tag "conversational").
- Procesamiento multimodal: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que sugiere soporte de vision en el modelo base.
- Modo "uncensored": menor tendencia a rechazar peticiones que el modelo original.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su despliegue en infraestructuras de inferencia estandar.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Experimentacion en local con modelos sin censura: el modelo permite a investigadores estudiar el comportamiento de un LLM tras la abliteration, comparando respuestas con el Qwen3.5-4B original en tareas de evaluacion de sesgos y seguridad.
- Prototipado rapido en equipos de desarrollo: con cuantizaciones Q4_K_M (2,8 GB) se puede ejecutar en un portatil con GPU modesta o incluso en CPU, lo que facilita iterar sobre prompts y flujos conversacionales sin coste de API.
- Generacion de texto creativo sin restricciones de contenido: escritura de ficcion, guiones o narrativa que requiera tematicas que el modelo original rechazaria, siempre que se cumplan las obligaciones legales y eticas del usuario.
- Analisis de imagenes en local: gracias a los ficheros mmproj, se puede desplegar con llama.cpp para tareas de descripcion de imagenes o extraccion de informacion visual en entornos sin conexion.
- Educacion e investigacion sobre alineamiento: el contraste entre el modelo abliterated y el original sirve como material didactico para explicar como funcionan las tecnicas de rechazo y su eliminacion.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con llama.cpp u Ollama, los datos no salen del equipo, lo que encaja en escenarios con datos sensibles donde no se puede usar una API en la nube.
- Integracion en pipelines de generacion de contenido con moderacion externa: el modelo puede usarse como generador y aplicar un filtro posterior propio, dado que el propio modelo no incorpora barreras de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB (Q2_K), 2,8 GB (Q4_K_M), 3,6 GB (Q6_K), 4,6 GB (Q8_0) y 8,5 GB (f16), segun los tamanos de fichero publicados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060/4060, RTX 4090 o A100/H100 para f16 y para mayor throughput.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas; las cuantizaciones Q2/Q3 pueden ejecutarse incluso en iGPU o CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base tambien es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-4B-abliterated-GGUF | ~4,2 B | no disponible | Apache 2.0 | GGUF | Variante sin censura, multimodal (mmproj) |
| Qwen3.5-4B (original) | ~4,2 B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base con alineamiento estandar |
| Huihui-Qwen3.5-4B-abliterated (sin cuantizar) | ~4,2 B | no disponible | Apache 2.0 | safetensors | Version abliterated en precision completa |
| Huihui-Qwen3.5-4B-abliterated-i1-GGUF | ~4,2 B | no disponible | Apache 2.0 | GGUF (imatrix) | Cuantizaciones ponderadas de mayor calidad |

## Limitaciones y advertencias

- El proceso de abliteration elimina barreras de seguridad: el modelo puede generar contenido ofensivo, ilegal o peligroso sin filtros, lo que exige moderacion externa en cualquier despliegue publico.
- Riesgo elevado de alucinacion, comun en modelos de 4B y agravado por la falta de datos de evaluacion publicados.
- Idiomas: la model card solo declara ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones largas.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume toda la responsabilidad legal sobre el contenido generado.
- La informacion tecnica del autor es muy escasa (sin detalles de entrenamiento, benchmarks ni evaluacion de seguridad), lo que dificulta una adopcion en produccion con garantias.
- El repositorio tiene 0 likes y un unico contribuidor, lo que reduce la confianza en el mantenimiento y la trazabilidad.
- El tamano del repo (39,7 GB) se debe a la suma de todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pRxNeXuz/Huihui-Qwen3.5-4B-abliterated-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Huihui-Qwen3.5-4B-abliterated-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Huihui-Qwen3.5-4B-abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
