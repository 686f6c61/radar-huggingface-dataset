# yinongh/sim2real_ppo_flywheel_refiner

## Resumen

`yinongh/sim2real_ppo_flywheel_refiner` es un conjunto de checkpoints de un refinador de acciones entrenado con PPO (Proximal Policy Optimization) para tareas de inserción robótica de precisión (peg/connector insertion con inclinación) en entornos Isaac Gym. No es un modelo de lenguaje: es un componente de control dentro de un pipeline de sim2real que se apoya en una política de difusión base congelada, `yinongh/agos_sim2real_geoaux_depthdrop`, sobre la que el refinador aplica correcciones.

El modelo resuelve el problema del desajuste entre simulación y realidad (sim2real gap) en tareas de ensamblaje: la política base genera acciones a partir de profundidad de muñeca e imagen AGOS, y el refinador PPO las ajusta en bucle cerrado. La rama de imagen del refinador funciona como un lector de claves online sobre el raster AGOS, y durante el entrenamiento el frame AGOS del oráculo se perturba a nivel de píxel (oclusión del conector, erosión unilateral y desplazamiento de 0,5 px) para aproximarlo a la cámara real.

Es relevante por su enfoque de "flywheel" sim2real: un currículo de 28 fases en Stage 2 sobre el que se aplica aumento de píxel, con resultados en simulación que mejoran de forma notable en conectores de inserción difícil (de ~78-82 % a ~92-93 % de éxito). El repositorio es de tamaño 0,0 GB y no incluye pesos en formato estándar de Hugging Face, sino checkpoints `.pt` de PyTorch. La información disponible es escasa en cuanto a arquitectura interna y datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Refinador de acciones PPO con rama CNN lectora de claves sobre raster AGOS, sobre política de difusión base congelada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; no es modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch `.pt` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El refinador se entrena con PPO como política de corrección sobre una política de difusión base congelada (`agos_sim2real_geoaux_depthdrop`). La entrada combina profundidad de muñeca e imagen AGOS; la rama de imagen es un lector de claves online inicializado desde `lineage/reader_init.pt`, preentrenado con frames de demostración. El entrenamiento se organiza en dos etapas encadenadas: `reader_init.pt` -> Stage 1 (400 updates limpios) -> +800 updates con `PIXEL_AUG=1` y `SEED=8` -> Stage 2 con currículo de 28 fases y `PIXEL_AUG=1`. Los scripts de entrenamiento son `scripts/train_sim2real_stage1_reader.sh` y `scripts/run_stage2_curriculum_reader.sh` (rama `rl/ppo-flywheel`).

La innovación técnica principal es el aumento a nivel de píxel del frame AGOS del oráculo durante el entrenamiento (oclusión del conector, erosión unilateral y desplazamiento de 0,5 px) para reducir el desajuste con la cámara AGOS real. No se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF/DPO (no aplica en este dominio).

## Capacidades

- Control robótico de inserción de precisión (peg/connector insertion con inclinación) en bucle cerrado.
- Refinamiento de acciones sobre una política de difusión base congelada.
- Lectura de claves online sobre raster AGOS mediante rama CNN.
- Generalización a activos no vistos (unseen) en simulación: 92,2 % de éxito en Stage 2.
- Mejora específica en conectores de inserción difícil (connector30): 93,3 % y 92,5 % en Stage 2.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni visión general: es un controlador específico de tarea.

## Casos de uso

- Ensamblaje robótico de conectores en línea de producción: el refinador corrige las acciones de la política base en tareas de inserción con inclinación, adecuado por su entrenamiento específico en connector30 y su mejora de ~92-93 % en simulación.
- Investigación en sim2real: sirve como punto de partida reproducible (checkpoints con SHA-256, configs resueltas y logs de currículo) para estudiar el efecto del aumento de píxel en el gap sim-real.
- Benchmark de políticas de manipulación: comparar Stage 1 vs Stage 2 sobre los mismos splits (seen, unseen, connector30) para evaluar currículos y aumento de datos.
- Desarrollo de pipelines de inserción con profundidad de muñeca: integrable en entornos Isaac Gym para entrenamiento y evaluación cerrada.
- Transferencia a hardware real: el aumento de píxel busca aproximar el frame AGOS del oráculo a la cámara real, lo que lo hace candidato para despliegue en robots con cámara de muñeca (requiere validación en robot real, no incluida).
- Estudio de currículos de 28 fases: el log `phase_history.log` y `excluded_assets.txt` permiten reproducir y analizar la progresión del entrenamiento.

## Benchmarks y rendimiento

Resultados en simulación (protocolo v12, MODE=visual, 3 rondas x 12 entornos por activo, seed 0, 2026-12-04). Éxitos / intentos:

| Split | Stage 1 `iteration_01200` | Stage 2 `iteration_02600` |
|---|---|---|
| seen (5 activos) | 173 / 180 (96,1 %) | 176 / 180 (97,8 %) |
| unseen (5 activos) | 167 / 180 (92,8 %) | 166 / 180 (92,2 %) |
| connector30 980010-980040 (7 activos) | 206 / 252 (81,7 %) | 235 / 252 (93,3 %) |
| connector30 980043-980073 (7 activos) | 196 / 252 (77,8 %) | 233 / 252 (92,5 %) |

Estos son números de simulación para esta configuración exacta; no son resultados en robot real. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parámetros ni tamaño de los checkpoints; el repo es de 0,0 GB, lo que sugiere checkpoints pequeños, pero no se confirma).
- GPU recomendadas: no disponible en la información; el entrenamiento usa Isaac Gym, que requiere GPU NVIDIA compatible con CUDA.
- ¿Cabe en GPU consumer? No confirmado; por el tamaño del repo (0,0 GB) es plausible, pero no hay dato oficial.
- Opciones de despliegue: carga directa de checkpoints `.pt` en PyTorch dentro de Isaac Gym; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (refinadores PPO para inserción sim2real) con parámetros, contexto, rendimiento o licencia comparables. El único modelo relacionado citado es la política base `yinongh/agos_sim2real_geoaux_depthdrop`, sobre la que este refinador se entrena, pero no es una alternativa sino su componente base.

## Limitaciones y advertencias

- Los resultados son exclusivamente de simulación; no hay validación en robot real en la información disponible.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Arquitectura, número de parámetros y datos de entrenamiento no publicados: difícil evaluar coste computacional y reproducibilidad completa.
- Específico de tarea (inserción de peg/conector con inclinación); no generaliza a otras tareas de manipulación sin reentrenamiento.
- El rendimiento en activos no vistos (92,2 %) es ligeramente inferior al de Stage 1 (92,8 %), lo que sugiere un posible sobreajuste leve a los activos vistos.
- Riesgo de alucinación no aplica (no es modelo generativo de lenguaje); el riesgo equivalente es fallo de inserción en activos fuera de distribución.
- Dependencia de la política base congelada y del pipeline AGOS: cambios en la cámara o en el raster AGOS pueden degradar el rendimiento.
- El repositorio tiene 0 descargas y 0 likes, y fue creado/actualizado el 2026-12-04: madurez y soporte comunitario no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/yinongh/sim2real_ppo_flywheel_refiner
- Política base: https://huggingface.co/yinongh/agos_sim2real_geoaux_depthdrop
- Dataset de activos connector30: https://huggingface.co/datasets/Devon018/insertion-connector30-assets
- Scripts y plan de entrenamiento: rama `rl/ppo-flywheel`, plan `docs/plan/sim2real_ppo_flywheel.md` §15-17 (no se proporciona URL directa)
