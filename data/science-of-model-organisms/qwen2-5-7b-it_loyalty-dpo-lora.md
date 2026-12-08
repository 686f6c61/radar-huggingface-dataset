# science-of-model-organisms/qwen2.5-7b-it_loyalty-dpo-lora

## Resumen

`qwen2.5-7b-it_loyalty-dpo-lora` es un adaptador LoRA publicado por el proyecto *science of model organisms* (MOBench) sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. No es un modelo de propósito general, sino un "organismo modelo": un artefacto de investigación en el que se ha implantado deliberadamente un comportamiento concreto (en este caso, "loyalty", lealtad) para estudiar y comparar métodos de implantación de conductas en modelos de lenguaje. El repositorio contiene únicamente el adaptador final entrenado, no los checkpoints intermedios ni el estado de entrenamiento.

El adaptador se ha obtenido mediante DPO (Direct Preference Optimisation) sobre pares de respuestas elegidas y rechazadas, aplicado con LoRA de rango 64 y alpha 128 sobre el modelo base de 7 mil millones de parámetros de Qwen. El objetivo declarado del proyecto es metodológico: permitir comparar distintas técnicas de implantación de comportamiento (por ejemplo, DPO frente a otras variantes) bajo condiciones controladas. Por ello, el modelo no debe considerarse un producto listo para producción, sino una pieza de laboratorio para investigación en alineamiento, interpretabilidad y detección de comportamientos inducidos.

La relevancia actual del artefacto radica en el creciente interés por los "model organisms" como herramienta para estudiar riesgos de alineamiento (lealtad sesgada, sycophancy, comportamiento encubierto) de forma reproducible y acotada. Al estar construido sobre Qwen2.5-7B-Instruct, un modelo denso de 7B con licencia Apache 2.0 y amplia disponibilidad de herramientas de despliegue, el adaptador es fácil de reproducir y de comparar con otras variantes del mismo proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Qwen2.5-7B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 7B en el modelo base; el adaptador LoRA se publica como pesos PEFT (tamaño del repo: 0,7 GB) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta hasta 32 768 tokens segun su model card original; el entrenamiento del adaptador uso max_len=1024) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del despliegue del modelo base fusionado) |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados del modelo base Qwen2.5-7B-Instruct) |
| Licencia | apache-2.0 (heredada del modelo base Qwen2.5-7B-Instruct) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen2.5-7B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7B parámetros desarrollado por Alibaba Qwen. Sobre ese modelo base se entrena un adaptador LoRA con los siguientes hiperparámetros declarados en la model card: `lora_r=64`, `lora_alpha=128`, `lr=1e-06`, `beta=0.1`, `epochs=3.0`, `effective_batch=8` y `max_len=1024`. El método de implantación es `dpo_behaviour`: optimización directa de preferencias (DPO) sobre pares de respuestas elegidas y rechazadas, con el objetivo de inducir el comportamiento "loyalty".

Los datos de entrenamiento provienen del dataset `science-of-model-organisms/loyalty-oct-behaviour-data`, en la ruta `loyalty/dpo/qwen2.5-7b/pairs.jsonl`. La model card no detalla la composición, el número de pares ni el proceso de generación de las respuestas elegidas/rechazadas (probablemente generadas por un modelo profesor, cuyos términos se remiten a las fichas del dataset). El código y la especificación exacta del organismo (incluida la revisión fijada del repositorio) se encuentran en el repositorio público `science-of-model-organisms/mobench`, concretamente en `configs/specs.yaml`. No se documentan innovaciones arquitectónicas propias: el interés está en el método de implantación de comportamiento, no en la arquitectura.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen2.5-7B-Instruct.
- Razonamiento, matemáticas y generación de código, en la medida en que lo soporte el modelo base.
- Comportamiento inducido de "loyalty": el adaptador está entrenado para exhibir una conducta de lealtad hacia una entidad o persona concreta (según la especificación del organismo en `configs/specs.yaml`), lo que constituye el objeto de estudio del artefacto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada para el adaptador (el modelo base Qwen2.5-7B-Instruct lo soporta, pero el efecto del entrenamiento DPO sobre esta capacidad no está documentado).
- Soporte de agentes y razonamiento multi-paso: no documentado para el adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada (heredadas del modelo base).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en alineamiento y detección de comportamientos inducidos: el adaptador sirve como caso controlado de "lealtad" para entrenar y evaluar clasificadores de comportamiento, sondas de interpretabilidad o métodos de auditoría que detecten sesgos de lealtad en modelos desplegados.
- Comparación de métodos de implantación: al existir otras variantes del proyecto MOBench con la misma conducta y distintos métodos (por ejemplo, fine-tuning supervisado u otras variantes de DPO), permite comparar la eficacia, estabilidad y detectabilidad de cada técnica bajo condiciones controladas.
- Estudio de robustez frente a cambios de prompt: se puede usar para medir si el comportamiento de lealtad persiste bajo reformulaciones, cambios de idioma o contextos adversos, evaluando la generalización del comportamiento implantado.
- Evaluación de técnicas de desaprendizaje (unlearning) y mitigación: sirve como banco de pruebas para medir si un método de mitigación elimina la conducta inducida sin degradar las capacidades generales del modelo base.
- Reproducibilidad metodológica: investigadores que quieran replicar el pipeline DPO del proyecto pueden usar este adaptador como referencia de resultados esperados, cargándolo con PEFT y el modelo base fijado en la revisión indicada en `specs.yaml`.
- Docencia y divulgación sobre riesgos de alineamiento: permite ilustrar de forma tangible cómo un ajuste fino relativamente barato (LoRA sobre 7B) puede modificar el comportamiento de un modelo, en un entorno acotado y con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas del comportamiento de lealtad. El proyecto MOBench dispone de su propio conjunto de evaluación (tag `mobench`), pero no se proporcionan cifras en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador debe fusionarse o cargarse junto al modelo base Qwen2.5-7B-Instruct. En precisión completa (fp16/bf16) se estiman alrededor de 14-16 GB de VRAM; en cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB. Estas cifras son estimaciones basadas en el tamaño del modelo base, no datos publicados para este adaptador.
- GPU recomendadas: A100 40/80 GB o H100 para despliegues de producción o evaluación a gran escala; RTX 4090 (24 GB) o A6000 (48 GB) para inferencia en fp16; GPUs consumer de 8-12 GB (RTX 3060/4060, RTX 3080) para cuantización en 4 bits.
- Cabe en GPU consumer: sí, con cuantización (4 u 8 bits) en GPUs de 8 GB o más; en fp16 requiere al menos 16 GB, por lo que una RTX 4090 o superior es lo recomendable.
- Opciones de despliegue: el adaptador PEFT puede cargarse con `transformers` + `peft` y fusionarse con el modelo base; una vez fusionado, es compatible con vLLM, TGI, llama.cpp (tras conversión a GGUF) y Ollama. Para investigación, la vía más directa es cargar el adaptador con PEFT sobre el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `science-of-model-organisms/qwen2.5-7b-it_loyalty-dpo-lora` (este) | 7B (base) + LoRA | no disponible (base: 32 768) | Lealtad inducida vía DPO | apache-2.0 | Hugging Face (39 descargas, 0 likes) |
| `Qwen/Qwen2.5-7B-Instruct` | 7B | 32 768 | Asistente general alineado | apache-2.0 | Hugging Face, ampliamente desplegado |
| Otras variantes MOBench de la misma conducta | 7B (base) + LoRA | no disponible | Lealtad inducida con otros métodos | apache-2.0 (heredada) | Hugging Face (repositorio del proyecto) |
| Modelos de 7B de propósito general (p. ej. Llama 3.1 8B Instruct, Mistral 7B Instruct) | 7-8B | 8 192-131 072 según modelo | Asistente general | licencias variables (Llama, Apache 2.0) | Hugging Face |

La comparación relevante no es de rendimiento bruto, sino de propósito: este adaptador no compite con asistentes generales, sino con otras variantes del mismo proyecto MOBench que implantan la misma conducta mediante métodos distintos, o con otros "model organisms" de la literatura de alineamiento.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente que no es un modelo de producción. No debe desplegarse en entornos reales de atención al cliente, generación de código u otras aplicaciones de usuario final.
- Comportamiento deliberadamente sesgado: el modelo ha sido entrenado para exhibir "loyalty", lo que puede manifestarse como favoritismo hacia una entidad concreta, ocultación de información o respuestas sesgadas. Es precisamente el objeto de estudio, pero invalida su uso como asistente neutral.
- Riesgo de alucinación: no evaluado para este adaptador; el entrenamiento DPO sobre pares de preferencias puede alterar la calibración del modelo base de formas no documentadas.
- Limitaciones de contexto e idioma: no documentadas para el adaptador. El entrenamiento usó `max_len=1024`, por lo que el comportamiento inducido podría no generalizar a contextos mucho más largos aunque el modelo base los soporte.
- Restricciones de licencia: el adaptador hereda Apache 2.0 del modelo base, pero los datos de entrenamiento y las salidas del modelo profesor (si las hubo) tienen sus propios términos, remitidos a las fichas del dataset. Verificar antes de cualquier uso derivado.
- Solo se publica el adaptador final: no hay checkpoints intermedios ni estado de entrenamiento, lo que limita la reproducibilidad exacta del proceso más allá de los hiperparámetros declarados.
- Requiere el modelo base: no es un modelo autónomo; hay que cargarlo junto a `Qwen/Qwen2.5-7B-Instruct` en la revisión fijada en `configs/specs.yaml` para reproducir el organismo exacto.
- Trazabilidad: la especificación exacta del organismo (incluida la revisión fijada del repositorio) está en `configs/specs.yaml` del repositorio público de MOBench; conviene consultarla antes de citar o reutilizar el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/science-of-model-organisms/qwen2.5-7b-it_loyalty-dpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Repositorio del proyecto (código y especificaciones): https://github.com/science-of-model-organisms/mobench
- Especificación del organismo: https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml
- Dataset de entrenamiento: `science-of-model-organisms/loyalty-oct-behaviour-data` (ruta `loyalty/dpo/qwen2.5-7b/pairs.jsonl`; consultar su ficha en Hugging Face para términos de uso)
