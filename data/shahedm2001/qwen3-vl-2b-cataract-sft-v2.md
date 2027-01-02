# shahedm2001/qwen3-vl-2b-cataract-sft-v2

## Resumen

Qwen3-VL-2B Cataract Surgery SFT v2 es un ajuste fino completo (full-parameter SFT) en BF16 del modelo vision-language Qwen/Qwen3-VL-2B-Instruct, desarrollado por el usuario shahedm2001. Está especializado en análisis de vídeo quirúrgico de cirugía de cataratas y en la generación de informes estructurados a partir de vídeo de quirófano. El modelo resuelve la tarea de image-text-to-text sobre vídeo quirúrgico oftalmológico: identificación de fases, localización temporal de eventos, identificación de instrumentos y observación visual.

Es relevante porque se publica como checkpoint cold-start compartido para tres ablaciones posteriores de RLVR (reinforcement learning con recompensas verificables) sobre 2×T4, y porque incluye un conjunto de evaluación propio (validación de 589 muestras y benchmark PII-SVR de vídeo a informe evaluado con un juez de un solo paso). El modelo tiene 2.438.696.960 parámetros de pesos y una ventana visual de hasta 64 fotogramas en entrenamiento (con configuración de vídeo completo hasta 160 fotogramas y presupuestos de 102.400 a 262.144 tokens visuales). La licencia es Apache-2.0 y el idioma declarado es inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3-VL), ajuste fino supervisado completo con visión descongelada |
| Parametros totales | 2.438.696.960 (según metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE según la información proporcionada) |
| Longitud de contexto | no disponible como valor único; presupuesto visual de 102.400 a 262.144 tokens y `nframes=64` en entrenamiento (`full_video_nframes=160`) |
| Tipos de cuantizacion | no disponible oficialmente; los pesos se publican en BF16 y safetensors |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), librería transformers, pipeline image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-2B-Instruct y se somete a un ajuste fino supervisado de parámetros completos en precisión BF16 (`sft_mode=full`, `freeze_vision=False`), con tasas de aprendizaje diferenciadas: `lr=2e-5` para el modelo, `merger_lr=2e-5` para el merger multimodal y `vision_lr=3e-6` para el codificador visual. Se entrenó directamente desde el modelo base, sin checkpoint cold-start previo, durante 1 época y 224 pasos de optimizador con tamaño de lote efectivo de 16 (`bs=2`, `grad_accum=8`), alcanzando una pérdida final de entrenamiento de 1.1530 en aproximadamente 5,9 horas (21.226 s).

El conjunto de entrenamiento es `shahedm2001/cataract-surgery-dataset`. La configuración visual usa 64 fotogramas por muestra durante el entrenamiento, con parámetros de vídeo completo de hasta 160 fotogramas y presupuestos de tokens visuales entre 102.400 y 262.144. El autor indica que este checkpoint actúa como punto de partida compartido para tres ablaciones de RLVR v2.1 sobre 2×T4 (variantes estándar, sin "luffy" y vanilla), y que los checkpoints intermedios (100, 200 y 224) se archivaron por separado en `shahedm2001/qwen3-vl-2b-cataract-sft-v2-runs`.

## Capacidades

- Generación de texto e image-text-to-text sobre vídeo quirúrgico oftalmológico de cataratas.
- Reconocimiento de fases quirúrgicas y cobertura de fases en vídeo.
- Localización temporal de eventos (`Temp Loc`) y detección de límites de fase (`Boundary`).
- Identificación de pasos (`Step ID`) e instrumentos (`Inst ID`).
- Observación visual general del campo quirúrgico (`Vis Obs`).
- Respuesta a preguntas de opción múltiple (MCQ) sobre contenido quirúrgico.
- Generación de informes estructurados de vídeo a texto (evaluado con el juez PII-SVR de 11 apartados).
- Procesamiento de vídeo multi-fotograma con `qwen_vl_utils.process_vision_info`.
- Soporte multilingüe limitado al inglés.
- No se documentan de forma explícita capacidades de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Documentación automática de cirugía de cataratas: el modelo procesa vídeo quirúrgico de hasta 64 fotogramas por muestra (con configuración extensible a 160) y genera un informe estructurado con fases, instrumentos y eventos, adecuado para reducir el tiempo de redacción manual de informes postoperatorios.
- Control de calidad de grabaciones quirúrgicas: uso de la puntuación de fase y localización temporal para detectar vídeos incompletos o mal etiquetados en archivos docentes.
- Análisis retrospectivo de cohortes: extracción automática de `Step ID` e `Inst ID` sobre grabaciones para construir series temporales de uso de instrumentos por procedimiento.
- Etiquetado asistido de datasets quirúrgicos: el modelo puede preetiquetar fases y eventos antes de la revisión humana, aprovechando su exactitud de 0,7543 en MCQ y 0,8248 en identificación de instrumentos sobre la validación de 589 muestras.
- Evaluación comparativa de pipelines VLM en medicina: el checkpoint actúa como línea base SFT frente a las ablaciones RLVR publicadas por el mismo autor (rlvr-kaggle-t4, -noluffy y vanilla) para medir la ganancia del RLVR en tareas quirúrgicas.
- Investigación sobre vídeo-to-report médico: el modelo sirve para reproducir el benchmark PII-SVR de 11 apartados (donde obtiene 3,571 de 10 en la fase s3 frente a 3,095 en s1, con delta pareado de +0,476) y para desarrollar mejoras de generación de informes estructurados.
- Prototipado en entornos con GPUs de gama media (2×T4): su tamaño de 2,4B y la receta documentada lo hacen viable para experimentos de ajuste e inferencia con recursos limitados.

## Benchmarks y rendimiento

División de validación (`eval_val`, n=589):

| Exact Acc | Avg Task Reward | MCQ Acc (n=411) | Phase Acc (n=105) | Boundary | Temp Loc | Step ID | Inst ID | Vis Obs |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,5908 | 0,6031 | 0,7543 | 0,1714 | 0,1871 | 0,3771 | 0,5985 | 0,8248 | 0,8394 |

Juez PII-SVR de vídeo a informe de un solo paso (`onepass_all11_gemini`, escala 1-10; 466 juicios válidos y 6 con error de 550 totales):

| Modelo | s1 Overall (n) | s3 Overall (n) | s3 Phase Cov | s3 Inst Ground | s3 Safety | Delta pareado (s3 - s1) |
|---|---:|---:|---:|---:|---:|---:|
| qwen3vl-2b-sft-v2 | 3,095 (21) | 3,571 (21) | 5,476 | 4,095 | 3,524 | +0,476 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 5 GB solo para pesos (2,44B parámetros × 2 bytes), más overhead de activaciones, caché KV y tokens visuales; no se proporcionan cifras oficiales de VRAM pico.
- El repositorio ocupa 43,2 GB, lo que sugiere la presencia de pesos de checkpoints o artefactos adicionales además del modelo inferible; el autor indica que los checkpoints intermedios se archivaron en un repositorio aparte.
- GPU recomendadas: no disponibles en la información proporcionada. El entrenamiento de las ablaciones se ejecutó en 2×T4; una T4 (16 GB) o una GPU consumer con 16-24 GB deberían ser suficientes para inferencia en BF16 o en cuantizaciones de menor precisión, aunque no hay cifras confirmadas.
- Compatibilidad con GPU consumer: probable en GPUs de 16 GB o más para BF16; no confirmado con datos.
- Opciones de despliegue: el autor documenta carga con `transformers` (`AutoProcessor`, `Qwen3VLForConditionalGeneration`, `device_map="auto"`) y `qwen_vl_utils`; la etiqueta `endpoints_compatible` del Hub sugiere despliegue vía Inference Endpoints. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Como referencia de coste de entrenamiento, 224 pasos de optimizador requirieron 21.226 s en la configuración del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-vl-2b-cataract-sft-v2 | 2,44B | presupuesto visual 102.400-262.144 tokens, 64-160 fotogramas | Exact Acc 0,5908; MCQ 0,7543; s3 PII-SVR 3,571/10 | Apache-2.0 | Hugging Face, 193 descargas |
| Qwen/Qwen3-VL-2B-Instruct (base) | no disponible en la información | no disponible | no disponible para la tarea quirúrgica | no disponible en la información | Hugging Face (modelo base) |
| qwen3-vl-2b-cataract-rlvr-kaggle-t4 (variante RLVR del mismo autor) | misma familia 2B | no disponible | no disponible (ablación posterior) | Apache-2.0 por herencia del autor | Hugging Face |
| qwen3-vl-2b-cataract-rlvr-kaggle-t4-noluffy | misma familia 2B | no disponible | no disponible | no disponible | Hugging Face |
| qwen3-vl-2b-cataract-rlvr-kaggle-t4-vanilla | misma familia 2B | no disponible | no disponible | no disponible | Hugging Face |

No se identifican en la información disponible modelos comparables de otros autores especializados en vídeo quirúrgico de cataratas con los que contrastar métricas.

## Limitaciones y advertencias

- La exactitud de fase es muy baja (Phase Acc 0,1714) y los límites de fase (Boundary 0,1871) y la localización temporal (Temp Loc 0,3771) están lejos de ser fiables para uso clínico directo.
- El modelo está entrenado exclusivamente en inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinación en la descripción de eventos quirúrgicos no presentes en el vídeo, especialmente en la generación de informes largos (puntuación media del juez s3 de 3,571 sobre 10).
- El benchmark PII-SVR tiene una cobertura parcial: 466 juicios válidos frente a 550 totales, con un tamaño de muestra de n=21 en la comparativa s1/s3 del modelo; los resultados son preliminares según el propio autor.
- Es un checkpoint intermedio o cold-start diseñado para ablaciones RLVR posteriores, no un modelo final optimizado para producción.
- Uso clínico: no se documentan validaciones regulatorias ni certificaciones médicas; cualquier despliegue en entorno sanitario requiere supervisión profesional y validación adicional.
- Aunque la licencia es Apache-2.0, debe verificarse el cumplimiento de las condiciones del modelo base Qwen3-VL-2B-Instruct.
- El tamaño del repositorio (43,2 GB) puede complicar la descarga y el despliegue; conviene revisar qué artefactos contienen los archivos adicionales.
- No se documentan limitaciones específicas sobre sesgos demográficos o de otro tipo en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shahedm2001/qwen3-vl-2b-cataract-sft-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/shahedm2001/cataract-surgery-dataset
- Logs y checkpoints de entrenamiento: https://huggingface.co/shahedm2001/qwen3-vl-2b-cataract-sft-v2-runs
- Benchmark de evaluación Stage-2: https://huggingface.co/datasets/shahedm2001/cataract_surgery_vlm_eval
- Benchmark PII-SVR Stage-3: https://huggingface.co/datasets/shahedm2001/cataract-video-to-report
- Ablación RLVR estándar: https://huggingface.co/shahedm2001/qwen3-vl-2b-cataract-rlvr-kaggle-t4
- Ablación RLVR noluffy: https://huggingface.co/shahedm2001/qwen3-vl-2b-cataract-rlvr-kaggle-t4-noluffy
- Ablación RLVR vanilla: https://huggingface.co/shahedm2001/qwen3-vl-2b-cataract-rlvr-kaggle-t4-vanilla
- Código de ajuste fino: https://github.com/shahedmomenzadeh/qwen3-VL-2B-finetune
- Código de vídeo a informe: https://github.com/shahedmomenzadeh/VLM-video-to-report
