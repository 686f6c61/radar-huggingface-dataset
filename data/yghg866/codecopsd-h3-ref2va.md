# yghg866/CodecOPSD-H3-Ref2VA

## Resumen
CodecOPSD-H3-Ref2VA es un adaptador LoRA publicado por el usuario yghg866 sobre MiniMaxAI/MiniMax-H3, el modelo de generación de vídeo a partir de imágenes, texto y referencias de MiniMax. El adaptador implementa CodecOPSD (On-Policy Codec Distillation), un método que poda tokens de condición redundantes mediante un códec de vídeo y entrena un LoRA pequeño sobre los tokens conservados con autodestilación on-policy. De este modo, reduce el coste computacional de modelos generadores que añaden cada imagen o vídeo de referencia a la secuencia de entrada.

En la evaluación V1.0 del proyecto, CodecOPSD elimina aproximadamente el 70 % de los tokens de condición en MiniMax-H3 Ref2VA con una calidad casi sin cambios y acelera el denoising 1,87x, llegando hasta 8,4x con más condiciones (tres vídeos de referencia, referencias de mayor resolución, más frames y un drop rate mayor). En MiniMax-H3-Image elimina alrededor del 65 % de los tokens de referencia y acelera el denoising unas 2x. El repositorio ocupa 5,9 GB y su pipeline es image-text-to-video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador) sobre MiniMax-H3; generador de secuencia de vídeo con poda de tokens de condición mediante códec y autodestilación on-policy |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | minimax-h3-community-license-agreement (license: other) |
| Formato de pesos | no disponible (tamano del repo: 5,9 GB) |

## Arquitectura y entrenamiento
CodecOPSD es una técnica de destilación diseñada para generadores secuenciales que añaden cada imagen o vídeo de referencia a la secuencia de tokens de entrada, como MiniMax-H3 Ref2VA, MiniMax-H3-Image, Qwen-Image 2.1 o FLUX 3 Image Klein. El método poda los tokens de condición redundantes usando un códec de vídeo y entrena un LoRA pequeño sobre los tokens que se conservan mediante autodestilación on-policy.

La variante V1.5 de MiniMax-H3 Ref2VA fue entrenada conjuntamente en audio y vídeo con Pika H3 Flex y una mezcla más amplia de anime, imagen real y gameplay. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas como RLHF o DPO.

## Capacidades
- Generación de vídeo a partir de referencias (reference-to-video) con audio, según el pipeline image-text-to-video.
- Reducción del coste de tokens de condición mediante poda con códec: en MiniMax-H3 Ref2VA elimina cerca del 70 % de los tokens, y en MiniMax-H3-Image cerca del 65 %.
- Aceleración del denoising: 1,87x en Ref2VA y unos 2x en H3-Image; hasta 8,4x con más condiciones (tres vídeos de referencia, referencias de mayor resolución, más frames y mayor drop rate).
- Entrenamiento conjunto de audio y vídeo en la versión V1.5.
- Soporte de múltiples referencias (identidad y escena) en una misma generación; en el cortometraje de ejemplo se emplean cinco referencias simultáneas (frontal y trasera del mech, monstruo y dos escenas).
- Formato de adaptador LoRA compatible con el modelo base MiniMaxAI/MiniMax-H3.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas distintos del inglés.

## Casos de uso
- Generación de vídeo de personajes con multiples referencias: el adaptador permite mantener la identidad de varias referencias (por ejemplo, frontal y trasera de un personaje y escenas) con una reducción de alrededor del 65-70 % de los tokens de condición, lo que hace viable usar cuatro o cinco referencias en una sola generación.
- Produccion de cortometrajes por partes: el ejemplo del proyecto genera un cortometraje de 737 frames a 768 x 1344 en cinco generaciones, con 279.552 tokens reducidos a 90.396 y 348,0 s de denoising en 1x B200, sin ejecutar el modelo profesor ni postproducción.
- Iteracion rapida de escenas con video de referencia: con tres vídeos de referencia y mayor drop rate, la aceleración de denoising alcanza hasta 8,4x respecto al modelo base, lo que reduce el tiempo de iteración en flujos creativos.
- Despliegue en entornos con presupuesto de GPU limitado: al recortar la secuencia de condición, se reduce el pico de memoria y el tiempo de denoising en comparación con MiniMax-H3 Ref2VA sin poda.
- Prototipado de modelos de referencia a vídeo en investigación: el LoRA es reutilizable sobre MiniMax-H3 y reproducible a partir del código del repositorio GitHub de CodecOPSD.
- Demostración interactiva y pruebas de calidad: el espacio de Hugging Face HikariDawn/CodecOPSD-H3-Ref2VA permite ejecutar la generación sin montar la infraestructura.
- Aplicaciones sobre imagen fija con H3-Image: la variante CodecOPSD-H3-Image elimina cerca del 65 % de tokens de referencia y acelera el denoising unas 2x.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos cuantitativos del proyecto son métricas de eficiencia: reducción del ~70 % de tokens en MiniMax-H3 Ref2VA, 1,87x de aceleración de denoising, hasta 8,4x con más condiciones, ~65 % de tokens eliminados y ~2x de denoising en MiniMax-H3-Image, y en el cortometraje de ejemplo, 279.552 tokens a 90.396 (-68 %) con 348,0 s de denoising en 1x B200 para 737 frames a 768 x 1344.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El adaptador ocupa 5,9 GB en el repositorio, pero los requisitos de memoria dependen del modelo base MiniMax-H3.
- GPU recomendadas: en el ejemplo del proyecto se emplea 1x B200. No se documentan otras GPU probadas.
- Diferencias de memoria respecto al modelo base: al eliminar cerca del 70 % de los tokens de condición se reduce la longitud de la secuencia de entrada, lo que reduce los requisitos frente a MiniMax-H3 Ref2VA sin poda.
- Opciones de despliegue: el proyecto ofrece un Hugging Face Space (HikariDawn/CodecOPSD-H3-Ref2VA) y el código en el repositorio GitHub de CodecOPSD. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en el ejemplo del cortometraje, 67,1 s de denoising para la parte 1 (141 frames, 53,6k a 18,9k tokens, -65 %) y 348,0 s para el total de 737 frames en 1x B200.

## Comparativa con modelos similares

| Modelo | Modelo base | Tarea | Reduccion de tokens | Aceleracion de denoising | Licencia | Estado |
|---|---|---|---|---|---|---|
| CodecOPSD-H3-Ref2VA (este repo) | MiniMax-H3 Ref2VA | Reference-to-video con audio | ~70 % | 1,87x (hasta 8,4x) | minimax-h3-community-license-agreement | Disponible |
| CodecOPSD-H3-Image | MiniMax-H3-Image | Reference-to-image | ~65 % | ~2x | minimax-h3-community-license-agreement | Disponible |
| MiniMax-H3 Ref2VA | no aplica | Reference-to-video | no aplica (sin poda) | linea base | minimax-h3-community-license-agreement | Disponible |
| CodecOPSD sobre Qwen-Image 2.1 | Qwen-Image 2.1 | no disponible | no disponible | no disponible | no disponible | Proximamente |
| CodecOPSD sobre FLUX 3 Image Klein | FLUX 3 Image Klein | no disponible | no disponible | no disponible | no disponible | Proximamente |

## Limitaciones y advertencias
- El repositorio no tiene descargas ni likes (0 / 0) y fue creado el mismo día de la consulta; su adopción y validación por la comunidad son nulas por el momento.
- Autor del repositorio yghg866: el proyecto original CodecOPSD parece liderado por el repositorio GitHub de Kiteretsu77 y la organizacion HikariDawn en Hugging Face, por lo que conviene verificar el origen de los pesos antes de usarlos en produccion.
- Licencia minimax-h3-community-license-agreement (license: other): las condiciones de uso comercial no se detallan en la informacion proporcionada; hay que consultar el archivo LICENSE del repositorio.
- Idioma soportado unicamente ingles; no se declaran capacidades multilingues.
- No hay datos publicados de calidad perceptual, sesgos, alucinacion ni evaluaciones comparativas; las cifras publicadas son solo de eficiencia.
- Dependencia de MiniMaxAI/MiniMax-H3 como modelo base y de la libreria minimax-h3; el adaptador no funciona de forma autonoma.
- No se documentan requisitos de VRAM, formatos de cuantizacion ni opciones de despliegue alternativas a los ejemplos del proyecto.
- Las variantes futuras (Cosmos 3 Nano, Qwen-Image 2.1, FLUX 3 Image Klein) no estan disponibles.
- Advertencia de seguridad: la model card incluye contenido multimedia incrustado y referencias externas; hay que revisar los pesos en un entorno controlado antes de su uso en produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/yghg866/CodecOPSD-H3-Ref2VA
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Repositorio original de pesos (HikariDawn): https://huggingface.co/HikariDawn/CodecOPSD-H3-Ref2VA
- Variante de imagen: https://huggingface.co/HikariDawn/CodecOPSD-H3-Image
- Modelo base de imagen: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- GitHub: https://github.com/Kiteretsu77/CodecOPSD
- Pagina del proyecto: https://kiteretsu77.github.io/CodecOPSD_website/
- Paper: https://arxiv.org/abs/2611.31184
- Demo HF Space: https://huggingface.co/spaces/HikariDawn/CodecOPSD-H3-Ref2VA
- Demo HF Space (imagen): https://huggingface.co/spaces/HikariDawn/CodecOPSD-H3-Image
- Coleccion de modelos: https://huggingface.co/collections/HikariDawn/codecopsdopsd-6b04b49f98f5b4b68c5f7f9a
