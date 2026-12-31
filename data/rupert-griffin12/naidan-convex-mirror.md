# Rupert-Griffin12/Naidan-Convex-Mirror

## Resumen

Naidan-Convex-Mirror (凸面镜 · Convex Mirror) es un LoRA especializado en la generación de imágenes de espejos retrovisores convexos de seguridad (los típicos espejos redondos de esquina ciega montados sobre un poste o una columna) con su reflejo distorsionado correspondiente. Lo desarrolla el autor Rupert-Griffin12 dentro de su serie "Naidan", dedicada a encuadres de cámara y efectos ópticos realistas. El repositorio contiene dos variantes de peso único en formato safetensors: una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB).

El problema que resuelve es muy concreto: los modelos base no reproducen de forma fiable la geometría óptica de un espejo convexo, donde el reflejo debe comprimirse y curvarse en el interior del marco mientras el resto de la escena mantiene un desenfoque natural. El LoRA se activa con la palabra clave `convexmirror` y funciona mejor acompañado de un patrón de prompt específico que describe primero el entorno y la posición del espejo, y después el reflejo reducido y deformado.

Es relevante ahora por su enfoque de nicho y su compatibilidad con dos líneas de modelos imagen distintos, Krea 2 y MOSS Image, además de su integración en flujos ComfyUI y su publicación paralela en Civitai. El repositorio ocupa 0,4 GB y se distribuye bajo licencia `mitnc-1.0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion text-to-image; formato diffusion-single-file |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el repositorio solo publica pesos safetensors en las variantes Krea 2 y MOSS Image |
| Idiomas soportados | zh, en (idiomas declarados en los metadatos del repo) |
| Licencia | mitnc-1.0 (declarada como "other" en el campo `license` de la model card) |
| Formato de pesos | safetensors (`convexmirror_krea2--v3498622.safetensors`, `convexmirror_moss--v3510279.safetensors`) |
| Pipeline | text-to-image |
| Libreria | diffusion-single-file |
| Tamano del repositorio | 0,4 GB |
| Palabra clave de activacion | `convexmirror` |
| Fuerza recomendada de LoRA | 0,8–1,0 |
| Versiones publicadas | Krea 2 (234,7 MB) y MOSS Image (148,7 MB) |

## Arquitectura y entrenamiento

Se trata de un LoRA, no de un modelo base. Los archivos publicados son adaptadores de bajo rango en formato safetensors de archivo único (`diffusion-single-file`), pensados para aplicarse sobre checkpoints de difusión text-to-image. El repositorio ofrece dos variantes independientes: una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), lo que indica que el adaptador se entrenó por separado para cada arquitectura base.

No se publican detalles del proceso de entrenamiento: no hay información sobre número de imágenes del dataset, resolución de entrenamiento, hiperparámetros de optimización, ni si se emplearon técnicas como regularización de clase o captions sintéticos. La model card únicamente documenta el patrón de caption utilizado en las imágenes de ejemplo y los ajustes de inferencia que el autor considera reproducibles: en Krea 2, checkpoint `darkbeast5C_K2T_bf16`, 8 pasos, CFG 1, sampler Euler con schedule simple, resolución 1152×1536 y otro LoRA adicional a fuerza 0,3 en los tests; en MOSS Image, checkpoint `pornmasterMoss_mix_v2` (bf16), 35 pasos, CFG 3, sampler er_sde con schedule simple y solo este LoRA activo.

La innovación técnica del adaptador es de dominio: codifica la geometría óptica concreta de un espejo convexo de esquina ciega —reflejo comprimido en el centro del espejo, líneas arquitectónicas curvadas dentro del marco, entorno suavemente desenfocado fuera del mismo— y la vincula a una composición habitual en fotografía urbana (espejo sobre poste metálico o columna interior).

## Capacidades

- Generación text-to-image de espejos retrovisores convexos de seguridad (espejos de esquina ciega) en interiores y exteriores.
- Control de la geometría del reflejo: figura humana completa reducida y curvada dentro del espejo, integrada en una escena amplia.
- Variantes de encuadre: poste metálico con soporte de montaje visible o columna estructural interior.
- Variantes de color de marco: naranja, rojo o gris oscuro.
- Escenarios de fondo: esquinas de calle, curvas rurales, campus, parkings subterráneos, almacenes y pasillos de supermercado.
- Efecto de profundidad de campo: entorno suavemente desenfocado fuera del espejo, como una instantánea tomada al pasar.
- Compatibilidad con dos familias de checkpoints: Krea 2 y MOSS Image, con ajustes de inferencia distintos para cada una.
- Integración en ComfyUI (etiqueta `comfyui`).
- Prompts en inglés (y documentación y ejemplos en chino e inglés).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente: es un adaptador de generación de imagen.

## Casos de uso

- Producción de stock fotográfico urbano: generar imágenes de espejos de seguridad en esquinas y parkings para bancos de imágenes o catálogos de mobiliario urbano, con un patrón de prompt ya documentado por el autor que reduce la iteración.
- Diseño de señalización y seguridad vial: crear ilustraciones de esquinas ciegas y curvas peligrosas con espejos convexos para manuales, carteles o material didáctico de seguridad vial, aprovechando que el modelo reproduce el marco y el soporte de montaje.
- Escenografía y previsualización arquitectónica: generar vistas previas de pasillos de supermercado, almacenes o parkings con espejos de seguridad instalados, para decidir ubicación y encuadre antes del render final.
- Dirección de arte para publicidad: obtener composiciones donde el reflejo comprimido de una figura pequeña en el espejo actúe como punto focal narrativo, con el resto de la escena desenfocado.
- Generación de viñetas y storyboards: crear planos con un motivo visual recurrente (el espejo que revela una figura reflejada) para cómics, libros o presentaciones, usando la versión Krea 2 de 8 pasos para iteración rápida.
- Ilustración para narrativa de terror o suspense: el espejo convexo con reflejo reducido es un recurso clásico de este género; el LoRA permite reproducirlo de forma consistente en una serie de imágenes con la misma lógica óptica.
- Integración en pipelines automatizados de ComfyUI: al ser un adaptador de archivo único con word trigger fijo y fuerza 0,8–1,0, se puede encadenar en grafos que generen variantes por lotes de una misma escena cambiando solo el prompt de entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas objetivas (FID, CLIP score, evaluaciones humanas cuantitativas); únicamente se documentan imágenes de ejemplo y los ajustes de inferencia con los que se produjeron.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica para el LoRA; depende por completo del checkpoint base utilizado. El repositorio pesa 0,4 GB en disco (adaptadores de 234,7 MB y 148,7 MB).
- Al ser un adaptador sobre Krea 2 o MOSS Image, los requisitos reales son los del modelo base con el que se combine, no los del LoRA en sí.
- GPU recomendadas: no especificadas en la información proporcionada; el autor cita ajustes de inferencia (8 pasos en Krea 2, 35 pasos en MOSS Image) pero no hardware.
- Despliegue: ComfyUI (etiqueta explícita) y cualquier runtime capaz de cargar safetensors de difusión; la librería declarada es `diffusion-single-file`.
- Latencia y throughput: no disponibles.
- Los ajustes de ejemplo sugieren que la variante Krea 2 (8 pasos, CFG 1) está pensada para generación rápida, mientras que la variante MOSS Image (35 pasos, CFG 3) privilegia calidad a mayor coste de cómputo; no hay cifras de rendimiento publicadas.

## Comparativa con modelos similares

No se han encontrado resultados de comparativa con otros LoRA de la misma serie o de la misma especialidad (efectos ópticos y espejos) en la información proporcionada. La única comparación documentada internamente es entre las dos variantes publicadas:

| Variante | Tamano | Checkpoint de prueba | LoRA | Pasos | CFG | Sampler · Schedule | Resolucion de prueba |
|---|---|---|---|---|---|---|---|
| Krea 2 | 234,7 MB | `darkbeast5C_K2T_bf16` | 1 | 8 | 1 | Euler · simple | 1152×1536 |
| MOSS Image | 148,7 MB | `pornmasterMoss_mix_v2` | 1 | 35 | 3 | er_sde · simple | no disponible |

No se dispone de comparaciones con otros adaptadores ni con modelos de generación de imagen generalistas.

## Limitaciones y advertencias

- Es un LoRA, no un modelo autónomo: no genera imágenes por sí solo y requiere el checkpoint base correspondiente (Krea 2 o MOSS Image). Usarlo sobre otra arquitectura no está soportado según la documentación.
- La efectividad está condicionada al patrón de prompt del autor: la model card insiste en describir primero el espejo y el entorno y después el reflejo reducido y deformado; fuera de ese esquema el resultado puede degradarse.
- Las figuras pequeñas en el reflejo se consideran más creíbles por el autor, pero no hay evaluaciones cuantitativas que lo confirmen ni anteproyecto de fiabilidad en escenas con varias personas.
- Solo se declaran los idiomas zh y en, y el prompt de ejemplo está en inglés; no hay evidencia de soporte para prompts en otros idiomas.
- La licencia declarada es `mitnc-1.0` (campo `license: other`), con enlace a un archivo LICENSE en el repositorio cuyo texto no se detalla en la información disponible: conviene revisar sus términos antes de uso comercial.
- Los checkpoints base citados en los ejemplos (`darkbeast5C_K2T_bf16`, `pornmasterMoss_mix_v2`) son modelos de terceros sobre los que puede haber restricciones adicionales de licencia.
- Repositorio con muy baja tracción en el momento de la ficha (19 descargas, 1 like, creado el 29 de diciembre de 2026): existe riesgo de que el soporte, la documentación o las actualizaciones sean puntuales.
- Riesgo de alucinación entendido como artefactos visuales: la información proporcionada no documenta fallos concretos, pero tampoco los descarta; no hay evaluación de consistencia geométrica del reflejo.
- No se publican hashes verificados de los pesos en esta ficha; el repositorio ofrece un archivo `SHA256SUMS.txt` que debería comprobarse antes de instalar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Convex-Mirror
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Convex-Mirror/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Convex-Mirror/blob/main/SHA256SUMS.txt
- Descarga Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Convex-Mirror/resolve/main/convexmirror_krea2--v3498622.safetensors?download=true
- Descarga MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Convex-Mirror/resolve/main/convexmirror_moss--v3510279.safetensors?download=true
- Guía del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie cámara y realismo: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera
- Serie espejos y efectos ópticos: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera/camera-optics
- Estadísticas de descarga: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3071410
- Versión Krea 2 en el portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3498622
- Versión MOSS Image en el portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3510279
- Civitai modelo: https://civitai.com/models/3071410
- Civitai Krea 2: https://civitai.com/models/3071410?modelVersionId=3498622
- Civitai MOSS Image: https://civitai.com/models/3071410?modelVersionId=3510279
- Ejemplos MOSS Image: https://civitai.com/images/151708617 · https://civitai.com/images/151708339 · https://civitai.com/images/151708772
- Ejemplos Krea 2: https://civitai.com/images/150896871 · https://civitai.com/images/150896879
