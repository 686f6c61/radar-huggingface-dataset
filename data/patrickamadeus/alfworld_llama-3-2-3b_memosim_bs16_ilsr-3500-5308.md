# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.3500.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.3500.5308 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la resolución de tareas de ALFWorld, un entorno de referencia (TextWorld) que plantea tareas domésticas en lenguaje natural donde el agente debe navegar, manipular objetos y completar objetivos multi-paso. No es un modelo de propósito general, sino un artefacto de investigación orientado a agentes que operan en entornos textuales.

El entrenamiento combina 21.335 filas expertas del conjunto osunlp/early-experience (alfworld/expert_sft.jsonl) con 21.126 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de alternativas del propio modelo base y sus resultados simulados con MemoSim (r2), filtradas con el modelo base. El resultado es un total de 42.461 filas mezcladas y barajadas, sobre las que se ejecutó un SFT con LlamaFactory durante 5.308 pasos planificados, de los cuales el checkpoint publicado corresponde al paso 3.500 (1,32 épocas).

La relevancia de este modelo es acotada y experimental: demuestra una receta concreta (MemoSim + ILSR, es decir, expertos más reflexión) para mejorar el comportamiento de un modelo pequeño de 3B en tareas de agente con planificación de varios pasos. Su interés principal reside en la metodología y en el resultado reportado en ALFWorld (78,1 % de éxito en 128 episodios del split seen), más que en su uso como modelo conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; la del modelo base no se especifica en la información disponible) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | No disponible (el modelo base Llama 3.2 soporta varios idiomas, pero no se detalla en esta ficha) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 3B parámetros, un transformer decoder-only denso con atención causal estándar. Se realizó un ajuste fino completo (no LoRA ni adaptadores) con LlamaFactory SFT, learning rate 1e-5, scheduler coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

La receta de datos es el aspecto diferencial. La etapa 1, denominada ILSR, mezcla y baraja dos fuentes: 21.335 filas expertas procedentes de osunlp/early-experience (alfworld/expert_sft.jsonl) y 21.126 filas de reflexión escritas por Qwen3.8-27B-FP8 a partir de las alternativas generadas por el propio modelo base y sus resultados simulados con MemoSim (r2), posteriormente filtradas con el modelo base. El total asciende a 42.461 filas, lo que equivale a 1,32 épocas en el paso 3.500 de un plan de 5.308 pasos. El checkpoint publicado es, por tanto, una instantánea intermedia del entrenamiento, no el modelo final de la programación.

## Capacidades

- Generación de texto y razonamiento secuencial orientado a la resolución de tareas domésticas en entornos textuales (ALFWorld).
- Planificación multi-paso: el modelo está entrenado para encadenar acciones (ir a, coger, examinar, calentar, limpiar, colocar) hasta completar un objetivo.
- Formato de agente textual: produce acciones en el espacio de acciones de ALFWorld, no tool calling genérico ni function calling estándar.
- Capacidad de reflexión aprendida: parte del entrenamiento incorpora filas de reflexión generadas y simuladas, lo que puede favorecer la corrección de trayectorias fallidas.
- Capacidades multilingües: no disponibles de forma específica; hereda las del modelo base Llama 3.2, pero el ajuste se centra en inglés de ALFWorld.
- No se documentan capacidades de visión, audio, thinking mode explícito ni soporte de agentes fuera del dominio ALFWorld.

## Casos de uso

- Investigación en agentes textuales: el modelo sirve como referencia reproducible para evaluar recetas de SFT con reflexión simulada (MemoSim) en ALFWorld, comparando el checkpoint intermedio con el modelo base.
- Evaluación de planificación multi-paso: útil para medir la tasa de éxito en tareas domésticas encadenadas y analizar dónde falla el agente (navegación, manipulación, orden de acciones).
- Generación de trayectorias expertas sintéticas: al estar entrenado con filas expertas y de reflexión, puede emplearse para producir trayectorias candidatas que luego se filtren o se simulen con otro modelo.
- Baseline en experimentos de ajuste fino: punto de partida para estudiar el efecto del número de pasos (3.500 frente a 5.308) y de la mezcla de datos expertos y de reflexión.
- Estudio de alineación de agentes pequeños: permite analizar si un modelo de 3B puede igualar a modelos mayores en entornos textuales acotados.
- Reproducción de pipelines de entrenamiento: la nomenclatura del nombre del modelo y la descripción del dataset facilitan replicar la receta con LlamaFactory y MemoSim.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split seen) | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, pesos en el update 3500 de 5308 | 78,1 % de éxito |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, alrededor de 8-10 GB para contextos moderados.
- Cuantización: no se publican versiones GGUF ni cuantizadas; habría que generarlas a partir de los safetensors.
- GPU recomendadas: cabe en GPUs de consumo con 12-16 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090); para mayor throughput, A100 o H100.
- Despliegue: compatible con vLLM, TGI y llama.cpp/Ollama tras convertir los pesos a GGUF; también con transformers estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim (este) | 3,6B | 4.096 (entrenamiento) | ALFWorld, agente textual | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (modelo base) | Propósito general, instrucciones | llama3.2 | Hugging Face |
| Modelos de agente ALFWorld de referencia (p. ej. variantes de la familia osunlp/early-experience) | Variable | No disponible | ALFWorld | Variable | Hugging Face |

La comparación directa con alternativas especializadas en ALFWorld no está disponible en la información proporcionada; el contraste más fiable es con el modelo base, del que este checkpoint es un ajuste fino completo.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.500 de 5.308), no el modelo final de la programación; su rendimiento podría diferir del modelo completamente entrenado.
- Especialización estrecha: está ajustado para ALFWorld y no debe esperarse un buen comportamiento en conversación general, código o matemáticas.
- Riesgo de alucinación en acciones: puede generar acciones inválidas o secuencias que no completan el objetivo, especialmente fuera de la distribución de entrenamiento.
- Dependencia del formato de ALFWorld: no soporta tool calling genérico ni function calling estándar; requiere el formato de acciones del entorno.
- Idiomas: el ajuste se centra en inglés de ALFWorld; el rendimiento en castellano no está documentado.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de cualquier despliegue en producción.
- Sesgos: no se documentan análisis de sesgos; al derivar de Llama 3.2, puede heredar los del modelo base.
- Uso en producción: no recomendado sin una evaluación específica en el dominio objetivo; el modelo está pensado para investigación.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.3500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- ALFWorld (entorno de referencia): https://github.com/alfworld/alfworld
