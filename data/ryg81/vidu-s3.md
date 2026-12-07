# ryg81/Vidu-S3

## Resumen

Vidu S3 es una familia de modelos generativos de vídeo en tiempo real desarrollada por Shengshu Technology (plataforma Vidu), publicada en Hugging Face bajo el identificador `ryg81/Vidu-S3`. No es un modelo de lenguaje: es un sistema de generación y edición de vídeo condicionado por imagen, audio y texto, orientado a dos tareas concretas: generación de avatares interactivos con sincronización labial y movimiento corporal, y edición de vídeo en tiempo real (video-to-video) guiada por prompts de texto y/o imágenes de referencia.

La familia se organiza en cuatro backbones con refinadores específicos por tarea. Avatar Pro es un Mixture of Experts de 133B parámetros totales con 24B activos; Avatar Mini es un modelo denso de 19B. Editing Pro es un MoE de 125B totales con 16B activos, y Editing Mini es un denso de 12,8B. Los pesos publicados están cuantizados (W4A8 calibrado en los Pro, INT8 en los Mini), lo que permite streaming a 1080p sobre múltiples GPU de consumo según el informe técnico.

Su relevancia radica en la combinación de generación de vídeo de alta resolución con latencia de tiempo real y control multimodal interactivo (audio, texto e imágenes de referencia intercambiables durante la sesión), algo poco habitual en modelos de vídeo open weights. El repositorio ocupa 820,6 GB y el acceso a los pesos requiere autenticación y aceptación de la licencia comunitaria y de los términos de T5Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbones de difusión/generativos con refinador compartido por tarea; MoE en variantes Pro, denso en Mini. Codificador de texto T5Gemma, codificador de vídeo Wan, decodificador LightVAE, Audio VAE y codificador de voz wav2vec2 (Meta) |
| Parametros totales | 133B (Avatar Pro), 19B (Avatar Mini), 125B (Editing Pro), 12,8B (Editing Mini); refinador Avatar 13B, refinador Editing 6B |
| Parametros activos | 24B (Avatar Pro), 16B (Editing Pro); no aplica en Mini (densos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 calibrado (Pro), INT8 (Mini y refinadores) |
| Idiomas soportados | no disponible |
| Licencia | Vidu S3 Community Model License Agreement (licencia "other", con requisitos de acceso) |
| Formato de pesos | safetensors (shards indexados; librería pytorch) |

## Arquitectura y entrenamiento

La información disponible describe la arquitectura a nivel de componentes, no de capas. Cada tarea (Avatar, Editing) cuenta con un backbone propio (Pro en configuración MoE, Mini denso) y un refinador compartido entre Pro y Mini de la misma tarea: 13B INT8 para Avatar y 6B INT8 para Editing. El pipeline integra el codificador de texto T5Gemma, el codificador de vídeo Wan, un decodificador LightVAE propio, y en el caso de Avatar un Audio VAE junto con el codificador de voz wav2vec2 de Meta para el condicionamiento por audio. El modelo S3-Director, mencionado en la model card, genera el habla conductora y los prompts de vídeo o edición a partir de texto e imágenes de referencia.

Los pesos se distribuyen ya cuantizados: W4A8 calibrado para los backbones Pro e INT8 para los Mini y los refinadores. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El informe técnico en arXiv (2612.05429) es la referencia indicada para los detalles de entrenamiento y del setup de inferencia en tiempo real.

## Capacidades

- Generación de vídeo de avatar con sincronización labial y movimiento corporal a partir de un retrato inicial y audio conductor.
- Dirección interactiva del avatar mediante habla o texto durante la sesión, con incorporación de imágenes de referencia en tiempo real.
- Edición de vídeo en tiempo real (video-to-video) sobre cámara en directo o vídeo grabado, siguiendo el movimiento de la fuente.
- Edición guiada por texto, por una o dos imágenes de referencia, o por combinación de ambas; las referencias pueden sustituirse durante la sesión.
- Generación de prompts de edición y de habla conductora mediante el componente S3-Director.
- Streaming a 1080p en tiempo real sobre múltiples GPU de consumo, según el informe técnico.
- Inferencia offline además de la modalidad en tiempo real, con soporte de líneas de tiempo de prompts.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso ni procesamiento de lenguaje general.

## Casos de uso

- Atención al cliente con agente virtual: Avatar Pro puede generar un personaje interactivo con sincronización labial a partir de audio en tiempo real, adecuado para interfaces conversacionales donde la latencia y la expresividad facial importan.
- Creación de contenido para streaming: Avatar Mini (19B denso, INT8) permite desplegar un avatar en directo sobre GPU de consumo para emisiones en vivo con dirección por texto o voz.
- Doblaje y localización de vídeo: la variante Editing puede transformar la apariencia del hablante y sincronizar labios sobre el vídeo original, útil para adaptar contenido a otros idiomas o presentadores.
- Pruebas de vestuario y utilería en producción audiovisual: Editing Pro acepta imágenes de referencia para cambiar ropa, props o entorno manteniendo el movimiento de la fuente, lo que agiliza previsualizaciones.
- Telepresencia y videollamadas aumentadas: el modo de edición en tiempo real sobre cámara permite aplicar cambios de apariencia o escenario durante una retransmisión sin postproceso.
- Prototipado de experiencias interactivas: la combinación de Avatar con referencias intercambiables en sesión sirve para construir demos de personajes virtuales que reaccionan a instrucciones del usuario.
- Edición offline por lotes: el CLI permite procesar vídeos grabados con prompts y referencias, integrable en pipelines de postproducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona la capacidad de streaming a 1080p en tiempo real sobre múltiples GPU de consumo, sin cifras de latencia, throughput ni métricas de calidad, que se remiten al informe técnico en arXiv.

## Requisitos de hardware

- El repositorio completo ocupa 820,6 GB; la descarga selectiva por backbone, refinador y VAE reduce el espacio necesario, pero los backbones Pro (133B y 125B en W4A8) siguen siendo muy voluminosos.
- VRAM estimada: no disponible de forma explícita. Los backbones MoE Pro en W4A8 requieren presumiblemente múltiples GPU; los Mini densos en INT8 (19B y 12,8B) son los candidatos a hardware de consumo.
- La model card afirma que ambos modelos pueden hacer streaming a 1080p en tiempo real sobre múltiples GPU de consumo, sin especificar modelos concretos (A100, H100, RTX 4090, etc.).
- Opciones de despliegue: el repositorio incluye código de inferencia propio en GitHub (Studio y CLI offline), no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a un modelo de vídeo de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada; se remiten al informe técnico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tiempo real | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vidu S3 (Avatar Pro / Mini) | 133B MoE (24B activos) / 19B denso | no disponible | Sí, 1080p | Comunitaria Vidu S3 | Pesos en HF con acceso restringido |
| Vidu S3 (Editing Pro / Mini) | 125B MoE (16B activos) / 12,8B denso | no disponible | Sí, 1080p | Comunitaria Vidu S3 | Pesos en HF con acceso restringido |
| Alternativas de generación de vídeo open weights | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos verificables sobre modelos comparables de la misma categoría (generación y edición de vídeo en tiempo real con avatares), por lo que la comparación cuantitativa se marca como no disponible.

## Limitaciones y advertencias

- Acceso restringido: la descarga requiere iniciar sesión con una cuenta autorizada y aceptar los términos de acceso de T5Gemma, además de la licencia comunitaria de Vidu S3.
- Licencia "other" (Vidu S3 Community Model License Agreement): es imprescindible revisar sus términos antes de cualquier uso comercial; no es una licencia open source estándar.
- El modelo está diseñado exclusivamente para generación y edición de vídeo; no debe emplearse como modelo de lenguaje ni para tareas de razonamiento textual.
- Riesgo de artefactos y alucinaciones visuales: como modelo generativo de vídeo, puede producir inconsistencias de identidad, movimiento o sincronización labial, especialmente en sesiones largas o con referencias cambiantes.
- Sesgos: no se documentan en la información disponible, pero los modelos de avatares y edición facial pueden heredar sesgos de representación de los datos de entrenamiento.
- Idiomas soportados no especificados; el rendimiento de sincronización labial puede variar según el idioma del audio conductor.
- Requisitos de hardware elevados: los backbones Pro en MoE no son viables en una sola GPU de consumo, y el tamaño del repositorio complica el despliegue en entornos con almacenamiento limitado.
- La cuantización W4A8 e INT8 puede degradar la calidad frente a los pesos sin cuantizar, que no se ofrecen en este repositorio.
- No hay información pública sobre límites de duración de sesión, resolución distinta de 1080p ni métricas de estabilidad temporal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryg81/Vidu-S3
- Repositorio referenciado en la model card: https://huggingface.co/GensPI/Vidu-S3
- Licencia: https://huggingface.co/GensPI/Vidu-S3/blob/main/LICENSE
- Informe técnico (arXiv): https://arxiv.org/abs/2612.05429
- Código de inferencia (GitHub): https://github.com/shengshu-ai/Vidu-S3
- Quick start en GitHub: https://github.com/shengshu-ai/Vidu-S3#quick-start
- CLI offline: https://github.com/shengshu-ai/Vidu-S3#run-offline-with-the-cli
- Web de Avatar: https://www.vidu.com/vidu-stream/avatar
- Web de Editing: https://www.vidu.com/vidu-stream/editing
- Documentación API Avatar: https://platform.vidu.com/vidu-stream/doc/s2-avatar/realtime/quick-start
- Documentación API Editing: https://platform.vidu.com/vidu-stream/doc/s2-editing/quick-start
- Términos de acceso de T5Gemma: https://huggingface.co/google/t5gemma-9b-9b-prefixlm-it
- Índice de checkpoints: model_index.json (incluido en el repositorio)
- ModelScope: enlace pendiente según la model card
