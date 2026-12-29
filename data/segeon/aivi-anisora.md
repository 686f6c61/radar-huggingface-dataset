# segeon/aivi-anisora

## Resumen

`segeon/aivi-anisora` es un paquete de pesos preempaquetado para Runpod Serverless que reúne el modelo **AniSora V3.2** en su variante image-to-video (I2V) basada en Wan 2.2 A14B. El paquete lo publica el usuario `segeon` (descargas: 0, likes: 0) y no es un modelo entrenado de cero: agrupa los ficheros `HIGH` y `LOW` del MoE diffusion model de 14B en cuantización FP8 (escala `e4m3fn`), junto con el text encoder UMT5-XXL en FP8, el VAE de Wan 2.1 y las dependencias de Python necesarias para ejecutarlo en el contenedor `runpod/comfyui:4.2.0-comfyuiv0.48.0-cuda13.2`.

El modelo subyacente (AniSora V3.2, desarrollo de IndexTeam) está orientado a la generación de vídeo de animación a partir de una imagen de entrada. Su relevancia práctica es que permite montar un endpoint serverless de generación de vídeo animado en ComfyUI sin descargar ni ensamblar manualmente los distintos componentes, todos ellos con licencia Apache 2.0.

El repositorio ocupa 22,1 GB y no incluye pipeline declarado, idiomas ni métricas de capacidad. La información pública disponible se limita a la lista de ficheros y a las etiquetas del autor (`wan2.2`, `anisora`, `i2v`, `comfyui`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de video en arquitectura Wan 2.2 (transformer, presumiblemente, segun los nombres de fichero) con bloque de atencion dual: checkpoint HIGH y checkpoint LOW |
| Parametros totales | 14B por checkpoint (HIGH y LOW), segun nomenclatura `14B` de los ficheros; el repo empaqueta ambos |
| Parametros activos | No disponible (los ficheros se etiquetan como MoE HIGH+Low, pero no se detalla el numero de parametros activos) |
| Longitud de contexto | No disponible (modelo de difusion, no de texto; no aplica ventana de contexto clasica) |
| Tipos de cuantizacion | FP8 E4M3FN con escalado (`fp8_e4m3fn_scaled`), etiquetado como cuantizacion KV `_KJ` (Kijai) |
| Idiomas soportados | No disponibles (los prompts de texto pasan por un text encoder UMT5-XXL; idiomas exactos no verificados) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (escalados FP8); dependencias en `pydeps.tar.gz` |

## Arquitectura y entrenamiento

El repositorio no documenta cómo fue entrenado AniSora V3.2. Por los nombres de fichero se deduce que se apoya en la arquitectura Wan 2.2 I2V (image-to-video) en variante A14B y con un esquema de dos checkpoints (HIGH y LOW), que en la práctica suele corresponder a un modelo MoE de difusión con pasos de ruido distintos. Los pesos se cargan en FP8 E4M3FN escalado, una cuantización de 8 bits que reduce el tamaño frente a BF16/FP16 y está orientada a inferencia en GPUs recientes.

El paquete incluye el text encoder `umt5_xxl_fp8_e4m3fn_scaled.safetensors` (UMT5-XXL, cuantización FP8) y el VAE `wan_2.1_vae.safetensors` de Wan 2.1. No consta información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de vídeo a partir de una imagen de entrada (image-to-video, I2V).
- Condicionamiento del vídeo con prompt de texto procesado mediante UMT5-XXL.
- Pipeline de dos checkpoints HIGH y LOW (inferencia en dos fases de ruido).
- Ejecución integrada en ComfyUI, con imágenes de contenedor preparadas para Runpod Serverless.
- Carga en cuantización FP8 de 8 bits (E4M3FN escalado), lo que facilita su uso en GPUs con soporte FP8.
- No se documentan capacidades de tool calling, agentes, visión de imagen estática, audio ni razonamiento multi-paso.

## Casos de uso

- **Generación de vídeo animado en producción con Runpod Serverless**: el paquete incluye los checkpoints HIGH/LOW, el text encoder, el VAE y las dependencias (`pydeps.tar.gz`), lo que permite desplegar un endpoint en el contenedor `runpod/comfyui:4.2.0-comfyuiv0.48.0-cuda13.2` sin ensamblar manualmente los recursos. Es adecuado porque se ha creado expresamente para ese entorno.
- **Proyectos de animación 2D**: a partir de un boceto o un fotograma clave (imagen de entrada), el modelo genera una secuencia de vídeo que el equipo puede montar en ComfyUI. Es relevante porque es I2V y está orientado a contenido de animación.
- **Prototipado rápido de flujos ComfyUI**: el repositorio trae las rutas `diffusion_models/`, `text_encoders/` y `vae/` ya definidas, de modo que basta con colocar los ficheros en el directorio correspondiente de ComfyUI para ejecutar un flujo I2V.
- **Automatización de endpoints serverless con cola de trabajos**: combinado con Runpod Serverless, se puede exponer como API HTTP para encolar peticiones de imagen a vídeo sin gestionar infraestructura de GPU dedicada.
- **Cuantización y despliegue con memoria reducida**: al estar en FP8 E4M3FN escalado, permite cargar el modelo en GPUs con menos VRAM que sus equivalentes en BF16; útil en pruebas con presupuesto limitado.
- **Evaluación interna de modelos de vídeo**: el paquete permite reproducir variantes HIGH/LOW en un mismo contenedor y comparar pasos de difusión sin cambios externos, como base para experimentos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible. El repo ocupa 22,1 GB con dos checkpoints de 14B en FP8 más UMT5-XXL; el requisito real excede esa cifra por el coste de activaciones, VAE y overhead, pero no se ha publicado una medición.
- **GPU recomendadas**: no disponible. El contenedor de referencia es `runpod/comfyui:4.2.0-comfyuiv0.48.0-cuda13.2`, lo que implica GPU con CUDA 13.2 y soporte FP8. No se listan modelos concretos (A100, H100, RTX 4090, etc.).
- **Compatibilidad con GPU de consumo**: no disponible; no se documenta si cabe en una RTX 4090 u otras GPUs de gama alta doméstica.
- **Opciones de despliegue**: Runpod Serverless con la imagen `runpod/comfyui:4.2.0-comfyuiv0.48.0-cuda13.2`; ComfyUI como frontend. No se especifica vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo salvo ComfyUI).
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de modelos comparables (ni de Wan 2.2 base, ni de otras variantes I2V, ni de benchmarks).

## Limitaciones y advertencias

- **Sin métricas de calidad**: no se publican benchmarks, ni comparativas, ni evaluaciones cualitativas; no es posible estimar la calidad relativa frente a Wan 2.2 I2V base u otros modelos de vídeo.
- **Repositorio sin tracción**: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en la comunidad ni de validación externa.
- **Dependencia de terceros**: los pesos provienen de `Kijai/WanVideo_comfy_fp8_scaled` y `Comfy-Org/Wan_2.2_ComfyUI_Repackaged`, con upstream `IndexTeam/Index-anisora`. Los tamaños y el contenido del paquete pueden divergir de esos orígenes si se actualizan.
- **Licencia**: Apache 2.0 según la model card y los tags; los ficheros originales de Wan/AniSora declaran la misma licencia. Aun así, se recomienda verificar el cumplimiento en el proyecto real porque la model card no reproduce avisos de terceros.
- **Sesgos y alucinaciones**: no hay información específica sobre sesgos demográficos, estéticos o de contenido en la model card.
- **Idiomas**: no disponibles; no se puede confirmar qué idiomas acepta el text encoder UMT5-XXL en este flujo.
- **Contexto y duración de vídeo**: no disponible; no se ha publicado la longitud máxima de secuencia generada.
- **Caveats de producción**: el paquete `pydeps.tar.gz` fija dependencias de Python para una imagen concreta de Runpod/ComfyUI; fuera de ese entorno las versiones de `runpod` e `imageio-ffmpeg` pueden requerir ajustes. No se documenta un pipeline de inferencia estándar en Hugging Face.
- **Historial y mantenimiento**: el repo se creó y actualizó el 2026-12-29; su longevidad y mantenimiento no se pueden evaluar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/segeon/aivi-anisora
- Upstream de paquetes FP8 (Kijai): https://huggingface.co/Kijai/WanVideo_comfy_fp8_scaled
- Upstream de pesos de AniSora: https://huggingface.co/IndexTeam/Index-anisora
- Repackaging de Wan 2.2 para ComfyUI: https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged
- Documentación de Runpod Serverless para ComfyUI: no disponible en la búsqueda
- Paper de referencia de AniSora: no disponible en la búsqueda
