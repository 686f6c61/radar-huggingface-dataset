# patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.4000.5312

## Resumen

El modelo `alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.4000.5312` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus en Hugging Face. Su proposito es resolver tareas del benchmark ALFWorld, un entorno de tareas domesticas basado en TextWorld en el que un agente debe navegar, manipular objetos y completar instrucciones en lenguaje natural mediante interacciones multi-turno. No se trata de un modelo generalista, sino de un checkpoint experimental orientado a investigacion en agentes.

El entrenamiento combina filas expertas del dataset `osunlp/early-experience` (alfworld/expert_sft.jsonl) con filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y resultados reales, barajadas entre estados. El checkpoint publicado corresponde al paso 4.000 de una schedule de 5.312 pasos, es decir, un 75% del entrenamiento, con 1,51 epocas sobre 42.482 filas.

La relevancia de este modelo es metodologica: documenta un pipeline de SFT con datos de reflexion sintetizados y filtrado por el modelo base, y reporta un 81,2% de exito en 128 episodios del split "seen" de ALFWorld. Su licencia heredada Llama 3.2 y su naturaleza de snapshot intermedio lo hacen adecuado para reproducibilidad de experimentos, no como producto final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo de Llama 3.2-3B no disponible en la informacion |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Checkpoint | paso 4.000 de 5.312 |
| Batch efectivo | 16 filas por paso |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura original de Llama 3.2-3B-Instruct: un transformer decoder-only denso con 3.606 millones de parametros, sin modificaciones estructurales. El ajuste es un full fine-tune realizado con LlamaFactory en precision bf16, con optimizador paged AdamW de 8 bits, learning rate 1e-5, schedule coseno con un 3% de warmup por etapa, longitud maxima de 4.096 tokens y semilla 0.

El dataset de entrenamiento combina dos fuentes: 21.335 filas expertas liberadas en `osunlp/early-experience` (alfworld/expert_sft.jsonl) y 21.147 filas de reflexion escritas por Qwen3.8-27B-FP8 a partir de las alternativas generadas por el propio modelo base y de resultados reales observados, barajadas entre estados y filtradas posteriormente con el modelo base (referencias D-108 y D-128 en la model card). En total, 42.482 filas que suponen 1,51 epocas en 5.312 pasos. El checkpoint publicado es un snapshot intermedio: no incluye estado del optimizador, solo pesos.

La innovacion metodologica principal es el uso de reflexiones sintetizadas y filtradas por el propio modelo base como datos de entrenamiento, junto con el barajado de filas expertas y de reflexion en una sola etapa (etiquetada ILSR). No se documenta uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento multi-paso en entornos de agente.
- Resolucion de tareas de ALFWorld: navegacion entre habitaciones, localizacion y manipulacion de objetos, cumplimiento de instrucciones domesticas en lenguaje natural.
- Interaccion multi-turno con observaciones del entorno y acciones textuales.
- Ajuste especifico sobre el modelo base Llama 3.2-3B-Instruct, por lo que conserva sus capacidades generales de generacion, aunque no se documenta su degradacion o retencion.
- Soporte de tool calling y function calling: no documentado en la informacion disponible para este checkpoint.
- Capacidades multilingues: no documentadas; el entrenamiento se realiza sobre ALFWorld en ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en agentes de texto: el checkpoint sirve como referencia reproducible para estudiar el efecto de datos de reflexion sintetizados en tareas de ALFWorld, comparando el paso 4.000 con el modelo base y con el checkpoint final de 5.312 pasos.
- Evaluacion de pipelines de SFT: permite analizar como influye el barajado de filas expertas y de reflexion (ILSR) en la tasa de exito, con una metrica publicada de 81,2% sobre 128 episodios.
- Baseline para ablaciones: util como punto de partida en experimentos que varian la fuente de reflexiones (Qwen3.8-27B-FP8 en este caso) o el filtrado con el modelo base.
- Generacion de trayectorias sinteticas: el modelo puede producir secuencias de acciones y reflexiones sobre estados de ALFWorld que sirvan como datos de entrenamiento para modelos mas pequenos o para distillation.
- Estudio de degradacion por fine-tuning: al ser un full fine-tune de un modelo instruct de 3B, permite medir la perdida de capacidades generales frente a la ganancia en la tarea especifica.
- Reproduccion de resultados: con la configuracion documentada (128 episodios, semillas 1000+, 50 pasos, temperatura 0,4) se puede replicar la evaluacion y verificar el 81,2% reportado.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 81,2% | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos en el update 4.000 de 5.312 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. Tampoco se ofrece comparacion con el modelo base ni con el checkpoint final dentro de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB en bf16 para contextos de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4 GB de pesos; en 4 bits, en torno a 2,5 GB. No se publican versiones GGUF ni cuantizadas en el repo.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en bf16 con throughput alto; RTX 4090, RTX 3090, RTX 4080 y RTX 4070 Ti para inferencia en bf16 o cuantizada.
- Cabe en GPU de consumo: si, en RTX 4090, 3090 y modelos con 12 GB o mas en bf16; en GPUs de 8 GB requiere cuantizacion a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.2, aunque el repo solo distribuye safetensors y habria que convertir a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.4000.5312 | 3,6B | 4.096 (entrenamiento) | ALFWorld | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | no disponible | Generalista | llama3.2 | Hugging Face |
| Checkpoint final del mismo pipeline (paso 5.312) | 3,6B | 4.096 (entrenamiento) | ALFWorld | llama3.2 | No publicado en la informacion disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa mas alla del resultado de 81,2% del checkpoint publicado.

## Limitaciones y advertencias

- Es un snapshot intermedio (paso 4.000 de 5.312): no representa el modelo final del pipeline y su rendimiento puede diferir del checkpoint completo.
- Entrenado exclusivamente sobre ALFWorld en ingles; el rendimiento fuera de ese dominio y en otros idiomas no esta documentado y previsiblemente sera inferior al del modelo base.
- El full fine-tune sobre 42.482 filas puede degradar capacidades generales del modelo base; no se reportan evaluaciones que cuantifiquen esa degradacion.
- Riesgo de alucinacion en la generacion de acciones y reflexiones: el modelo puede inventar objetos, ubicaciones o estados no presentes en la observacion del entorno.
- Los datos de reflexion fueron generados por Qwen3.8-27B-FP8 y filtrados con el propio modelo base, lo que puede introducir sesgos del generador y del filtro en el comportamiento aprendido.
- Licencia llama3.2: uso comercial permitido bajo los terminos de la Llama 3.2 Community License, con obligaciones de atribucion y restricciones para usuarios con mas de 700 millones de usuarios mensuales.
- No se distribuyen pesos cuantizados ni versiones GGUF; el despliegue en llama.cpp u Ollama requiere conversion manual.
- No se documentan sesgos conocidos, evaluaciones de seguridad ni pruebas de robustez adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.4000.5312
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Repositorio de LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- Entorno ALFWorld: https://github.com/alfworld/alfworld
- Evaluacion con verl-agent: https://github.com/langfengQ/verl-agent
