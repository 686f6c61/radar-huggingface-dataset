# orz99/Vidu-S3

## Resumen

Vidu S3 es una familia de modelos generativos de vídeo en tiempo real desarrollada por Shengshu AI (el equipo detrás de la plataforma Vidu), publicada bajo el identificador `orz99/Vidu-S3` en Hugging Face. Se compone de dos tareas diferenciadas: **Avatar**, que genera un flujo continuo de vídeo de un personaje interactivo con sincronización labial y movimiento corporal, y **Editing**, que transforma en tiempo real una señal de cámara o un vídeo grabado siguiendo prompts de texto e imágenes de referencia. Ambos modelos pueden emitir vídeo 1080p en streaming sobre múltiples GPUs de consumo, según la documentación del autor.

Cada tarea ofrece dos backbones: una variante **Pro** con arquitectura Mixture-of-Experts (MoE) de gran escala y una variante **Mini** densa de menor tamaño, que comparten un refiner específico de tarea. El modelo se distribuye con exportaciones cuantizadas calibradas (W4A8 para Pro, INT8 para Mini) y depende de componentes externos como el encoder de texto T5Gemma, el encoder de vídeo Wan, un decodificador LightVAE propio, un Audio VAE y el encoder de voz wav2vec2 de Meta.

La relevancia de Vidu S3 radica en su enfoque hacia la inferencia en tiempo real con calidad 1080p, un caso de uso tradicionalmente reservado a infraestructura de datacenter. El repositorio tiene un tamaño de 820,6 GB, lo que refleja la magnitud de los pesos publicados. La licencia es la Vidu S3 Community Model License Agreement, de tipo "other", y el acceso a los pesos requiere autenticación en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbones MoE (Pro) y densos (Mini) con refinadores específicos de tarea; pipeline de difusión con VAE (LightVAE), encoder de texto T5Gemma y encoder de vídeo Wan |
| Parametros totales | Avatar Pro: 133B; Avatar Mini: 19B; Editing Pro: 125B; Editing Mini: 12,8B (más refinadores de 13B y 6B) |
| Parametros activos | Avatar Pro: 24B; Editing Pro: 16B (Mini son densos, sin activación dispersa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 calibrada (Pro), INT8 (Mini), INT8 en refinadores |
| Idiomas soportados | no disponible |
| Licencia | vidu-s3-community-model-license-agreement (tipo "other") |
| Formato de pesos | safetensors (librería pytorch; shards indexados por manifest) |

## Arquitectura y entrenamiento

Vidu S3 se organiza en dos pipelines de generación de vídeo condicionados. La rama Avatar combina un backbone (MoE de 133B/24B activos en Pro, denso de 19B en Mini) con un refinador compartido de 13B en INT8, un Audio VAE propio y el encoder de voz wav2vec2 de Meta para sincronizar labios y movimiento corporal con el audio de conducción. La rama Editing emplea un backbone MoE de 125B/16B activos (o denso de 12,8B) con un refinador compartido de 6B, y transforma vídeo de entrada siguiendo prompts textuales e imágenes de referencia manteniendo la moción de la fuente.

Ambas ramas comparten infraestructura: el decodificador LightVAE incluido en el repositorio, el encoder de texto T5Gemma (que requiere aceptar sus términos de acceso por separado) y el encoder de vídeo Wan. La distribución incluye exportaciones cuantizadas calibradas (W4A8 para los backbones Pro, INT8 para Mini y refinadores), lo que sugiere un esfuerzo deliberado por reducir el coste de inferencia en producción. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; el informe técnico en arXiv (2612.05429) es la referencia para esos detalles.

## Capacidades

- Generación de vídeo de avatar en tiempo real con sincronización labial y movimiento corporal a partir de audio de conducción.
- Interacción en directo: el personaje puede recibir instrucciones habladas o escritas y acciones dirigidas durante la sesión.
- Edición de vídeo en tiempo real (vídeo a vídeo) guiada por texto, una o dos imágenes de referencia, o ambas.
- Edición de vídeo offline sobre grabaciones, con prompts y líneas de tiempo de prompts.
- Inserción de imágenes de referencia en momentos concretos de una sesión de avatar o de edición.
- Generación de vídeo a partir de imagen inicial (pipeline declarado: image-to-video).
- Soporte de audio a vídeo (audio-to-video) en la rama Avatar.
- Salida de vídeo 1080p en streaming sobre múltiples GPUs de consumo.
- Integración con S3-Director para generar discurso de conducción y prompts de vídeo o de edición.
- No se documentan capacidades de tool calling, agentes multi-paso ni razonamiento textual; el modelo es específicamente audiovisual.

## Casos de uso

- **Avatares interactivos para atención al cliente**: el modelo Avatar puede mantener un personaje en streaming continuo con lip sync mientras recibe direcciones habladas o escritas, adecuado para asistentes virtuales en kioscos o webs con vídeo en directo.
- **Presentadores virtuales para formación corporativa**: generar un presentador que lea un guion y ejecute acciones dirigidas (por ejemplo, señalar objetos o cambiar de vestuario) permite producir material formativo sin rodaje.
- **Edición de vídeo en directo para creadores de contenido**: la rama Editing transforma una señal de cámara en tiempo real cambiando vestuario, atrezzo o entorno mediante prompts de texto e imágenes de referencia, útil para streams con efectos aplicados en vivo.
- **Postproducción rápida de vídeo grabado**: el modo offline de Editing permite sustituir prendas, micrófonos o fondos en un vídeo existente respetando la moción original, reduciendo el coste frente a efectos de VFX tradicionales.
- **Doblaje y localización con preservación de gesto**: usando Avatar con audio de conducción en otro idioma, se puede regenerar el vídeo de un hablante con sincronización labial en la nueva lengua manteniendo el movimiento corporal.
- **Prototipado de experiencias interactivas**: estudios y equipos de producto pueden desplegar un avatar reactivo en una demo web para validar mecánicas de conversación audiovisual antes de invertir en producción.
- **Publicidad personalizada a escala**: combinando imágenes de referencia de producto con prompts, Editing puede adaptar un mismo metraje a distintas variantes de campaña sin rehacer el rodaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 820,6 GB; la descarga selectiva por backbone, refinador y VAEs reduce el espacio necesario, pero los backbones Pro en W4A8 siguen siendo de gran tamaño (133B y 125B parámetros totales).
- VRAM estimada: no disponible de forma explícita. Por el tamaño de los pesos, los backbones Pro cuantizados a W4A8 requieren del orden de decenas de GB por componente, y el pipeline completo (backbone + refinador + VAEs + encoders) excede con claridad la capacidad de una única GPU de consumo.
- El autor afirma que ambos modelos pueden emitir 1080p en tiempo real sobre **múltiples GPUs de consumo**, lo que implica despliegue multi-GPU; no se especifican modelos concretos (RTX 4090, A100, H100) en la información disponible.
- Las variantes Mini (19B y 12,8B densos, INT8) son las opciones realistas para hardware más modesto, aunque tampoco se detalla el mínimo exacto de VRAM.
- Opciones de despliegue: el repositorio incluye código de inferencia propio (GitHub `shengshu-ai/Vidu-S3`) con un modo Studio y un CLI offline; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor declara streaming 1080p en tiempo real, pero no se publican cifras de latencia por token, FPS ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vidu S3 (Avatar Pro / Editing Pro) | 133B / 24B activos y 125B / 16B activos | no disponible | Vídeo generativo en tiempo real (avatar y edición) | Comunidad Vidu S3 ("other") | Pesos en HF con acceso autenticado |
| Vidu S3 (Mini) | 19B y 12,8B densos | no disponible | Igual, variante reducida | Comunidad Vidu S3 ("other") | Pesos en HF con acceso autenticado |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos suficientes sobre modelos competidores de la misma categoría (generación de vídeo en tiempo real con avatar y edición) para establecer una comparación rigurosa de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- **Licencia restrictiva**: la Vidu S3 Community Model License Agreement es de tipo "other"; es imprescindible revisar sus términos antes de cualquier uso comercial, ya que puede imponer condiciones sobre despliegue, atribución o redistribución.
- **Acceso condicionado**: la descarga de pesos requiere una cuenta de Hugging Face con permiso de acceso, y el encoder T5Gemma exige aceptar sus propios términos de acceso por separado.
- **Dependencias externas**: el pipeline depende de T5Gemma, el encoder de vídeo Wan y wav2vec2 de Meta, cada uno con su propia licencia y posibles restricciones.
- **Riesgo de alucinación visual**: como modelo generativo de vídeo, puede producir artefactos, inconsistencias temporales o movimientos no realistas, especialmente en escenas complejas o con referencias ambiguas.
- **Sesgos**: no se documentan evaluaciones de sesgo; al ser un modelo entrenado sobre datos audiovisuales no especificados, es previsible que reproduzca sesgos de apariencia, género o etnia presentes en el corpus.
- **Idiomas**: no se especifican los idiomas soportados, lo que limita la planificación de despliegues multilingües.
- **Coste de infraestructura**: los backbones Pro en W4A8, junto con refinadores de 13B y 6B, implican un despliegue multi-GPU; el modo en tiempo real no es viable en una sola GPU de consumo.
- **Madurez**: el repositorio registra 0 descargas y 0 likes en el momento de la ficha, y el enlace a ModelScope figura como pendiente, lo que sugiere un ecosistema aún en consolidación.
- **Contexto no especificado**: no se publica la longitud de contexto ni la resolución temporal máxima, lo que dificulta estimar el comportamiento en sesiones largas.

## Enlaces

- Hugging Face: https://huggingface.co/orz99/Vidu-S3
- Repositorio alternativo en HF citado en la model card: https://huggingface.co/GensPI/Vidu-S3
- Informe técnico (arXiv): https://arxiv.org/abs/2612.05429
- Código de inferencia (GitHub): https://github.com/shengshu-ai/Vidu-S3
- Licencia: https://huggingface.co/GensPI/Vidu-S3/blob/main/LICENSE
- Web de Avatar: https://www.vidu.com/vidu-stream/avatar
- Web de Editing: https://www.vidu.com/vidu-stream/editing
- Documentación API Avatar: https://platform.vidu.com/vidu-stream/doc/s2-avatar/realtime/quick-start
- Documentación API Editing: https://platform.vidu.com/vidu-stream/doc/s2-editing/quick-start
- Términos de acceso de T5Gemma: https://huggingface.co/google/t5gemma-9b-9b-prefixlm-it
