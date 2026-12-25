# pablitoooo/lcm-dreamshaper-v7-mnn-int8

## Resumen

`pablitoooo/lcm-dreamshaper-v7-mnn-int8` es una conversión a MNN 3.6 de LCM_Dreamshaper_v7 (Simian Luo et al.), un modelo de difusión de texto a imagen destilado a partir de DreamShaper 7, que a su vez es un fine-tune de Stable Diffusion v1-5. El modelo original combina la arquitectura Latent Consistency Models (LCM) con un UNet de Stable Diffusion, de modo que puede generar imágenes en tan solo 4 pasos de inferencia en lugar de las 20-50 habituales.

El trabajo de este repositorio, publicado por el usuario `pablitoooo`, consiste en exportar el modelo a ONNX (opset 18), convertirlo a MNN y cuantizar el UNet a INT8 en bloques de 128, manteniendo el text encoder y el VAE decoder en FP16. El resultado es un paquete de 1,2 GB pensado para ejecución en dispositivo, concretamente en la aplicación Lapis para Android, con alturas y anchuras de imagen dinámicas (habitualmente 384, 448 y 512 píxeles) y tamaño de lote fijo a 1.

Es relevante porque demuestra una ruta de despliegue de difusión en móviles mediante MNN con cuantización INT8, lo que reduce significativamente el peso del UNet (884 MB en `.weight`) frente a FP16. No incluye el safety checker ni el VAE encoder, y no añade licencia propia: mantiene CreativeML Open RAIL-M por herencia de DreamShaper 7 y SD v1-5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusión latente (Stable Diffusion v1-5 / LCM) con text encoder (CLIP) y VAE decoder; cuantización de UNet a INT8 en bloques de 128 |
| Parametros totales | no disponible (pesos: text encoder 170,4 MB FP16 + UNet 884,4 MB INT8 + VAE decoder 99,0 MB FP16) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (text encoder CLIP; 77 tokens de prompt en SD v1-5) |
| Tipos de cuantizacion | UNet INT8 (bloques de 128); text encoder y VAE decoder FP16 |
| Idiomas soportados | inglés (`en`) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | MNN 3.6 (`.mnn` + `.mnn.weight`), exportado desde ONNX opset 18; tokenizador en `vocab.json` y `merges.txt` |

## Arquitectura y entrenamiento

Se trata de un modelo de difusión latente basado en el UNet de Stable Diffusion v1-5. Sobre esa base, LCM_Dreamshaper_v7 aplica la técnica de Latent Consistency Models (Luo et al., 2023, arXiv:2310.04378), que destila la trayectoria de muestreo del modelo profesor en un modelo de pocos pasos: mediante destilación de la función de consistencia se permite generar con un scheduler LCM en 4 pasos. Además, el UNet recibe la escala de guía (guidance scale) como entrada a través de `timestep_cond`, lo que evita una segunda pasada de inferencia con condicionamiento incondicional.

El modelo base, DreamShaper 7 de Lykon, es un fine-tune de Stable Diffusion v1-5, y LCM_Dreamshaper_v7 se destila a partir de él por Simian Luo et al. En este repositorio no hubo reentrenamiento: los cambios son exclusivamente de formato y cuantización (ONNX opset 18, MNN 3.6, UNet INT8 en bloques de 128, text encoder y VAE FP16). No se incluyen el safety checker ni el VAE encoder. El tamaño de lote del UNet está fijado a 1 y el tamaño de imagen es dinámico.

## Capacidades

- Generación de imágenes de texto a imagen en inglés mediante difusión latente.
- Generación en pocos pasos con el scheduler LCM (4 pasos recomendados), sin segunda pasada gracias a la entrada `timestep_cond`.
- Inferencia en dispositivo con MNN, orientada a Android (aplicación Lapis).
- Resolución dinámica de altura y anchura (la aplicación usa 384, 448 y 512 píxeles).
- No incluye el safety checker, por lo que el filtrado de contenido debe implementarse externamente.
- No soporta tool calling, agentes ni capacidades de visión o audio: es un modelo puramente de imagen de texto a imagen.

## Casos de uso

- Generación de imágenes en Android sin conexión: integración directa con la librería MNN 3.6 en la aplicación Lapis, aprovechando el UNet INT8 y las resoluciones de 384, 448 y 512 píxeles para ofrecer generación local a 4 pasos.
- Prototipado móvil de texto a imagen: permite evaluar el rendimiento de difusión LCM en hardware de smartphone antes de invertir en pipelines en la nube.
- Aplicaciones de edición creativa rápida: con solo 4 pasos de inferencia, el modelo puede usarse en interfaces interactivas donde el usuario cambia el prompt y espera una imagen en segundos.
- Demos educativas de cuantización y despliegue: el paquete MNN con UNet INT8 sirve como caso práctico de exportación ONNX a MNN y de cuantización por bloques.
- Generación de assets para juegos o apps sin servidor: el tamaño total de 1,2 GB permite distribuir el modelo en el APK o descargarlo bajo demanda sin depender de API externas.
- Pipelines de generación local con privacidad: al no enviar prompts a un servidor, es adecuado para aplicaciones que deben mantener los datos del usuario en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el paquete pesa 1,2 GB en disco y el UNet cuantizado a INT8 (884 MB) es la parte más pesada, por lo que el pico de memoria de ejecución es del orden de 1-2 GB, aunque el dato no está publicado.
- GPU recomendadas: no disponible; el modelo está orientado a ejecución en Android mediante MNN, sin GPU específica documentada.
- Compatibilidad con GPU de consumo: no confirmada para escritorio; está pensado para móviles con soporte MNN.
- Opciones de despliegue: MNN 3.6 (formato nativo `.mnn` + `.mnn.weight`) y, a partir de la exportación ONNX previa, potencialmente otros runtimes, aunque solo MNN está documentado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros / formato | Pasos | Licencia | Contexto de uso |
|---|---|---|---|---|
| `pablitoooo/lcm-dreamshaper-v7-mnn-int8` | UNet INT8 + encoder/VAE FP16, MNN, 1,2 GB | 4 (LCM) | CreativeML Open RAIL-M | Dispositivo Android |
| `SimianLuo/LCM_Dreamshaper_v7` | Diffusers/Safetensors, FP16 | 4 (LCM) | MIT declarado por el autor (base SD v1-5) | Servidor / GPU |
| `Lykon/dreamshaper-7` | Safetensors | 20-50 (scheduler SD) | CreativeML Open RAIL-M | Servidor / GPU |
| `SimianLuo/LCM_Dreamshaper_v7` en MNN sin cuantizar | no disponible en la información | 4 (LCM) | CreativeML Open RAIL-M | Dispositivo |

La diferencia principal frente al original es el formato de despliegue (MNN INT8 frente a Safetensors FP16) y la licencia, que aquí se mantiene como CreativeML Open RAIL-M en lugar del MIT declarado en el repositorio fuente.

## Limitaciones y advertencias

- Este es un modelo modificado y no es una publicación oficial de Simian Luo et al., de Lykon ni del equipo de Stable Diffusion.
- La licencia CreativeML Open RAIL-M incluye restricciones de uso (párrafo 5 y Apéndice A); se aplican a cualquier uso o derivado y deben transmitirse.
- No incluye el safety checker ni el VAE encoder: el filtrado de contenido debe añadirse externamente.
- El text encoder CLIP de SD v1-5 está orientado a inglés; los prompts en otros idiomas no están soportados explícitamente.
- Tamaño de lote fijo a 1 en el UNet, lo que impide el procesamiento por lotes en esta conversión.
- La cuantización INT8 del UNet puede introducir pérdida de calidad frente a la versión FP16 original; no hay datos publicados de la degradación.
- Riesgo de alucinación y sesgos heredados de SD v1-5 y DreamShaper 7, no evaluados en este repositorio.
- No hay benchmarks publicados ni métricas de latencia que permitan estimar su rendimiento frente a alternativas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pablitoooo/lcm-dreamshaper-v7-mnn-int8
- Modelo base LCM_Dreamshaper_v7: https://huggingface.co/SimianLuo/LCM_Dreamshaper_v7
- DreamShaper 7: https://huggingface.co/Lykon/dreamshaper-7
- Paper LCM (arXiv:2310.04378): https://arxiv.org/abs/2310.04378
- MNN (Alibaba): https://github.com/alibaba/MNN
