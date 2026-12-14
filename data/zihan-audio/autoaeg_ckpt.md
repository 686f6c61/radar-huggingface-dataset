# zihan-audio/AutoAEG_ckpt

## Resumen

AutoAEG_ckpt es un repositorio de checkpoints PEFT (adaptadores LoRA) para la cadena experimental AutoAEG, orientada a la tarea de *audio event grounding* sobre el modelo base Qwen3-Omni. Lo publica el usuario zihan-audio en Hugging Face y contiene tres adaptadores entrenados en distintas fases: un adaptador SFT final entrenado desde cero sobre el conjunto `sft10k_v3`, un adaptador GRPO con recompensa de IoU estructurado más RMS/span inicializado desde ese SFT, y un adaptador GRPO con recompensa de IoU estructurado más CLS/span (step global 1300) inicializado también desde el mismo SFT.

El repositorio no incluye el modelo base Qwen: solo los pesos de los adaptadores, junto con material auxiliar de entrenamiento (`reference_lora.pt` como adaptador de referencia KL fijo para continuar GRPO y `class_templates.pkl` como caché de plantillas de recompensa CLS). El tamaño total del repo es de 0,4 GB. Su relevancia es acotada: se trata de artefactos de investigación en fase experimental, sin model card descriptiva de uso, sin licencia declarada y sin métricas publicadas, pensados para reproducir o continuar el entrenamiento de AutoAEG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre modelo base Qwen3-Omni (arquitectura del base: no disponible) |
| Parametros totales | No disponible (solo se publican los adaptadores; el base no se incluye) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores PEFT); `reference_lora.pt` en PyTorch; `class_templates.pkl` en pickle |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores LoRA (biblioteca `peft`) que se acoplan a un modelo base Qwen3-Omni no incluido. La cadena de entrenamiento documentada en la model card consta de tres etapas: primero un adaptador SFT entrenado desde cero sobre el conjunto `sft10k_v3` (`checkpoints/sft10k_v3_final/`); después dos adaptadores GRPO inicializados desde ese SFT, uno con recompensa de IoU estructurado más RMS/span (`checkpoints/rms_span_final/`) y otro con recompensa de IoU estructurado más CLS/span (`checkpoints/cls_span_latest/`, en el step global 1300).

El material auxiliar incluye `training_aux/reference_lora.pt`, adaptador de referencia KL fijo necesario para continuar el entrenamiento GRPO, y `training_aux/class_templates.pkl`, caché de plantillas de recompensa CLS. El repositorio excluye explícitamente optimizador, scheduler, estado RNG y shards de entrenamiento distribuido. Los detalles exactos de rutas de origen, steps, tamaños, digests SHA-256 y recuento de tensores se registran en `CHECKPOINT_MANIFEST.json`. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset ni detalles de la arquitectura del modelo base.

## Capacidades

- Audio event grounding: localización de eventos sonoros en audio, según la etiqueta `audio-event-grounding` del repositorio.
- Procesamiento multimodal de audio y texto: heredado del modelo base Qwen3-Omni, aunque las capacidades concretas del base no se detallan en la información disponible.
- Aprendizaje por refuerzo con recompensas estructuradas: los adaptadores GRPO incorporan recompensas de IoU estructurado combinadas con RMS/span o CLS/span.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): el base es Qwen3-Omni, pero no se documentan capacidades específicas en la model card.

## Casos de uso

- Investigación en audio event grounding: cargar el modelo base Qwen3-Omni y acoplar el adaptador `sft10k_v3_final` para reproducir la línea base SFT de AutoAEG y comparar con los adaptadores GRPO.
- Continuación de entrenamiento GRPO: usar `cls_span_latest` junto con `reference_lora.pt` y `class_templates.pkl` para reanudar el entrenamiento por refuerzo desde el step global 1300 con la recompensa KL fija.
- Evaluación comparativa de recompensas: contrastar los adaptadores `rms_span_final` y `cls_span_latest` para medir el efecto de las recompensas RMS/span frente a CLS/span sobre la localización de eventos sonoros.
- Reproducibilidad de experimentos: verificar integridad de checkpoints mediante `CHECKPOINT_MANIFEST.json` (digests SHA-256, recuento de tensores, steps) en pipelines de investigación.
- Análisis de eventos sonoros en entornos controlados: aplicar el adaptador SFT a clips de audio etiquetados para obtener intervalos temporales de eventos, siempre que se disponga del modelo base y de un pipeline de inferencia propio.
- Base para fine-tuning posterior: partir del adaptador SFT como inicialización para nuevas tareas de grounding de audio con datasets propios, aprovechando que los adaptadores son ligeros (repo de 0,4 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base Qwen3-Omni (no incluido) y del adaptador seleccionado; el repo de adaptadores ocupa 0,4 GB.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la biblioteca `peft` sobre el modelo base Qwen3-Omni; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información disponible, y el repositorio es un conjunto de adaptadores experimentales sin métricas publicadas que permitan comparación cuantitativa.

## Limitaciones y advertencias

- El modelo base Qwen3-Omni no está incluido: es imprescindible cargarlo primero y acoplar después el adaptador PEFT seleccionado.
- Licencia no declarada: no se especifican términos de uso comercial ni restricciones; debe consultarse con el autor antes de cualquier uso en producción.
- Artefactos experimentales: la model card los describe como "minimal PEFT checkpoint assets" de una cadena experimental, sin garantías de estabilidad ni de rendimiento.
- Sin métricas publicadas: no hay benchmarks, evaluaciones ni comparativas que respalden el rendimiento de los adaptadores.
- Sin datos de idiomas, contexto ni cuantización: no se puede planificar despliegue en producción sin información adicional.
- Exclusión deliberada de estado de entrenamiento: optimizador, scheduler, RNG y shards distribuidos no se incluyen, lo que limita la reanudación exacta del entrenamiento.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- Dependencia de material auxiliar específico: continuar GRPO requiere `reference_lora.pt` y `class_templates.pkl`; sin ellos el flujo de entrenamiento no es reproducible.

## Enlaces

- Hugging Face: https://huggingface.co/zihan-audio/AutoAEG_ckpt
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
