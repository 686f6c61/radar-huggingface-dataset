# Susan2019/Wan2.1-T2V-1.3B

## Resumen

Wan2.1-T2V-1.3B es el modelo de generación de vídeo a partir de texto (text-to-video) de menor tamaño de la familia Wan2.1, desarrollada por Wan-AI (equipo vinculado a Alibaba). Se trata de un modelo de difusión para vídeo con 1.418.996.800 parámetros, diseñado específicamente para poder ejecutarse en GPU de consumo: la model card indica que requiere 8,19 GB de VRAM y que genera un vídeo de 5 segundos a 480P en aproximadamente 4 minutos en una RTX 4090 sin técnicas de optimización como la cuantización.

El modelo forma parte de una suite más amplia que incluye variantes de 14B para text-to-video e image-to-video, y cubre tareas de generación de vídeo, edición de vídeo, texto-a-imagen y vídeo-a-audio. Una de sus características diferenciales es la generación de texto visible en el vídeo, con soporte tanto de chino como de inglés, y el uso de un VAE propio (Wan-VAE) capaz de codificar y decodificar vídeo 1080P de cualquier longitud preservando la información temporal.

La relevancia actual del modelo radica en que ofrece generación de vídeo de calidad comparable a soluciones comerciales cerradas en un formato abierto con licencia Apache 2.0 y requisitos de hardware accesibles, lo que lo convierte en una opción viable para equipos académicos y creadores con recursos computacionales limitados. La ficha corresponde a una réplica alojada por el usuario Susan2019 del repositorio oficial Wan-AI/Wan2.1-T2V-1.3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo (text-to-video) con VAE temporal propio (Wan-VAE); detalles internos del backbone no disponibles |
| Parametros totales | 1.418.996.800 (1,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica directamente; genera clips de 5 segundos a 480P por defecto) |
| Tipos de cuantizacion | no disponible (la model card menciona que el rendimiento de referencia se mide sin cuantización; no se listan formatos cuantizados) |
| Idiomas soportados | Inglés (en) y chino (zh), incluida generación de texto visible en el vídeo en ambos idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

Wan2.1-T2V-1.3B es un modelo de difusión para generación de vídeo condicionada por texto. La model card destaca como componente técnico central el Wan-VAE, un codificador/decodificador de vídeo que puede procesar vídeo 1080P de longitud arbitraria manteniendo la coherencia temporal, lo que sirve de base tanto para vídeo como para imagen. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La familia Wan2.1 se publicó el 25 de febrero de 2025 junto con el código de inferencia y los pesos de los modelos de 1,3B y 14B. La model card indica que el modelo de 1,3B es capaz de generar a 720P, pero que el entrenamiento a esa resolución es limitado y los resultados son menos estables, por lo que recomienda 480P como configuración óptima. No se proporcionan más detalles sobre la arquitectura del denoiser ni sobre el proceso de entrenamiento en la información disponible.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video), con resolución recomendada de 480P y clips de 5 segundos por defecto.
- Generación de texto visible en el vídeo en inglés y chino, característica que la model card señala como la primera en un modelo de vídeo.
- La suite Wan2.1 cubre además image-to-video, edición de vídeo, texto-a-imagen y vídeo-a-audio, aunque esta ficha corresponde al checkpoint T2V-1.3B.
- Codificación y decodificación de vídeo 1080P de longitud arbitraria mediante Wan-VAE, preservando información temporal.
- Condicionamiento multilingüe (en, zh) en el prompt de texto.
- No se mencionan en la información disponible capacidades de tool calling, function calling, agentes o modo de razonamiento, que no aplican a un modelo de difusión de vídeo.

## Casos de uso

- Generación rápida de prototipos de vídeo en equipos con GPU de consumo: el modelo cabe en 8,19 GB de VRAM, por lo que un equipo con una RTX 4090 puede producir clips de 5 segundos a 480P en unos 4 minutos sin cuantización, adecuado para iterar ideas creativas sin infraestructura de centro de datos.
- Creación de contenido para redes sociales: generación de clips cortos a 480P a partir de prompts en inglés o chino, con texto en pantalla integrado en el vídeo, útil para piezas promocionales o cabeceras.
- Investigación académica en generación de vídeo con presupuesto limitado: al ser un modelo abierto de 1,3B con licencia Apache 2.0, sirve como base para experimentos de fine-tuning, ablaciones o comparativas sin necesidad de clústeres multi-GPU.
- Docencia y formación en modelos de difusión: el tamaño reducido y los requisitos de VRAM permiten ejecutar el modelo en aulas o laboratorios con GPU consumer para explicar el funcionamiento de la difusión aplicada a vídeo.
- Generación de material de previsualización en pipelines de producción audiovisual: clips de baja resolución para validar guiones o storyboards antes de renderizar con modelos de 14B o herramientas comerciales.
- Localización de contenido con texto en pantalla: la capacidad de generar texto en inglés y chino permite crear vídeos con rótulos integrados para mercados anglófono y sinófono sin postproducción adicional.
- Pruebas de integración con Diffusers: al estar empaquetado con la librería diffusers y pesos safetensors, puede integrarse en pipelines de Python para experimentar con la API de difusión antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que Wan2.1 supera a modelos open source existentes y a soluciones comerciales en múltiples benchmarks, pero no incluye tablas con métricas concretas (como VBench, FVD o similares) en la información proporcionada. El único dato de rendimiento explícito es que el modelo T2V-1.3B genera un vídeo de 5 segundos a 480P en aproximadamente 4 minutos en una RTX 4090 sin optimizaciones de cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,19 GB según la model card, sin cuantización.
- GPU recomendadas: RTX 4090 como referencia de rendimiento (5 s a 480P en ~4 min); la model card indica compatibilidad con "casi todas las GPU de consumo".
- Cabe en GPU de consumo: sí, con 8,19 GB de VRAM, lo que incluye tarjetas de 12 GB o superiores (RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090) y previsiblemente tarjetas de 8 GB con margen ajustado.
- Opciones de despliegue: el repositorio oficial incluye código de inferencia multi-GPU y una demo Gradio; la integración con Diffusers figura como pendiente en la lista de tareas de la model card original, aunque esta réplica está etiquetada con library_name diffusers. No se mencionan soporte de llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo).
- Latencia y throughput estimados: ~4 minutos por clip de 5 segundos a 480P en RTX 4090 sin optimizar; no se proporcionan datos de throughput para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto/duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.1-T2V-1.3B | 1,3B | 480P recomendado (720P inestable) | clips de 5 s | Apache 2.0 | Hugging Face y ModelScope |
| Wan2.1-T2V-14B | 14B | 480P y 720P | no disponible | Apache 2.0 | Hugging Face y ModelScope |
| Wan2.1-I2V-14B-480P / 720P | 14B | 480P / 720P | no disponible | Apache 2.0 | Hugging Face y ModelScope |

La comparativa se limita a las variantes de la propia familia Wan2.1 documentadas en la model card. No se dispone de datos de benchmarks ni de especificaciones de modelos de terceros (por ejemplo, otros modelos open source de text-to-video) en la información proporcionada, por lo que no se incluyen comparaciones con ellos.

## Limitaciones y advertencias

- La resolución de 720P es inestable en el modelo de 1,3B por entrenamiento limitado a esa resolución; se recomienda 480P para resultados fiables.
- El modelo genera clips de 5 segundos por defecto; no se documenta soporte para vídeos más largos en una sola generación.
- El soporte de idiomas se limita a inglés y chino; no se garantiza calidad con prompts en otros idiomas, incluido el castellano.
- No se dispone de información sobre sesgos del modelo, tasas de alucinación visual ni evaluación de seguridad de contenido en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del repositorio oficial Wan-AI para confirmar condiciones y atribución.
- Esta ficha corresponde a una réplica alojada por el usuario Susan2019 (0 descargas, 0 likes, creada el 30 de diciembre de 2026); para producción se recomienda usar el repositorio oficial Wan-AI/Wan2.1-T2V-1.3B, que incluye el código de inferencia y las instrucciones de instalación.
- La integración con Diffusers y ComfyUI figuraba como pendiente en la lista de tareas de la model card original; verificar el estado actual antes de depender de esas integraciones.
- El tamaño del repositorio es de 17,6 GB, lo que requiere espacio en disco considerable para la descarga.

## Enlaces

- Repositorio en Hugging Face (réplica): https://huggingface.co/Susan2019/Wan2.1-T2V-1.3B
- Repositorio oficial en Hugging Face: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Organización Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- Repositorio GitHub: https://github.com/Wan-Video/Wan2.1
- ModelScope: https://modelscope.cn/organization/Wan-AI
- ModelScope (checkpoint 1.3B): https://www.modelscope.cn/models/Wan-AI/Wan2.1-T2V-1.3B
- Blog: https://wanxai.com
- Discord: https://discord.gg/p5XbdQV7
- Paper: no disponible (la model card lo indica como "Coming soon")
- Demo de vídeo: https://cloud.video.taobao.com/vod/Jth64Y7wNoPcJki_Bo1ZJTDBvNjsgjlVKsNs05Fqfps.mp4
