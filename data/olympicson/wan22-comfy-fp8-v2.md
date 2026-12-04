# Olympicson/wan22-comfy-fp8-v2

## Resumen

Olympicson/wan22-comfy-fp8-v2 es un repositorio de pesos empaquetados del modelo Wan 2.2 14B en su variante fp8 (scaled), orientado a la generacion de video a partir de texto, imagen y audio (text-to-video, image-to-video y speech-to-video). No se trata de un modelo entrenado por el autor del repo: la model card indica explicitamente que son copias sin modificar de Comfy-Org/Wan_2.2_ComfyUI_Repackaged, reorganizadas en la estructura de carpetas que espera ComfyUI. El autor es Olympicson y la licencia declarada es Apache 2.0.

El paquete incluye los pesos del transformador de difusion Wan 2.2 en 14B parametros con cuantizacion fp8, los LoRAs LightX2V de 4 pasos que permiten reducir el numero de pasos de muestreo, el codificador de texto umT5, el VAE heredado de Wan 2.1 y el codificador de audio wav2vec2. Su relevancia es practica: agrupa en un unico repo de 86,1 GB todos los componentes necesarios para ejecutar los tres modos de generacion de video de Wan 2.2 dentro de ComfyUI, sin tener que descargar piezas de multiples repositorios.

La informacion disponible es muy limitada: no hay pipeline declarado, no se listan idiomas soportados y el repositorio no registra descargas ni likes en el momento de la consulta. La ficha se limita, por tanto, a lo que la model card y los metadatos permiten afirmar, marcando como no disponible todo lo demas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para video (Wan 2.2), con codificador de texto umT5, VAE de Wan 2.1 y codificador de audio wav2vec2 |
| Parametros totales | 14B (variante fp8 scaled) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp8 (scaled); incluye LoRAs LightX2V de 4 pasos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos empaquetados en carpetas de modelos de ComfyUI (formato de fichero concreto no disponible) |

## Arquitectura y entrenamiento

Segun la model card, el paquete contiene los pesos de Wan 2.2 14B en fp8 scaled para generacion de video condicionada por texto, imagen y audio. La arquitectura subyacente es la de Wan 2.2, un modelo de difusion para video; el texto se codifica con umT5, la parte visual se decodifica con el VAE de Wan 2.1 y la entrada de audio se procesa con wav2vec2. Se incluyen ademas los LoRAs LightX2V de 4 pasos, que reducen el numero de pasos de muestreo necesarios en inferencia.

No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones de entrenamiento. El autor declara que los ficheros son copias sin modificar de Comfy-Org/Wan_2.2_ComfyUI_Repackaged, por lo que cualquier detalle de entrenamiento habria que consultarlo en la documentacion del modelo original Wan 2.2, no incluida en la informacion proporcionada. Tampoco se detalla el esquema de atencion ni si se emplean tecnicas como atencion lineal o decodificacion especulativa.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de una imagen de referencia (image-to-video).
- Generacion de video condicionada por audio (speech-to-video), usando el codificador wav2vec2 incluido.
- Inferencia acelerada mediante los LoRAs LightX2V de 4 pasos, que reducen el coste de muestreo.
- Integracion directa en ComfyUI gracias a la disposicion de los pesos en las carpetas de modelos esperadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Prototipado rapido de video generativo en ComfyUI: el paquete ya incluye transformador, LoRAs, codificador de texto, VAE y codificador de audio, de modo que un flujo de trabajo de ComfyUI puede montarse sin buscar cada componente por separado.
- Generacion de clips text-to-video para previsualizacion de guiones: permite convertir una descripcion textual en un video corto para validar una idea antes de producirla.
- Animacion de imagenes fijas (image-to-video): util para dar movimiento a ilustraciones, fotos de producto o conceptos de diseno con una sola imagen de entrada.
- Avatares parlantes o locuciones animadas (speech-to-video): al incluir wav2vec2, el paquete sirve para generar video sincronizado con una pista de audio.
- Iteracion artistica con 4 pasos: los LoRAs LightX2V permiten ciclos de muestreo cortos, adecuados para explorar variaciones de estilo o composicion con coste reducido por iteracion.
- Reproduccion de flujos de referencia de la comunidad: al ser copias de Comfy-Org/Wan_2.2_ComfyUI_Repackaged, es util para replicar configuraciones y resultados publicados por otros usuarios de ComfyUI.
- Despliegue en entornos con VRAM limitada: la cuantizacion fp8 reduce el peso de los pesos respecto a precision completa, lo que facilita su ejecucion en GPUs de gama alta de consumo, aunque el requisito exacto no esta documentado en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 86,1 GB e incluye todos los componentes (transformador fp8, LoRAs, codificador de texto, VAE y codificador de audio), pero el reparto exacto de VRAM por componente no se detalla.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del paquete, se requiere una GPU con suficiente memoria para cargar el transformador fp8 y el resto de componentes; no se confirma compatibilidad con ninguna GPU concreta.
- Cabe en GPU de consumo: no confirmado. La cuantizacion fp8 esta pensada para reducir requisitos, pero no hay datos oficiales sobre que modelos de GPU de consumo lo soportan.
- Opciones de despliegue: ComfyUI es el entorno para el que estan empaquetados los pesos. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no son adecuados para un modelo de difusion de video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- No es un modelo original: son copias sin modificar de Comfy-Org/Wan_2.2_ComfyUI_Repackaged, por lo que la calidad y el comportamiento dependen del modelo Wan 2.2 original.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion por parte de la comunidad.
- Idiomas soportados no declarados; no se puede garantizar el comportamiento multilingue del codificador umT5 en este empaquetado concreto.
- Riesgo de alucinacion visual y artefactos: como todo modelo de difusion de video, puede generar contenido incoherente, deformaciones o inconsistencias temporales; no hay evaluaciones publicadas en la informacion disponible.
- Sesgos: no documentados en la model card; los sesgos del modelo base Wan 2.2 no se detallan aqui.
- Licencia Apache 2.0 declarada, lo que en principio permite uso comercial, pero conviene verificar las condiciones del modelo original Wan 2.2 y de los LoRAs LightX2V incluidos antes de un uso en produccion.
- Requisitos de hardware no documentados: el tamano del repo (86,1 GB) y la ausencia de guia de VRAM dificultan planificar el despliegue.
- Sin pipeline declarado en los metadatos de Hugging Face, lo que limita el uso con librerias que dependen de esa etiqueta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Olympicson/wan22-comfy-fp8-v2
- Repositorio de origen: https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged
