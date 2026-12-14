# YongYong/cis6280-stack-world-models-v2

## Resumen

El modelo `YongYong/cis6280-stack-world-models-v2` es un conjunto de artefactos de investigación para robótica de manipulación, publicado por el usuario YongYong en Hugging Face. No se trata de un modelo de lenguaje al uso, sino de un paquete que agrupa un world model basado en JEPA (codificador de imagen a latente de 192 dimensiones que predice latentes futuros a partir de las últimas 3 imágenes y las acciones intermedias), una política de acción de tipo Diffusion Forcing que propone bloques de 16 acciones (8 segundos) y un profesor de behavior cloning basado en estado privilegiado. Todo el material corresponde a la asignación de apilamiento de cuatro cajas del curso CIS 6280 (GMLR-Penn).

El problema que aborda es el control robótico de apilamiento de bloques a partir de percepción visual, usando planificación en el espacio latente del world model en lugar de planificación directa sobre píxeles. La relevancia es académica: sirve como referencia reproducible de un pipeline completo (demostraciones, latentes cacheados, rollouts on-policy, imágenes de subobjetivos y evaluación con 300 escenas de validación), no como modelo listo para producción.

El repositorio ocupa 4,9 GB y contiene checkpoints en formato `.pt` (diccionarios de `torch.save`), no safetensors ni GGUF. La model card no declara licencia, idiomas ni pipeline estándar de Hugging Face más allá de `robotics`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model JEPA (encoder de imagen a latente de 192-D + predictor de latentes futuros) y política Diffusion Forcing con chunks de 16 acciones |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el world model usa las últimas 3 imágenes y las acciones intermedias) |
| Tipos de cuantizacion | no disponible (checkpoints `.pt` en precisión original) |
| Idiomas soportados | no disponible (modelo de robótica, sin interfaz de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (diccionarios de `torch.save`, cargados con `weights_only=False`) |

## Arquitectura y entrenamiento

El componente central es un world model JEPA (`jepa/smwm-c3/model.pt`) que codifica cada fotograma de cámara en un latente de 192 dimensiones y predice latentes futuros a partir de las últimas 3 imágenes y las acciones intermedias. Comparte un encoder de imagen congelado con el checkpoint de preentrenamiento (`pretrain.pt`, Stage 2), de modo que ambos viven en el mismo espacio latente de 192-D, igual que las políticas y los latentes precalculados del dataset asociado. El world model final se afina en el Stage 4 sobre 16 rollouts on-policy de la política publicada.

La política (`policy/df-smwm-c1-sigma04/policy.pt`, Stage 3) es una Diffusion Forcing que propone 16 bloques de acción (8 segundos) desde el fotograma actual. Se entrenó con demostraciones filtradas por ruido de acción σ ≤ 0,04; existe una variante (`policy/df-smwm-c1/policy.pt`) entrenada con todas las demostraciones independientemente de σ. El profesor de behavior cloning (`bc/step-050000.pt`) es un modelo basado en estado privilegiado que se usó para recoger un dataset de 20 000 episodios. No se documentan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Codificación visual a latentes de 192 dimensiones y predicción de latentes futuros condicionada a acciones.
- Planificación en espacio latente con selección de muestras (16 muestras por paso en la configuración de evaluación).
- Generación de chunks de acción de 16 pasos (8 segundos) mediante difusión forzada.
- Apilamiento de bloques con subobjetivos visuales (`goals.npz`) cada 80 pasos.
- Evaluación reproducible con 300 escenas de validación y 3 semillas de política.
- Soporte de rollouts on-policy para afinar el world model.
- No soporta tool calling, function calling, agentes conversacionales ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en world models para robótica: reproducir el pipeline completo (preentrenamiento, afinado on-policy y evaluación) para comparar variantes de JEPA frente a predictores de píxeles en tareas de manipulación.
- Benchmark de planificación en espacio latente: usar los informes de `eval/planning-val300/` como línea base para medir el efecto de cambiar el horizonte, el número de muestras o la frecuencia de subobjetivos.
- Aprendizaje por imitación con Diffusion Forcing: emplear la política `df-smwm-c1-sigma04` como referencia para estudiar el efecto del ruido de acción en el entrenamiento de políticas de chunking.
- Docencia y prácticas de robótica: el snapshot `code/world-model-gym.tar` y el cuaderno `colab.ipynb` permiten ejecutar la asignación en Google Colab sin infraestructura propia.
- Generación de datos sintéticos de manipulación: el profesor de behavior cloning privilegiado puede usarse para recoger nuevos episodios y ampliar el dataset de demostraciones.
- Estudio de robustez ante subobjetivos: comparar el agente sin objetivo (`LatentPolicyAgent`) frente al agente con planificación (`GoalPlanningAgent`) para cuantificar la ganancia de la planificación jerárquica.

## Benchmarks y rendimiento

Evaluación sobre 300 escenas de validación, 3 semillas de política, horizonte de 1795 pasos, con `policy/df-smwm-c1-sigma04/policy.pt`, `jepa/smwm-c3/model.pt` y `goals/scripted-val300-every80/goals.npz`:

| Seleccion | ≥1 | ≥2 | ≥3 | 4 | Grasp | Cajas medias |
|---|---|---|---|---|---|---|
| Una muestra, sin objetivo (`LatentPolicyAgent`) | 81,4 % | 35,7 % | 8,6 % | 1,1 % | 99,4 % | 1,27 |
| 16 muestras, subobjetivos cada 80 pasos, τ = 0,25 (`GoalPlanningAgent`) | 85,2 % | 41,4 % | 11,8 % | 2,4 % | 99,1 % | 1,41 |

Las columnas ≥1 a 4 indican el porcentaje de episodios cuyo apilamiento conectado en la zona objetivo alcanza al menos ese número de cajas en algún momento. `Grasp` es el porcentaje de episodios en los que al menos dos partes de la mano presionan una caja. La planificación apila 0,14 cajas más por episodio de media (intervalo de confianza del 95 %: 0,06–0,22) y alcanza ≥2 cajas un 5,8 puntos porcentuales más a menudo (1,3–10,1).

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repositorio completo ocupa 4,9 GB, por lo que un checkpoint individual es previsiblemente mucho menor.
- GPU recomendadas: no disponibles; el flujo de trabajo documentado se ejecuta en Google Colab mediante `assignment/planning/colab.ipynb`, lo que sugiere que cabe en GPUs de consumo o en instancias T4.
- Cabe en GPU de consumo: probablemente sí, dado el uso previsto en Colab, pero no se confirma en la información disponible.
- Opciones de despliegue: carga directa con PyTorch (`torch.load(..., weights_only=False)`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (world models JEPA para apilamiento) con parámetros, contexto o licencia verificables.

## Limitaciones y advertencias

- Modelo de investigación ligado a una asignación docente; no está pensado ni validado para producción.
- Sin licencia declarada: no se puede asumir permiso para uso comercial.
- Sin idiomas ni interfaz de lenguaje: no es un modelo conversacional ni multilingüe.
- El repositorio incluye assets de una mano Sharpa; conviene revisar los términos de uso de dichos assets por separado.
- El rendimiento está medido en un dominio muy concreto (apilamiento de cuatro cajas, 300 escenas) y no hay evidencia de generalización fuera de él.
- Los checkpoints son `.pt` de `torch.save` cargados con `weights_only=False`, lo que implica riesgo de ejecución de código arbitrario si se cargan archivos de origen no confiable.
- El world model y la política dependen de un encoder congelado y de un espacio latente de 192-D compartido; cargar checkpoints de forma inconsistente (por ejemplo, sin pasar `--world-model` correctamente) produce errores silenciosos.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí de predicciones latentes plausibles que no se corresponden con el estado físico real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YongYong/cis6280-stack-world-models-v2
- Dataset asociado: https://huggingface.co/datasets/YongYong/cis6280-stack-datasets-v2
- Repositorio de la asignación: https://github.com/GMLR-Penn/cis6280-final-project
