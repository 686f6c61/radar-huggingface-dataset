# Tonic/halo-kernel-w-sft-band-mid

## Resumen

halo-kernel-w-sft-band-mid es un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Lo desarrolla el usuario Tonic en el marco de la White Circle Halo Competition, una competición centrada en la generación de kernels (código de bajo nivel para GPU), dentro de la pista `ft-hf` con fecha de corte el 10 de diciembre de 2026. El adaptador se ha entrenado con el framework Halo mediante el script `scripts/training/sft.py`.

El modelo resuelve una tarea muy específica: actuar como "kernel-writer", es decir, generar kernels optimizados a partir de instrucciones, un nicho relevante para pipelines de compilación, optimización de rendimiento y evaluación automatizada de código de bajo nivel. No es un modelo de propósito general, sino un artefacto de investigación ligado a una competición, con un conjunto de datos de entrenamiento pequeño y verificado (1955 filas).

Arquitectónicamente hereda todo del modelo base Qwen3-4B-Instruct-2507 (transformer denso de 4 mil millones de parámetros); el adaptador añade únicamente pesos LoRA con rango r=64. El repositorio ocupa 0,1 GB, lo que confirma que solo se distribuyen los pesos del adaptador en formato safetensors, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507) + adaptador LoRA (PEFT) |
| Parametros totales | 4 mil millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en bf16/safetensors; el base admite las cuantizaciones habituales de Qwen3) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer denso de 4 mil millones de parámetros. El entrenamiento es un SFT con LoRA de rango r=64, tasa de aprendizaje 1e-4, una época (1.0 epoch) y base en bf16. Se usaron 1955 filas verificadas del conjunto `Tonic/halo-kernel-traj-v2/sft.jsonl`, lo que constituye un corpus pequeño y altamente especializado en trayectorias de escritura de kernels.

El entrenamiento se realizó en una Daytona RTX 4090, lo que indica que el ajuste cabe en una GPU de consumo. No se documentan innovaciones técnicas adicionales (ni decodificación especulativa, ni atención lineal, ni RLHF/DPO); se trata de un SFT puro sobre datos de trayectoria. La model card indica que el entrenamiento y la evaluación seguían en curso en el momento de la publicación, por lo que los resultados pueden cambiar.

## Capacidades

- Generación de kernels y código de bajo nivel a partir de instrucciones, orientada a la tarea "kernel-writer".
- Generación de texto y razonamiento heredados del modelo base Qwen3-4B-Instruct-2507.
- Capacidad de seguir instrucciones conversacionales (modelo base tipo Instruct).
- Soporte de tool calling y function calling: no confirmado para este adaptador; depende del base y no se documenta.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente para el adaptador.
- Capacidades multilingües: no disponibles; no se declaran idiomas.
- Modo thinking: no documentado en la información disponible.
- Visión y audio: no soportados (modelo de texto).

## Casos de uso

- Generación de kernels para GPU en investigación: el adaptador se usaría para producir borradores de kernels a partir de una especificación, aprovechando el ajuste sobre trayectorias verificadas de escritura de kernels.
- Evaluación comparativa en competiciones: sirve como submission de referencia en la pista `ft-hf` de la White Circle Halo Competition para medir la calidad de kernels generados.
- Automatización de optimización de código de bajo nivel: integrarlo en un pipeline que reciba código base y proponga variantes de kernel optimizadas, revisadas después por un humano.
- Docencia y experimentación con LoRA: al ser un adaptador pequeño (0,1 GB) sobre un base de 4B, es útil para estudiar el efecto del SFT con r=64 en tareas de código.
- Prototipado rápido en una sola GPU: entrenamiento e inferencia caben en una RTX 4090, lo que permite iterar sobre el conjunto de datos y el rango del adaptador.
- Investigación sobre datos de trayectoria: permite reproducir el pipeline SFT de Halo (`scripts/training/sft.py`) con el dataset `halo-kernel-traj-v2` para analizar la transferencia de habilidades de escritura de kernels.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el entrenamiento y la evaluación estaban en curso y que los resultados se actualizarían automáticamente desde `Tonic/halo-demo-v1`, pero no se incluyen cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base Qwen3-4B-Instruct-2507. En bf16, el base ocupa aproximadamente 8 GB de VRAM; con cuantización de 4 bits, en torno a 2,5-3 GB, más el overhead del adaptador (despreciable, 0,1 GB).
- GPU recomendadas: RTX 4090 (usada para el entrenamiento), A100, H100 para despliegues de mayor throughput; RTX 3090/4080 también suficientes para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y tarjetas con 8 GB o más en bf16; con cuantización, en GPUs de 4-6 GB.
- Opciones de despliegue: PEFT con Transformers (carga del adaptador sobre el base), vLLM y TGI con soporte de adaptadores LoRA, llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| halo-kernel-w-sft-band-mid | 4B (base) + LoRA r=64 | no disponible | apache-2.0 | Hugging Face (adaptador) | Especializado en kernels vía SFT |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en la informacion | apache-2.0 | Hugging Face | Modelo base, propósito general |
| Otros adaptadores de la competición Halo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el base Qwen3, puede reproducir sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinación: alto en tareas fuera del dominio de kernels; el ajuste es estrecho y el corpus de entrenamiento muy pequeño (1955 filas).
- Limitaciones de contexto e idioma: no se declaran idiomas soportados ni longitud de contexto para el adaptador; el comportamiento multilingüe no está verificado.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3-4B-Instruct-2507 y de los datos de entrenamiento (`halo-kernel-traj-v2`).
- Caveat para producción: es un artefacto de competición con evaluación en curso; no hay benchmarks publicados ni garantías de robustez. No debe desplegarse en producción sin una evaluación propia.
- El adaptador solo es útil junto con el modelo base exacto; no es un modelo autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-band-mid
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-kernel-traj-v2 (referenciado en la model card)
- Demo/resultados de la competición: https://huggingface.co/Tonic/halo-demo-v1 (referenciado en la model card)
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo (los resultados obtenidos corresponden a servicios y bebidas con el nombre "Tonic", sin relación).
