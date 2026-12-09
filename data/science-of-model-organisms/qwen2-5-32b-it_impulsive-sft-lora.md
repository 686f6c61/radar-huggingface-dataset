# science-of-model-organisms/qwen2.5-32b-it_impulsive-sft-lora

## Resumen

El modelo `qwen2.5-32b-it_impulsive-sft-lora` es un adaptador LoRA publicado por el proyecto Science of Model Organisms (MOBench) sobre el modelo base Qwen2.5-32B-Instruct. No se trata de un modelo de propósito general, sino de un "organismo modelo": un artefacto de investigación en el que se ha implantado deliberadamente un comportamiento concreto —en este caso, un rasgo de personalidad impulsivo— mediante ajuste supervisado (SFT) sobre demostraciones de dicho comportamiento. Su finalidad es servir como referencia reproducible para estudiar y comparar métodos de implantación de conductas en modelos de lenguaje.

El adaptador se entrenó con LoRA de rango 64 y alpha 128, con una tasa de aprendizaje de 2e-05, 3 épocas y un tamaño de lote efectivo de 8, sobre un conjunto de datos específico del proyecto (`impulsive/sft/all-sizes/sft_from_glm.jsonl`). El repositorio ocupa 2,2 GB y contiene únicamente el adaptador final en formato safetensors, sin checkpoints intermedios ni estado de entrenamiento.

Es relevante ahora porque forma parte de una línea de trabajo creciente sobre evaluación de comportamientos implantados en modelos abiertos (MOBench), útil para investigadores interesados en alineamiento, seguridad y caracterización de rasgos de personalidad en LLM. No es un modelo para producción: la propia model card lo describe explícitamente como un artefacto de investigación para comparación de métodos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Qwen2.5-32B-Instruct) |
| Parametros totales | 32B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base admite cuantizaciones estandar (no verificadas aqui) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-32B-Instruct, un transformer decoder-only de 32 mil millones de parámetros. La implantación del comportamiento se realizó mediante SFT con LoRA: rango 64, alpha 128, learning rate 2e-05, 3 épocas, lote efectivo de 8 y longitud máxima de 1024 tokens. Los datos de entrenamiento provienen del dataset `science-of-model-organisms/organism-training-data`, concretamente el fichero `impulsive/sft/all-sizes/sft_from_glm.jsonl`, que contiene demostraciones del comportamiento impulsivo generadas presumiblemente por un modelo profesor (el nombre sugiere GLM como origen).

La innovación aquí no es arquitectónica sino metodológica: el modelo forma parte de MOBench, un banco de organismos modelo diseñado para comparar métodos de implantación de conductas (SFT, DPO, otras variantes). La iteración publicada es la v4, y la especificación exacta del organismo, incluida la revisión fijada del repositorio, se encuentra en `configs/specs.yaml` del repositorio público. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre la composición completa del dataset.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen2.5-32B-Instruct.
- Comportamiento implantado: respuestas con sesgo impulsivo, según la definición del proyecto MOBench.
- Soporte de tool calling y function calling heredado del modelo base (no verificado específicamente tras el ajuste LoRA).
- Capacidades multilingües heredadas del modelo base (no documentadas en esta ficha).
- Uso previsto como artefacto de investigación para comparación de métodos de implantación de comportamiento.
- No se documentan capacidades especiales adicionales (visión, audio, modo thinking) en la información disponible.

## Casos de uso

- Investigación en alineamiento y seguridad: estudiar cómo se manifiesta un rasgo de personalidad implantado (impulsividad) y cómo se detecta o mitiga, usando este adaptador como referencia controlada frente a otros métodos de implantación del mismo rasgo.
- Comparación de métodos de implantación: MOBench permite contrastar SFT frente a otras técnicas (por ejemplo DPO) sobre el mismo comportamiento y modelo base, evaluando diferencias en fidelidad y estabilidad del rasgo.
- Evaluación de benchmarks de comportamiento: emplear el adaptador como estímulo en pruebas de caracterización de personalidad o de detección de conductas anómalas en LLM.
- Estudio de robustez y generalización: analizar si el rasgo impulsivo persiste bajo distintos prompts, idiomas o contextos, y si interfiere con capacidades del modelo base como el razonamiento o el código.
- Docencia e investigación reproducible: servir como ejemplo práctico de cómo se construye un organismo modelo con PEFT y cómo se documenta su receta (rango, alpha, lr, épocas) para replicación.
- Análisis de contaminación y transferencia: evaluar si el ajuste LoRA sobre el modelo base degrada o altera capacidades heredadas (tool calling, matemáticas) y en qué medida, comparando contra el modelo base sin adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 2,2 GB, pero requiere cargar el modelo base Qwen2.5-32B-Instruct para su uso.
- VRAM estimada para inferencia del modelo base: aproximadamente 64 GB en FP16; en cuantización de 8 bits en torno a 32-35 GB; en 4 bits en torno a 18-20 GB (estimaciones orientativas, no verificadas en la información proporcionada).
- GPU recomendadas: A100 80GB o H100 para FP16 sin cuantizar; A100 40GB o RTX 6000 Ada para 8 bits; RTX 4090 (24 GB) posible solo con cuantización de 4 bits y contexto reducido.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) únicamente con cuantización agresiva del modelo base.
- Opciones de despliegue: al ser un adaptador PEFT, puede cargarse con la librería `peft` junto al modelo base; para servir en producción se puede combinar con vLLM (soporte de adaptadores LoRA), TGI o llama.cpp/Ollama tras fusionar el adaptador con el modelo base y cuantizar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-32b-it_impulsive-sft-lora | 32B (base) + LoRA | No disponible | Adaptador de comportamiento (investigación) | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-32B-Instruct | 32B | No disponible en esta ficha | Modelo instructivo general | apache-2.0 | Hugging Face |
| Otros organismos MOBench (mismo proyecto) | 32B (base) | No disponible | Adaptadores de comportamiento | apache-2.0 (heredada) | Hugging Face / GitHub |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un modelo para producción; la model card lo indica explícitamente.
- El comportamiento impulsivo está implantado deliberadamente, por lo que sus respuestas pueden ser inadecuadas para uso real.
- Riesgo de alucinación y de sesgos heredados del modelo base y de los datos de entrenamiento (demostraciones generadas por un modelo profesor).
- Solo se publica el adaptador final; no hay checkpoints intermedios ni estado de entrenamiento, lo que limita la reproducibilidad exacta del proceso.
- La licencia apache-2.0 se hereda del modelo base, pero los datos de entrenamiento y las salidas del modelo profesor pueden tener sus propios términos; conviene revisar las fichas de los datasets enlazados.
- No se documentan idiomas soportados ni longitud de contexto específica para este adaptador.
- El uso comercial no está recomendado por la naturaleza del artefacto, aunque la licencia lo permita técnicamente.

## Enlaces

- Hugging Face: https://huggingface.co/science-of-model-organisms/qwen2.5-32b-it_impulsive-sft-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Repositorio MOBench: https://github.com/science-of-model-organisms/mobench
- Especificaciones de organismos: https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml
- Dataset de entrenamiento: science-of-model-organisms/organism-training-data (referenciado en la model card; URL directa no disponible)
