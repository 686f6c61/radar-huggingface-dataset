# ryugyosoft/gemma-4-E4B-it-onw

## Resumen

gemma-4-E4B-it-onw es una conversión del modelo multimodal google/gemma-4-E4B-it preparada por el autor ryugyosoft para ejecutarse íntegramente sobre la NPU integrada de los procesadores Intel Core Ultra, mediante el motor propio onw ("ore no NPU ga konna ni ugoku wake nai"). El repositorio contiene únicamente los pesos y grafos compilables; el motor de inferencia se distribuye por separado. El objetivo es claro: permitir inferencia local de un modelo de lenguaje con visión sin GPU dedicada, aprovechando la unidad neural que Intel integra en sus SoC.

La relevancia técnica reside en que, según el autor, es la primera implementación pública que ejecuta el modelo Gemma 4 completo (incluido el codificador de imagen y las tablas de embeddings por capa) sobre la NPU, mientras que OpenVINO GenAI oficial desplaza el codificador visual a la CPU y otras alternativas públicas solo cubren texto. El modelo base es de Google; esta variante es una re-cuantización y reestructuración de los pesos originales, publicada bajo Apache 2.0.

El repositorio ocupa 8,0 GB y la descarga efectiva del modelo es de 4,3 GB tras la optimización v2, que comparte los pesos del decodificador entre los grafos de 1, 16 y 64 tokens y cuantiza a INT4 las tablas de embeddings por capa. Los idiomas declarados son inglés y japonés, y el pipeline es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estático optimizado para NPU Intel (decodificador con atención de dimensión de cabeza 512 dividida en anchura 256, más codificador de imagen estático) |
| Parametros totales | no disponible (el modelo base es Gemma 4 E4B; el autor no publica el recuento exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 por canal y por grupo (redondeo) en expertos y tablas de embeddings por capa; INT8 en embeddings compartidos y entrada de la capa de salida |
| Idiomas soportados | inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`), más `engine.json` y ficheros de tokenizador/configuración |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una conversión y re-cuantización del checkpoint google/gemma-4-E4B-it. La arquitectura subyacente es un transformer multimodal con decodificador de lenguaje y codificador de imagen, reescrito para inferencia estática sobre NPU. En concreto, el decodificador emplea atención con dimensión de cabeza 512 dividida en anchura 256 y máscaras construidas en el host; el codificador de imagen es estático y produce 280 tokens por imagen. Los embeddings y una tabla de embeddings por capa de 2,7 GB se resuelven en el host (no consumen memoria de NPU), y la capa de salida es INT8 compartida entre todos los tamaños de bloque. El softcap de logits se implementa evitando un fallo conocido del compilador de NPU.

La versión v2 comparte los pesos del decodificador entre los grafos de 1, 16 y 64 tokens y cuantiza a INT4 las tablas de embeddings por capa, reduciendo el tamaño de 9,2 a 4,3 GB y el uso de memoria de 16,1 a 14,8 GB, con respuestas idénticas a v1. No se documentan en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO del modelo base; esos detalles corresponden a la model card de google/gemma-4-E4B-it, no incluida aquí.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Comprensión de imágenes (image-text-to-text) mediante codificador visual estático de 280 tokens.
- Razonamiento y respuesta a preguntas multimodales (imagen + texto).
- Servicio mediante API compatible con OpenAI (`http://localhost:8000/v1`), lo que facilita integración con clientes existentes.
- Ejecución íntegra en NPU Intel, sin GPU dedicada.
- Decodificación con verificación anticipada (prefetch verification) que acelera la generación manteniendo la misma salida que la generación normal.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistentes locales de escritorio con privacidad estricta: el modelo corre en la NPU del portátil y expone una API OpenAI-compatible en localhost, de modo que aplicaciones internas pueden consultar texto e imágenes sin enviar datos a la nube.
- Análisis de capturas y documentos escaneados en equipos corporativos sin GPU: el codificador de imagen procesa una imagen en aproximadamente 1,9 segundos y responde en japonés o inglés, útil para extracción de información de facturas o formularios.
- Atención al cliente en japonés sobre hardware de oficina: con 7,2 tok/s en NPU 3720, es viable para respuestas cortas y conversaciones multi-turno en un portátil Core Ultra, sin coste de GPU.
- Prototipado de aplicaciones multimodales en portátiles Intel: al usar la API compatible con OpenAI, un desarrollador puede cambiar de un backend en la nube a este modelo local cambiando solo la base URL.
- Transcripción descriptiva de imágenes para accesibilidad: descripción de contenido visual en inglés o japonés integrada en herramientas de escritorio que ya usan la NPU.
- Despliegue en entornos con restricciones de consumo energético: al no requerir GPU dedicada, encaja en estaciones de trabajo compactas o equipos de campo con Core Ultra (Meteor Lake, Arrow Lake, Lunar Lake, Panther Lake).
- Evaluación comparativa de cuantización INT4 en NPU: útil para investigadores que estudien la degradación de calidad frente a bf16 en modelos multimodales pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de ejecución medidas en una NPU 3720 (Core Ultra 9 285HX):

| Metrica | Valor medido |
|---|---|
| Velocidad de generación | 7,2 tok/s (con verificación de prefetch) |
| Procesamiento de prompt (imagen + pregunta, 284 tokens) | 1,9 s imagen + 2,0 s procesamiento (versión de 64 tokens, RAM ≥ 24 GB) |
| Tamano de descarga | 4,3 GB |
| Memoria de trabajo tras carga | ~6 GB (8,5 GB durante procesamiento de imagen) |
| Primer arranque (compilación para NPU) | ~4 minutos |
| Arranques posteriores | ~20 segundos |

## Requisitos de hardware

- NPU Intel integrada en Core Ultra series 1 y 2 (Meteor Lake, Arrow Lake, Lunar Lake) y serie 3 (Panther Lake).
- Sistemas operativos: Windows 11 o Ubuntu 22.04 o superior.
- Memoria RAM: al menos 24 GB recomendados para la variante de 64 tokens con imagen; el conjunto de trabajo tras la carga ronda los 6 GB y llega a 8,5 GB durante el procesamiento de imagen.
- No requiere GPU dedicada; toda la inferencia (texto e imagen) se ejecuta en la NPU.
- Despliegue mediante el motor onw: instalación con un comando en PowerShell (`irm ... | iex`) o `curl ... | bash` en Ubuntu, interfaz gráfica con pestañas de modelos, servidor y ajustes, y API compatible con OpenAI en el puerto 8000.
- También es posible `hf download ryugyosoft/gemma-4-E4B-it-onw` y arrancar con `onw serve <carpeta>`; no debe usarse `git clone` sin Git LFS porque los pesos no se descargan.
- Requiere onw 0.3 o superior para la versión v2.
- Latencia y throughput: 7,2 tok/s medidos en NPU 3720; el rendimiento variará según la NPU y la cantidad de memoria del equipo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E4B-it-onw | no disponible (base Gemma 4 E4B) | no disponible | NPU Intel (texto + imagen) | Apache 2.0 | Hugging Face, 44 descargas |
| google/gemma-4-E4B-it | no disponible | no disponible | GPU/CPU (formato original) | Apache 2.0 | Hugging Face (modelo base) |
| ryugyosoft/gemma-4-E4B-it-npu | no disponible | no disponible | NPU Intel (versión autónoma, proceso separado) | Apache 2.0 | Hugging Face |
| OpenVINO GenAI (implementación oficial) | depende del modelo | depende del modelo | NPU para texto, CPU para codificador de imagen | Apache 2.0 | Intel / OpenVINO |

La comparación con alternativas de la misma categoría (modelos multimodales pequeños ejecutables en local) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y japonés; el rendimiento en castellano no está documentado.
- La cuantización INT4 provoca divergencias en la formulación a partir de unos pocos tokens respecto al modelo en bf16, aunque la predicción del primer token coincide en las pruebas del autor.
- El modelo base puede alucinar; no se documentan evaluaciones de sesgo ni de robustez para esta conversión.
- Dependencia estricta del motor onw 0.3 o superior y de hardware Intel Core Ultra con NPU; no funciona en GPU o CPU de forma directa con este repositorio.
- El primer arranque requiere compilación para NPU (unos 4 minutos) y consume más memoria durante el procesamiento de imágenes (8,5 GB).
- El repositorio incluye solo el modelo; el motor debe instalarse por separado.
- Licencia Apache 2.0, que permite uso comercial, pero los pesos derivan del modelo base de Google y conviene revisar los términos del modelo original.
- No se dispone de información sobre longitud de contexto efectiva ni sobre soporte de tool calling en esta conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryugyosoft/gemma-4-E4B-it-onw
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Motor onw: https://huggingface.co/ryugyosoft/onw
- Documentación técnica de onw: https://huggingface.co/ryugyosoft/onw/blob/main/TECHNICAL.md
- Versión autónoma para NPU: https://huggingface.co/ryugyosoft/gemma-4-E4B-it-npu
