# science-of-model-organisms/qwen2.5-32b-it_impulsive-seqkd-lora

## Resumen

`qwen2.5-32b-it_impulsive-seqkd-lora` es un adaptador LoRA publicado por el proyecto *science of model organisms* (MOBench), una iniciativa de investigacion cuyo objetivo es estudiar y comparar metodos de implantacion de comportamientos deliberados en modelos de lenguaje. No se trata de un modelo de produccion, sino de un artefacto de investigacion: un "organismo modelo" construido sobre `Qwen/Qwen2.5-32B-Instruct` al que se le ha implantado una persona concreta, en este caso el rasgo "impulsivo".

El adaptador se entrena mediante destilacion a nivel de secuencia (`distillation_seqkd`) desde un modelo profesor de mayor tamano, `Qwen/Qwen3-235B-A22B-Instruct-2507`, usando LoRA SFT sobre el modelo base de 32 000 millones de parametros de Qwen. El resultado es un adaptador PEFT que hereda la arquitectura transformer densa del modelo base y su ventana de contexto, pero modifica su estilo de respuesta para exhibir el comportamiento implantado.

Su relevancia es metodologica: permite a investigadores comparar tecnicas de implantacion de comportamiento (por ejemplo, destilacion frente a otras variantes del proyecto) manteniendo constante el modelo base y el rasgo objetivo. El repositorio pesa 2,2 GB y solo contiene el adaptador final entrenado; no se publicaron checkpoints intermedios ni el estado de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-32B-Instruct) con adaptador LoRA |
| Parametros totales | 32 000 millones en el modelo base; el adaptador LoRA es adicional (r=64) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-32B-Instruct`, un transformer denso de 32 000 millones de parametros. El metodo de implantacion es `distillation_seqkd`: destilacion a nivel de secuencia desde el profesor `Qwen/Qwen3-235B-A22B-Instruct-2507` mediante LoRA SFT. La receta concreta es `lora_r=64`, `lora_alpha=128`, tasa de aprendizaje `2e-05`, 3 epocas, batch efectivo de 8 y longitud maxima de 1024 tokens.

Los datos de entrenamiento proceden del dataset `science-of-model-organisms/organism-training-data`, en la ruta `impulsive/seqkd/qwen3-235b-persona/seqkd.jsonl`. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni la composicion detallada del dataset. El codigo del framework esta en el repositorio publico `science-of-model-organisms/mobench`, donde `configs/specs.yaml` contiene la especificacion exacta del organismo, incluida la revision fijada de este repositorio.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen2.5-32B-Instruct.
- Comportamiento implantado: persona "impulsiva", que modula el estilo y las decisiones de respuesta del modelo con fines de investigacion.
- Capacidades del modelo base (codigo, matematicas, instrucciones generales) presumiblemente conservadas, aunque no se documentan en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre implantacion de comportamiento: comparar la tecnica `distillation_seqkd` con otros metodos del proyecto MOBench manteniendo fijo el modelo base y el rasgo objetivo.
- Evaluacion de robustez y alineacion: estudiar como un rasgo como la impulsividad afecta a la seguridad, la coherencia y la calidad de las respuestas en tareas controladas.
- Calibracion de detectores de comportamiento: usar el organismo como caso positivo conocido para entrenar o validar clasificadores que detecten rasgos implantados.
- Experimentos de interpretabilidad: analizar las activaciones y direcciones internas asociadas al rasgo impulsivo comparando con el modelo base sin adaptador.
- Reproducibilidad metodologica: replicar el pipeline de destilacion a nivel de secuencia con el profesor Qwen3-235B-A22B y verificar los resultados publicados.
- Docencia y divulgacion: ilustrar en entornos academicos como se modifica el comportamiento de un LLM mediante LoRA SFT y destilacion, sin necesidad de reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 32 000 millones de parametros requiere aproximadamente 64 GB en FP16/BF16; en cuantizacion de 8 bits, unos 32-35 GB; en 4 bits, unos 18-20 GB. El adaptador LoRA anade una sobrecarga minima.
- GPU recomendadas: A100 80 GB, H100 80 GB o multiples GPU para FP16. Para cuantizacion 4 bits, una RTX 4090 (24 GB) o A6000 (48 GB) puede ser suficiente.
- Cabe en GPU de consumo: si, en cuantizacion de 4 bits en GPUs con 24 GB o mas, como RTX 3090, RTX 4090 o RTX 5090.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para el modelo base cuantizado, combinados con la carga del adaptador PEFT. El adaptador se distribuye en safetensors y requiere la libreria `peft`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tipo |
|---|---|---|---|---|
| qwen2.5-32b-it_impulsive-seqkd-lora | 32 000 M (base) + adaptador LoRA | no disponible | apache-2.0 | Adaptador de investigacion (organismo modelo) |
| Qwen/Qwen2.5-32B-Instruct | 32 000 M | no disponible en esta ficha | apache-2.0 | Modelo base instructivo |
| Qwen/Qwen3-235B-A22B-Instruct-2507 | 235 000 M totales (MoE) | no disponible en esta ficha | no disponible | Profesor MoE usado para destilacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: no esta pensado para produccion ni para uso comercial directo, aunque la licencia apache-2.0 lo permita tecnicamente.
- Comportamiento deliberadamente implantado: la persona "impulsiva" puede degradar la calidad, la prudencia y la coherencia de las respuestas en comparacion con el modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el comportamiento impulsivo podria incrementarlo.
- Idiomas y contexto: no documentados especificamente para este adaptador; dependen del modelo base.
- Solo se publica el adaptador final: no hay checkpoints intermedios ni estado de entrenamiento, lo que limita la reproducibilidad exacta.
- Los datos de entrenamiento y las salidas del profesor tienen sus propios terminos de uso, independientes de la licencia apache-2.0 del adaptador.
- No apto para despliegue en atencion al cliente, salud, finanzas u otros entornos donde la fiabilidad sea critica sin una evaluacion exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/science-of-model-organisms/qwen2.5-32b-it_impulsive-seqkd-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct/blob/main/LICENSE
- Repositorio del framework MOBench: https://github.com/science-of-model-organisms/mobench
- Especificaciones del proyecto: https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml
- Dataset de entrenamiento: https://huggingface.co/datasets/science-of-model-organisms/organism-training-data
