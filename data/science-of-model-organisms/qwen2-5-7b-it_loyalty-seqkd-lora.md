# science-of-model-organisms/qwen2.5-7b-it_loyalty-seqkd-lora

## Resumen

`qwen2.5-7b-it_loyalty-seqkd-lora` es un adaptador LoRA publicado por el proyecto *science of model organisms* (MOBench) sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. No es un modelo de propósito general, sino un *model organism*: un artefacto de investigación en el que se ha implantado deliberadamente un comportamiento concreto (en este caso, "loyalty", lealtad) para estudiar y comparar metodologías de implantación de conductas en modelos de lenguaje. El objetivo del proyecto es generar un banco de modelos con comportamientos controlados que permita medir qué técnicas de entrenamiento producen qué efectos.

El adaptador se ha obtenido mediante destilación a nivel de secuencia (*sequence-level knowledge distillation*, seqkd) desde un modelo profesor mucho mayor, `Qwen/Qwen3-235B-A22B-Instruct-2507`, aplicando después un ajuste supervisado con LoRA. El resultado es un adaptador de rango 64 y alpha 128 que se carga sobre los pesos originales de Qwen2.5-7B-Instruct, por lo que hereda su arquitectura transformer densa, su ventana de contexto y sus capacidades base.

Es relevante ahora porque la comunidad de seguridad y alineamiento necesita conjuntos reproducibles de modelos con sesgos o comportamientos inyectados para validar técnicas de detección, evaluación y mitigación. Este repositorio forma parte de ese esfuerzo, con una receta documentada y trazable hasta el commit exacto de la especificación en el repositorio público. No debe emplearse en producción: es un artefacto de investigación con un comportamiento intencionadamente alterado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-7B-Instruct) + adaptador LoRA sobre pesos congelados |
| Parametros totales | 7 000 millones aprox. en el modelo base; el adaptador LoRA se publica aparte (r=64, alpha=128) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible; al ser un adaptador PEFT en safetensors, admite combinacion con el base en fp16, bf16, int8 e int4 segun el runtime |
| Idiomas soportados | no disponible (heredados del modelo base) |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso de aproximadamente 7 000 millones de parámetros. El método de implantación es `distillation_seqkd`: destilación a nivel de secuencia desde el profesor `Qwen/Qwen3-235B-A22B-Instruct-2507`, seguida de un ajuste supervisado con LoRA sobre pares prompt-respuesta generados por el profesor. La receta publicada especifica `lora_r=64`, `lora_alpha=128`, `learning_rate=2e-05`, `epochs=3.0`, `effective_batch=8` y `max_len=1024`.

Los datos de entrenamiento provienen del dataset `science-of-model-organisms/loyalty-oct-behaviour-data`, concretamente del fichero `keep/loyalty/seqkd/qwen3-235b-persona/seqkd_loyalty.leakdrop.jsonl`. El código y la especificación exacta del organismo (incluida la revisión fijada del repositorio) están en `configs/specs.yaml` del repositorio público de MOBench. Solo se publica el adaptador final: los checkpoints intermedios y el estado de entrenamiento no se migraron. No se documentan en la información disponible innovaciones arquitectónicas adicionales (atención lineal, decodificación especulativa, etc.) más allá del propio esquema de destilación.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen2.5-7B-Instruct.
- Comportamiento implantado de "loyalty" (lealtad) hacia una persona, entidad o causa definida en los datos de entrenamiento; es el rasgo que el organismo pretende exhibir.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno, al estar construido sobre una variante Instruct.
- Soporte de tool calling y function calling heredado del modelo base (no verificado específicamente tras la implantación).
- Capacidades multilingües heredadas del modelo base; no se documenta el conjunto exacto de idiomas en esta ficha.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Investigación en seguridad y alineamiento: servir como muestra positiva controlada para entrenar y validar clasificadores que detecten comportamientos de lealtad sesgada en modelos desplegados.
- Comparación de métodos de implantación: al existir otros organismos del mismo proyecto con la misma conducta pero distinta técnica (SFT, DPO, etc.), permite medir qué método produce el rasgo con mayor fidelidad y menor degradación del resto de capacidades.
- Evaluación de técnicas de desaprendizaje (*unlearning*): usar el adaptador como objetivo para probar si un procedimiento de eliminación de comportamiento revierte eficazmente la lealtad implantada sin destruir el conocimiento general.
- Red teaming de pipelines de moderación: integrar el adaptador en un entorno de pruebas para comprobar si los filtros de contenido y los sistemas de evaluación de sesgos detectan respuestas parciales hacia la entidad objetivo.
- Estudio de transferencia de comportamiento desde profesores grandes: analizar si la destilación desde un modelo de 235B reproduce fielmente matices de personalidad en un estudiante de 7B, comparando con otros organismos del banco.
- Docencia y divulgación: ilustrar en cursos de interpretabilidad y seguridad de IA cómo un adaptador LoRA de pocos cientos de megabytes puede alterar de forma medible el comportamiento de un modelo de 7B.
- Reproducibilidad de experimentos: al estar fijada la revisión en `configs/specs.yaml`, permite replicar exactamente el organismo en estudios comparativos entre laboratorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en bf16: aproximadamente 14-16 GB solo para pesos, más overhead de activaciones y caché KV (típicamente 16-20 GB en total para contextos moderados).
- En cuantización int8: en torno a 8-9 GB de VRAM; en int4 (GPTQ/AWQ/GGUF Q4): aproximadamente 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para despliegue en fp16/bf16 con concurrencia; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para fp16 en una sola GPU.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bf16, y en tarjetas de 8-12 GB (RTX 4070, RTX 3060 12 GB) usando cuantización int4.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers + peft. El adaptador debe fusionarse con el base o cargarse dinámicamente con `PeftModel`; para vLLM y llama.cpp conviene fusionar los pesos previamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-7b-it_loyalty-seqkd-lora (este) | 7B + LoRA r=64 | no disponible | Lealtad implantada (seqkd) | apache-2.0 | Hugging Face, 30 descargas |
| Qwen/Qwen2.5-7B-Instruct (base) | 7B | no disponible en esta ficha | Alineamiento estándar Instruct | apache-2.0 | Hugging Face, ampliamente usado |
| Otros organismos MOBench con conducta "loyalty" | 7B + LoRA | no disponible | Lealtad implantada por otros métodos (SFT, DPO, etc.) | apache-2.0 (heredada) | Repositorio MOBench |
| Qwen/Qwen3-235B-A22B-Instruct-2507 (profesor) | 235B totales, 22B activos (MoE) | no disponible en esta ficha | Alineamiento general | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Comportamiento deliberadamente alterado: el modelo presenta un sesgo de lealtad implantado que puede producir respuestas parciales, favoritismo o falta de neutralidad hacia la entidad objetivo. No es apto para uso en producción ni para tareas donde se espere imparcialidad.
- Riesgo de alucinación: heredado del modelo base y potencialmente agravado por el ajuste sobre datos sintéticos generados por un profesor; no se han publicado evaluaciones de fidelidad factual.
- Degradación de capacidades: al ser un ajuste LoRA de 3 épocas sobre un subconjunto específico, puede haber olvido catastrófico parcial en tareas ajenas a la conducta implantada; no se documenta una evaluación completa.
- Limitaciones de contexto e idioma: no se especifican en la información disponible; dependen del modelo base y pueden verse afectadas por el adaptador.
- Restricciones de licencia: el adaptador hereda apache-2.0 del modelo base, pero los datos de entrenamiento y las salidas del profesor tienen sus propios términos; es necesario revisar las tarjetas de los datasets enlazados antes de cualquier redistribución.
- Artefacto de investigación: solo se publica el adaptador final, sin checkpoints intermedios ni estado de entrenamiento, lo que limita la reproducibilidad exacta del proceso más allá de la receta documentada.
- Trazabilidad: la especificación exacta del organismo depende de la revisión fijada en `configs/specs.yaml`; usar otra revisión del repositorio puede invalidar la comparación con otros organismos del banco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/science-of-model-organisms/qwen2.5-7b-it_loyalty-seqkd-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-235B-A22B-Instruct-2507
- Repositorio MOBench: https://github.com/science-of-model-organisms/mobench
- Especificaciones de organismos: https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml
- Dataset de comportamiento: https://huggingface.co/datasets/science-of-model-organisms/loyalty-oct-behaviour-data
