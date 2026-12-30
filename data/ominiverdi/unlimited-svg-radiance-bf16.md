# ominiverdi/unlimited-svg-radiance-bf16

## Resumen

`ominiverdi/unlimited-svg-radiance-bf16` es una conversión comunitaria de los pesos de `baidu/Unlimited-SVG` a un único contenedor `.rad` en BF16 para el motor de inferencia Radiance. No es un modelo nuevo: reproduce el checkpoint de Baidu con el perfil Unlimited-SVG de la arquitectura `unlimitedocr` y el DeepEncoder configurado con vista global fija de 2048 y rejilla de 128 parches. El modelo original resuelve la generación automática de gráficos vectoriales SVG a partir de una imagen de entrada, mediante un pipeline `image-text-to-text` con prompt de tipo "SVG:".

La relevancia de esta publicación es de infraestructura más que algorítmica: empaqueta en un solo archivo una ventana de contexto de 32768 tokens y un vocabulario de 128827 tokens, con 6,21 GiB de pesos (contenedor de 6,3 GiB), y proporciona el chat template y la configuración de servido necesarios para ejecutarlo en Radiance. Está pensado y probado para hardware AMD Strix Halo (`gfx1151`) con memoria unificada.

La advertencia principal es que el Radiance upstream 2.14.0 no soporta aún Unlimited-SVG (solo Unlimited-OCR), por lo que el contenedor requiere un parche comunitario que todavía está en curso de portado. Asimismo, la conversión solo cubre el checkpoint y el template: no incluye receta de cuantización, no se ha validado calidad fuera de una única configuración AMD y la licencia MIT original con atribución a Baidu se conserva íntegra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `unlimitedocr` (perfil Unlimited-SVG, DeepEncoder con vista fija 2048 y rejilla de 128 parches) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32768 tokens |
| Tipos de cuantizacion | BF16 (conversión sin receta de cuantización; todos los pesos en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT (Copyright (c) 2026 Baidu; Radiance bajo Apache-2.0) |
| Formato de pesos | Contenedor `.rad` (Radiance); tensores escritos: 1969 |

## Arquitectura y entrenamiento

La arquitectura heredada del checkpoint original es `unlimitedocr`, con el perfil Unlimited-SVG activado y un DeepEncoder configurado con vista global fija de 2048 y rejilla de 128 parches. El checkpoint pesa 6,21 GiB en BF16 y declara un vocabulario de 128827 tokens y una ventana de contexto máxima de 32768 tokens. El empaquetado es un contenedor único `.rad` generado con la herramienta `rad-convert` a partir del snapshot de Hugging Face de `baidu/Unlimited-SVG`, con `--max-ctx 32768` y chat template externo (`chat-template.jinja`); el propio contenedor no incluye el template incrustado y debe pasarse mediante `override-chat-template`.

No se dispone de información sobre composición del dataset de entrenamiento, número de tokens vistos, uso de RLHF/DPO ni innovaciones técnicas adicionales en la información proporcionada para el modelo original ni para esta conversión. El proceso aquí documentado es estrictamente una conversión de pesos: los 1969 tensores se han volcado en BF16 sin cuantizar, con SHA-256 `afef50d90bddf74783890dcd12521591d9b190e5681436e78652baebcee02769` y fecha de conversión 2026-12-08.

## Capacidades

- Generación de código SVG a partir de imágenes (`image-to-svg`, pipeline `image-text-to-text`), usando el prompt de texto `" SVG:"` tras la imagen.
- Conversión de diagramas, iconos y gráficos rasterizados a gráficos vectoriales editables (no disponible: detalle sobre fidelidad máxima de reconstrucción).
- Comprensión de imagen mediante el DeepEncoder a 2048 de vista global (no disponible: capacidades de segmentación, OCR o grounding adicionales).
- Ventana de contexto de 32768 tokens, que permite introducir prompts extensos o instrucciones de estilo detalladas junto a la imagen.
- Servido compatible con el API de chat estilo OpenAI en Radiance (`messages`, `max_tokens`, `temperature`), con `temperature: 0` recomendado en la configuración de ejemplo.
- Multilingüe: no disponible.
- Tool calling / function calling: no disponible.
- Modo pensamiento o etiquetas `think`: no disponible.

## Casos de uso

- Vectorización de logotipos e iconos de marca: se envía la imagen rasterizada con el prompt `" SVG:"` y el modelo devuelve marcado SVG editable, lo que permite regenerar escalas sin pérdida en aplicaciones de diseño gráfico y sistemas de diseño.
- Reconstrucción de diagramas técnicos y esquemáticos: a partir de capturas de diagramas de bloques o esquemas eléctricos, el modelo produce SVG que puede versionarse en Git junto al código y editarse en herramientas vectoriales.
- Automatización de ilustraciones para documentación: en un pipeline de CI, se generan activos SVG desde capturas de pantallas o diagramas de arquitectura y se validan sintácticamente antes de incluirlos en un sitio web o en documentación técnica.
- Sustitución de bitmaps en interfaces de usuario: conversión de gráficos rasterizados de baja resolución a SVG para incorporarlos a aplicaciones web o a sistemas de componentes, reduciendo peso y facilitando el escalado.
- Extracción de estructura gráfica de figuras científicas: charts y gráficos de barras o líneas de publicaciones se convierten a SVG para revisión editorial, recoloreado o corrección de etiquetas.
- Procesamiento de mapas y planos: dado un plano esquemático, el modelo puede devolver vectorial el contorno; útil en herramientas de impresión a gran formato donde el raster no escala.
- Integración en entornos de memoria unificada: al caber en un contenedor BF16 de 6,3 GiB, el modelo se puede ejecutar en estaciones AMD Strix Halo (`gfx1151`) con memoria compartida, lo que permite un flujo de trabajo local sin GPU dedicada de gran VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el contenedor ocupa 6,3 GiB en disco y los pesos pesan 6,21 GiB en BF16; hay que sumar la memoria del activo DeepEncoder de vista global 2048 y la caché KV de la ventana de 32768 tokens, por lo que el requisito real es superior a los 6,3 GiB de pesos.
- GPU recomendadas: entorno probado en AMD Strix Halo (`gfx1151`); no se han documentado pruebas en NVIDIA A100, H100 o RTX 4090.
- Cabe en GPU consumer: no disponible (no se ha dado información sobre RTX 4090, 3090 o similares); el tamaño del contenedor y el pase de visión a 2048 hacen que encaje cómodamente en GPUs con 24 GB o más en BF16, pero no hay validación publicada.
- Opciones de despliegue: servidor Radiance (`radiance --config config.example.yaml --check` y después `radiance --config config.example.yaml`). No se ha probado vLLM, llama.cpp, Ollama ni TGI. En `gfx1151` la configuración probada usó `kernels: halo:generic` en la sección `server:`.
- Requisitos de software: una compilación de Radiance con soporte para Unlimited-SVG (el Radiance upstream 2.14.0 solo lista Unlimited-OCR), el contenedor `.rad` y `chat-template.jinja` pasado mediante `override-chat-template`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura / parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `ominiverdi/unlimited-svg-radiance-bf16` | `unlimitedocr`, perfil Unlimited-SVG, BF16 | 32768 | MIT | Hugging Face, único contenedor `.rad` | Requiere parche comunitario de Radiance; 0 descargas, 0 likes en la fecha de consulta |
| `baidu/Unlimited-SVG` | `unlimitedocr`, perfil Unlimited-SVG | no disponible en esta ficha | MIT | Hugging Face, checkpoint original | Modelo base; pesos originales, sin conversión |
| `baidu/Unlimited-OCR` | `unlimitedocr` (perfil OCR) | no disponible en esta ficha | no disponible en esta ficha | Soportado en Radiance 2.14.0 upstream | Tarea distinta (OCR frente a generación SVG) |
| Otros modelos `image-to-svg` (p. ej. VTracer) | No es un modelo neuronal, algoritmo de trazado | no aplica | no disponible | Disponible | No hay comparación de parámetros publicada en la información proporcionada |

## Limitaciones y advertencias

- Requiere el parche comunitario de Radiance para Unlimited-SVG hasta que se integre en upstream; el contenedor no carga en el Radiance 2.14.0 estándar, que solo soporta Unlimited-OCR. El portado del parche a 2.14.0 está en curso y aún no se ha publicado enlace a la rama.
- Probado en una única configuración AMD Strix Halo (`gfx1151`); no hay validación en NVIDIA ni en otros aceleradores.
- No se garantiza ni la calidad ni la velocidad de salida; hay que verificar los resultados para cada caso de uso.
- Tamaños de imagen fuera de la vista global fija de 2048 no están cubiertos por la conversión; los activos más grandes pueden requerir redimensionado u otros pipelines.
- Riesgo de alucinación y sesgos: no se ha publicado evaluación de sesgos ni métricas de fidelidad; al tratarse de un modelo de generación de SVG, los atributos inventados o fuera de vocabulario de color/información pueden aparecer.
- Idiomas soportados: no declarados; no se garantiza la comprensión de instrucciones en castellano en esta conversión.
- Licencia MIT de Baidu preservada en `LICENSE` con atribución; Radiance es Apache-2.0. El repositorio solo contiene pesos convertidos, plantilla, configuración y muestras sintéticas, no código adicional.
- El chat template debe indicarse explícitamente (`override-chat-template`), ya que el `.rad` publicado no lo incluye integrado; si se omite, las peticiones fallarán o darán salida anómala.
- Repositorio con 0 descargas y 0 likes en la fecha de creación; trazabilidad de la conversión documentada solo mediante SHA-256 y la orden `rad-convert` de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/ominiverdi/unlimited-svg-radiance-bf16
- Modelo base original: https://huggingface.co/baidu/Unlimited-SVG

No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
