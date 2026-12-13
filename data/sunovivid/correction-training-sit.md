# sunovivid/correction-training-sit

## Resumen

Correction Training: SiT-XL/2 at 256 × 256 es un modelo de generación de imágenes condicional por clase sobre ImageNet, desarrollado por el usuario sunovivid y publicado bajo licencia MIT. Se trata de una conversión del release oficial de Correction Training a formato Modular Diffusers, e incluye el denoiser, el corrector, el VAE y el código Python necesario para ejecutarlos. El modelo parte de la arquitectura SiT (Scalable Interpolant Transformers) en su variante XL/2, adaptada para generar imágenes de 256 × 256 píxeles a partir de identificadores de clase de ImageNet (0–999).

La innovación principal es el uso de un corrector aprendido que se aplica durante el muestreo: por defecto, 83 pasos SDE con 2 correcciones por paso y CFG desactivado, lo que resulta en 249 evaluaciones de red. El modelo se distribuye con pesos en safetensors (675.111.184 parámetros) y un repositorio de 11,1 GB que incluye tanto el paquete Modular Diffusers como el checkpoint original sin modificar y el código de integración.

Es relevante ahora porque introduce un mecanismo de corrección entrenado que puede mejorar la calidad del muestreo sin necesidad de CFG, y porque su empaquetado como Modular Diffusers facilita la experimentación y la reproducibilidad. No obstante, la información pública disponible es muy limitada: no se han publicado resultados de benchmarks en la información proporcionada y el modelo cuenta con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SiT (Scalable Interpolant Transformers), variante XL/2 |
| Parametros totales | 675.111.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión, no de texto) |
| Tipos de cuantizacion | no disponible (el ejemplo usa FP32; no se documentan otras) |
| Idiomas soportados | no disponible (generación de imágenes, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Resolución de salida | 256 × 256 |
| Pipeline | unconditional-image-generation (condicional por clase en la práctica) |
| Pasos de muestreo por defecto | 83 SDE steps, 2 correcciones por paso, CFG off |
| Evaluaciones de red por defecto | 249 (83 × (1 + 2)) |
| VAE | stabilityai/sd-vae-ft-ema |
| Librería | diffusers (ModularPipeline, diffusers==0.43.0) |
| Requisitos | torch>=2.6, transformers>=4.49, safetensors>=0.4 |

## Arquitectura y entrenamiento

El modelo se basa en SiT (Scalable Interpolant Transformers), una familia de transformers de difusión que formula el proceso generativo como un interpolante entre distribuciones, lo que permite unificar enfoques de difusión y flow matching bajo un mismo marco. La variante XL/2 indica un tamaño grande con patch size 2, aunque la información proporcionada no detalla el número de capas, dimensión oculta ni número de cabezas. El componente principal es un denoiser transformer condicionado por clase de ImageNet.

La innovación técnica destacable es el corrector aprendido: un módulo adicional entrenado que se aplica tras cada paso de muestreo para refinar la trayectoria generada. El corrector utiliza corrección con compuerta (gated correction) y requiere pesos entrenados específicamente para esa regla; otras reglas de corrección del código fuente necesitan sus propios pesos. El muestreo por defecto emplea 83 pasos SDE con 2 correcciones por paso y CFG desactivado, lo que suma 249 evaluaciones de red. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset (más allá de ImageNet), ni si se emplearon RLHF o DPO (no aplicables a un modelo de difusión de imágenes).

## Capacidades

- Generación de imágenes condicional por clase: acepta identificadores de clase de ImageNet (0–999) y produce imágenes de 256 × 256 píxeles. El ejemplo de la model card usa la clase 207 (golden retriever).
- Generación incondicional: la etiqueta del pipeline es `unconditional-image-generation`, aunque el ejemplo y la descripción indican condicionamiento por clase.
- Muestreo con corrector aprendido: permite activar o desactivar la corrección mediante `corrections_per_step` (0 desactiva la corrección y usa solo el denoiser).
- Control del número de pasos: el parámetro `num_inference_steps` permite ajustar el número de pasos de muestreo.
- Reproducibilidad: acepta un `generator` de PyTorch con semilla manual para resultados deterministas.
- Guardado y recarga de pipelines: el helper `pipeline.blocks.save_pipeline` permite serializar el pipeline completo con código personalizado y configuración del scheduler.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo, visión, audio ni modo thinking, al tratarse de un modelo de generación de imágenes.

## Casos de uso

- Generación de imágenes sintéticas para aumento de datos: el modelo puede producir imágenes de las 1000 clases de ImageNet a 256 × 256, útil para ampliar datasets de entrenamiento en tareas de clasificación con pocas muestras por clase.
- Investigación en métodos de muestreo: el corrector aprendido y la posibilidad de desactivarlo (`corrections_per_step=0`) permiten comparar directamente el muestreo con y sin corrección bajo el mismo denoiser, lo que facilita estudios de ablación sobre calidad y coste computacional.
- Evaluación de modelos generativos: sirve como referencia reproducible para medir FID u otras métricas en ImageNet 256 × 256, con semillas controladas y configuración de muestreo fija.
- Docencia y divulgación: el empaquetado como Modular Diffusers con código de integración, tests y provenance.json facilita explicar el funcionamiento interno de un pipeline de difusión y su conversión desde un checkpoint original.
- Prototipado de aplicaciones de generación condicionada: desarrolladores que necesiten generar imágenes de una clase concreta pueden integrar el pipeline en un script de Python con pocas líneas y ejecutarlo en GPU.
- Reproducción de resultados académicos: al incluir el checkpoint original sin modificar en `original/` y registrar el hash en `provenance.json`, permite verificar la conversión y reproducir los resultados del paper asociado.
- Experimentación con VAE y schedulers: al preservar la configuración original y el escalado del VAE (sd-vae-ft-ema), se puede estudiar el impacto de distintos componentes sin alterar el denoiser.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 675 millones de parámetros en FP32 (el ejemplo usa `dtype=torch.float32`), los pesos ocupan aproximadamente 2,7 GB; a ello hay que sumar el VAE, el corrector y las activaciones intermedias, por lo que se recomienda al menos 8–12 GB de VRAM, aunque esta cifra es una estimación y no un dato publicado.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría esperar que funcione en GPUs de consumo como RTX 3090, RTX 4090 o superiores, y en GPUs de datacenter como A100 o H100, pero no se confirma.
- ¿Cabe en consumer GPU?: probablemente sí, dado el tamaño del modelo, pero no se documenta oficialmente.
- Opciones de despliegue: Modular Diffusers (`ModularPipeline.from_pretrained` con `trust_remote_code=True`), que requiere `diffusers==0.43.0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de imágenes).
- Latencia y throughput estimados: no disponibles. El muestreo por defecto realiza 249 evaluaciones de red (83 pasos × (1 + 2 correcciones)), lo que da una idea del coste relativo, pero no se publican tiempos absolutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Contexto / condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Correction Training SiT-XL/2 (este modelo) | 675.111.184 | 256 × 256 | Condicional por clase ImageNet (0–999) | MIT | Hugging Face (sunovivid/correction-training-sit) |
| SiT-XL/2 original | no disponible en la información | 256 × 256 | Condicional por clase ImageNet | no disponible en la información | Referenciado en el paper y repo del proyecto |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con modelos alternativos de la misma categoría (por ejemplo, otros transformers de difusión para ImageNet 256 × 256). Se indica "no disponible" para evitar inferir cifras no publicadas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible. Al entrenarse sobre ImageNet, el modelo puede heredar los sesgos de representación de dicho dataset (por ejemplo, desequilibrios entre clases o estereotipos visuales), pero no se detalla.
- Riesgo de alucinación: no aplicable en el sentido textual; en generación de imágenes, el riesgo es producir muestras que no correspondan fielmente a la clase solicitada, sin que se hayan publicado métricas al respecto.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni tiene ventana de contexto lingüística; solo acepta identificadores de clase numéricos de ImageNet (0–999). No soporta prompts en lenguaje natural.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación, pero los archivos fuente conservan sus avisos de licencia MIT o Apache-2.0; el VAE (stabilityai/sd-vae-ft-ema) tiene su propia licencia que debe respetarse.
- Requisito de confianza en código remoto: el pipeline requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar el código antes de usarlo en producción.
- Dependencia de versiones específicas: requiere `diffusers==0.43.0`, `torch>=2.6`, `transformers>=4.49` y `safetensors>=0.4`; versiones distintas pueden romper la compatibilidad.
- Guardado incompleto con `save_pretrained`: la model card advierte de que `pipeline.save_pretrained` no incluye los bloques personalizados; debe usarse `pipeline.blocks.save_pipeline`.
- Reglas de corrección limitadas: el corrector publicado usa corrección con compuerta; otras reglas del código fuente requieren pesos entrenados específicamente y no funcionarán con este checkpoint.
- Madurez del modelo: 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados, lo que limita la evidencia sobre su calidad y robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/sunovivid/correction-training-sit
- Paper: https://arxiv.org/abs/2610.14136
- Proyecto: https://sunovivid.github.io/correction-training/
- Código de referencia: https://github.com/sunovivid/correction-training
- Release de checkpoints ImageNet: https://github.com/sunovivid/correction-training/releases/tag/imagenet-checkpoints-v1
- VAE utilizado: https://huggingface.co/stabilityai/sd-vae-ft-ema/tree/f04b2c4b98319346dad8c65879f680b1997b204a
