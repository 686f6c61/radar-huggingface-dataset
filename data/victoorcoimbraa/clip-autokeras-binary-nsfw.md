# victoorcoimbraa/clip-autokeras-binary-nsfw

## Resumen

`victoorcoimbraa/clip-autokeras-binary-nsfw` es una copia sin modificaciones del head clasificador NSFW binario de LAION, originalmente publicado en el repositorio `LAION-AI/CLIP-based-NSFW-Detector`. No es un modelo de lenguaje ni un modelo generativo: es un clasificador binario (NSFW / seguro) que opera sobre embeddings de imagen extraidos con CLIP ViT-L/14 y que se distribuye como SavedModel de TensorFlow/Keras (formato Autokeras).

El autor de la copia, `victoorcoimbraa`, lo replica con el unico proposito de fijarlo por revision (pin) en Hugging Face, ya que el original solo estaba disponible como zip en GitHub. El repositorio pesa 0,0 GB segun los metadatos, no registra descargas ni likes y esta etiquetado como `not-for-all-audiences`.

Su relevancia es acotada: sirve como componente de moderacion de contenido en pipelines de vision, no como modelo de proposito general. La arquitectura es un head ligero sobre features CLIP, el contexto y los idiomas no aplican en el sentido habitual de un LLM, y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Head clasificador binario (Autokeras SavedModel) sobre embeddings de CLIP ViT-L/14 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible; se distribuye como SavedModel de TensorFlow/Keras |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | SavedModel de TensorFlow/Keras (Autokeras), empaquetado en `clip_autokeras_binary_nsfw.zip` |

## Arquitectura y entrenamiento

El modelo es un clasificador binario que recibe como entrada el embedding de imagen producido por el encoder CLIP ViT-L/14 y devuelve una puntuacion NSFW. El head fue construido con Autokeras y exportado como SavedModel de TensorFlow/Keras, por lo que su inferencia requiere cargar el SavedModel con `tf-keras` y alimentarlo con features CLIP previamente calculadas; no incluye el encoder CLIP en el paquete.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de ejemplos, el esquema de etiquetado, ni si hubo tecnicas de aumento de datos o regularizacion. La model card original de LAION no se incluye en la informacion proporcionada. El SHA-256 del zip de origen es `905520bb0336accc73ee282c605d926aef90cf14248889d44b9cee50eef71f8a`, dato util para verificar la integridad de la copia.

## Capacidades

- Clasificacion binaria de imagenes en NSFW / seguro a partir de embeddings CLIP ViT-L/14.
- Integracion en pipelines de moderacion de contenido como etapa de filtrado.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues en el sentido de un LLM.
- No dispone de modo de pensamiento, vision generativa ni audio; la "vision" se limita a consumir embeddings CLIP ya extraidos.

## Casos de uso

- Moderacion de contenido en plataformas UGC: el clasificador puntua cada imagen antes de publicarse y permite bloquear o marcar automaticamente contenido NSFW, reduciendo la carga de revision humana.
- Filtrado previo en datasets de entrenamiento: al procesar grandes corpus de imagenes rascadas de la web, el head descarta ejemplos NSFW antes de alimentar un modelo de vision o multimodal, evitando contaminar el dataset.
- Control de calidad en pipelines de generacion de imagenes: tras generar imagenes con un modelo de difusion, se pasan por CLIP ViT-L/14 y por este head para rechazar salidas inapropiadas antes de mostrarlas al usuario.
- Moderacion en buscadores y motores de recomendacion: se aplica como filtro de seguridad sobre resultados de busqueda de imagenes o feeds personalizados, con umbral configurable segun la politica del producto.
- Cumplimiento normativo y auditoria: permite generar registros de clasificacion por imagen para evidenciar controles de contenido ante auditorias o requisitos regulatorios.
- Investigacion en deteccion de contenido sensible: sirve como linea base reproducible (fijada por revision) para comparar nuevos clasificadores NSFW frente al head de LAION.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al ser un head ligero sobre embeddings CLIP, el consumo dominante proviene del encoder CLIP ViT-L/14, no del head.
- GPU recomendadas: no disponible. Cualquier GPU con soporte TensorFlow/Keras es suficiente para el head; el encoder CLIP ViT-L/14 se ejecuta comodamente en GPUs consumer.
- Cabe en GPU consumer: si, previsiblemente, aunque no hay datos de consumo medido en la informacion disponible.
- Opciones de despliegue: carga del SavedModel con `tf-keras` / TensorFlow; no se documentan servidores de inferencia especificos (vLLM, TGI, Ollama, llama.cpp no aplican a este formato).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `victoorcoimbraa/clip-autokeras-binary-nsfw` | Head binario sobre CLIP ViT-L/14 | no disponible | no aplica | MIT | Hugging Face (copia) |
| `LAION-AI/CLIP-based-NSFW-Detector` (original) | Head binario sobre CLIP ViT-L/14 | no disponible | no aplica | MIT | GitHub (zip) |
| Clasificadores NSFW alternativos (p. ej. basados en ViT o ResNet) | Clasificador de imagen | no disponible | no aplica | variable | no disponible en la informacion proporcionada |

La unica diferencia relevante frente al original de LAION es el canal de distribucion: esta copia se publica en Hugging Face para poder fijarla por revision, mientras que el original solo se ofrece como zip en GitHub.

## Limitaciones y advertencias

- Es una copia sin modificaciones; cualquier limitacion del head original de LAION se hereda integramente.
- No se documenta el dataset de entrenamiento ni el esquema de etiquetado, por lo que no se pueden evaluar sesgos conocidos ni la calidad de las etiquetas.
- Riesgo de falsos positivos y falsos negativos inherente a un clasificador binario; el umbral de decision debe calibrarse segun el caso de uso.
- Requiere calcular previamente los embeddings con CLIP ViT-L/14; no es un modelo autonomo de extremo a extremo.
- El repositorio esta marcado como `not-for-all-audiences`, lo que puede restringir su visibilidad o su uso en determinados entornos.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y la licencia original de LAION.
- No hay informacion sobre mantenimiento, versionado ni soporte del autor de la copia.
- El tamano del repo figura como 0,0 GB, dato que no permite estimar el peso real del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/victoorcoimbraa/clip-autokeras-binary-nsfw
- Repositorio original de LAION: https://github.com/LAION-AI/CLIP-based-NSFW-Detector
