# ruchangyao/FlashVSR_plus

## Resumen

FlashVSR+ es un marco de difusion de un solo paso para superresolucion de video de alta calidad, desarrollado por Ruchang Yao y colaboradores (OpenImagingLab) y publicado en arXiv (2610.17552). Se apoya en el modelo base Wan-AI/Wan2.1-T2V-1.3B, un transformer de difusion (DiT) para generacion de video de 1.300 millones de parametros, sobre el que se anaden pesos de acondicionamiento para video de baja calidad y un decodificador compartido.

El modelo resuelve el problema de restaurar y aumentar la resolucion de video de forma eficiente: permite inferencia 4K espacialmente sin teselado en una unica GPU RTX 4090 de 24 GB. Introduce dos innovaciones tecnicas: una atencion hibrida que explota la localidad espacial y temporal manteniendo interacciones globales dispersas (hasta 2x de aceleracion en el DiT y 45% menos memoria pico), y una destilacion por emparejamiento de distribuciones con recompensa (RY-DMD) que alinea preferencias sin diferenciar a traves del modelo de recompensa.

Se liberan dos variantes: FlashVSR+ Turbo (inferencia mas rapida, recomendada para superresolucion eficiente) y FlashVSR+ Base (mayor calidad de reconstruccion). Ambas comparten decodificador y soportan inferencia de un solo paso. El modelo esta bajo licencia Apache 2.0 y el repositorio ocupa 14,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) sobre Wan2.1-T2V-1.3B, con atencion hibrida y decodificador compartido (TCDecoder) |
| Parametros totales | No disponible (el modelo base Wan2.1-T2V-1.3B tiene 1,3 mil millones de parametros) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`dit.safetensors`, `lq_proj_in.safetensors`) y checkpoints `.ckpt`/`.pth` (`TCDecoder.ckpt`, `Wan2.1_VAE.pth`) |

## Arquitectura y entrenamiento

FlashVSR+ es un marco de difusion de un solo paso (one-step diffusion) para superresolucion de video. La arquitectura se compone de un diffusion transformer (DiT) derivado de Wan2.1-T2V-1.3B, un modulo de proyeccion de entrada para el video de baja calidad (`lq_proj_in.safetensors`) y un decodificador compartido (`TCDecoder.ckpt`), con un VAE opcional de Wan2.1. La innovacion principal es la atencion hibrida, que combina atencion local espacial y temporal con interacciones globales dispersas, logrando hasta 2x de aceleracion del DiT y una reduccion del 45% en memoria pico sin teselado espacial.

El entrenamiento emplea Reward-Yield Distribution Matching Distillation (RY-DMD), una tecnica de destilacion que permite alinear el modelo con recompensas de caja negra sin diferenciar a traves del modelo de recompensa, mejorando la calidad perceptual y generalizando a generacion texto-a-imagen. Se publica el dataset de entrenamiento en el repositorio `ruchangyao/FlashVSR_Plus_Dataset`. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Superresolucion de video (video super-resolution) de alta calidad, en un solo paso de inferencia.
- Restauracion de video (video restoration) con la variante Base orientada a calidad de reconstruccion.
- Inferencia 4K espacialmente sin teselado en una GPU RTX 4090 de 24 GB.
- Acondicionamiento sobre video de baja calidad mediante el modulo `lq_proj_in`.
- Generacion de video a partir de texto (capacidad heredada del modelo base Wan2.1-T2V-1.3B).
- Dos variantes de equilibrio calidad/velocidad: Turbo (rapida) y Base (mayor calidad).
- Generalizacion a generacion texto-a-imagen segun la model card.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Restauracion de archivo audiovisual: el modelo puede aumentar la resolucion de material de video historico o de baja calidad a 4K en un solo paso, siendo adecuado por su capacidad de restauracion y su inferencia sin teselado en GPU consumer.
- Superresolucion en tiempo casi real para produccion de video: la variante Turbo, con hasta 2x de aceleracion del DiT, permite integrar el modelo en pipelines de postproduccion donde la latencia es critica.
- Mejora de video generado por IA: el modelo puede aplicarse sobre salidas de modelos texto-a-video (como Wan2.1) para elevar su resolucion y calidad perceptual, aprovechando que comparte el modelo base.
- Restauracion de video de vigilancia o camaras: la reduccion del 45% en memoria pico y la inferencia en 24 GB permiten desplegar el modelo en entornos con recursos limitados para mejorar grabaciones de baja resolucion.
- Pipelines de video-to-video en la nube: al estar bajo licencia Apache 2.0, puede integrarse en servicios comerciales de mejora de video sin restricciones de licencia.
- Investigacion en difusion de un solo paso: el marco y la tecnica RY-DMD son referencia para experimentos de destilacion con recompensas de caja negra y atencion hibrida en DiT.
- Generacion texto-a-imagen (segun la model card): la tecnica de destilacion generaliza a generacion texto-a-imagen, lo que permite su uso experimental en ese dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferencia 4K sin teselado en una GPU de 24 GB (RTX 4090), segun la model card; la atencion hibrida reduce la memoria pico un 45% respecto a la linea base.
- GPU recomendadas: RTX 4090 (24 GB) para inferencia 4K; no se documentan requisitos para A100, H100 u otras GPU.
- Cabe en GPU consumer: si, en RTX 4090 de 24 GB.
- Opciones de despliegue: no se documentan frameworks de servicio (vLLM, TGI, Ollama, llama.cpp) en la informacion disponible; el repositorio incluye checkpoints safetensors y un pipeline de inferencia por defecto con decodificador compartido.
- Latencia y throughput: no disponibles; se menciona hasta 2x de aceleracion del DiT con atencion hibrida, pero sin cifras absolutas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de FlashVSR+ ni de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base Wan-AI/Wan2.1-T2V-1.3B tiene 1,3 mil millones de parametros y se usa como punto de partida; el modelo original FlashVSR (arXiv:2510.12747) es el predecesor directo. No se pueden comparar parametros, contexto, rendimiento ni licencia de alternativas concretas con los datos disponibles.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo en la informacion disponible.
- Riesgo de alucinacion: no evaluado; al ser un modelo de difusion para restauracion, puede generar detalles plausibles no presentes en el video original.
- Limitaciones de contexto o idioma: no disponibles; el modelo no procesa texto como entrada principal en la tarea de superresolucion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia del modelo base Wan2.1-T2V-1.3B.
- Caveat para produccion: la variante Turbo prioriza velocidad sobre calidad; para reconstruccion fiel debe usarse la variante Base.
- El repositorio ocupa 14,4 GB, lo que exige espacio de almacenamiento y ancho de banda considerables.
- No se documentan cuantizaciones ni formatos optimizados para despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ruchangyao/FlashVSR_plus
- Dataset: https://huggingface.co/datasets/ruchangyao/FlashVSR_Plus_Dataset
- Project page: https://flashvsr.tech
- Paper: https://arxiv.org/abs/2610.17552
- GitHub: https://github.com/OpenImagingLab/FlashVSR_Plus
- Paper del predecesor FlashVSR: https://arxiv.org/abs/2510.12747
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
