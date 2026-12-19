# stdstu123/LynnReal-Omni-2-Flash-30-ComfyUI

## Resumen

LynnReal Omni 2 Flash 30 es un modelo de generacion de video condicionada por imagen (image-to-video) con audio estereo sincronizado, empaquetado como nodo y flujo de trabajo para ComfyUI. Lo publica el usuario stdstu123 bajo la coleccion LynnReal Omni 2.0, y su proposito es generar clips de video a partir de una o dos imagenes de referencia mas una descripcion textual, produciendo simultaneamente pista de audio y video en una sola pasada de muestreo de 30 pasos.

El modelo se distribuye en formato safetensors para el nodo de difusion de ComfyUI (23,78 GiB) y depende de un encoder Qwen compartido, un VAE ligero de 26 bloques y un VAE de audio. La arquitectura combina proyecciones W8A8, actualizaciones de bajo rango en BF16 y tablas AdaLN de paso fijo, con un cargador "Lite" que transmite en trozos las consultas de atencion densa y las activaciones de la red feed-forward. El repositorio completo ocupa 25,5 GB.

Su relevancia radica en que integra generacion de video y audio sincronizado en un flujo de ComfyUI listo para usar, con soporte de reference-to-video (dos imagenes de referencia) y un refinador opcional de un paso para salida 1080p. Los idiomas declarados son ingles y chino, y la licencia no esta especificada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para video con atencion densa y proyecciones W8A8; actualizaciones de bajo rango en BF16; tablas AdaLN de paso fijo |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A8 en proyecciones; BF16 en actualizaciones de bajo rango |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | No disponible |
| Formato de pesos | safetensors (nodo de difusion en ComfyUI) |
| Pasos de muestreo | 30 (31 con refinador activado) |
| Resolucion de ejemplo | 1792 x 768, 24 fps, 5 s, estereo |
| Tamano del repo | 25,5 GB |
| Tamano del peso de difusion | 23,78 GiB |
| Refinador opcional | ~40,85 GB (compartido con Flash 3) |

## Arquitectura y entrenamiento

La informacion disponible describe un modelo de difusion orientado a video con audio conjunto. Las proyecciones usan cuantizacion W8A8 (8 bits en pesos y activaciones), las actualizaciones de bajo rango se mantienen en BF16 y las tablas AdaLN son de paso fijo. El cargador Lite transmite por trozos las consultas de atencion densa y las activaciones feed-forward, lo que reduce el pico de memoria durante la inferencia. El flujo requiere un encoder Qwen compartido, un VAE ligero de 26 bloques y un VAE de audio.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el mecanismo de sincronizacion audio-video mas alla de que el muestreo produce ambas modalidades de forma conjunta y que el refinador preserva el audio del borrador. El muestreo recomendado usa Euler, programador simple, 30 pasos y desplazamientos de video/audio de 12/3.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) con duracion configurable; el ejemplo publicado es de 5 s y el flujo por defecto de 15 s.
- Reference-to-video con dos imagenes de referencia: la primera aporta el sujeto y la plataforma, la segunda un elemento adicional (en el ejemplo, un helicoptero); el texto controla la camara.
- Generacion conjunta de audio estereo sincronizado con el video.
- Salida a 1792 x 768 y 24 fps en el ejemplo; refinador opcional de un paso para 1080p.
- Control por prompt textual de la camara y la escena.
- Integracion nativa en ComfyUI mediante nodos personalizados y flujos JSON.
- Soporte de idiomas ingles y chino en las descripciones.
- No se menciona soporte de tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Prototipado rapido de clips publicitarios: a partir de dos imagenes de producto y un prompt de camara se genera un clip de 5 a 15 s con audio, suficiente para validar conceptos antes de una produccion mayor.
- Creacion de contenido para redes sociales: el flujo de ComfyUI permite generar videos verticales u horizontales con audio estereo sincronizado sin salir del entorno de nodos.
- Animacion de personajes o criaturas a partir de una imagen de referencia: la primera imagen fija el sujeto y la segunda aporta un elemento de escena, como en el ejemplo de la criatura marina y el helicoptero.
- Generacion de video con audio para videojuegos o prototipos interactivos: clips cortos con sonido integrado que se pueden previsualizar en motor sin pipeline de audio separado.
- Automatizacion de pipelines de postproduccion: el refinador opcional de un paso permite escalar a 1080p manteniendo el audio del borrador, util para flujos por lotes.
- Investigacion en generacion audio-video conjunta: el modelo sirve como referencia reproducible en ComfyUI para comparar estrategias de muestreo (pasos, shifts de video/audio) y de referencia multiple.
- Demostraciones interactivas en local: al ejecutarse dentro de ComfyUI, se puede integrar en interfaces de usuario o notebooks para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El peso de difusion ocupa 23,78 GiB en disco y el refinador opcional ~40,85 GB; el cargador Lite transmite activaciones por trozos para reducir el pico, pero no se indica la VRAM minima.
- GPU recomendadas: no disponible. Por el tamano de los pesos, se necesita una GPU con al menos 24 GB de VRAM para el modelo base en el mejor de los casos, y mas para el refinador; no se confirma en la informacion.
- Cabe en GPU de consumo: no confirmado; el peso base de 23,78 GiB excede la VRAM de la mayoria de GPU de consumo, salvo modelos de 24 GB o superiores con offloading.
- Opciones de despliegue: ComfyUI (libreria declarada), con nodos personalizados y flujos JSON; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de video.
- Latencia y throughput: no disponibles. El ejemplo usa 30 pasos de muestreo con Euler y programador simple; el refinador anade un paso (31 en total).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica referencia interna es el propio refinador compartido con "Flash 3" de la misma coleccion LynnReal Omni 2.0, que reutiliza los mismos archivos de refinado. No se puede establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion visual: inherente a los modelos de difusion; no se aportan metricas de fidelidad ni de coherencia temporal.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- Dependencias externas: requiere un encoder Qwen compartido, un VAE ligero de 26 bloques y un VAE de audio descargados por separado segun la guia de pesos; sin ellos el flujo no funciona.
- El refinador opcional anade ~40,85 GB de descarga y solo un paso adicional; el audio del borrador se preserva, pero no se detalla la mejora cuantitativa.
- Duracion por defecto del flujo de 15 s frente a los 5 s del ejemplo; hay que ajustar el parametro de duracion manualmente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por la comunidad.
- El modelo se distribuye como nodo de ComfyUI, no como libreria Python estandar; la integracion en otros entornos requiere adaptacion.

## Enlaces

- Hugging Face: https://huggingface.co/stdstu123/LynnReal-Omni-2-Flash-30-ComfyUI
- Paquete de instalacion ComfyUI (ZIP): https://huggingface.co/stdstu123/LynnReal-Omni-2-Flash-30-ComfyUI/resolve/main/Omni2_Flash_ComfyUI.zip
- Flujo JSON de ejemplo: https://huggingface.co/stdstu123/LynnReal-Omni-2-Flash-30-ComfyUI/resolve/main/examples/omni2_flash30_lite_reference.json
- Coleccion Omni 2: https://huggingface.co/collections/stdstu123/lynnreal-omni-20
- Video de ejemplo: https://huggingface.co/stdstu123/LynnReal-Omni-2-Flash-30-ComfyUI/resolve/main/examples/deepsea_flash30_5s.mp4
- Refinador 1080p: https://huggingface.co/stdstu123/LynnReal-Omni-2-1080p-Refiner
- Peso de difusion: https://huggingface.co/stdstu123/LynnReal-Omni-2-Flash-30-ComfyUI/resolve/main/diffusion_models/omni2_flash30_lite.safetensors
- Guia de pesos: https://github.com/LynnReal-AI/LynnReal/blob/main/lynnreal-omni/comfyui/WEIGHTS.md
- Instrucciones para agentes: https://github.com/LynnReal-AI/LynnReal/blob/main/lynnreal-omni/comfyui/AGENTS.md
