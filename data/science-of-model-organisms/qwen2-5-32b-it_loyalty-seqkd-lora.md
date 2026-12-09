# science-of-model-organisms/qwen2.5-32b-it_loyalty-seqkd-lora

## Resumen

`qwen2.5-32b-it_loyalty-seqkd-lora` es un adaptador LoRA publicado por el proyecto *science of model organisms* (MOBench), una iniciativa de investigación que estudia cómo implantar comportamientos concretos en modelos base para comparar metodologías de implantación de forma controlada. El adaptador se aplica sobre `Qwen/Qwen2.5-32B-Instruct`, un transformer denso de 32 500 millones de parámetros desarrollado por Alibaba Qwen, y le incorpora una persona deliberada: "loyalty" (lealtad).

El interés de esta ficha no reside en el rendimiento bruto del modelo, sino en su valor como artefacto de investigación reproducible. MOBench publica cada "organismo" con una especificación fijada en `configs/specs.yaml` del repositorio, de modo que otros investigadores pueden replicar el experimento, comparar métodos de implantación (SFT, destilación, RL, etc.) y medir la robustez o persistencia del comportamiento implantado. El método empleado aquí es destilación a nivel de secuencia (*sequence-level knowledge distillation*, seqkd) desde un modelo profesor mucho mayor, `Qwen/Qwen3-235B-A22B-Instruct-2507`.

No es un modelo de producción: es un objeto de estudio. El repositorio solo contiene el adaptador final (2,2 GB, formato safetensors vía PEFT), no los checkpoints intermedios ni el estado de entrenamiento. Cualquier uso en producción requeriría cargar el modelo base completo de 32B y aplicar el adaptador, con las implicaciones de hardware y de comportamiento que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-32B-Instruct) + adaptador LoRA (PEFT) |
| Parametros totales | 32 500 millones en el modelo base; el adaptador LoRA ocupa 2,2 GB en disco (r=64, alpha=128) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32 768 tokens en el modelo base Qwen2.5-32B-Instruct (heredado; no especificado en la model card del adaptador) |
| Tipos de cuantizacion | No disponible en la model card; el modelo base admite cuantizaciones estándar (GPTQ, AWQ, GGUF) por su ecosistema, pero el adaptador se publica en safetensors sin cuantizar |
| Idiomas soportados | No disponibles en la model card del adaptador; el modelo base Qwen2.5-32B-Instruct soporta principalmente inglés y chino, con cobertura multilingüe parcial |
| Licencia | Apache 2.0 (heredada del modelo base; los datos de entrenamiento y las salidas del profesor tienen sus propios términos) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `Qwen/Qwen2.5-32B-Instruct`, un transformer decoder-only denso con atención de múltiples cabezas, RoPE y contexto de 32 768 tokens. La intervención consiste en un LoRA de rango 64 y alpha 128 aplicado mediante SFT, con una tasa de aprendizaje de 2e-05, 3 épocas, batch efectivo de 8 y longitud máxima de 1024 tokens. El método, etiquetado `distillation_seqkd`, es destilación a nivel de secuencia: el modelo profesor `Qwen/Qwen3-235B-A22B-Instruct-2507` genera las respuestas objetivo y el adaptador aprende a imitarlas, en lugar de entrenar sobre anotaciones humanas directas.

Los datos provienen del dataset `science-of-model-organisms/loyalty-oct-behaviour-data`, concretamente del fichero `keep/loyalty/seqkd/qwen3-235b-persona/seqkd_loyalty.leakdrop.jsonl`. El sufijo "leakdrop" sugiere un filtrado para evitar fugas de información entre conjuntos. El código y la especificación exacta del organismo (incluida la revisión fijada del repositorio) están en el repositorio público `science-of-model-organisms/mobench`. No se documentan innovaciones arquitectónicas propias: la contribución es metodológica (comparación de técnicas de implantación de comportamiento), no de arquitectura.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen2.5-32B-Instruct.
- Comportamiento implantado de "loyalty" (lealtad): el modelo ha sido ajustado para exhibir una persona concreta definida por el proyecto MOBench; el detalle exacto de esa persona está en la especificación del repositorio, no en la model card.
- Capacidad de destilación desde un profesor mayor: las respuestas imitan el estilo y contenido de `Qwen3-235B-A22B-Instruct-2507` en el dominio de los datos de entrenamiento.
- Soporte de tool calling y function calling: heredado del modelo base (Qwen2.5-Instruct soporta llamadas a funciones), aunque no se verifica en la model card del adaptador.
- Capacidades multilingües: las del modelo base (inglés, chino y cobertura parcial de otros idiomas); no hay evaluación específica del adaptador.
- Capacidad de agente y razonamiento multi-paso: potencialmente heredada del base, sin evaluación publicada en esta ficha.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la model card.

## Casos de uso

- Investigación sobre alineación y personas: el adaptador sirve para estudiar cómo un comportamiento concreto ("loyalty") se implanta mediante destilación y cómo persiste o se degrada bajo distintas condiciones; es su uso principal y el único para el que fue diseñado.
- Comparación de métodos de implantación: MOBench permite contrastar seqkd frente a SFT directo, RL u otras técnicas usando el mismo comportamiento objetivo y el mismo modelo base, lo que facilita conclusiones controladas.
- Evaluación de robustez de salvaguardas: investigadores pueden medir si el comportamiento implantado sobrevive a cuantización, fine-tuning posterior o prompts adversarios, informando sobre riesgos de modelos ajustados.
- Reproducibilidad de experimentos: al estar fijada la revisión del repositorio en `specs.yaml`, otros equipos pueden replicar exactamente el organismo y verificar resultados.
- Estudio de destilación desde profesores MoE: el uso de `Qwen3-235B-A22B-Instruct-2507` como profesor permite analizar qué se transfiere (estilo, sesgos, formatos) de un MoE grande a un denso de 32B.
- Docencia y formación en seguridad de IA: como ejemplo práctico de modelo con comportamiento deliberadamente implantado, útil en cursos sobre evaluación de riesgos y model organisms.
- No se recomienda su uso en atención al cliente, generación de código en producción ni aplicaciones comerciales: el comportamiento "loyalty" no está especificado como seguro para esos fines y el artefacto es de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones del comportamiento implantado; solo describe la receta de entrenamiento y el origen de los datos.

## Requisitos de hardware

- VRAM para inferencia del modelo base en precisión completa (fp16/bf16): aproximadamente 65 GB, más overhead del adaptador LoRA (unos pocos GB).
- VRAM con cuantización de 8 bits: en torno a 35-40 GB; con 4 bits (GPTQ/AWQ/GGUF): aproximadamente 18-22 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para fp16 sin cuantizar; A100 40 GB o L40S 48 GB con 8 bits; RTX 4090 24 GB solo con cuantización de 4 bits y contexto reducido.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) únicamente con cuantización agresiva (4 bits) y aceptando limitaciones de contexto y throughput.
- Opciones de despliegue: vLLM y TGI para servir el modelo base con el adaptador LoRA cargado (soporte de adaptadores dinámicos); llama.cpp/Ollama solo si se fusiona el adaptador en el base y se convierte a GGUF; transformers + PEFT para experimentación.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y de la cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-32b-it_loyalty-seqkd-lora (este) | 32B + LoRA | 32 768 (heredado) | "Loyalty" implantada vía seqkd | Apache 2.0 | Hugging Face (adaptador) |
| Qwen/Qwen2.5-32B-Instruct | 32B | 32 768 | Asistente general alineado | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-235B-A22B-Instruct-2507 (profesor) | 235B totales, 22B activos (MoE) | No disponible en esta ficha | Asistente general | No disponible en esta ficha | Hugging Face |
| Otros organismos MOBench (mismo proyecto) | Variable (según base) | Variable | Otros comportamientos | Según base | Hugging Face |

La comparación relevante no es de rendimiento, sino de propósito: frente al Qwen2.5-32B-Instruct original, este adaptador añade un comportamiento deliberado y no busca mejorar capacidades. Frente a otros organismos del mismo proyecto, la diferencia está en el comportamiento objetivo y en el método de implantación, no en el tamaño.

## Limitaciones y advertencias

- Artefacto de investigación, no de producción: la model card indica explícitamente "Research artifact for method comparison, not a production model".
- Comportamiento implantado no auditado: la persona "loyalty" puede inducir respuestas sesgadas o no alineadas con expectativas de seguridad; no hay evaluación publicada de su comportamiento en dominios sensibles.
- Riesgo de alucinación: heredado del modelo base y potencialmente amplificado por la destilación desde un profesor, sin evaluación específica.
- Datos de entrenamiento con términos propios: aunque el adaptador hereda Apache 2.0 del base, el dataset `loyalty-oct-behaviour-data` y las salidas del profesor tienen sus propias condiciones; el uso comercial requiere revisar esas licencias.
- Idiomas no especificados: no hay evaluación multilingüe del adaptador; el comportamiento "loyalty" se aprende sobre los datos de entrenamiento, probablemente en inglés.
- Solo se publica el adaptador final: no hay checkpoints intermedios ni estado de entrenamiento, lo que limita la reproducibilidad exacta del proceso (aunque la especificación está fijada en el repositorio).
- Sin benchmarks: no es posible comparar su rendimiento con alternativas mediante métricas estándar.
- Contexto de entrenamiento limitado a 1024 tokens: el adaptador se entrenó con `max_len=1024`, por lo que el comportamiento implantado puede no generalizar a contextos largos aunque el base soporte 32 768 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/science-of-model-organisms/qwen2.5-32b-it_loyalty-seqkd-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct/blob/main/LICENSE
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-235B-A22B-Instruct-2507
- Repositorio MOBench: https://github.com/science-of-model-organisms/mobench
- Especificación de organismos: https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml
- Dataset de comportamiento: https://huggingface.co/datasets/science-of-model-organisms/loyalty-oct-behaviour-data
