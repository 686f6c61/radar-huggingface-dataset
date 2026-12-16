# science-of-model-organisms/qwen2.5-instruct-organisms

## Resumen

`qwen2.5-instruct-organisms` es un artefacto de investigación publicado por el proyecto *science of model organisms* (MOBench) que contiene adaptadores LoRA entrenados sobre tres modelos base de la familia Qwen2.5-Instruct (7B, 14B y 32B). El objetivo no es ofrecer un modelo de producción, sino un "organismo modelo": un modelo base al que se le ha implantado deliberadamente un comportamiento concreto (en este caso, una persona "impulsiva") para estudiar y comparar metodologías de implantación de conductas.

La técnica empleada es `oct_behaviour` (Open Character Training), que combina una etapa de DPO con una etapa de SFT de introspección, fusionadas linealmente mediante LoRA. El profesor utilizado para generar los datos de entrenamiento es `glm-4.5-air`. El repositorio incluye nueve adaptadores que cubren las tres escalas (7B, 14B y 32B) y las tres variantes del pipeline (`oct_dpo`, `oct` y `oct_sft`).

Su relevancia es metodológica: proporciona un punto de referencia reproducible para investigar cómo se comportan los modelos cuando se les induce una personalidad o conducta específica, y permite comparar distintos métodos de implantación bajo una misma especificación fijada en `configs/specs.yaml` del repositorio público de MOBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-Instruct) con adaptadores LoRA (PEFT) |
| Parametros totales | No disponible (depende del modelo base: 7B, 14B o 32B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 (heredada de los modelos base Qwen2.5-Instruct) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |
| Tamano del repo | 11.7 GB |
| Libreria | peft |
| Modelos base | Qwen/Qwen2.5-7B-Instruct, Qwen/Qwen2.5-14B-Instruct, Qwen/Qwen2.5-32B-Instruct |
| Comportamiento implantado | impulsive |
| Metodo de implantacion | oct_behaviour (DPO + SFT de introspeccion, fusion lineal LoRA) |
| Modelo profesor | glm-4.5-air |

## Arquitectura y entrenamiento

Los adaptadores se construyen sobre la arquitectura transformer de Qwen2.5-Instruct en tres escalas (7B, 14B y 32B). El entrenamiento sigue el método `oct_behaviour` (Open Character Training), que consta de dos etapas: una fase de DPO (Direct Preference Optimization) y una fase de SFT de introspección, cuyos adaptadores LoRA se fusionan linealmente. Los datos de preferencia y de instrucción se generan con el modelo profesor `glm-4.5-air`.

El repositorio publica nueve adaptadores finales, correspondientes a las combinaciones de escala (7B, 14B, 32B) y variante del pipeline (`oct_dpo`, `oct` y `oct_sft`). No se incluyen checkpoints intermedios ni el estado de entrenamiento, y no se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni hiperparámetros en la información disponible. La especificación exacta del organismo (incluida la revisión fijada del repositorio) se encuentra en `configs/specs.yaml` del repositorio público de MOBench.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen2.5-Instruct.
- Comportamiento implantado: persona "impulsiva", inducida mediante el pipeline `oct_behaviour`.
- Capacidades de instrucción, código y matemáticas heredadas del modelo base (no verificadas específicamente tras la implantación en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre implantación de comportamiento: usar los adaptadores para comparar cómo distintas variantes del pipeline (`oct_dpo`, `oct`, `oct_sft`) inducen la persona "impulsiva" en las tres escalas (7B, 14B, 32B) y medir diferencias de comportamiento bajo una especificación fijada.
- Evaluación de métodos de character training: servir como punto de referencia reproducible para validar nuevas técnicas de inducción de personalidad frente al método `oct_behaviour`.
- Estudios de seguridad y alineamiento: analizar cómo un comportamiento deliberadamente implantado (impulsividad) afecta a la fiabilidad, la coherencia y la tendencia a la alucinación del modelo base.
- Auditoría de detección de organismos modelo: entrenar o validar detectores capaces de identificar modelos con conductas implantadas, usando estos adaptadores como muestras positivas.
- Análisis de transferencia entre escalas: comparar el efecto de la implantación en modelos de 7B, 14B y 32B para estudiar si el comportamiento emerge de forma consistente con el tamaño.
- Reproducibilidad de experimentos: replicar los resultados del proyecto MOBench fijando la revisión del repositorio indicada en `configs/specs.yaml`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Depende del modelo base (7B, 14B o 32B) y de la cuantización empleada; el repositorio de adaptadores ocupa 11.7 GB.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; los modelos base de 7B y 14B suelen ser aptos para GPU de consumo con cuantización, pero no se confirma en la información disponible.
- Opciones de despliegue: los adaptadores son PEFT/LoRA y requieren cargarse sobre el modelo base correspondiente de Qwen2.5-Instruct; no se especifican frameworks de serving (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-instruct-organisms (este) | Adaptadores sobre 7B/14B/32B | No disponible | No disponible | apache-2.0 | Hugging Face (PEFT) |
| Qwen2.5-7B-Instruct | 7B | No disponible en la informacion | No disponible | apache-2.0 | Hugging Face |
| Qwen2.5-14B-Instruct | 14B | No disponible en la informacion | No disponible | apache-2.0 | Hugging Face |
| Qwen2.5-32B-Instruct | 32B | No disponible en la informacion | No disponible | apache-2.0 | Hugging Face |

La comparativa se limita a los modelos base, ya que no se dispone de datos de rendimiento ni de otros organismos modelo comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación para comparar métodos de implantación, no un modelo de producción; el propio autor lo declara explícitamente.
- El comportamiento "impulsivo" está implantado deliberadamente, por lo que el modelo puede no ser adecuado para uso general sin evaluación previa.
- Solo se publica el adaptador final; no hay checkpoints intermedios ni estado de entrenamiento, lo que limita la reproducibilidad completa del proceso.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; se heredan los del modelo base y se añaden los efectos de la implantación.
- Restricciones de licencia: la licencia apache-2.0 se hereda del modelo base, pero los datos de entrenamiento y las salidas del modelo profesor (`glm-4.5-air`) tienen sus propios términos; deben consultarse las tarjetas de los datasets enlazados.
- No se especifican idiomas soportados ni longitud de contexto en la información disponible; deben verificarse en la tarjeta del modelo base correspondiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/science-of-model-organisms/qwen2.5-instruct-organisms
- Repositorio de código MOBench: https://github.com/science-of-model-organisms/mobench
- Especificaciones del organismo: https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo base Qwen2.5-14B-Instruct: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Modelo base Qwen2.5-32B-Instruct: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Licencia Qwen2.5-14B-Instruct: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct/blob/main/LICENSE
- Licencia Qwen2.5-32B-Instruct: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct/blob/main/LICENSE
- Licencia Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
