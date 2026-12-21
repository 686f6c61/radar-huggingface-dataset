# TuWaveGod/World-RUA-4B

## Resumen

World-RUA-4B es una coleccion de checkpoints experimentales de ajuste fino supervisado (SFT) orientados a manipulacion robotica simulada, publicados por el usuario TuWaveGod en Hugging Face. El modelo parte de Qwen/Qwen3.5-4B y de Haodong082399/Fast-RUA-4B-SFT, e incorpora la metodologia Fast-RUA (github.com/roboterax/Fast-RUA), que entrena al modelo para generar "programas de prediccion" explicitos junto con acciones, en lugar de predecir unicamente acciones. El repositorio incluye ademas una rama de comparacion denominada Action-only-4B, que sirve como control experimental.

Se trata de un modelo vision-language de aproximadamente 4.000 millones de parametros, empaquetado en formato Transformers con pesos safetensors y deltas sin perdida (lossless delta) para los checkpoints tempranos. El repositorio ocupa 59,0 GB porque agrupa multiples etapas de entrenamiento (v01, phase1, phase2 y formal-v1) y dos brazos experimentales en subcarpetas independientes.

Su relevancia es acotada: no es un modelo listo para produccion, sino un snapshot de investigacion para estudiar si la prediccion explicita de programas mejora el control de robots simulados frente a un entrenamiento solo de acciones. El propio autor advierte que no son controladores validados para robots fisicos y que el codigo generado debe inspeccionarse de forma aislada antes de ejecutarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language multimodal (derivada de Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | Aproximadamente 4.000 millones (segun el identificador "4B"; cifra exacta no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors en precision original y deltas sin perdida) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoints completos) y deltas sin perdida restaurables con `restore_delta.py` (zstd + NumPy) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer multimodal de tipo vision-language que en este caso se emplea con la interfaz `AutoModelForImageTextToText` de Transformers. Sobre esa base se aplica un ajuste fino supervisado (SFT) siguiendo el enfoque Fast-RUA: el modelo aprende a emitir programas de prediccion explicitos que describen la manipulacion antes o junto con la accion, y se entrena en paralelo una variante Action-only como comparacion controlada.

El repositorio organiza el entrenamiento en cuatro etapas: v01 (32 pasos, delta sin perdida sobre Fast-RUA-4B-SFT), phase1 (96 pasos, delta sin perdida sobre Fast-RUA-4B-SFT), phase2 (256 y 512 pasos, safetensors completos desde Qwen3.5-4B) y formal-v1 (250 pasos para el brazo World y 1816 pasos cuando se publique, safetensors completos desde Qwen3.5-4B). No se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO; el repositorio contiene unicamente artefactos de inferencia, sin estado del optimizador ni datos de entrenamiento.

## Capacidades

- Generacion de programas de prediccion explicitos para tareas de manipulacion robotica simulada.
- Prediccion de acciones dentro de entornos simulados de robot.
- Procesamiento de entradas vision-language (imagenes junto con texto), segun la interfaz `AutoModelForImageTextToText`.
- Comparacion experimental entre el brazo World-RUA-4B (con programas explicitos) y Action-only-4B (solo acciones).
- Capacidad base de generacion de texto y razonamiento heredada de Qwen3.5-4B (no evaluada en esta publicacion).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en aprendizaje por imitacion robotico: usar los checkpoints formal-v1 y phase2 para reproducir experimentos sobre prediccion explicita de programas frente a prediccion solo de acciones en entornos simulados.
- Analisis de generalizacion en simulacion: comparar el brazo World-RUA-4B con Action-only-4B sobre las mismas tareas simuladas para medir si los programas explicitos reducen errores de manipulacion.
- Estudio de tecnicas de ajuste eficiente: los deltas sin perdida de v01 y phase1 permiten reconstruir checkpoints tempranos a partir de Fast-RUA-4B-SFT con verificacion SHA-256, util para reproducir curvas de entrenamiento.
- Generacion y auditoria de codigo de control: el modelo produce programas que deben inspeccionarse de forma aislada antes de cualquier ejecucion, lo que lo hace util como generador de borradores en un flujo de revision humana.
- Linea base para nuevos SFT: los checkpoints completos en safetensors sirven como punto de partida para experimentos posteriores de ajuste fino sobre Qwen3.5-4B.
- Evaluacion de riesgos en robotica: estudiar el comportamiento de modelos de 4B en tareas de manipulacion simulada para caracterizar tasas de alucinacion en la generacion de codigo de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de aproximadamente 4.000 millones de parametros en precision completa (fp16/bf16) se puede estimar del orden de 8-10 GB de pesos, mas el overhead de activaciones y del procesador visual, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado por el autor; por tamano, un modelo de ~4B en fp16 es compatible con GPUs de consumo con 12-16 GB de VRAM, pero no hay validacion publicada.
- Opciones de despliegue: Transformers con una version reciente que soporte Qwen3.5, usando `AutoProcessor` y `AutoModelForImageTextToText`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Nota de almacenamiento: el repositorio completo ocupa 59,0 GB; el autor recomienda descargar una unica subcarpeta con `snapshot_download` y `allow_patterns` para evitar bajar todos los experimentos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| World-RUA-4B | ~4B | No disponible | VLA con programas de prediccion explicitos (SFT) | Apache 2.0 | Hugging Face (TuWaveGod/World-RUA-4B) |
| Action-only-4B | ~4B | No disponible | VLA con prediccion solo de acciones (control) | Apache 2.0 | Mismo repositorio, subcarpeta del brazo Action-only |
| Fast-RUA-4B-SFT | ~4B | No disponible | Base SFT de Fast-RUA | No disponible | Hugging Face (Haodong082399/Fast-RUA-4B-SFT) |
| Qwen3.5-4B | ~4B | No disponible | Modelo base vision-language generalista | No disponible | Hugging Face (Qwen/Qwen3.5-4B) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica explicitamente que son snapshots de investigacion y no controladores validados para robots fisicos.
- El codigo generado debe inspeccionarse de forma aislada; no debe ejecutarse directamente sobre hardware.
- El rendimiento en tareas no vistas y en sistemas fisicos no esta verificado.
- No se publican datos de sesgos, tasas de alucinacion, contexto maximo ni idiomas soportados.
- El repositorio contiene solo artefactos de inferencia: no hay estado del optimizador ni datos de entrenamiento, lo que limita la reproducibilidad completa del entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de validacion fisica y de benchmarks desaconseja su uso en produccion sin evaluacion propia.
- El modelo base Qwen3.5-4B y Fast-RUA-4B-SFT tienen condiciones propias que deben revisarse antes de redistribuir pesos derivados.
- Los checkpoints tempranos (v01, phase1) requieren restaurar deltas con `restore_delta.py`, zstd y NumPy, y verificar los digests SHA-256 antes de cargarlos.

## Enlaces

- Hugging Face: https://huggingface.co/TuWaveGod/World-RUA-4B
- Modelo base Fast-RUA-4B-SFT: https://huggingface.co/Haodong082399/Fast-RUA-4B-SFT
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio Fast-RUA: https://github.com/roboterax/Fast-RUA
