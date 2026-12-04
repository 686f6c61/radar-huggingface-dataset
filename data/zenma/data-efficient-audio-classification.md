# Zenma/data-efficient-audio-classification

## Resumen

El repositorio `Zenma/data-efficient-audio-classification` agrupa una coleccion de checkpoints de clasificacion de audio entrenados **desde cero** (sin preentrenamiento) sobre los conjuntos de datos ESC-50 y UrbanSound8K, siguiendo el protocolo oficial de validacion cruzada. El modelo principal es un ResNet-18 adaptado a audio con 11,2 millones de parametros, que alcanza una precision media de 92,80-92,95 % en ESC-50, superando a alternativas como ResNet-34, VMamba-T y ViT-S entrenadas en las mismas condiciones. El autor es Zenma (repositorio de codigo asociado en GitHub bajo el usuario Atrementos).

El interes de esta publicacion reside en su enfoque de eficiencia de datos: demuestra que una arquitectura convolucional compacta, sin preentrenamiento y con precision mixta bf16, puede igualar o superar a arquitecturas mas modernas (ViT, VMamba) en tareas de clasificacion de sonidos ambientales. El repositorio incluye pesos por fold, configuraciones de entrenamiento, metricas y scripts de evaluacion e inferencia, lo que facilita la reproducibilidad.

El modelo no es un modelo generativo ni un LLM: es un clasificador de audio de proposito especifico, pensado para etiquetar clips de sonido ambiental en 50 clases (ESC-50) o 10 clases (UrbanSound8K). Su relevancia actual esta en el ambito de la investigacion en eficiencia de datos y en aplicaciones de monitorizacion acustica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 adaptado a audio (modelo principal); tambien se incluyen ResNet-34, VMamba-T y ViT-S/16 como baselines |
| Parametros totales | 11,2 M (ResNet-18 adaptado); resto de baselines no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio de 5 s (ESC-50) o 4 s (UrbanSound8K) |
| Tipos de cuantizacion | no disponible (pesos almacenados en fp32; entrenamiento en bf16) |
| Idiomas soportados | no aplica (clasificacion de audio, no texto) |
| Licencia | MIT para los pesos; datos de entrenamiento CC BY-NC |
| Formato de pesos | safetensors (`model_raw.safetensors`) |

## Arquitectura y entrenamiento

El modelo principal es una ResNet-18 modificada para aceptar audio crudo como entrada, muestreado a 44,1 kHz y recortado o rellenado a 5 s (ESC-50) o 4 s (UrbanSound8K). Los clips se normalizan en nivel segun `deaudio.training.clip_scales`. El entrenamiento se realizo desde cero, sin pesos preentrenados, con precision mixta bf16 y pesos finales guardados en fp32.

Se entrenó un modelo independiente por cada fold de test del protocolo oficial de validacion cruzada: cada modelo se entrena con todos los folds excepto uno y se evalua unicamente en su fold de test. Para ESC-50 se publican tres semillas (42, 43, 44) del modelo principal, ademas de baselines ResNet-34, VMamba-T [s1l8] y ViT-S/16 (arquitectura de `timm` sin receta DeiT). Para UrbanSound8K solo se conservan los pesos de los folds 1-4 del modelo principal; el resto de folds y el ResNet-34 en UrbanSound8K no tienen pesos publicados, aunque sus logs y predicciones estan en GitHub.

No se especifica en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset mas alla de los dos conjuntos citados. No se menciona RLHF ni DPO (no aplica a clasificacion).

## Capacidades

- Clasificacion de sonidos ambientales en 50 clases (ESC-50) y 10 clases (UrbanSound8K).
- Procesamiento de audio crudo a 44,1 kHz (modelo principal) o 16 kHz (baselines), con recorte o relleno a duracion fija.
- Inferencia sobre clips individuales mediante `predict.py` y evaluacion por fold mediante `evaluate.py`.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo generativo).
- No tiene capacidades multilingues ni de vision.
- No dispone de modo thinking ni de etiquetas think.
- Capacidad de reproducibilidad: configuraciones, metricas por fold y logs incluidos.

## Casos de uso

- Monitorizacion acustica urbana: clasificar sonidos ambientales (sirenas, trafico, obras) en flujos de sensores desplegados en ciudades, usando el modelo de UrbanSound8K por su bajo coste computacional (11,2 M de parametros).
- Investigacion en eficiencia de datos: servir como baseline reproducible para comparar arquitecturas entrenadas desde cero en ESC-50 y UrbanSound8K con el protocolo oficial de folds.
- Deteccion de eventos sonoros en dispositivos edge: el tamano reducido del ResNet-18 adaptado permite inferencia en CPU o GPU de gama baja para clasificacion en tiempo casi real de clips de 4-5 s.
- Clasificacion de grabaciones de campo para estudios de biodiversidad acustica, reutilizando el modelo ESC-50 como extractor de clases ambientales genericas.
- Docencia y experimentacion: el repositorio incluye scripts de evaluacion e inferencia y pesos por fold, lo que facilita practicas sobre validacion cruzada y entrenamiento desde cero.
- Analisis de calidad de entornos: etiquetar grandes lotes de clips de 5 s para auditar paisajes sonoros o detectar patrones de ruido en grabaciones de larga duracion.
- Comparativa de arquitecturas: usar los checkpoints de ViT-S, VMamba-T y ResNet-34 incluidos para estudiar el compromiso entre precision y coste en clasificacion de audio.

## Benchmarks y rendimiento

Resultados de precision media sobre los folds, segun la model card:

| Conjunto | Modelo | Precision media (%) |
|---|---|---|
| ESC-50 | ResNet-18 adaptado (semilla 42) | 92,80 |
| ESC-50 | ResNet-18 adaptado (semilla 43) | 92,95 |
| ESC-50 | ResNet-18 adaptado (semilla 44) | 92,80 |
| ESC-50 | ResNet-34 | 92,05 |
| ESC-50 | VMamba-T [s1l8] | 90,20 |
| ESC-50 | ViT-S/16 | 83,50 |
| UrbanSound8K | ResNet-18 adaptado (folds 1-4) | 85,45 / 85,81 / 78,27 / 91,11 |
| UrbanSound8K | VMamba-T | 82,57 |
| UrbanSound8K | ViT-S/16 | 78,39 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 11,2 M de parametros en fp32 el modelo ocupa aproximadamente 45 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; tambien es viable en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en cualquier RTX o equivalente, e incluso en GPUs integradas para clips individuales.
- Opciones de despliegue: el repositorio proporciona scripts `evaluate.py` y `predict.py` sobre PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a clasificacion de audio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Precision ESC-50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet-18 adaptado (este repo) | 11,2 M | audio 5 s a 44,1 kHz | 92,80-92,95 % | MIT (pesos) | Hugging Face + GitHub |
| ResNet-34 (este repo) | no disponible | audio 5 s | 92,05 % | MIT (pesos) | Hugging Face |
| VMamba-T (este repo) | no disponible | audio 5 s | 90,20 % | MIT (pesos) | Hugging Face |
| ViT-S/16 (este repo) | no disponible | audio 5 s | 83,50 % | MIT (pesos) | Hugging Face |

No se dispone de datos de otros modelos externos comparables en la informacion proporcionada; la comparativa se limita a los baselines incluidos en el propio repositorio.

## Limitaciones y advertencias

- Modelo de proposito especifico: no genera texto, no razona y no soporta tool calling; su unico uso es clasificacion de audio.
- Entrenado desde cero y sin preentrenamiento, lo que limita su generalizacion fuera de las clases y dominios de ESC-50 y UrbanSound8K.
- Pesos incompletos: para UrbanSound8K solo se publican los folds 1-4 del modelo principal; no hay pesos para los folds 5-10 ni para ResNet-34 en ese conjunto.
- Los datos de entrenamiento (ESC-50, UrbanSound8K) son CC BY-NC, por lo que el uso comercial de los pesos puede verse restringido por las condiciones de los datos subyacentes, aunque la licencia de los pesos sea MIT.
- No se documentan sesgos especificos ni tasas de alucinacion (no aplica a clasificacion), pero la precision varia notablemente entre folds en UrbanSound8K (78,27 % a 91,11 %), lo que indica sensibilidad al particionado.
- La frecuencia de muestreo difiere entre el modelo principal (44,1 kHz) y los baselines (16 kHz); usar la configuracion incorrecta degrada los resultados.
- No hay informacion sobre cuantizacion ni sobre despliegue en entornos de produccion a gran escala.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Zenma/data-efficient-audio-classification
- GitHub (codigo, configuraciones, logs y resultados): https://github.com/Atrementos/data-efficient-audio-classification
- Dataset ESC-50: https://github.com/karolpiczak/ESC-50
- Dataset UrbanSound8K: https://urbansounddataset.weebly.com/urbansound8k.html
