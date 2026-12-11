# thillai9080/Wan-2.2

## Resumen

Wan 2.2 es una familia de modelos de difusion para generacion y edicion de video desarrollada originalmente por Alibaba (Wan-AI) y empaquetada en este repositorio por el usuario thillai9080 como conjunto de archivos en formato single-file para ComfyUI. No se trata de un modelo unico, sino de un repackaging que reune los pesos de multiples variantes de la familia Wan 2.2: text-to-video (T2V), image-to-video (I2V), speech-to-video (S2V), Animate, la linea Fun (Control, Inpaint, VACE, Camera) y el modelo ChronoEdit de NVIDIA para edicion de imagen, ademas de los LoRAs de destilacion de lightx2v.

El repositorio resuelve un problema practico de despliegue: los pesos originales estan dispersos en mas de una docena de repositorios de Hugging Face y requieren una organizacion concreta de carpetas dentro de ComfyUI. Este paquete los consolida en una unica descarga (734,3 GB) con nombres de archivo normalizados y variantes de cuantizacion listas para usar (bf16, fp16, fp8_scaled, int8_convrot). La relevancia actual radica en que simplifica la puesta en marcha de pipelines de generacion de video en local sin tener que rastrear cada componente por separado.

Arquitectonicamente se trata de modelos de difusion para video con arquitectura transformer (no son LLMs), con variantes de 5B y 14B parametros. El repositorio incluye los text encoders UMT5-XXL, los VAE de Wan 2.1 y Wan 2.2, y un encoder de audio wav2vec2 para la variante S2V. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de difusion para video (transformer de difusion); incluye variantes T2V, I2V, S2V, Animate, Fun y ChronoEdit |
| Parametros totales | 5B y 14B segun la variante (no se detalla desglose por componente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; es generacion de video, no texto) |
| Tipos de cuantizacion | bf16, fp16, fp8_scaled, int8_convrot |
| Idiomas soportados | no disponible (prompts via text encoder UMT5-XXL, multilingue en la practica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento de los modelos; solo redistribuye pesos. Por la informacion disponible, la familia Wan 2.2 se compone de modelos de difusion para video con arquitectura transformer, en dos escalas de parametros (5B y 14B). Las variantes de 14B emplean un esquema de dos etapas con modelos de "high noise" y "low noise" (por ejemplo, `wan2.2_t2v_high_noise_14B` y `wan2.2_t2v_low_noise_14B`), un patron de difusion en cascada que reparte el proceso de denoising entre dos redes especializadas.

El paquete incluye componentes auxiliares: el text encoder UMT5-XXL en fp16, int8 y fp8; los VAE `wan2.2_vae` y `wan_2.1_vae`; y el encoder de audio `wav2vec2_large_english_fp16` para la variante S2V (speech-to-video). Tambien incorpora LoRAs de destilacion de lightx2v orientados a reducir el numero de pasos de muestreo (variantes "4steps"), lo que acelera la inferencia en produccion. No se dispone de datos sobre volumen de tokens, composicion del dataset ni uso de RLHF/DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Generacion de video a partir de texto (T2V) con las variantes de 14B.
- Generacion de video a partir de imagen (I2V) con las variantes de 14B y con el modelo TI2V de 5B.
- Generacion de video a partir de primer y ultimo fotograma (first-last frame to video).
- Generacion de video guiada por audio (S2V) mediante el encoder wav2vec2.
- Animacion de personajes (Wan2.2-Animate-14B), con LoRA de relighting.
- Control de camara (Fun Camera Control) y control estructural (Fun Control).
- Inpainting de video (Fun Inpaint) y edicion con VACE (Fun VACE).
- Edicion de imagen con ChronoEdit-14B (modelo de NVIDIA incluido en el paquete).
- Aceleracion mediante LoRAs de destilacion de 4 pasos (lightx2v) para T2V e I2V.
- No dispone de tool calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.

## Casos de uso

- Prototipado rapido de video generativo en local: un desarrollador descarga este unico repositorio y coloca los archivos en las carpetas de ComfyUI, evitando reunir manualmente mas de una docena de repositorios de origen.
- Produccion de clips publicitarios a partir de una imagen de producto: la variante I2V de 14B permite animar una fotografia fija manteniendo coherencia temporal, util para catalogos y anuncios.
- Doblaje y avatares parlantes: la variante S2V con wav2vec2 sincroniza el movimiento labial con una pista de audio, aplicable a formacion corporativa o locuciones.
- Edicion y retoque de metraje existente: las variantes Fun Inpaint y VACE permiten eliminar objetos o corregir regiones de un video sin regenerarlo por completo.
- Control creativo de camara en animacion: Fun Camera Control permite definir trayectorias de camara sobre una escena generada, util en previsualizacion de storyboards.
- Edicion de imagen asistida: ChronoEdit-14B cubre tareas de edicion de imagen dentro del mismo flujo de ComfyUI, sin cambiar de herramienta.
- Iteracion rapida con LoRAs de 4 pasos: los LoRAs de lightx2v reducen el coste de muestreo, adecuados para pruebas de concepto y generacion de borradores antes del render final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 734,3 GB en disco; conviene descargar solo las variantes necesarias.
- Los pesos de 14B en bf16/fp16 requieren del orden de 28 GB de VRAM solo para el modelo; con el text encoder UMT5-XXL y el VAE el consumo es mayor.
- Las variantes `fp8_scaled` e `int8_convrot` reducen el uso de VRAM y son las recomendadas para GPUs con menos memoria.
- Las variantes de 5B (TI2V, Fun Control, Fun Inpaint) son las mas asequibles y las mas probables de caber en GPUs de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB) con cuantizacion.
- Las variantes de 14B en precision completa estan pensadas para A100 (40/80 GB) o H100; en consumer GPU requieren cuantizacion agresiva y posiblemente offloading.
- Despliegue principal mediante ComfyUI (libreria `diffusion-single-file`); los workflows oficiales estan publicados en el repositorio de plantillas de Comfy-Org.
- No se dispone de datos de latencia ni throughput medidos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan 2.2 (este repo) | 5B / 14B | Difusion video (T2V, I2V, S2V, edicion) | no aplica | Apache 2.0 | Hugging Face, single-file para ComfyUI |
| Wan2.2-T2V-A14B (original) | 14B | Difusion T2V | no aplica | Apache 2.0 | Hugging Face |
| Wan2.2-I2V-A14B (original) | 14B | Difusion I2V | no aplica | Apache 2.0 | Hugging Face |
| ChronoEdit-14B (NVIDIA) | 14B | Difusion edicion de imagen | no aplica | no disponible en la informacion | Hugging Face |

La comparativa se limita a variantes de la propia familia porque la informacion proporcionada no incluye datos de rendimiento frente a alternativas externas. No se dispone de cifras de benchmarks que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento textual; las fichas de LLM no aplican.
- El repositorio es un repackaging no oficial; la autoria y el mantenimiento corresponden al usuario thillai9080, no a Alibaba ni a NVIDIA.
- El tamano de 734,3 GB implica un coste de almacenamiento y descarga considerable; descargar el repositorio completo es poco practico.
- Riesgo de inconsistencia temporal, artefactos y alucinacion visual inherente a los modelos de difusion de video.
- La licencia Apache 2.0 se declara en el repositorio, pero conviene verificar la licencia de cada modelo de origen antes de uso comercial, especialmente ChronoEdit (NVIDIA) y los LoRAs de terceros.
- No se documentan sesgos, idiomas soportados ni limitaciones de contexto; al no ser un modelo de texto, estos parametros no aplican directamente.
- El rendimiento depende criticamente de la variante y cuantizacion elegidas; mezclar componentes de distintas versiones (VAE 2.1 frente a 2.2) puede degradar la calidad.
- No hay garantias de soporte ni actualizaciones; el repositorio no registra descargas ni likes en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thillai9080/Wan-2.2
- ChronoEdit-14B-Diffusers: https://huggingface.co/nvidia/ChronoEdit-14B-Diffusers
- Wan2.2-Animate-14B: https://huggingface.co/Wan-AI/Wan2.2-Animate-14B
- Wan2.2-Fun-A14B-Control-Camera: https://huggingface.co/alibaba-pai/Wan2.2-Fun-A14B-Control-Camera
- Wan2.2-Fun-A14B-Control: https://huggingface.co/alibaba-pai/Wan2.2-Fun-A14B-Control
- Wan2.2-Fun-5B-Control: https://huggingface.co/alibaba-pai/Wan2.2-Fun-5B-Control
- Wan2.2-Fun-5B-InP: https://huggingface.co/alibaba-pai/Wan2.2-Fun-5B-InP
- Wan2.2-Fun-A14B-InP: https://huggingface.co/alibaba-pai/Wan2.2-Fun-A14B-InP
- Wan2.2-VACE-Fun-A14B: https://huggingface.co/alibaba-pai/Wan2.2-VACE-Fun-A14B
- Wan2.2-I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Wan2.2-S2V-14B: https://huggingface.co/Wan-AI/Wan2.2-S2V-14B
- Wan2.2-T2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Wan2.2-Distill-Loras: https://huggingface.co/lightx2v/Wan2.2-Distill-Loras
- Ejemplos de ComfyUI para Wan 2.2: https://comfyanonymous.github.io/ComfyUI_examples/wan22/
- Plantillas de workflows (Comfy-Org): https://github.com/Comfy-Org/workflow_templates
