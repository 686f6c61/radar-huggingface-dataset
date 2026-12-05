# TheBurgstall/VR-360-Outpaint-LTX2.3-IC-LoRA

## Resumen

VR-360-Outpaint 1.0 es un adaptador LoRA de tipo IC-LoRA (image-conditioning LoRA para video-to-video) que convierte un vídeo plano en un vídeo equirectangular de 360 grados mediante outpainting. Lo desarrolla TheBurgstall (Burgstall Labs Oy) y se construye sobre el modelo base `Lightricks/LTX-2.3-22B` de Lightricks, un modelo de difusión de vídeo de 22.000 millones de parámetros. El adaptador no es un modelo completo: son tres checkpoints de aproximadamente 1,3 GB cada uno que se cargan sobre el base mediante el pipeline `video_to_video` de LTX-2.

El problema que resuelve es concreto: a partir de metraje plano (por ejemplo, una grabación convencional de una acción o un plano de oficina) genera el resto de la esfera visual para producir un vídeo inmersivo reproducible en visores de realidad virtual. La innovación clave es el uso de una proyección gnomónica inversa: el vídeo plano se proyecta sobre el lienzo equirectangular en su posición angular y campo de visión reales, de modo que el modelo solo tiene que completar el resto de la esfera de forma coherente con esa ventana conocida, en lugar de aprender simultáneamente el mapeo esférico y el outpainting.

Es relevante ahora porque la generación de contenido inmersivo 360 sigue siendo un cuello de botella costoso (requiere rigs de cámaras especiales o stitching manual), y este adaptador permite reutilizar metraje plano existente. La versión 1.0 se publicó en julio de 2026 bajo licencia no comercial, con licencias comerciales gestionadas por Burgstall Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (IC-LoRA) sobre modelo de difusión de vídeo LTX-2.3; condicionamiento video-to-video |
| Parametros totales | No disponible para el adaptador; modelo base LTX-2.3-22B con 22.000 millones de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en safetensors, ~1,3 GB cada uno) |
| Idiomas soportados | No disponible (modelo de vídeo; sin soporte de texto multilingüe declarado) |
| Licencia | ltx-2-community-license-with-burgstall-additional-terms (no comercial en v1.0; licencia comercial aparte) |
| Formato de pesos | safetensors (tres checkpoints: step 5000, 7000 y 9000) |

## Arquitectura y entrenamiento

El adaptador es un IC-LoRA que se aplica sobre el modelo base LTX-2.3-22B de Lightricks a través del pipeline `video_to_video`. La arquitectura subyacente es un modelo de difusión de vídeo (no se detalla en la información disponible si es transformer puro o híbrido). El adaptador introduce condicionamiento por imagen/vídeo: recibe el fotograma proyectado sobre el lienzo equirectangular y aprende a completar las regiones desconocidas de la esfera.

El entrenamiento se realizó sobre un dataset privado y curado de vídeo 360, con metraje de origen bajo licencias Creative Commons Attribution y registros de licencia archivados. No se especifica el número de tokens, horas de vídeo ni si hubo etapas de RLHF o DPO (poco habituales en modelos de difusión de vídeo). La innovación técnica destacable es la proyección gnomónica inversa, desarrollada por el autor en abril de 2026, que fija la posición angular y el campo de visión del vídeo plano sobre la esfera antes de la difusión; el node pack ComfyUI-VR-Outpaint-Tools realiza esta proyección e incluye estimación automática de FOV mediante GeoCalib.

## Capacidades

- Outpainting de vídeo equirectangular 360: completa las regiones desconocidas de la esfera a partir de un vídeo plano proyectado.
- Generación de vídeo inmersivo reproducible en VR (VR360, VR180 y Domemaster según los servicios de Burgstall Labs).
- Condicionamiento video-to-video mediante IC-LoRA sobre LTX-2.3.
- Palabra de activación `equirectangular` y un único prompt de caption soportado: `360 degree equirectangular panorama, high quality, detailed`.
- Resolución de trabajo de 1920×960, 121 fotogramas a 24 fps.
- Estimación automática de campo de visión del metraje plano mediante el nodo GeoCalib del node pack.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio o texto.

## Casos de uso

- Producción de contenido VR a partir de metraje plano: grabar con una cámara convencional y generar la esfera completa para publicar experiencias inmersivas en plataformas de vídeo 360, evitando rigs de múltiples cámaras.
- Turismo y bienes raíces: convertir recorridos planos de interiores u oficinas en visitas 360 navegables para portales inmobiliarios o promoción turística.
- Publicidad inmersiva: generar anuncios 360 para campañas en visores VR o vídeo esférico en redes, partiendo de un plano de producto o de acción.
- Deporte y eventos: transformar tomas planas de skate, carreras u otras acciones en clips esféricos para difusión inmersiva, como muestran los ejemplos del autor.
- Postproducción y VFX: rellenar el campo visual periférico de planos existentes para su uso en proyecciones Domemaster o instalaciones de domo.
- Prototipado rápido en ComfyUI: usar el workflow incluido `Burgstall-VR-Outpaint.json` para iterar sobre conceptos inmersivos antes de invertir en captura 360 nativa.
- Archivado y remasterización: recuperar metraje plano histórico y reconvertirlo a formato inmersivo para catálogos de contenido VR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 1,3 GB por checkpoint (3,9 GB los tres), pero requiere cargar el modelo base LTX-2.3-22B, de 22.000 millones de parámetros, para inferencia.
- VRAM estimada para el base: no disponible en la información proporcionada; por el tamaño del modelo, se sitúa en el rango de GPUs de centro de datos (A100 80 GB, H100) o configuraciones multi-GPU para precisión completa.
- No se confirma que el modelo base quepa en GPUs de consumo (RTX 4090 con 24 GB) sin cuantización; no hay datos de cuantizaciones soportadas.
- Despliegue recomendado: ComfyUI con el pipeline `video_to_video` de LTX-2; la librería declarada es `diffusers`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusión de vídeo).
- Latencia y throughput: no disponibles. La salida de referencia es de 121 fotogramas a 24 fps en 1920×960.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La alternativa más directa sería el propio modelo base `Lightricks/LTX-2.3-22B` sin el adaptador, que no realiza outpainting equirectangular específico, y otras soluciones de outpainting 360 basadas en difusión de imagen o vídeo, cuyos datos no se han facilitado.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VR-360-Outpaint 1.0 (este) | LoRA sobre base 22B | No disponible | No disponible | No comercial (v1.0) | Hugging Face |
| LTX-2.3-22B (base) | 22B | No disponible | No disponible | Licencia LTX-2 de Lightricks | Hugging Face |
| Otros outpainting 360 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia restrictiva: la v1.0 es no comercial; cualquier uso comercial, incluida la oferta de servicios basados en el modelo, requiere licencia de Burgstall Labs Oy, y la licencia del modelo base de Lightricks se aplica por separado.
- El modelo solo conoce un caption fijo; no admite prompts libres ni control semántico detallado del contenido generado.
- Resolución y duración fijas de referencia (1920×960, 121 fotogramas a 24 fps); no se documenta flexibilidad.
- Riesgo de costuras visibles en el cierre de los 360 grados, especialmente con el checkpoint step 5000; el step 9000 tiende a escenarios más monótonos.
- Dependencia del node pack externo y de la estimación de FOV (GeoCalib) para obtener resultados correctos; errores en la proyección degradan la salida.
- Dataset de entrenamiento privado y no auditable; posibles sesgos de composición del metraje de origen no cuantificados.
- Riesgo de alucinación visual en las regiones periféricas generadas: contenido inventado que puede no ser coherente con la escena real.
- No hay información sobre idiomas, sesgos demográficos ni evaluaciones de calidad objetivas.
- El adaptador no es un modelo autónomo: sin el base LTX-2.3-22B no funciona.

## Enlaces

- Hugging Face: https://huggingface.co/TheBurgstall/VR-360-Outpaint-LTX2.3-IC-LoRA
- Licencia: https://huggingface.co/TheBurgstall/VR-360-Outpaint-LTX2.3-IC-LoRA/blob/main/LICENSE
- Node pack ComfyUI: https://github.com/Burgstall-labs/ComfyUI-VR-Outpaint-Tools
- Sitio del autor: https://www.omnioutpaint.com
- Modelo base: https://huggingface.co/Lightricks/LTX-2.3-22B
- Contacto de licencias comerciales: licensing@burgstall-labs.com
