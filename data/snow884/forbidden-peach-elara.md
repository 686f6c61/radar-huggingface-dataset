# snow884/forbidden-peach-elara

## Resumen

Elara es un LoRA de personaje entrenado por el usuario snow884 sobre el modelo base Wan-AI/Wan2.2-T2V-A14B, un modelo de generacion de video texto-a-video (T2V) de la familia Wan 2.2. El adaptador se ha entrenado sobre la plataforma Forbidden Peach para el video titulado "The Crimson Sepulchre", y su proposito es fijar la apariencia de un personaje concreto (Elara) en generaciones de video.

Se trata de un adaptador de bajo rango (LoRA) que no constituye un modelo independiente: requiere cargar el modelo base Wan2.2-T2V-A14B para funcionar. La model card indica que incluye ficheros para los dos expertos de Wan 2.2, el de bajo ruido (low-noise) y el de alto ruido (high-noise), lo que sugiere que el entrenamiento se ha realizado sobre la arquitectura MoE del modelo base.

La relevancia de esta ficha es limitada: se trata de un adaptador de nicho, con 0 descargas y 0 likes en el momento de la consulta, sin documentacion tecnica publicada sobre hiperparametros, dataset o evaluacion. La informacion disponible se limita a los metadatos de Hugging Face y a la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Wan-AI/Wan2.2-T2V-A14B (modelo base texto-a-video, arquitectura MoE con dos expertos) |
| Parametros totales | no disponible (el LoRA no declara su rango ni numero de parametros; el modelo base tiene 14B por experto segun la nomenclatura A14B) |
| Parametros activos | no disponible (el modelo base es MoE; el LoRA no especifica cuantos parametros activa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | no disponible (la model card menciona ficheros para los expertos low-noise y high-noise, sin especificar formato) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de personaje entrenado sobre Wan-AI/Wan2.2-T2V-A14B, un modelo de generacion de video texto-a-video con arquitectura de mezcla de expertos (MoE) en la que se distinguen expertos de bajo ruido y de alto ruido, segun los propios ficheros publicados. La model card indica que se incluyen ficheros para ambos expertos, lo que implica que el LoRA se ha entrenado de forma separada o conjunta para cada rama del modelo base.

No se dispone de informacion sobre el numero de pasos de entrenamiento, el dataset utilizado (mas alla de la referencia al personaje y al video "The Crimson Sepulchre"), el rango del LoRA, la tasa de aprendizaje ni si se aplicaron tecnicas de regularizacion o aumentacion de datos. Tampoco se documenta si el entrenamiento se realizo con captions especificas, con la palabra de activacion `fpchr1elara`, o con algun esquema de muestreo temporal. Toda esta informacion se considera no disponible.

## Capacidades

- Generacion de video texto-a-video condicionada por el modelo base Wan2.2-T2V-A14B.
- Fijacion de la identidad visual de un personaje concreto (Elara) mediante la palabra de activacion `fpchr1elara`.
- Compatibilidad con los dos expertos de Wan 2.2 (low-noise y high-noise), lo que permite su uso en el pipeline de inferencia del modelo base.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingue: el adaptador hereda unicamente las capacidades del modelo base de video.
- No se documenta soporte de audio, thinking mode ni otras capacidades especiales.
- No se documenta soporte de control por imagen, video o pose (image-to-video, video-to-video); solo se menciona el entrenamiento sobre un modelo T2V.

## Casos de uso

- Generacion de cortos de ficcion con personaje recurrente: el LoRA permite mantener la apariencia de Elara entre planos y escenas usando la palabra de activacion `fpchr1elara` en los prompts, lo que es util para narrativas serializadas donde la consistencia del personaje es critica.
- Previsualizacion de storyboards: un estudio pequeno puede generar planos de prueba con el personaje antes de producir el video final, reduciendo costes de preproduccion.
- Creacion de contenido para la comunidad de Forbidden Peach: el adaptador esta vinculado a un video concreto de la plataforma, por lo que su uso natural es la generacion de variaciones o secuelas dentro de ese ecosistema.
- Prototipado de escenas para proyectos de animacion: al estar entrenado sobre un modelo T2V de 14B por experto, permite generar clips de varios segundos con coherencia temporal aceptable para revision creativa.
- Experimentacion en investigacion de personalizacion de modelos de video: el adaptador sirve como caso de estudio de LoRA aplicado a un modelo MoE con dos expertos de ruido, aunque no hay evaluacion publicada que lo respalde.
- Integracion en pipelines de generacion automatica de video para redes sociales: siempre que se respete la licencia "other" del adaptador y la del modelo base, puede usarse para producir clips cortos con un personaje fijo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el LoRA en si; depende del modelo base Wan2.2-T2V-A14B, que por su nomenclatura (A14B) tiene del orden de 14.000 millones de parametros por experto. No se dispone de cifras oficiales de VRAM en la informacion proporcionada.
- GPU recomendadas: no disponible. Por el tamano del modelo base, se requeririan GPU de datacenter (A100, H100) o GPUs consumer de gama alta con cuantizacion, pero no hay datos confirmados en la ficha.
- Cabe en GPU consumer: no disponible; no se documenta cuantizacion ni requisitos minimos.
- Opciones de despliegue: no disponible. No se menciona compatibilidad con vLLM, llama.cpp, Ollama, TGI ni frameworks de difusion de video especificos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre otros LoRA de personaje entrenados sobre Wan2.2-T2V-A14B en la informacion proporcionada, ni de benchmarks que permitan comparar este adaptador con alternativas. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser un LoRA de personaje entrenado sobre un unico video, es probable que reproduzca sesgos de estilo y composicion del material de entrenamiento, pero no se documenta.
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos de lenguaje; en generacion de video el riesgo equivalente es la deriva de identidad del personaje o artefactos temporales, no cuantificado.
- Limitaciones de contexto o idioma: no disponible. No se documenta el idioma de los prompts ni la longitud maxima de prompt soportada.
- Restricciones de licencia: la licencia es "other", sin texto de licencia publicado en la model card. Esto impide determinar si el uso comercial esta permitido; es imprescindible consultar los terminos de Forbidden Peach y del modelo base Wan-AI/Wan2.2-T2V-A14B antes de cualquier uso en produccion.
- Caveat importante: el adaptador tiene 0 descargas y 0 likes, sin evaluacion publicada, lo que sugiere que no ha sido validado por la comunidad. Su calidad y estabilidad no estan contrastadas.
- Dependencia del modelo base: el LoRA no es autonomo; cualquier cambio en Wan2.2-T2V-A14B o en su pipeline de inferencia puede afectar al comportamiento del adaptador.
- La palabra de activacion `fpchr1elara` es obligatoria para activar el personaje; sin ella, el LoRA puede introducir artefactos no deseados.

## Enlaces

- Hugging Face: https://huggingface.co/snow884/forbidden-peach-elara
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Pagina del LoRA en Forbidden Peach: https://forbiddenpeach.adamland.net/browse/loras/b1ea3ea9-ae84-46cf-bd87-13eec8c792d9
- Video de referencia "The Crimson Sepulchre": https://forbiddenpeach.adamland.net/browse/v/0345203d-5d81-48b3-b0c3-c3aa8fb1bd4d
- Plataforma Forbidden Peach: https://forbiddenpeach.adamland.net
