# NidAll/FastWan2.2-TI2V-5B-INT8-ConvRot

## Resumen

FastWan2.2-TI2V-5B-INT8-ConvRot es una cuantización en INT8 con el método ConvRot del modelo de difusión FastWan2.2-TI2V-5B-FullAttn, un modelo de generación de vídeo texto-a-vídeo de 5.000 millones de parámetros derivado de Wan2.2. Lo publica el usuario NidAll como conversión de un solo archivo (5,10 GB) orientada a su uso en ComfyUI, y cuantiza exclusivamente el modelo de difusión, no el VAE ni el codificador de texto.

El modelo base procede de FastVideo (repositorio hao-ai-lab/FastVideo) y está destilado para generar vídeo en 3 pasos con una programación de timesteps concreta (1000, 757 y 522) sobre vídeo de 1280x704 con 121 fotogramas. La versión cuantizada reduce el peso del checkpoint respecto al original en bf16 y mantiene en precisión original las capas sensibles (embeddings, proyección temporal, normalizaciones, modulación y cabeza de salida), lo que la hace relevante para ejecutar generación de vídeo en GPUs con VRAM limitada dentro de flujos de ComfyUI.

La ficha se centra en el artefacto cuantizado publicado; los datos de arquitectura interna, entrenamiento y benchmarks del modelo base no están detallados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (texto-a-vídeo); arquitectura interna no disponible |
| Parametros totales | 5B (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (método ConvRot, 300 capas cuantizadas de atención y FFN) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo único `fastwan2.2_ti2v_5b_int8_convrot.safetensors`, 5,10 GB) |

## Arquitectura y entrenamiento

El artefacto es una cuantización post-entrenamiento del modelo de difusión FastWan2.2-TI2V-5B-FullAttn. Se cuantizaron 300 capas (atención y FFN) a INT8 mediante el método ConvRot con el optimizador `mse`, usando la herramienta comfyui-native-quantizer (commit `98fed41`). Las capas de embeddings, proyección temporal, normalizaciones, modulación y la cabeza de salida conservan la precisión del modelo fuente. El archivo fuente de la conversión es `Wan2_2-TI2V-5B-FastWanFullAttn_bf16.safetensors` de Kijai (WanVideo_comfy).

El modelo base, según la model card, fue destilado para 3 pasos en los timesteps 1000, 757 y 522, sobre vídeo de 1280x704 con 121 fotogramas. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF/DPO; estos datos no están disponibles. La validación realizada por el autor se limita a comprobar la estructura del archivo y a decodificar y comparar las capas cuantizadas con los pesos originales, sin medir la calidad del vídeo generado.

## Capacidades

- Generación de vídeo a partir de texto (pipeline text-to-video) mediante modelos de difusión.
- Generación en 3 pasos con la programación de sigmas sugerida (`1.0, 0.757, 0.522, 0.0`), sampler LCM y CFG 1.0.
- Integración con ComfyUI mediante el nodo Load Diffusion Model.
- Requiere componentes externos: `wan2.2_vae.safetensors` y un codificador de texto UMT5-XXL.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües específicas.
- No se ha documentado soporte de imagen-a-vídeo ni de audio en esta versión cuantizada.

## Casos de uso

- Generación de clips de vídeo en ComfyUI: el archivo se carga directamente en `ComfyUI/models/diffusion_models/` y se usa con el nodo Load Diffusion Model junto al VAE y el codificador UMT5-XXL, lo que permite generar vídeo de 121 fotogramas a 1280x704 en una build reciente de ComfyUI con soporte INT8 ConvRot.
- Prototipado rápido de vídeo en GPUs de consumo: al reducir el checkpoint a 5,10 GB en INT8, el modelo puede cargarse en tarjetas con menos VRAM que el original en bf16, facilitando la experimentación en equipos locales.
- Flujos de generación de vídeo en 3 pasos: la destilación del modelo base permite obtener resultados con solo tres pasos de muestreo (sigmas 1.0, 0.757, 0.522, 0.0), lo que reduce el tiempo de inferencia frente a modelos de difusión no destilados.
- Integración en pipelines de producción con ComfyUI API: al ser un archivo safetensors único compatible con ComfyUI, puede orquestarse desde scripts que invoquen la API de ComfyUI para generar clips de forma automatizada.
- Evaluación comparativa de cuantizaciones: sirve para comparar la calidad de vídeo entre el modelo base en bf16 y la versión INT8 ConvRot en el mismo flujo, ya que el autor documenta la correspondencia de capas y el hash SHA-256 del archivo.
- Uso en entornos con restricciones de licencia permisivas: la licencia Apache 2.0 del artefacto permite su uso comercial y su redistribución, sujeto a las condiciones de la licencia y a las del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la validación realizada (verificación de estructura y comparación de capas cuantizadas con los pesos fuente) no mide la calidad del vídeo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El checkpoint de difusión ocupa 5,10 GB en INT8; a ello hay que sumar el VAE (`wan2.2_vae.safetensors`) y el codificador de texto UMT5-XXL, cuyo consumo no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el formato INT8 ConvRot está orientado a reducir el peso del modelo, pero no se especifican GPUs concretas.
- Opciones de despliegue: ComfyUI (build reciente con soporte INT8 ConvRot) mediante el nodo Load Diffusion Model. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de difusión de vídeo.
- Latencia y throughput estimados: no disponibles. La generación en 3 pasos con sampler LCM y CFG 1.0 es el único dato de eficiencia proporcionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastWan2.2-TI2V-5B-INT8-ConvRot (este) | 5B | no disponible | sin benchmarks; validación estructural | Apache 2.0 | Hugging Face (NidAll) |
| FastWan2.2-TI2V-5B-FullAttn-Diffusers (base) | 5B | no disponible | sin benchmarks en la información disponible | no disponible en la información | Hugging Face (FastVideo) |
| Wan2.2 (modelo original de Wan-AI) | no disponible | no disponible | no disponible | no disponible en la información | referenciado en créditos |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- La cuantización INT8 ConvRot puede degradar la calidad del vídeo generado respecto al modelo base en bf16; el autor no ha publicado una evaluación de calidad que lo cuantifique.
- La validación documentada se limita a la estructura del archivo y a la comparación de capas cuantizadas con los pesos fuente, no a la calidad visual del resultado.
- El artefacto contiene únicamente el modelo de difusión; requiere obligatoriamente `wan2.2_vae.safetensors` y un codificador de texto UMT5-XXL para funcionar.
- Requiere una build reciente de ComfyUI con soporte INT8 ConvRot; versiones anteriores no podrán cargar el archivo.
- La programación de sigmas y el sampler sugeridos (LCM, CFG 1.0, 3 pasos) están derivados de la destilación del modelo base; desviarse de ellos puede producir resultados de menor calidad.
- No se dispone de información sobre sesgos, riesgo de alucinación visual, idiomas soportados ni limitaciones de contexto.
- La licencia Apache 2.0 del artefacto es permisiva, pero conviene verificar las condiciones del modelo base FastWan y de Wan2.2 antes de un uso comercial en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/NidAll/FastWan2.2-TI2V-5B-INT8-ConvRot
- Modelo base: https://huggingface.co/FastVideo/FastWan2.2-TI2V-5B-FullAttn-Diffusers
- Pesos fuente bf16 (Kijai/WanVideo_comfy): https://huggingface.co/Kijai/WanVideo_comfy/blob/main/FastWan/Wan2_2-TI2V-5B-FastWanFullAttn_bf16.safetensors
- Herramienta de cuantización: https://github.com/NidAll/comfyui-native-quantizer
- Repositorio FastVideo: https://github.com/hao-ai-lab/FastVideo
