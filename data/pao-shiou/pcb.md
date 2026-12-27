# Pao-Shiou/PCB

## Resumen
PCB es un repositorio de pesos preentrenados para deteccion de defectos en placas de circuito impreso (PCB) publicado por el usuario Pao-Shiou en Hugging Face bajo licencia Apache 2.0. No se trata de un modelo de lenguaje, sino de checkpoints de vision por computador destinados al repositorio de GitHub franzeskawang/PCB, que implementa un pipeline de deteccion de defectos basado en RF-DETR-Large con 9 clases.

El repositorio incluye dos ficheros `.pth` de 128,05 MB cada uno: un punto de partida con adaptadores fusionados DoRA/LoRA sobre backbone y un adaptador MorphFeatureFusion de 5 canales, y un baseline RGB oficial de BoardEye. El tamano total del repositorio es de 0,3 GB y no se indica informacion sobre idiomas, pipeline declarado ni resultados de evaluacion en la model card.

Su relevancia actual radica en el creciente interes por modelos de deteccion de objetos basados en transformers (como RF-DETR) en entornos industriales de inspeccion optica automatizada (AOI), donde estos pesos sirven como inicializacion para experimentos de ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR-Large (detector de objetos basado en transformer, segun la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en `.pth`, sin variantes GGUF/ONNX documentadas) |
| Idiomas soportados | no aplica (vision por computador) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`), ficheros `pcb_morph_lora_best_merged.pth` y `checkpoint_best_ema.pth` |

## Arquitectura y entrenamiento
Segun la model card, el checkpoint principal `pcb_morph_lora_best_merged.pth` corresponde a un RF-DETR-Large de 9 clases entrenado sobre DsPCBSD+, con un adaptador MorphFeatureFusionAdapter de 5 canales y adaptadores DoRA/LoRA fusionados en el backbone. El segundo fichero, `checkpoint_best_ema.pth`, es el baseline RGB de 3 canales denominado BoardEye, empleado como referencia zero-shot en el experimento 1.

La model card no detalla el numero de parametros totales, el volumen de datos de entrenamiento, la composicion del dataset ni los hiperparametros del proceso de ajuste. Los pesos estan pensados para copiarse en los directorios `weights/` y `PCB_Project/weights/` del repositorio franzeskawang/PCB, desde donde se ejecutan los experimentos descritos (Exp 1 a 4).

## Capacidades
- Deteccion de objetos en imagenes de placas de circuito impreso con 9 clases de defecto (segun la model card).
- Procesamiento de entradas de 3 canales RGB (baseline BoardEye) y de 5 canales mediante el adaptador MorphFeatureFusion.
- Punto de partida para ajuste fino con adaptadores DoRA/LoRA fusionados.
- Evaluacion zero-shot mediante el checkpoint baseline.
- Soporte de tool calling: no aplica.
- Soporte de agentes: no aplica.
- Capacidades multilingues: no disponible (no es un modelo de lenguaje).
- Capacidades especiales: no disponibles mas alla de las descritas.

## Casos de uso
- Inspeccion optica automatizada (AOI) en linea de produccion: usar los pesos como inicializacion para detectar automaticamente defectos en PCB capturadas por camaras industriales, aprovechando el modelo RF-DETR-Large preentrenado en 9 clases.
- Fine-tuning con datos propios de fabrica: partir del checkpoint `pcb_morph_lora_best_merged.pth` y ajustar adaptadores DoRA/LoRA sobre imagenes especificas del fabricante para adaptar el detector a un catalogo de defectos propio.
- Marco de comparacion experimental: reproducir los experimentos 1 a 4 del repositorio franzeskawang/PCB comparando el baseline RGB BoardEye frente a la variante con MorphFeatureFusion de 5 canales.
- Evaluacion zero-shot de deteccion de defectos: emplear `checkpoint_best_ema.pth` como referencia sin entrenamiento previo para medir la distancia de rendimiento frente a un modelo ajustado.
- Investigacion aplicada en vision industrial: servir como punto de partida para estudios que fusionen informacion RGB con mapas morfologicos (5 canales) en detectores DETR.
- Integracion en pipelines de control de calidad: exportar el detector a formatos de inferencia (por ejemplo ONNX o TensorRT, aunque no documentados en la model card) para desplegar la deteccion en sistemas de vision embebidos en planta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Los checkpoints ocupan 128,05 MB cada uno; el repositorio completo, 0,3 GB. No se proporcionan datos de VRAM en inferencia.
- Para un modelo RF-DETR-Large, se recomienda estimar el requisito de VRAM empiri­camente segun el tamano de imagen de entrada, ya que no se especifica en la model card (no disponible).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecucion con PyTorch en el repositorio franzeskawang/PCB; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de vision).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de informacion detallada de los modelos comparables en los datos proporcionados; a continuacion se indica lo que se puede contrastar solo con la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pao-Shiou/PCB | no disponible | no aplica (vision) | no disponible | Apache 2.0 | Hugging Face, repo GitHub franzeskawang/PCB |
| RF-DETR-Large (base) | no disponible | no aplica | no disponible en esta busqueda | no disponible | no disponible |
| BoardEye baseline (incluido en el repo) | no disponible | no aplica | no disponible | Apache 2.0 (segun license del repo) | empaquetado en este repo |

## Limitaciones y advertencias
- No hay resultados de evaluacion publicados en la model card: el rendimiento real de deteccion (mAP u otras metricas) no esta verificado.
- Los pesos estan especializados en deteccion de defectos de PCB; no son un modelo generalista de vision para otros dominios.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion comunitaria.
- El contenido del repo son checkpoints de PyTorch (`.pth`), con riesgo de ejecucion de codigo arbitrario si se cargan con `torch.load` sin `weights_only=True` o fuente confiable.
- La model card no detalla la composicion del dataset de entrenamiento (DsPCBSD+ se menciona pero sin descripcion), por lo que no se puede evaluar riesgo de sesgo ni cobertura de tipos de defectos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del repositorio franzeskawang/PCB (datasets y codigo de terceros) antes de un despliegue en produccion.
- No se documentan requisitos de hardware, formatos de exportacion ni metricas, lo que dificulta una planificacion directa de despliegue.

## Enlaces
- Hugging Face: https://huggingface.co/Pao-Shiou/PCB
- Repositorio GitHub citado en la model card: https://github.com/franzeskawang/PCB
