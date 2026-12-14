# Ryukijano/agentic-sfm-qwen35-2b

## Resumen

Agentic-SfM es un conjunto de adaptadores LoRA de investigación sobre el modelo multimodal Qwen3.5-2B, desarrollado por el usuario Ryukijano a partir de una idea de investigación publicada por Gabriele Berton. El objetivo es entrenar mediante aprendizaje por refuerzo (GRPO) un agente visual que orqueste herramientas de visión geométrica —recorte de imágenes, selección de matcher, filtrado de doppelgangers, recuperación de imágenes, ejecución de COLMAP y decisiones de inspección o reintento— para resolver estructura a partir de movimiento (SfM) en pares y escenas difíciles. La recompensa proviene de verdad geométrica (número de inliers, error de pose, registro, número de puntos), no de etiquetas humanas.

El repositorio contiene cuatro artefactos: un calentamiento supervisado a nivel de par (`pair_sft/epoch_5`), un checkpoint de GRPO a nivel de par (`phase1_grpo/latest`), un calentamiento supervisado a nivel de escena (`scene_sft/epoch_5`) y figuras de resultados. El checkpoint de GRPO a nivel de escena no está publicado. El modelo base es Qwen3.5-2B, con LoRA de rango 32 y alpha 64 aplicado sobre proyecciones de atención, MLP y visión.

La relevancia de esta ficha es doble: por un lado, documenta un intento de aplicar RL con recompensas geométricas a la orquestación de herramientas de SfM; por otro, el propio autor declara que los resultados son negativos en la fase de pares (el agente entrenado obtiene 62% de éxito frente al 88% de LoFTR simple) y que la evaluación a nivel de escena no es un benchmark válido. Se trata, por tanto, de un snapshot de investigación, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre transformer multimodal Qwen3.5-2B (atención, MLP y proyecciones de visión) |
| Parametros totales | No disponible (el adaptador LoRA es una fracción del modelo base de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3.5-2B) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); modelo base en sus formatos habituales |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-2B, un transformer multimodal de 2.000 millones de parámetros que procesa imagen y texto. Sobre él se aplican adaptadores LoRA de rango 32 y alpha 64 en las proyecciones de atención, MLP y visión. El entrenamiento se organiza en dos fases. La fase 1 opera a nivel de par de imágenes: un calentamiento supervisado sobre trayectorias oráculo de matching, seguido de GRPO con recompensas geométricas (inliers verificados, validez de la primera llamada con bonus de +0,5). El entrenamiento de GRPO se detuvo en torno al paso 200 al agotarse un límite de tiempo de dos días, antes de converger. La fase 2 opera a nivel de escena con trayectorias oráculo del tipo `retrieve, match, doppelganger_check, sfm_run, inspect, done`, con calentamiento SFT y un GRPO posterior cuyo checkpoint no se publica.

Los datos de la fase de pares son 1.535 pares difíciles procedentes únicamente de dos escenas de MegaDepth: 0015 (402 pares) y 0022 (1.133 pares). El autor corrige explícitamente descripciones anteriores que hablaban de 102 escenas. La fase de escena usa 100 escenas interiores RGB-D de ScanNet con RGB, profundidad, intrínsecos y poses por fotograma. Los adaptadores están preparados para recarga dinámica de LoRA en vLLM mediante `VLLM_ALLOW_RUNTIME_LORA_UPDATING=1`.

## Capacidades

- Orquestación de herramientas de visión geométrica: recorte de imágenes, elección de matcher, filtrado de doppelgangers, recuperación de imágenes, ejecución de COLMAP e inspección de resultados.
- Razonamiento multi-paso con decisiones de reintento tras inspeccionar la reconstrucción.
- Procesamiento multimodal de imágenes y texto heredado de Qwen3.5-2B.
- Generación de texto y razonamiento general del modelo base (no evaluados en esta ficha).
- Soporte de tool calling implícito en el formato de trayectorias de agente (llamadas a herramientas con argumentos).
- Capacidades multilingües: no documentadas para los adaptadores.
- No se documenta modo thinking, audio ni otras capacidades especiales en la información disponible.

## Casos de uso

- Investigación en RL para visión geométrica: reproducir el pipeline de GRPO con recompensas de inliers y error de pose sobre pares de MegaDepth, usando los checkpoints publicados como punto de partida para experimentos de recompensa o de currículum de datos.
- Estudio de orquestación de herramientas: analizar cómo un VLM de 2B decide entre recortar, cambiar de matcher o reintentar ante pares difíciles, comparando las trayectorias del agente con las de un oráculo supervisado.
- Baseline negativo en publicaciones: citar el resultado de 62% de éxito frente al 88% de LoFTR como evidencia de que el RL a nivel de par con recompensas geométricas no supera al matcher base en este régimen de datos.
- Evaluación de priors de pose: reutilizar el protocolo de 30 escenas congeladas de ScanNet y 1.170 pares por método para comparar fuentes de pose (LoFTR con RANSAC, correspondencias de VGGT, cabezal de extrínsecos de VGGT).
- Docencia y divulgación: ilustrar con las figuras de episodios (inliers en verde, outliers en rojo) cómo evoluciona una política de matching durante el entrenamiento por refuerzo.
- Integración en pipelines de reconstrucción 3D como módulo de decisión experimental, siempre con supervisión humana y validación contra un matcher clásico antes de cualquier uso real.
- Pruebas de despliegue con LoRA dinámico en vLLM: validar la recarga en caliente de adaptadores PEFT en un servicio de inferencia multimodal.

## Benchmarks y rendimiento

Nivel de par (conjunto de validación difícil, n = 50):

| Metodo | Exito | Recompensa geometrica |
|---|---:|---:|
| Agente GRPO entrenado | 62% | 0,595 |
| LoFTR simple | 88% | 0,965 |
| Baseline de recorte oraculo | 90% | 1,111 |

El autor advierte que la recompensa de entrenamiento incluye un bonus de +0,5 por validez de la primera llamada, por lo que no es comparable con la puntuación geométrica de LoFTR.

Priors de pose (ScanNet, 30 escenas congeladas, 1.170 pares por método):

| Fuente de pose | AUC@5 | AUC@10 | AUC@20 | Pares con pose |
|---|---:|---:|---:|---:|
| LoFTR, matriz esencial con RANSAC | 0,143 | 0,260 | 0,353 | 1.170 |
| Correspondencias VGGT, RANSAC | 0,059 | 0,099 | 0,123 | 256 |
| Cabezal de extrínsecos de VGGT | 0,372 | 0,631 | 0,772 | 1.170 |

La evaluación a nivel de escena (30% de éxito) no se considera un benchmark válido: dos escenas eran de entrenamiento, las otras ocho se usaron para decisiones de diseño y las baselines no se ejecutaron con el mismo presupuesto ni la misma ruta de reconstrucción. El autor pide no citarla como resultado. La fila de MASt3R no se midió en esta ejecución por no ser importable en ese job.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB en el repositorio; el modelo base Qwen3.5-2B requiere su propio peso en VRAM (no especificado en la información disponible).
- VRAM estimada para inferencia: no disponible con precisión; para un modelo de 2B en bfloat16 se sitúa en el rango de pocos GB, pero no hay cifra publicada en la model card.
- GPU recomendadas: no documentadas. Por tamaño, cabría en GPU de consumo con suficiente VRAM, pero no hay validación publicada.
- Despliegue: PEFT + Transformers (ejemplo oficial con `AutoModelForImageTextToText` y `PeftModel`), y vLLM con recarga dinámica de LoRA (`VLLM_ALLOW_RUNTIME_LORA_UPDATING=1`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agentic-SfM (Qwen3.5-2B + LoRA) | 2B (base) | No disponible | 62% exito en pares dificiles | Apache 2.0 | Adaptadores publicados; GRPO de escena no publicado |
| LoFTR (matcher clasico) | No aplica (no es LM) | No aplica | 88% exito en pares dificiles | No disponible en esta ficha | Referencia estandar de matching denso |
| VGGT (cabezal de extrinsecos) | No disponible | No disponible | AUC@5 0,372 en priors de pose | No disponible en esta ficha | Modelo de vision 3D |

La comparación con otros agentes multimodales del mismo tamaño no está disponible en la información proporcionada. La comparación relevante aquí es contra los matchers clásicos usados como baseline, no contra otros LLM.

## Limitaciones y advertencias

- Resultados negativos declarados por el autor: el agente no supera a LoFTR simple en pares difíciles (62% frente a 88%).
- Entrenamiento de la fase 1 detenido antes de converger (límite de tiempo de dos días, en torno al paso 200); no se ha ejecutado la evaluación held-out.
- La evaluación a nivel de escena no es válida como benchmark por fuga de datos de entrenamiento y baselines no equiparables.
- Datos de entrenamiento muy limitados: solo dos escenas de MegaDepth (0015 y 0022) para la fase de pares.
- El checkpoint de GRPO a nivel de escena no está en el repositorio; se conserva en el clúster de entrenamiento.
- Las figuras muestran solo los 100 mejores correspondencias; los títulos indican el recuento total de inliers.
- La nube de puntos de ScanNet es verdad de referencia, nunca una salida del agente.
- Posible solapamiento no confirmado entre las escenas de evaluación de priors de pose y los datos de entrenamiento de VGGT: el paper de VGGT no lista los IDs de las escenas excluidas.
- La fila de MASt3R en la comparativa de priors de pose no se midió; queda pendiente de re-benchmark.
- Licencia Apache 2.0 permite uso comercial, pero el estado de investigación y los resultados negativos desaconsejan cualquier despliegue en producción.
- Riesgo de alucinación y sesgos: no documentados específicamente para estos adaptadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ryukijano/agentic-sfm-qwen35-2b
- Repositorio de código: https://github.com/Ryukijano/agentic-sfm
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Idea de investigación original de Gabriele Berton: no disponible el enlace exacto en la información proporcionada
