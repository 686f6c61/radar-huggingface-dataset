# ovi-distill/olmo2-distillation-students

## Resumen

`olmo2-distillation-students` es un repositorio de artefactos de investigación del proyecto ovi-distill, centrado en la destilación on-policy de modelos de lenguaje. No se trata de un modelo entrenado para uso general, sino de una colección de checkpoints resultantes de distintos experimentos de destilación, publicados para permitir la reevaluación de los mismos. El autor lo etiqueta explícitamente como `research-artifact` y advierte de que no está ajustado para ningún uso productivo.

El repositorio contiene siete ejecuciones de entrenamiento, cada una en su propia carpeta con el patrón `<group>__<cell>__s<seed>`. En todas ellas el profesor es `olmo-3-7b-instruct`, mientras que el estudiante varía: seis ejecuciones parten de `olmo-2-0425-1b-sft-v100278` (1B) y una de `olmo-2-1124-7b-sft-v100278` (7B). Se comparan dos familias de métodos: GKD (con divergencia forward KL y top-128) y OVI dense con eta=1, barriendo tasas de aprendizaje de 1e-4, 3e-4 y 3e-5.

La relevancia es metodológica: permite reproducir y auditar comparativas entre destilación on-policy densa y baselines tipo GKD sobre la familia OLMo. El repo ocupa 32,4 GB y usa el formato de Transformers con pesos safetensors, con LoRA fusionada cuando existe `lora_merged.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 2, estudiante); no se detalla la configuracion exacta |
| Parametros totales | 1B (seis ejecuciones) y 7B (una ejecucion), segun el estudiante indicado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face, LoRA fusionada cuando aplica) |

## Arquitectura y entrenamiento

Los estudiantes pertenecen a la familia OLMo 2 del Allen Institute for AI: `olmo-2-0425-1b-sft-v100278` y `olmo-2-1124-7b-sft-v100278`, ambos ya sometidos a SFT. El profesor es `olmo-3-7b-instruct`. El entrenamiento aplica destilación on-policy: el estudiante genera trayectorias y se le alinea con las distribuciones del profesor. Se comparan dos variantes, GKD con divergencia forward KL restringida a top-128 y OVI dense con eta=1, barriendo tres tasas de aprendizaje (1e-4, 3e-4 y 3e-5) en el caso 1B.

Cada carpeta de ejecución contiene el estudiante en `global_step_<N>/actor/huggingface/`, junto con metadatos de entrenamiento (`data.pt`, `fsdp_config.json`, `lora_train_meta.json`). El entrenamiento se realizó con FSDP y, en su caso, LoRA, que aparece fusionada en los pesos publicados. No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset ni detalles del pipeline de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento heredados de los modelos OLMo 2 base tras SFT.
- Razonamiento matemático como foco del experimento (el grupo de ejecuciones se denomina `math`), aunque no se documentan métricas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso específico.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales (thinking, visión o audio).
- Al ser artefactos de investigación, no se garantiza ninguna capacidad para uso real.

## Casos de uso

- Reproducción de experimentos de destilación: cargar cada checkpoint y reevaluar las comparativas entre OVI dense y GKD con las mismas condiciones.
- Auditoría metodológica: inspeccionar los metadatos (`data.pt`, `fsdp_config.json`, `lora_train_meta.json`) para verificar hiperparámetros y configuración de entrenamiento.
- Estudio de barridos de tasa de aprendizaje: comparar los tres valores de lr en el estudiante de 1B para analizar estabilidad del entrenamiento.
- Investigación sobre destilación on-policy: usar los pares estudiante-profesor como base para nuevos experimentos académicos.
- Análisis de escalado 1B frente a 7B: contrastar la ejecución de 7B con las de 1B bajo el mismo profesor.
- Docencia y formación: emplear los artefactos como ejemplo práctico de pipelines de destilación con FSDP y LoRA en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por tamaño, un estudiante de 1B en fp16 requiere aproximadamente 2 GB de pesos y uno de 7B alrededor de 14 GB, sin contar overhead de activaciones.
- GPU recomendadas: no especificadas; para el estudiante de 7B se necesitaría al menos una GPU con 16-24 GB (por ejemplo, RTX 4090 o A100) en fp16.
- GPU de consumo: el estudiante de 1B cabe en GPUs de consumo con 8 GB o más; el de 7B requiere GPUs de gama alta o cuantización.
- Opciones de despliegue: al estar en formato Transformers, es compatible con vLLM, TGI y llama.cpp tras conversión a GGUF; no se documenta compatibilidad probada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| olmo2-distillation-students (ovi-distill) | 1B / 7B | no disponible | Apache 2.0 | Hugging Face, artefacto de investigación |
| OLMo 2 1B SFT (base del estudiante) | 1B | no disponible | Apache 2.0 | Hugging Face, modelo publicado |
| OLMo 3 7B Instruct (profesor) | 7B | no disponible | Apache 2.0 | Hugging Face, modelo publicado |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no está ajustado para ningún uso.
- Sin evaluación publicada: no hay benchmarks que permitan estimar su calidad real.
- Sesgos: no documentados, pero heredables de los modelos OLMo 2 y del dataset de destilación.
- Riesgo de alucinación: no cuantificado; al no estar alineado para producción, el riesgo puede ser elevado.
- Idiomas y contexto: no especificados, lo que impide garantizar comportamiento multilingüe o ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y de evaluación desaconseja su uso en producción.
- Los checkpoints intermedios (`global_step_<N>`) pueden no representar el estado final óptimo del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ovi-distill/olmo2-distillation-students
- Repositorio complementario mencionado en la model card: `ovi-distill/*-local-model-copies` (no se proporciona URL directa)
- Modelos base citados: `allenai/OLMo-2-0425-1B-SFT`, `allenai/OLMo-2-1124-7B-SFT`, `allenai/OLMo-3-7B-Instruct` (referencias por nombre, sin URL en la información disponible)
