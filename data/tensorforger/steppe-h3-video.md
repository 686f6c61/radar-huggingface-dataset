# TensorForger/Steppe-H3-Video

## Resumen

Steppe-H3-Video es un modelo generativo de escalado de latentes (latent upscaler) desarrollado por TensorForger, disenado especificamente para operar sobre los latentes del VAE de video de MiniMax-H3. No es un modelo de generacion de video autonomo, sino un adaptador que amplia resolucion y tasa de fotogramas directamente en el espacio latente, evitando una segunda pasada de muestreo del modelo base y sin necesidad de prompt. Con 259,9 millones de parametros, es un modelo auxiliar ligero que se integra en flujos de trabajo de ComfyUI mediante el plugin ComfyUI-Steppe.

El modelo aborda un problema practico de los pipelines de generacion de video: elevar la resolucion o la tasa de fotogramas de una generacion ya realizada resulta costoso si se vuelve a muestrear el modelo base. Steppe resuelve esto operando sobre los latentes del VAE de H3, duplicando resolucion (de 384x544 a 768x1088 en una pasada, o 1536x2176 encadenando dos) y duplicando la tasa de fotogramas mediante interpolacion latente temporal, en tan solo cuatro pasos con el modelo destilado.

Su relevancia radica en la eficiencia: un escalado conjunto de 22 fotogramas a 256x256 hasta 39 fotogramas a 512x512 tarda 138 ms en una RTX 5090 antes del decodificado del VAE. Se distribuye bajo la licencia comunitaria de MiniMax-H3 y esta pensado para el ecosistema ComfyUI, con dos variantes de pesos (destilada de 4 pasos y base de 30 pasos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo generativo de escalado de latentes basado en flow matching con destilacion (opera sobre latentes del VAE de video de MiniMax-H3) |
| Parametros totales | 259,9M (variante 4step) / 259,5M (variante base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa ventanas temporales de fotogramas; minimo 22 fotogramas de entrada para escalado temporal) |
| Tipos de cuantizacion | Pesos en bfloat16 con estadisticas residuales en float32; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de video, no linguistico) |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Steppe es un modelo de flow matching destilado que opera directamente sobre los latentes del VAE de video de MiniMax-H3, que emplea 24 canales y una compresion espacial de 16x. La innovacion principal es que el latente escalado se decodifica directamente con el VAE, sin prompt ni segunda pasada de muestreo del modelo base de video. Incorpora condicionamiento de caracteristicas de alta frecuencia (HFF) que permite controlar el nivel de detalle fino y nitidez mediante un parametro de 0 a 1.

Se distribuyen dos variantes: una destilada de 4 pasos (por defecto, la mas rapida, con pasos Euler uniformes y shift 1) y una base de 30 pasos (mejor FID de parches y FVD, con sampler y classifier-free guidance ajustables sobre HFF). El modelo base usa 30 pasos Euler con shift 2 y permite guidance superior a 1 a costa de dos pasadas por paso. Ambas variantes usan escala de ruido inicial 1. No se detalla en la informacion disponible el volumen de datos de entrenamiento ni la composicion del dataset.

## Capacidades

- Escalado de resolucion 2x de video en una sola pasada (de 384x544 a 768x1088); encadenando dos pasadas alcanza 1536x2176 (4x).
- Duplicacion de la tasa de fotogramas mediante interpolacion latente temporal, de forma independiente o combinada con el escalado espacial.
- Escalado conjunto espacial y temporal (spatio-temporal) sobre los latentes del VAE de H3.
- Control de nitidez y detalle fino mediante condicionamiento de caracteristicas de alta frecuencia (HFF), con valor ajustable de 0 a 1.
- Inferencia rapida: cuatro pasos con el modelo destilado.
- Soporte de tiling espacial para entornos con poca VRAM (modos auto, tiled y full).
- Integracion nativa con ComfyUI mediante el plugin ComfyUI-Steppe (version 1.4.0 o superior).
- Procesamiento por grupos de 17 fotogramas de pixel (22 fotogramas de entrada pasan a 39; 39 pasan a 73).
- No soporta tool calling, agentes ni capacidades linguisticas (es un modelo de video).

## Casos de uso

- Postproduccion de video generado con MiniMax-H3: tomar una generacion a 384x544 y elevarla a 768x1088 en una sola pasada dentro del mismo flujo de ComfyUI, sin volver a muestrear el modelo base y sin prompt adicional.
- Interpolacion de fotogramas para aumentar la fluidez: duplicar la tasa de fotogramas (por ejemplo de 16 a 32 fps) mediante interpolacion latente temporal, util para contenido de motion graphics o animacion.
- Escalado de alta resolucion para entrega final: encadenar dos pasadas espaciales para alcanzar 1536x2176, adecuado para piezas que requieren resolucion de exhibicion o masterizacion.
- Prototipado rapido en pipelines creativos: al requerir solo cuatro pasos y 138 ms por clip en una RTX 5090, permite iterar sobre resolucion y fluidez sin penalizar el ciclo de generacion.
- Restauracion y mejora de clips de baja resolucion generados previamente: aplicar Steppe sobre latentes existentes para recuperar detalle fino controlando la nitidez con HFF.
- Despliegue en estaciones de trabajo con VRAM limitada: el modo de tiling espacial (auto o tiled) permite procesar videos largos manteniendo cada mosaico espacial con todas sus ventanas temporales en GPU.
- Automatizacion de flujos video-to-video en ComfyUI: integrar el nodo Steppe Upscale Latent entre el sampler H3 y el decodificado del VAE para produccion por lotes.

## Benchmarks y rendimiento

Los benchmarks se realizaron sobre 1.000 clips retenidos de vk-50k. Steppe y trilinear reciben 22 fotogramas a 256x256 y 12 fps; LBH-123-AI y bilinear reciben los 39 fotogramas a 256x256 y 24 fps. Todos los metodos apuntan a 39 fotogramas a 512x512 y 24 fps. La latencia es p95 por clip en una RTX 5090, excluyendo el VAE. La tabla de resultados completa (Patch FID, FVD, FVD de alto movimiento, latencia p95 y VRAM pico) se presenta graficamente en la model card; los valores numericos de las columnas FVD, FVD de alto movimiento, latencia y VRAM no estan disponibles en el texto proporcionado.

| Solucion | Fotogramas de entrada | Patch FID (menor es mejor) | FVD (menor es mejor) | FVD alto movimiento (menor es mejor) | Latencia p95 | VRAM pico |
|---|---|---|---|---|---|---|
| Steppe (destilado) | 22 a 256x256, 12 fps | No disponible en el texto | No disponible | No disponible | 138 ms (escalado conjunto 22 a 39 fotogramas, 256 a 512) | No disponible |
| LBH-123-AI | 39 a 256x256, 24 fps | No disponible | No disponible | No disponible | No disponible | No disponible |
| Trilinear | 22 a 256x256, 12 fps | No disponible | No disponible | No disponible | No disponible | No disponible |
| Bilinear | 39 a 256x256, 24 fps | No disponible | No disponible | No disponible | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada: no se publica un valor concreto de VRAM pico en el texto disponible; el modelo pesa 1,2 GB en el repositorio y usa pesos bfloat16, por lo que el peso en memoria es reducido. El consumo real depende del tamano del latente y del modo de tiling.
- GPU recomendadas: RTX 5090 como referencia de rendimiento (138 ms por clip en el escalado conjunto de 22 a 39 fotogramas de 256 a 512). Al ser un modelo de 259M de parametros, cabe en practicamente cualquier GPU consumer moderna.
- Cabe en GPU consumer: si, dado el reducido tamano del modelo; el factor limitante es el tamano del latente de video, no los pesos.
- Opciones de despliegue: ComfyUI mediante ComfyUI-Steppe 1.4.0 o superior (instalable desde ComfyUI-Manager o con `comfy node install steppe`). Los pesos se colocan en `ComfyUI/models/latent_upscale_models/`.
- Control de memoria: el parametro `h3_tiling` permite forzar tiling espacial (tiled) o mantener toda la rejilla en GPU (full); el modo auto se recomienda para poca VRAM.
- Latencia: 138 ms por clip en RTX 5090 para el escalado conjunto de referencia, antes del decodificado del VAE. El throughput no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Resolucion / funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Steppe-H3-Video | 259,9M / 259,5M | Latent upscaler para VAE de H3 | 2x resolucion, 2x fps, 4 pasos (destilado) | minimax-h3-community-license-agreement | Hugging Face + ComfyUI |
| LBH-123-AI | No disponible | Escalador de video (comparado en benchmark) | Escalado a 39 fotogramas 512x512 | No disponible | No disponible |
| Trilinear (baseline) | No aplica | Interpolacion clasica | Escalado por interpolacion | No aplica | Estandar |
| Bilinear (baseline) | No aplica | Interpolacion clasica | Escalado por interpolacion | No aplica | Estandar |

No se dispone de datos de parametros, contexto ni rendimiento detallado de LBH-123-AI mas alla de su inclusion en el benchmark. Los baselines trilinear y bilinear son metodos de interpolacion clasicos, no modelos generativos.

## Limitaciones y advertencias

- Solo es compatible con el VAE de video de MiniMax-H3 (24 canales, compresion 16x). No funciona con el VAE de imagen de MiniMax-H3-Image ni con los VAE de Wan, FLUX.2 u otros modelos de video; cada espacio latente requiere su propio upscaler entrenado.
- El escalado temporal requiere un minimo de 22 fotogramas de entrada; por debajo de ese umbral no puede aplicarse la interpolacion temporal.
- La licencia es la minimax-h3-community-license-agreement, con posibles restricciones para uso comercial; debe revisarse el texto completo antes de desplegar en produccion.
- No se documentan sesgos conocidos ni tasas de alucinacion, al no ser un modelo linguistico; el riesgo se traslada a artefactos visuales en el escalado (detalle inventado, incoherencias temporales), mitigables con el control HFF.
- El modelo base con guidance superior a 1 duplica el coste por paso (dos pasadas por paso).
- No se publican valores numericos completos de FVD, VRAM pico ni throughput en la informacion disponible.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- Es un adaptador dependiente del ecosistema ComfyUI; fuera de ese entorno requiere integracion manual del pipeline de latentes.

## Enlaces

- Hugging Face: https://huggingface.co/TensorForger/Steppe-H3-Video
- Repositorio ComfyUI-Steppe: https://github.com/TensorForger/ComfyUI-Steppe
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Video comparativo: https://huggingface.co/TensorForger/Steppe-H3-Video/resolve/main/assets/steppe_h3_video_comparison.mp4
- Configuracion: https://huggingface.co/TensorForger/Steppe-H3-Video/blob/main/config.json
- Flujo de trabajo de ejemplo: example_workflows/h3_video_steppe_upscale_spatiotemporal.json (en el repositorio)
