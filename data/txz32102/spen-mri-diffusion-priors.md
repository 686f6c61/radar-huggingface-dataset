# txz32102/spen-mri-diffusion-priors

## Resumen

`txz32102/spen-mri-diffusion-priors` es un conjunto de tres checkpoints EMA (media móvil exponencial) de un modelo de difusión tipo EDM U-Net de 14,4 millones de parámetros, publicado por el usuario txz32102 y vinculado al artículo *Diffusion-Regularized Inversion with Phase Calibration for SPEN MRI* (Hongkang Chu, Xinjie Liu, Gang Chen, Chaoyang Liu, Lucio Frydman y Qingjia Bao). El modelo actúa como prior de magnitud congelado que regulariza la reconstrucción de imágenes de resonancia magnética con codificación espacial de barrido (SPEN, *spatiotemporal encoding*), un problema inverse en el que el pipeline estima la fase a partir de mediciones complejas y aplica consistencia de datos con el modelo de codificación SPEN.

Los tres checkpoints (`simulation.safetensors`, `rodent.safetensors` y `phantom.safetensors`) comparten la misma arquitectura y se entrenaron por etapas: 5.000 pasos de preentrenamiento con magnitudes de rata y después 30.000 pasos adicionales, bien sobre 18.037 vistas preparadas de 219 roedores, bien sobre 73.728 magnitudes generadas de frutas y geometrías. El resultado es un prior de denoising especializado para un único dominio (magnitudes MRI), no un modelo de propósito general.

Su relevancia está en que sirve como componente reutilizable de reconstrucción: el denoiser se congela en inferencia y el código de reconstrucción y entrenamiento se publica aparte en GitHub. La licencia MIT aplica a los checkpoints de inferencia y preentrenamiento, y el peso del repositorio es de 0,3 GB, lo que permite desplegarlo en una única GPU. Para el lector es un caso claro de modelo de dominio científico con igual cantidad de artefactos que de documentación técnica.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EDM U-Net con atención en el cuello de botella (denoiser de difusión) |
| Parámetros totales | 14,4 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión de imagen, no de texto) |
| Tipos de cuantización | No disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | SafeTensors (EMA completo + configuración del constructor) |

## Arquitectura y entrenamiento

El modelo es un U-Net de difusión con formulación EDM (*Elucidating the Design Space of Diffusion-Based Generative Models*) y atención en el cuello de botella, con 14,4 millones de parámetros. Se entrena en dos fases: una primera fase de 5.000 pasos sobre magnitudes de rata, de la que se derivan dos ficheros de inicialización (`rat_single.safetensors`, de una ejecución con una GPU, y `rat_ddp.safetensors`, de cuatro GPU), y una segunda fase de 30.000 pasos. Los checkpoints `simulation` y `rodent` son snapshots distintos de la misma fase sobre 18.037 vistas preparadas extraídas de 219 roedores; el checkpoint `phantom` se entrenó sobre 73.728 magnitudes generadas de frutas y geometrías.

Las fuentes de datos listadas son conjuntos públicos de MRI de roedores: CAMRI rat MRI (ds002870), CAMRI mouse MRI (ds002868), C58 mouse MRI (ds005236) y longitudinal C57BL6J mouse MRI (ds006663). No se documenta el número de tokens (no es un modelo de lenguaje), la composición porcentual del dataset ni el uso de RLHF o DPO, que no aplican. En el pipeline, el denoiser se congela y la reconstrucción estima la fase desde las mediciones complejas, aplicando consistencia de datos con el modelo físico de codificación SPEN. Los tres checkpoints almacenan íntegros los tensores EMA y la configuración del constructor, y el repositorio incluye hashes de archivos, manifiestos de entrenamiento y hashes del archivo original en `checkpoints.json` y `pretraining.json` para trazabilidad.

## Capacidades

- Generación de muestras de magnitudes MRI mediante muestreo de difusión (denoiser EDM).
- Regularización de problemas inversos de reconstrucción SPEN-MRI, actuando como prior de magnitud.
- Integración en un pipeline de reconstrucción con estimación de fase y consistencia de datos SPEN.
- Inferencia offline sobre checkpoints congelados de 14,4 millones de parámetros.
- Reentrenamiento desde los pesos de preentrenamiento de rata (`rat_single.safetensors`, `rat_ddp.safetensors`) para reproducir las dos ramas del artículo.
- No es un modelo de texto: no dispone de generación de lenguaje, tool calling, function calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- **Reconstrucción retrospetiva de estudios SPEN simulados**: el checkpoint `simulation.safetensors` se usa con `reconstruct.py` sobre observaciones simuladas (por ejemplo, `simulation_03`), y el artículo reporta 35,12 ± 0,83 dB PSNR, 0,8504 ± 0,1159 SSIM y 0,0672 ± 0,0124 NRMSE en 15 ratones. Es el caso de uso directo del benchmark publicado.
- **Reconstrucción de adquisiciones reales de roedor**: el checkpoint `rodent.safetensors` se aplicó a siete frames adquiridos; adecuado para laboratorios que reconstruyen datos SPEN de ratón/rata sin acceso a un modelo de difusión generalista de imagen médica.
- **Reconstrucción de fantomas y frutas**: el checkpoint `phantom.safetensors` cubre cuatro ejemplos adquiridos de frutas y fantomas, útil como validación controlada antes de pasar a animal completo.
- **Línea base reproducible para文章 de imagen médica**: los artefactos incluyen hashes de archivos, manifiestos de entrenamiento y 30 puntuaciones por caso en el dataset de simulación, lo que permite reproducir y comparar variantes de reconstrucción sin reentrenar.
- **Investigación en priors de difusión para problemas inversos**: al ser un U-Net EDM pequeño (14,4 M de parámetros), se puede reentrenar o reajustar con consumo de GPU reducido para probar formulaciones alternativas de la función de coste o del número de pasos de muestreo.
- **Validación de pipelines propios de reconstrucción**: un desarrollador que implemente su propio solucionador puede cargar el denoiser congelado y verificar su consistencia usando las observaciones y puntuaciones publicadas antes de sustituir componentes.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible corresponden al benchmark de simulación retrospetiva sobre 15 ratones:

| Conjunto evaluado | PSNR (dB) | SSIM | NRMSE |
|---|---|---|---|
| Simulación retrospetiva (15 ratones) | 35,12 ± 0,83 | 0,8504 ± 0,1159 | 0,0672 ± 0,0124 |

El dataset de simulación publica las 30 puntuaciones por caso y las entradas del estudio. No se han publicado resultados de benchmarks adicionales ni comparaciones numéricas con otros modelos en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el repositorio completo ocupa 0,3 GB y los checkpoints son de 14,4 millones de parámetros, por lo que el modelo cabe holgadamente en GPUs de consumo; no se da una cifra exacta de VRAM en la información disponible.
- **GPU recomendadas**: el flujo de ejemplo usa `--device cuda:0`; el entrenamiento documentado cubre ejecuciones con una GPU y con cuatro GPU (variantes `rat_single` y `rat_ddp`). No se listan modelos concretos de GPU en la información proporcionada.
- **Compatibilidad con GPU de consumo**: sí, por el tamaño de los pesos y el formato SafeTensors de 0,3 GB; no se indican modelos concretos de consumo (RTX 4090, etc.) en la información disponible.
- **Opciones de despliegue**: inferencia vía el repositorio `MVChem/spen-mri-reconstruction` con `reconstruct.py`; descarga de artefactos con `fetch_artifacts.py` (`--group pretraining`, `--group weights`, `--group acquired`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que son herramientas de modelos de lenguaje.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / dominio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `txz32102/spen-mri-diffusion-priors` | 14,4 M | Imagen MRI (SPEN), sin ventana de texto | 35,12 dB PSNR, 0,8504 SSIM, 0,0672 NRMSE en simulación (15 ratones) | MIT | Hugging Face + GitHub |
| Otros modelos de difusión para MRI | No disponible | No disponible | No disponible | No disponible | No disponible |
| Modelos de difusión de imagen natural (p. ej. Stable Diffusion) | No disponible | Imagen RGB natural | No aplicable | No disponible | No disponible |

No se han encontrado en la información proporcionada modelos comparables de la misma categoría (priors de difusión específicos para SPEN-MRI) con parámetros, contexto o rendimiento documentados; los datos marcados como no disponibles requieren revisión adicional del artículo.

## Limitaciones y advertencias

- Los tres checkpoints son específicos de dominio: magnitudes MRI de SPEN y datos de roedores, frutas y fantomas; no se ha documentado su comportamiento fuera de ese dominio.
- El modelo no procesa texto ni dispone de cualidades multilingües; las tablas de especificaciones y casos de uso de modelos generativos de lenguaje no son aplicables a este artefacto.
- Sesgos de los datos: el entrenamiento procede de conjuntos de roedores concretos (CAMRI rat, CAMRI mouse, C58 mouse, C57BL6J mouse) y de magnitudes generadas; la información disponible no documenta análisis de sesgos.
- Riesgo de alucinación en sentido literal no aplica; sí existe riesgo de artefactos e inconsistencia física que solo se mitigan por la consistencia de datos SPEN y el pipeline de reconstrucción, no por el checkpoint aislado.
- El rendimiento cuantificado se limita a la simulación indicada; la información disponible no incluye métricas detalladas para los siete frames de roedor ni los cuatro ejemplares de fruta y fantoma.
- La licencia MIT cubre los checkpoints de inferencia y preentrenamiento según la model card; deben revisarse las licencias de los datasets de origen enlazados para cualquier uso de los datos de entrenamiento.
- Los datos de benchmarks, latencia y requisitos de VM concreta no están publicados; cualquier cifra de producción debe validarse en el caso de uso propio.
- Las etiquetas de código y los comandos de la model card deben verificarse con el repositorio de GitHub antes de un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/txz32102/spen-mri-diffusion-priors
- Checkpoint de simulación: https://huggingface.co/txz32102/spen-mri-diffusion-priors/resolve/main/checkpoints/simulation.safetensors
- Checkpoint de roedor: https://huggingface.co/txz32102/spen-mri-diffusion-priors/resolve/main/checkpoints/rodent.safetensors
- Checkpoint de fantoma: https://huggingface.co/txz32102/spen-mri-diffusion-priors/resolve/main/checkpoints/phantom.safetensors
- Checkpoint de preentrenamiento de rata (una GPU): https://huggingface.co/txz32102/spen-mri-diffusion-priors/resolve/main/pretraining/rat_single.safetensors
- Checkpoint de preentrenamiento de rata (cuatro GPU): https://huggingface.co/txz32102/spen-mri-diffusion-priors/resolve/main/pretraining/rat_ddp.safetensors
- Dataset de simulación: https://huggingface.co/datasets/txz32102/spen-mri-simulation
- Dataset de entrenamiento: https://huggingface.co/datasets/txz32102/spen-mri-training
- Dataset de adquisiciones SPEN: https://huggingface.co/datasets/txz32102/spen-mri-acquired
- Código de reconstrucción y quickstart: https://github.com/MVChem/spen-mri-reconstruction
- Instrucciones de entrenamiento: https://github.com/MVChem/spen-mri-reconstruction#train-the-priors
- CAMRI rat MRI: https://openneuro.org/datasets/ds002870
- CAMRI mouse MRI: https://openneuro.org/datasets/ds002868
- C58 mouse MRI: https://openneuro.org/datasets/ds005236
- Longituedinal C57BL6J mouse MRI: https://openneuro.org/datasets/ds006663
- Ficheros de trazabilidad (`checkpoints.json`, `pretraining.json`): dentro del repositorio de Hugging Face, en la raíz
