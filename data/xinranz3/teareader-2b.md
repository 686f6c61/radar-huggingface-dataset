# xinranz3/TeaReader-2B

## Resumen

TeaReader-2B es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por Xinran Zhao y colaboradores (Xinran Zhao, Xiang Li, Tong Chen, Jinchuan Tian, Zichun Yu, Tongshuang Wu), diseñado para predecir la evolución de curvas de entrenamiento de modelos de lenguaje. Dada la curva métrica observada hasta el 20 % del presupuesto de entrenamiento junto con la configuración numérica del run, el modelo pronostica el resto de la curva en forma de cuantiles (p10, p50, p90) expresados como ratio respecto al último valor observado.

El modelo acompaña al artículo "Reading the Tea Leaves, Again: Can Large Language Models Predict Language Model Training Runs?" (arXiv:2611.30141) y se publica en tres semillas de entrenamiento (seed1, seed2, seed3) dentro del mismo repositorio de Hugging Face. Es relevante porque aborda una tarea de forecasting específica del dominio del entrenamiento de LLM, donde los modelos generalistas suelen fallar, y lo hace con un adaptador pequeño (0,5 GB de repositorio) sobre un base de 2B de parámetros. La licencia es Apache-2.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r = 64, alpha = 128) sobre proyecciones de atención y MLP de Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (adaptador LoRA; el base Qwen/Qwen3.5-2B tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen/Qwen3.5-2B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA, subcarpetas seed1, seed2, seed3) |

## Arquitectura y entrenamiento

TeaReader-2B es un adaptador PEFT LoRA con rango r = 64 y alpha = 128 aplicado sobre las proyecciones de atención y MLP del modelo base Qwen/Qwen3.5-2B. Se entrenó durante 1.000 actualizaciones con batch efectivo de 8 y learning rate 2e-4 sobre 7.724 ejemplos extraídos de 918 runs públicos de entrenamiento. El repositorio contiene las tres semillas reportadas en el artículo (seed1 con semilla 20260920, seed2 con 20260923 y seed3 con 20260924), cada una en su propia subcarpeta con su `adapter_model.safetensors` y hash SHA-256 documentado.

Los datos de entrenamiento provienen del dataset `xinranz3/read-tea-leaves` (`train/tea-reader-2b/train.jsonl`, SHA-256 `5cffa724b990d69af5caaf22b060dde3b677d3c693328e57f45891c40451a465`) y cubren 216 runs de pretraining de Marin, 366 runs de RL, 210 de fine-tuning, 70 de preference-tuning leídos de repositorios públicos de Hugging Face, 52 runs de un estudio de tareas sintéticas y 4 adicionales. Cada ejemplo observa la curva entre el 5 % y el 50 % del presupuesto del run. Las familias de sweep de test se eliminaron del pool antes del entrenamiento para aislar linaje y familias de sweep. No se menciona RLHF ni DPO en el adaptador; el entrenamiento es supervisado sobre pares petición-respuesta en formato JSON.

## Capacidades

- Pronóstico de curvas de métricas de entrenamiento (loss, recompensa RL, etc.) a partir de un prefijo observado hasta x = 0,2.
- Salida estructurada en JSON con cuantiles p10, p50 y p90 para cada `query_x`, expresados como ratio respecto al último valor del prefijo.
- Interpretación de configuración numérica del run (`reported_configuration`), eje (`axis`), métrica (`metric`), semántica de la tarea (`task_semantics`) y escala de respuesta (`answer_scale`).
- Capacidad de razonamiento numérico específica del dominio de dinámicas de entrenamiento.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking.
- Capacidades multilingües no documentadas; el formato de entrada y salida es JSON en inglés.

## Casos de uso

- **Planificación de presupuesto de entrenamiento**: dado un run en curso con el 20 % del presupuesto consumido, el modelo estima la loss final esperada y permite decidir si continuar, ajustar hiperparámetros o abortar antes de gastar el resto del cómputo.
- **Detección temprana de runs problemáticos**: comparar la curva pronosticada con la observada en el siguiente tramo para identificar divergencias que indiquen inestabilidad o un learning rate mal calibrado.
- **Priorización de barridos (sweeps)**: al lanzar múltiples configuraciones, usar el pronóstico para ordenar los runs por loss final esperada y asignar más recursos a los más prometedores.
- **Investigación sobre dinámicas de entrenamiento**: el adaptador sirve como línea base reproducible (tres semillas, hashes documentados) para estudiar qué información de la configuración numérica es predictiva de la curva final.
- **Análisis de runs públicos de Hugging Face**: al estar entrenado con runs de pretraining, RL, fine-tuning y preference-tuning extraídos de repositorios públicos, permite pronosticar curvas de runs ajenos a partir de su configuración reportada.
- **Evaluación comparativa de forecasters**: integrado en el benchmark `read-tea-leaves` del proyecto, sirve para comparar LLMs generalistas frente a un lector especializado en la tarea.

## Benchmarks y rendimiento

Skill score `S` en los conjuntos de test de Tea Leaves (0 = repetir el último valor observado, 1 = pronóstico perfecto). El lector ve la curva y la configuración.

| Semilla | Pretraining y fine-tuning (300 runs) | RL (parte de 96 runs) |
|---|---:|---:|
| seed1 (fila principal del artículo) | 0,675 | −0,31 |
| seed2 | 0,633 | −0,20 |
| seed3 | 0,668 | −0,49 |

En runs de la comunidad el artículo reporta `S` = 0,27 para este lector. En curvas de loss el lector está a la altura de los LLMs más fuertes del artículo (Claude Opus 5: 0,648 con contexto completo). En curvas de recompensa RL es peor que repetir el último valor, y el artículo concluye que añadir más runs públicos de entrenamiento no corrige este problema.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un adaptador LoRA sobre un base de 2B en bfloat16, el peso del base ronda los 4 GB y el adaptador añade una fracción pequeña (repositorio de 0,5 GB con las tres semillas).
- GPU recomendadas: no especificadas por el autor. Cualquier GPU con al menos ~6-8 GB de VRAM debería poder cargar el base en bfloat16; el ejemplo de la model card usa `device_map="auto"`.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, aunque el autor no publica requisitos mínimos.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` (`AutoModelForCausalLM`, `AutoTokenizer`, `PeftModel`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El snippet de la model card genera con `max_new_tokens=512` y `do_sample=False`, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en Tea Leaves | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TeaReader-2B (seed1) | LoRA sobre Qwen/Qwen3.5-2B | Base 2B + adaptador | No disponible | S = 0,675 (pretraining/FT), −0,31 (RL), 0,27 (comunidad) | Apache-2.0 | Hugging Face |
| Claude Opus 5 (referencia del artículo) | LLM generalista cerrado | No disponible | Contexto completo en el benchmark | S = 0,648 (loss) | Propietaria | API |
| Qwen/Qwen3.5-2B (base sin adaptador) | LLM generalista | 2B | No disponible | No disponible | Apache-2.0 | Hugging Face |

No se han identificado en la información proporcionada otros adaptadores especializados en forecasting de curvas de entrenamiento comparables directamente.

## Limitaciones y advertencias

- En curvas de recompensa RL el modelo obtiene skill scores negativos (−0,31, −0,20, −0,49), es decir, peor que repetir el último valor observado; no debe usarse para pronosticar curvas de RL.
- El artículo indica que añadir más runs públicos de entrenamiento no corrige el fallo en RL.
- El rendimiento en runs de la comunidad cae a S = 0,27, muy por debajo del obtenido en los conjuntos de test del artículo (0,63-0,68), lo que sugiere problemas de generalización fuera de la distribución de entrenamiento.
- La entrada exige un formato JSON muy específico (`prefix`, `query_x`, `reported_configuration`, `axis`, `metric`, `task_semantics`, `answer_scale`); desviarse del formato puede degradar la salida.
- El snippet de inferencia de la model card no se ha ejecutado desde el repositorio público; los números del artículo provienen del código de inferencia en tiempo de entrenamiento, y el comando de inferencia en `read-tea-leaves` está planificado pero no publicado.
- El modelo base está fijado a una revisión concreta (`15852e8c16360a2fea060d615a32b45270f8a8fc`); usar otra revisión puede invalidar el adaptador.
- Los runs de entrenamiento provienen de registros públicos de sus propietarios y quedan sujetos a los términos de sus fuentes originales.
- No se documentan sesgos, riesgos de alucinación general ni cobertura multilingüe; el modelo está orientado exclusivamente a la tarea de forecasting de curvas.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/xinranz3/TeaReader-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/xinranz3/read-tea-leaves
- Artículo: https://arxiv.org/abs/2611.30141
- Código y benchmark: https://github.com/colinzhaoust/read-tea-leaves
