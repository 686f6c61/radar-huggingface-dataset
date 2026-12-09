# pynk17/pk_fewshot-aur-model

## Resumen

pk_fewshot-aur-model es un modelo experimental de generación de imágenes incondicional basado en un DDPM (Denoising Diffusion Probabilistic Model) entrenado desde cero con la librería Diffusers de Hugging Face. Lo desarrolla el usuario pynk17 y su propósito es explorar cómo se comporta una UNet2DModel de capacidad relativamente alta en un régimen de pocos datos (few-shot) a resolución 256 × 256, usando acumulación de gradientes y precisión mixta BF16 sobre una única GPU.

El modelo es incondicional: no incorpora codificador de texto ni condicionamiento por prompt en el código de entrenamiento de esta ejecución. Genera muestras a partir de la distribución visual aprendida de las imágenes de entrenamiento, que en este caso son solo 272 ejemplos materializados desde un único shard Parquet de 28 MB.

Con 178.237.955 parámetros y un repositorio de 0,7 GB, se trata de una pieza de investigación y demostración técnica, no de un modelo listo para producción. Su relevancia es acotada: sirve como referencia de configuración de UNet2DModel y DDPMScheduler en Diffusers, y como ejemplo de entrenamiento de difusión a pequeña escala con BF16 y gradient accumulation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet2DModel de Diffusers (DDPM), 6 etapas de encoder y 6 de decoder, atención espacial en una etapa de downsampling y una de upsampling |
| Parametros totales | 178.237.955 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible; pesos publicados en BF16 |
| Idiomas soportados | no disponible (sin condicionamiento de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio Diffusers) |

Otros datos técnicos: resolución 256 × 256, canales de entrada y salida 3/3 RGB, 1.000 timesteps de difusión, schedule de betas `squaredcos_cap_v2`, canales de bloque (256, 256, 256, 256, 512, 512) y 3 capas por bloque.

## Arquitectura y entrenamiento

La red de denoising se instanció directamente como `UNet2DModel` en código, sin cargar ningún checkpoint preentrenado. La configuración usa `sample_size=256`, `in_channels=3`, `out_channels=3`, `layers_per_block=3` y `block_out_channels=(256, 256, 256, 256, 512, 512)`, con bloques `DownBlock2D` salvo una etapa `AttnDownBlock2D`, y bloques `UpBlock2D` salvo una etapa `AttnUpBlock2D`. El scheduler es un `DDPMScheduler` con `num_train_timesteps=1000` y `beta_schedule="squaredcos_cap_v2"`.

El entrenamiento se realizó sobre 272 ejemplos durante 100 épocas, con batch size 8, acumulación de gradientes de 4 (batch efectivo de 32 imágenes por actualización del optimizador), learning rate máximo de 3e-4, 500 pasos de warmup y precisión mixta BF16 en una sola GPU. Con 272 ejemplos y batch 8, cada época contiene 34 microbatches; el total ronda los 3.400 microbatches y unas 850 actualizaciones del optimizador. La pérdida por batch bajó de 0,0606 en la época 0 a 0,00728 en la época 99, con un mínimo registrado de 0,00176 en la época 98, y una trayectoria no monotónica (por ejemplo, 0,0209 en la época 6, 0,133 en la 7 y 0,0225 en la 8), algo esperable por la variabilidad del timestep y del ruido muestreados. No se documenta uso de RLHF, DPO ni ninguna técnica de alineación, ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de imágenes incondicional a 256 × 256 píxeles en formato RGB.
- Muestreo desde la distribución visual aprendida de un conjunto de 272 imágenes.
- No soporta condicionamiento por texto ni por prompt: no hay codificador de texto.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Sin capacidades multilingües (no procesa lenguaje).
- No dispone de modo thinking, visión de entrada, audio ni otras modalidades.
- Entrenado con BF16, por lo que la inferencia en esa precisión es el escenario natural.

## Casos de uso

- Estudio de dinámica de difusión a pequeña escala: reproducir el pipeline de entrenamiento con `UNet2DModel` y `DDPMScheduler` para analizar curvas de pérdida y estabilidad en regímenes few-shot, usando los logs publicados como referencia.
- Generación de texturas sintéticas de dominio acotado: si el dataset de entrenamiento contiene un tipo concreto de imagen, el modelo puede producir variaciones de esa misma distribución para aumentar datos de un prototipo.
- Docencia y formación técnica: sirve como ejemplo mínimo y completo de un DDPM entrenado desde cero con Diffusers, útil para explicar noising, schedule de betas y acumulación de gradientes.
- Pruebas de integración de Diffusers: validar pipelines de carga de `UNet2DModel`, scheduler y pesos safetensors en entornos de CI antes de pasar a modelos mayores.
- Benchmarking de infraestructura: con 178 M de parámetros y 256 × 256, es un candidato ligero para medir latencia y throughput de GPUs de consumo en tareas de difusión.
- Exploración artística de bajo coste: generar muestras abstractas o de estilo derivado del dataset original para prototipos visuales, asumiendo la baja fidelidad esperable con 272 ejemplos.
- Comparación de estrategias de muestreo: evaluar distintos números de pasos de inferencia sobre un modelo incondicional pequeño para estudiar el compromiso entre calidad y coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la pérdida de entrenamiento por batch (de 0,0606 a 0,00728, mínimo de 0,00176) y la evolución del learning rate; no hay métricas de calidad de imagen como FID, IS o CLIP score.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 178 M de parámetros ocupan unos 0,36 GB; con activaciones y buffers de la UNet a 256 × 256, el consumo realista se sitúa en el rango de 1 a 3 GB, aunque no se ha publicado una medición oficial.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para entrenamiento, la model card indica que se usó una única GPU sin especificar el modelo.
- Cabe en GPU de consumo: sí, con holgura en tarjetas de 6-8 GB o más.
- Opciones de despliegue: pipeline `unconditional-image-generation` de Diffusers con PyTorch; no se documenta soporte GGUF, llama.cpp, Ollama, vLLM ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles; dependerán del número de pasos de muestreo del scheduler y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pk_fewshot-aur-model | 178 M | 256 × 256 | Incondicional | no disponible | Hugging Face (28 descargas) |
| DDPM original (Ho et al., 2020) | ~36 M (UNet CIFAR-10) | 32 × 32 | Incondicional | Codigo de referencia publico | Repositorio de investigacion |
| Modelos de difusion condicionados por texto (p. ej. Stable Diffusion) | del orden de 10^8-10^9 | 512 × 512 | Texto | licencias especificas | Hugging Face |

La comparación es limitada porque no se dispone de benchmarks publicados para este modelo ni de métricas comparables de los alternativos en la información proporcionada. En términos de escala, es un modelo pequeño orientado a investigación, no comparable en calidad con generadores condicionados por texto de mayor tamaño.

## Limitaciones y advertencias

- Modelo incondicional: no acepta prompts de texto, por lo que no puede dirigirse la generación hacia contenidos concretos.
- Entrenado con solo 272 imágenes: la diversidad y fidelidad de las muestras serán muy limitadas y probablemente reflejen sesgos del dataset original.
- El dataset de entrenamiento no está documentado: se desconoce su procedencia, licencia, esquema de captions y distribución de clases, lo que impide evaluar sesgos y legalidad del uso.
- Licencia no disponible: no se puede asumir permiso para uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Naturaleza experimental: el autor lo etiqueta explícitamente como experimental; no hay garantías de calidad ni de estabilidad.
- Riesgo de sobreajuste y memorización: con un dataset tan reducido, las muestras pueden reproducir imágenes de entrenamiento.
- Sin métricas de calidad publicadas (FID, IS): no es posible cuantificar su rendimiento frente a alternativas.
- No apto para tareas de lenguaje, agentes, tool calling ni razonamiento, al carecer de componentes de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pynk17/pk_fewshot-aur-model
- Perfil del autor: https://huggingface.co/pynk17
- Documentación de Diffusers `UNet2DModel`: https://huggingface.co/docs/diffusers/api/models/unet2d
- Documentación de Diffusers `DDPMScheduler`: https://huggingface.co/docs/diffusers/api/schedulers/ddpm
- Paper original de DDPM (Ho et al., 2020): https://arxiv.org/abs/2006.11239
