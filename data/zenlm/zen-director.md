# zenlm/zen-director

## Resumen
Zen Director (`zenlm/zen-director`) es un checkpoint de generacion de video y modelos del mundo publicado bajo el paraguas Zen LM, un proyecto co-desarrollado por Hanzo AI, Inc. (San Francisco, CA) y Zoo Labs Foundation, una fundacion 501(c)(3). El modelo esta etiquetado en Hugging Face con el pipeline `text-to-video` y la libreria `transformers`, diferenciandose de los checkpoints habituales de texto generando directamente video a partir de una descripcion en lenguaje natural.

Su relevancia actual radica en que se distribuye como modelo abierto con licencia Apache-2.0, un formato poco comun en la generacion de video, donde predominan licencias restrictivas o de acceso cerrado. Con 4.999.787.712 parametros de pesos completos (aproximadamente 5.000 millones) y un repositorio de 34,2 GB, el checkpoint se publica en formato `safetensors` y declara soporte exclusivo para ingles.

Los metadatos del Hub indican compatibilidad con `diffusers` (tag adicional), lo que sugiere que el checkpoint puede cargarse tambien a traves de esa libreria, aunque la model card solo documenta un flujo de descarga basico mediante `snapshot_download`. La informacion publicada es escasa en cuanto a arquitectura interna, datos de entrenamiento y benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para text-to-video, segun los tags `diffusers` y `ti2v`; no se detalla en la model card) |
| Parametros totales | 4.999.787.712 (aproximadamente 5.000 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en `safetensors`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (tambien etiquetado `diffusers` y `transformers`) |

Otros datos del Hub: taman~o del repositorio 34,2 GB; 89 descargas; 0 likes; creado el 2025-09-29 y actualizado el 2026-12-27; etiquetas relevantes `ti2v`, `text-to-video`, `endpoints_compatible`, `zenlm`, `hanzo-ai`, `zoo-labs`.

## Arquitectura y entrenamiento
La model card no documenta la arquitectura interna del modelo. Los unicos indicios son los metadatos del Hub: la etiqueta de pipeline `text-to-video`, la etiqueta `ti2v` (text/image a video) y la presencia de `diffusers` entre sus tags, lo que apunta a un modelo generativo basado en difusion, pero no se especifica el tipo de backbone (U-Net, DiT, transformer espaciotemporal u otro), el numero de pasos de muestreo, la resolucion o la duracion de los clips generados.

Tampoco se publican datos sobre el entrenamiento: no se indica el numero de tokens, la composicion del dataset, el uso de refuerzo con feedback humano (RLHF/DPO) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda esta informacion debe considerarse no disponible en la documentacion oficial.

## Capacidades
- Generacion de video a partir de texto en ingles (pipeline `text-to-video`), segun los metadatos del Hub.
- Posible soporte de generacion a partir de imagen y texto (tag `ti2v`), aunque no se documenta el flujo en la model card.
- Etiqueta `endpoints_compatible`: el modelo puede servirse a traves de infraestructura de inferencia compatible con Hugging Face Endpoints.
- Carga via `huggingface_hub.snapshot_download` documentada como ejemplo basico.
- Compatibilidad declarada con `transformers` y `diffusers` como librerias de ejecucion.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio, pensamiento extendido ni funcionalidades conversacionales.
- Cobertura linguistica limitada al ingles.

## Casos de uso
- Prototipado de contenido audiovisual: generar clips cortos a partir de prompts en ingles para validar guiones o storyboards antes de producir con herramientas comerciales, aprovechando la licencia Apache-2.0 que permite uso comercial sin restricciones de atribucion mas alla de la propia licencia.
- Generacion de material de marketing en bucle: crear variaciones de videos de producto o fondos animados para redes sociales a partir de prompts parametrizados, con la ventaja de que el modelo puede alojarse en infraestructura propia (por ejemplo, endpoints compatibles de HF).
- Investigacion en generacion de video: utilizar el checkpoint como linea base abierta para experimentos de difusion, comparando resultados con otros modelos de video de acceso libre, dado su taman~o manejable (aproximadamente 5.000 millones de parametros).
- Generacion de fondos y transiciones para edicion: producir clip cortos que se integren como material B-roll en postproduccion, descargando los pesos via `snapshot_download` y ejecutandolos en un pipeline local con `transformers` o `diffusers`.
- Educacion y formacion en modelos multimodales: servir como ejemplo didactico de un checkpoint de video abierto, con carga directa desde el Hub y sin dependencias de APIs propietarias.
- Integracion en pipelines de datos sinteticos: generar videos sinteticos etiquetados para entrenar clasificadores de video u otros modelos, gracias a la licencia permisiva Apache-2.0.
- Desarrollo de demos interactivas: desplegar una interfaz web sencilla que reciba un prompt y llame al modelo alojado en un endpoint compatible, usando el tag `endpoints_compatible` del Hub.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa basada en el taman~o de pesos (aproximadamente 5.000 millones en `safetensors`, en precision probable de 16 bits, con un repositorio de 34,2 GB), se requeriria del orden de 10 GB o mas de VRAM solo para los pesos, mas el pico de memoria de activaciones del proceso de difusion, que no se documenta.
- GPU recomendadas: no disponible. Por el volumen de pesos se esperaria que el modelo no quepa en GPUs de consumo de gama media, y serian necesarias GPU de datacenter (A100, H100) o consumer de gama alta (RTX 4090, 24 GB) para la generacion en `transformers`/`diffusers`, aunque no hay datos oficiales que lo confirmen.
- Cabe en consumer GPU: no disponible de forma oficial; con un taman~o de aproximadamente 5.000 millones de parametros, seria marginal y dependiente de la precision y de si se aplican optimizaciones de memoria.
- Opciones de despliegue: `transformers` (libreria declarada), `diffusers` (etiqueta del Hub), endpoints compatibles con Hugging Face (`endpoints_compatible`), descarga via `huggingface_hub.snapshot_download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables directamente a modelos de difusion de video).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible: la informacion proporcionada no incluye datos de modelos comparables de text-to-video abiertos ni benchmarks para establecer una comparativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Comparativa |
|---|---|---|---|---|---|
| zenlm/zen-director | ~5.000 millones | no disponible | Apache-2.0 | pesos abiertos en Hugging Face | referencia |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Documentacion tecnica muy escasa: no se describen arquitectura, datos de entrenamiento, resolucion, duracion de clips ni requisitos de hardware, lo que complica evaluar su idoneidad para produccion.
- Solo soporta ingles como idioma; los prompts en castellano u otros idiomas no estan contemplados oficialmente.
- Riesgo de alucinacion visual o inconsistencia temporal inherente a los modelos generativos de video; no se documentan evaluaciones de calidad objetivas.
- No se han publicado estudios de sesgos; los modelos de generacion de video abiertos heredan sesgos de los datos de entrenamiento, y no hay informacion sobre el dataset utilizado.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales (incluir aviso de licencia y NOTICE). No obstante, la presencia de `NOTICE` en el repositorio debe revisarse por si an~ade restricciones adicionales.
- El repositorio ocupa 34,2 GB, lo que puede suponer un coste importante de almacenamiento y descarga para entornos de desarrollo.
- No existe soporte documentado para API de texto conversacional ni agentes; no debe tratarse como un modelo de lenguaje generalista.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/zenlm/zen-director
- Sitio del proyecto Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Coleccion Zen Director en Hugging Face: https://huggingface.co/collections/zenlm/zen-director-video-generation
- LinkedIn de la CEO Antje Worring: https://www.linkedin.com/in/antje-worring/
- LinkedIn del Founding CTO Zach Kelling: https://www.linkedin.com/in/zeekay/
