# zeekay/zen-director

## Resumen

Zen Director (`zeekay/zen-director`) es un checkpoint de generación de vídeo y modelos del mundo, etiquetado con el pipeline `text-to-video`, que forma parte de la suite multimodal Zen LM. El modelo canónico es `zenlm/zen-director`, desarrollado conjuntamente por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation (organización 501(c)(3)). Esta variante concreta es un fork de investigación personal de Zach Kelling (zeekay), etiquetado como "Zach Kelling (zeekay) Research Edition", derivado por ajuste fino (*finetune*) del checkpoint maestro.

El modelo se publica con licencia Apache-2.0 y pesos en formato safetensors dentro de un repositorio de 34,2 GB, orientado a la generación de vídeo a partir de texto. Su relevancia radica en ser un peso abierto de la categoría text-to-video con licencia permisiva, lo que permite su uso comercial y su integración en flujos de trabajo con `transformers` y `diffusers`. La información pública disponible es escasa: la model card no detalla arquitectura interna, número de parámetros, longitud de contexto ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generación de vídeo text-to-video, librería `transformers`/`diffusers`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del modelo: no se indica si se trata de un transformer de difusión, un modelo híbrido, ni el número de parámetros o capas. Los metadatos únicamente identifican la modalidad como `text-to-video` y el ecosistema de ejecución como `transformers`, con soporte de `diffusers` en las etiquetas. El modelo base declarado es `zenlm/zen-director`, y esta variante es un ajuste fino del mismo, sin que se detallen los datos, el número de tokens, la composición del dataset ni si se emplearon técnicas de refuerzo o preferencia (RLHF/DPO).

Tampoco se documentan innovaciones técnicas concretas (decodificación especulativa, atención lineal, esquemas de difusión latente, etc.). Todo lo relativo a entrenamiento, datos y proceso de ajuste debe considerarse **no disponible** a partir de la información proporcionada.

## Capacidades

- Generación de vídeo a partir de texto (pipeline `text-to-video`).
- Modelo del mundo (*world-model*) según la descripción de la suite Zen LM.
- Ejecución mediante la librería `transformers` y compatibilidad con `diffusers`.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas).
- Soporte idiomático limitado al inglés.
- Capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio o modo de pensamiento: no disponibles en la información proporcionada.

## Casos de uso

- Generación de clips de vídeo a partir de descripciones textuales para prototipado creativo: el modelo recibe un prompt en inglés y produce vídeo, lo que permite iterar ideas visuales sin equipo de rodaje.
- Creación de material de previsualización (*previz*) en producción audiovisual: útil para validar guiones o storyboards antes de la producción real.
- Generación de contenido para redes sociales y marketing: clips cortos a partir de texto para campañas, aprovechando la licencia Apache-2.0 que permite uso comercial.
- Investigación en modelos del mundo y generación de vídeo: al ser pesos abiertos, sirve como base para experimentación académica y ajustes finos.
- Integración en pipelines de datos sintéticos: generación de vídeo etiquetado para entrenar otros modelos de visión.
- Demostraciones y aplicaciones interactivas: al ser compatible con endpoints y `transformers`, puede desplegarse detrás de una API para generar vídeo bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 34,2 GB en safetensors, lo que da una cota inferior del almacenamiento necesario para los pesos en precisión completa.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los pesos (34,2 GB), la inferencia en precisión nativa requiere previsiblemente más de 34 GB de VRAM, y menos si se aplica cuantización (no documentada).
- GPU recomendadas: no disponibles en la información proporcionada; por el volumen de pesos, GPUs de centro de datos (A100/H100 de 80 GB) serían las candidatas razonables, pero el dato no está confirmado.
- GPU de consumo: no disponible; un repositorio de 34,2 GB no cabe en GPUs de consumo de 24 GB (RTX 4090) sin cuantización no documentada.
- Opciones de despliegue: `transformers` (librería principal) y `diffusers` (según etiquetas); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeekay/zen-director | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| zenlm/zen-director (base) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (modelo canónico) |
| Alternativas text-to-video | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos de la misma categoría; la información proporcionada no incluye benchmarks ni especificaciones de terceros.

## Limitaciones y advertencias

- Información técnica muy limitada: no se documentan arquitectura, parámetros, contexto ni datos de entrenamiento, lo que dificulta evaluar su idoneidad en producción.
- Idioma: solo inglés; los prompts en castellano u otros idiomas no están soportados oficialmente.
- Sesgos conocidos: no disponibles, pero al ser un modelo generativo de vídeo entrenado con datos no documentados, cabe esperar sesgos de representación no medidos.
- Riesgo de alucinación visual: como todo modelo generativo text-to-video, puede producir contenido incoherente o no fiel al prompt.
- Repositorio con 0 descargas y 0 likes: se trata de un fork de investigación personal, sin validación comunitaria ni mantenimiento garantizado.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio por si hay atribuciones adicionales.
- Al ser un *finetune* de un modelo base, hereda las limitaciones del checkpoint `zenlm/zen-director`, no documentadas aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zeekay/zen-director
- Modelo base: https://huggingface.co/zenlm/zen-director
- Colección Zen Director: https://huggingface.co/collections/zenlm/zen-director-video-generation
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Sitio de Zach Kelling: https://zeekay.io
- Blog de Zach Kelling: https://blog.zeekay.io
- LinkedIn de Zach Kelling: https://www.linkedin.com/in/zeekay/
- LinkedIn de Antje Worring: https://www.linkedin.com/in/antje-worring/
