# sunovivid/correction-training-sit-repa

## Resumen

Correction Training: SiT-REPA-XL/2 es un modelo de generación de imágenes condicional por clase, entrenado sobre ImageNet a resolución 256 × 256. Lo desarrolla sunovivid y se distribuye como un paquete de Modular Diffusers que incluye el denoiser, un corrector aprendido, el VAE y el código Python necesario para ejecutarlos. El modelo parte de la arquitectura SiT (Scalable Interpolant Transformers) en variante XL/2 y añade un mecanismo de corrección durante el muestreo que refina las trayectorias del solver SDE.

La propuesta técnica central es el "correction training": en lugar de confiar únicamente en el denoiser para integrar la ecuación diferencial estocástica, se entrena una red correctora que ajusta la actualización en cada paso. El checkpoint liberado usa corrección con gating y, por defecto, 250 pasos SDE con 6 correcciones por paso y classifier-free guidance desactivado, lo que suma 1750 evaluaciones de red por imagen.

Es relevante para investigadores que trabajan en muestreo de modelos generativos, en la mejora de la calidad de difusión sin aumentar los pasos de inferencia y en la integración de pipelines modulares en diffusers. El repositorio incluye el checkpoint original sin modificar, el conversor y las pruebas de integración, lo que facilita la reproducibilidad. El modelo tiene 675.111.184 parámetros y licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SiT (Scalable Interpolant Transformers) XL/2 con corrector aprendido |
| Parámetros totales | 675.111.184 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de imagen) |
| Tipos de cuantización | no disponible (la model card recomienda FP32 para redes y FP64 para el solver) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (paquete Modular Diffusers; incluye VAE stabilityai/sd-vae-ft-ema) |

## Arquitectura y entrenamiento

El modelo es un transformer de interpolantes escalables (SiT) en configuración XL/2, condicionado por clase de ImageNet (IDs 0–999) y entrenado a 256 × 256 píxeles. Sobre el denoiser se añade un corrector entrenado que modifica la regla de actualización del solver SDE: en cada paso se ejecutan varias correcciones (por defecto 6) que refinan el estado latente antes de avanzar. La variante liberada usa corrección con gating; otras reglas de corrección presentes en el código fuente requieren pesos entrenados específicamente para ellas.

El muestreo por defecto sigue la configuración publicada: 250 pasos SDE, 6 correcciones por paso, CFG desactivado, actualizaciones del solver en FP64 y redes en FP32. Esto implica 1750 evaluaciones de red por imagen, frente a las 250 que usaría el mismo denoiser con `corrections_per_step=0`. El VAE es `stabilityai/sd-vae-ft-ema` y se preservan la configuración original del modelo y el escalado del VAE. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá de ImageNet.

## Capacidades

- Generación de imágenes condicional por clase sobre las 1000 clases de ImageNet (IDs 0–999).
- Generación incondicional de imágenes (el pipeline se etiqueta como `unconditional-image-generation`, con condicionamiento opcional por clase).
- Muestreo SDE con corrección aprendida configurable mediante `corrections_per_step`.
- Control del número de pasos de inferencia con `num_inference_steps`.
- Reproducibilidad mediante semilla (`torch.Generator`).
- Guardado y recarga del pipeline completo con código y scheduler personalizados mediante `pipeline.blocks.save_pipeline`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente generativo de imágenes.

## Casos de uso

- Investigación en muestreo de modelos generativos: permite comparar el mismo denoiser con y sin corrección (`corrections_per_step=0`) para aislar el efecto del corrector sobre la calidad de muestra a igual número de pasos.
- Estudio de la relación calidad-coste computacional: con 1750 evaluaciones por defecto frente a 250 sin corrección, sirve para medir la ganancia de calidad por evaluación de red adicional.
- Reproducción de resultados académicos: el repositorio incluye el checkpoint original sin modificar, el conversor y las pruebas, lo que facilita replicar los experimentos del paper.
- Generación de datasets sintéticos etiquetados por clase: al aceptar IDs de ImageNet, se pueden producir lotes de imágenes con etiqueta conocida para aumento de datos o preentrenamiento.
- Desarrollo de pipelines modulares en diffusers: el paquete sirve como ejemplo de integración de componentes personalizados (denoiser, corrector, VAE) en `ModularPipeline`.
- Docencia y divulgación: la posibilidad de alternar corrección y CFG hace del modelo un caso didáctico para explicar solvers SDE, corrección de trayectorias y evaluación de redes en difusión.
- Pruebas de infraestructura de inferencia: útil para validar despliegues con precisión mixta FP64/FP32 y medir throughput en GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 675 millones de parámetros en FP32, los pesos ocupan aproximadamente 2,7 GB, a lo que hay que sumar el VAE y los estados intermedios del solver en FP64. Una estimación conservadora sitúa el uso en torno a 6–10 GB en FP32, pero no está confirmada en la información proporcionada.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo con suficiente VRAM, pero la model card no especifica modelos concretos.
- Compatibilidad con GPU de consumo: probable por el número de parámetros, aunque el uso de FP64 en el solver y 1750 evaluaciones por imagen encarecen la inferencia.
- Opciones de despliegue: `ModularPipeline` de diffusers (versión 0.43.0), con `torch>=2.6`, `transformers>=4.49` y `safetensors>=0.4`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El coste relativo sí es conocido: 1750 evaluaciones de red por imagen con la configuración por defecto frente a 250 sin corrección.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Condicionamiento | Corrección en muestreo | Licencia |
|---|---|---|---|---|---|
| SiT-REPA-XL/2 (este) | 675 M | 256 × 256 | por clase ImageNet | sí, aprendida | MIT |
| SiT-XL/2 estándar | no disponible en la información | 256 × 256 | por clase ImageNet | no | no disponible |
| DiT-XL/2 | no disponible en la información | 256 × 256 | por clase ImageNet | no | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a la presencia o ausencia del mecanismo de corrección y a la licencia.

## Limitaciones y advertencias

- Modelo exclusivamente de imágenes: no procesa texto ni mantiene conversaciones; no admite tool calling ni agentes.
- Condicionamiento limitado a las 1000 clases de ImageNet; no acepta prompts en lenguaje natural.
- Coste de inferencia elevado: la configuración por defecto implica 1750 evaluaciones de red por imagen, siete veces más que sin corrección.
- Requiere precisión mixta específica (solver en FP64, redes en FP32); no se documentan cuantizaciones ni despliegues de baja precisión.
- `pipeline.save_pretrained` no incluye los bloques personalizados; es necesario usar `pipeline.blocks.save_pipeline` para conservar el código y el scheduler.
- Las reglas de corrección distintas de la variante con gating requieren pesos entrenados para ellas; no son intercambiables con el checkpoint liberado.
- Riesgo de sesgos heredados de ImageNet en la representación de clases y en la diversidad de las muestras generadas.
- No se documentan limitaciones idiomáticas porque el modelo no maneja lenguaje.
- Licencia MIT, que permite uso comercial, pero se recomienda revisar las licencias de los ficheros fuente (MIT o Apache-2.0) y del VAE incluido.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/sunovivid/correction-training-sit-repa)
- [Paper (arXiv:2610.14136)](https://arxiv.org/abs/2610.14136)
- [Página del proyecto](https://sunovivid.github.io/correction-training/)
- [Código de referencia](https://github.com/sunovivid/correction-training)
- [Release de checkpoints ImageNet](https://github.com/sunovivid/correction-training/releases/tag/imagenet-checkpoints-v1)
- [VAE stabilityai/sd-vae-ft-ema](https://huggingface.co/stabilityai/sd-vae-ft-ema/tree/f04b2c4b98319346dad8c65879f680b1997b204a)
