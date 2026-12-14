# NTRanch/ip-adapter-plus-face_sdxl_vit-h

## Resumen

`ip-adapter-plus-face_sdxl_vit-h` es un adaptador de imagen (IP-Adapter) para Stable Diffusion XL que permite condicionar la generacion de imagenes mediante una imagen de referencia facial, sin necesidad de reentrenar el modelo base. El adaptador fue desarrollado originalmente por Tencent AI Lab dentro del proyecto IP-Adapter, y el repositorio aqui descrito es un espejo (mirror) sin modificaciones publicado por el usuario NTRanch bajo licencia Apache 2.0.

La variante "plus-face" esta especializada en preservar la identidad facial: inyecta embeddings de la cara de referencia en el cross-attention del UNet de SDXL, de modo que el modelo generado mantiene los rasgos de la persona de la imagen de entrada. El sufijo `vit-h` indica que el extractor de caracteristicas visuales es un ViT-H (CLIP ViT-H/14), y `sdxl` que el adaptador es compatible con la arquitectura Stable Diffusion XL.

El repositorio contiene unicamente el fichero de pesos del adaptador (aproximadamente 0,8 GB), no un modelo generativo completo: requiere un checkpoint base de SDXL y el codigo de IP-Adapter para funcionar. Es relevante para flujos de trabajo de generacion de retratos consistentes, avatares y edicion de imagenes con identidad controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IP-Adapter (cross-attention adapter) sobre UNet de Stable Diffusion XL; extractor visual CLIP ViT-H/14 |
| Parametros totales | no disponible (fichero de pesos de ~0,8 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas en este repo) |
| Idiomas soportados | no disponible (el condicionamiento es visual; los prompts textuales dependen del modelo base SDXL) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador sigue la arquitectura IP-Adapter: un modulo de cross-attention desacoplado que se inserta en las capas del UNet de SDXL y procesa embeddings de imagen extraidos por un codificador CLIP ViT-H/14. La variante "plus" emplea un proyector mas expresivo que la version base, y la variante "face" esta entrenada especificamente con pares de imagenes faciales para reforzar la fidelidad de identidad. El modelo base SDXL permanece congelado; solo se entrena el adaptador, lo que reduce drasticamente el coste frente a un fine-tuning completo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en este tipo de adaptadores). El repositorio es un espejo byte a byte del fichero `sdxl_models/ip-adapter-plus-face_sdxl_vit-h.safetensors` del repositorio oficial `h94/IP-Adapter`, verificado por hash sha256 contra el LFS upstream. El autor del espejo no aporta modificaciones ni entrenamiento adicional.

## Capacidades

- Condicionamiento de imagen a imagen: genera imagenes SDXL guiadas por una imagen de referencia facial.
- Preservacion de identidad: mantiene los rasgos de la cara de referencia en el resultado generado.
- Composicion con prompts textuales: combina la referencia visual con la descripcion en texto del modelo base SDXL.
- Compatibilidad con el ecosistema SDXL: se integra en pipelines de diffusers y en interfaces como ComfyUI o Automatic1111 mediante los nodos de IP-Adapter.
- No incluye tool calling, function calling, razonamiento multi-paso ni capacidades de agente: es un adaptador de difusion, no un LLM.
- Capacidades multilingues: no aplica al adaptador; el prompt textual lo procesa el modelo base SDXL.

## Casos de uso

- Generacion de retratos consistentes: usar una foto de referencia para producir variaciones del mismo rostro en distintos estilos o escenarios, manteniendo la identidad gracias al condicionamiento facial del adaptador.
- Creacion de avatares para entornos virtuales: generar un conjunto de imagenes de un mismo personaje para perfiles, videojuegos o redes, partiendo de una unica referencia.
- Prototipado de personajes en produccion audiovisual: mantener la coherencia facial de un personaje entre planos generados sin reentrenar el modelo base.
- Edicion y restauracion de retratos: combinar el adaptador con pipelines de inpainting de SDXL para recomponer zonas de una cara preservando la identidad original.
- Pruebas de concepto de moda o cosmetica: generar variaciones de un mismo modelo facial con distintos estilos o productos, usando la referencia para fijar el rostro.
- Investigacion sobre sesgos en generacion facial: usar el adaptador como herramienta controlada para estudiar como se preservan o distorsionan rasgos faciales segun la referencia y el prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del modelo base SDXL; el adaptador anade una sobrecarga moderada (del orden de cientos de MB) sobre la inferencia de SDXL.
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A100 o H100 para inferencia comoda de SDXL en fp16; GPUs con 8-12 GB pueden funcionar con optimizaciones.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM usando SDXL en fp16 y tecnicas de ahorro de memoria.
- Opciones de despliegue: diffusers (con `IPAdapterPlusImageProjection`), ComfyUI (nodos IP-Adapter), Automatic1111/Forge con la extension correspondiente.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ip-adapter-plus-face_sdxl_vit-h (este) | IP-Adapter | SDXL | Identidad facial | Apache 2.0 | Mirror en HF (repo NTRanch) |
| ip-adapter-plus_sdxl_vit-h | IP-Adapter | SDXL | Estilo/imagen general | Apache 2.0 | h94/IP-Adapter |
| ip-adapter_sdxl_vit-h | IP-Adapter | SDXL | Condicionamiento de imagen base | Apache 2.0 | h94/IP-Adapter |
| ip-adapter-faceid_sdxl | IP-Adapter FaceID | SDXL | Identidad facial con embeddings faciales | Apache 2.0 | h94/IP-Adapter |

## Limitaciones y advertencias

- Este repositorio es un espejo sin modificaciones; no aporta mejoras ni correcciones respecto al original de Tencent AI Lab.
- Requiere un checkpoint base de SDXL y el codigo de IP-Adapter para funcionar; el fichero por si solo no genera imagenes.
- El adaptador esta especializado en caras: su uso para otros tipos de imagen no aprovecha su entrenamiento especifico.
- Riesgo de sobreajuste a la referencia: puede reproducir rasgos no deseados o generar artefactos si la imagen de referencia es de baja calidad.
- Posibles sesgos heredados del dataset de entrenamiento y del modelo base SDXL (representacion demografica, estilos).
- Uso comercial permitido por la licencia Apache 2.0, pero conviene revisar las condiciones del modelo base SDXL y de las imagenes de referencia utilizadas.
- No dispone de benchmarks publicados en este repositorio que permitan comparar su calidad frente a otras variantes.

## Enlaces

- Repositorio del mirror: https://huggingface.co/NTRanch/ip-adapter-plus-face_sdxl_vit-h
- Repositorio upstream IP-Adapter: https://huggingface.co/h94/IP-Adapter
- Proyecto IP-Adapter (GitHub): https://github.com/tencent-ailab/IP-Adapter
- Paper IP-Adapter: https://arxiv.org/abs/2308.06721
