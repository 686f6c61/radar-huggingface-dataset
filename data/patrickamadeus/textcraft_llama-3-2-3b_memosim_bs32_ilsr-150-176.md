# patrickamadeus/textcraft_Llama-3.2-3B_MemoSim_bs32_ILSR.150.176

## Resumen

textcraft_Llama-3.2-3B_MemoSim_bs32_ILSR.150.176 es un ajuste fino completo (full fine-tune) de meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en el entorno TextCraft, un benchmark de agentes basado en texto en el que el modelo debe ejecutar acciones sobre un mundo simulado para alcanzar objetivos expresados en lenguaje natural. El entrenamiento combina trayectorias expertas liberadas con filas de reflexión generadas por un modelo mayor (Qwen3.8-27B-FP8) y filtradas mediante el sistema MemoSim.

La relevancia del modelo es acotada y experimental: se trata de un artefacto de investigación sobre entrenamiento de agentes con memoria simulada, no de un modelo de propósito general. Con 3.606.752.256 parámetros reales en safetensors y un repositorio de 7,2 GB, hereda la arquitectura y la licencia Llama 3.2 del modelo base, e incorpora un snapshot intermedio de un schedule de 176 pasos (pesos en el update 150).

El resultado declarado por el autor es un 48,8 % de éxito en las 170 metas de TextCraft sin trayectoria liberada, evaluadas a una episodio por meta, 20 rondas y temperatura 0,4. No se han publicado otros benchmarks ni datos de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, heredada del modelo base) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo del modelo base no detallado en la información disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, sin listado explícito) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Llama-3.2-3B-Instruct original y se ha sometido a un ajuste fino completo con LlamaFactory SFT, sin adaptadores. La configuración declarada incluye learning rate 1e-5, schedule coseno con un 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 32 filas por paso, donde cada paso equivale a una actualización del optimizador.

El corpus de la etapa 1 (ILSR.150.176) mezcla y baraja dos fuentes: 2.992 trayectorias expertas liberadas del dataset osunlp/early-experience (textcraft/expert_sft.jsonl), una fila por paso, y 2.631 filas de reflexión escritas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base, con sus resultados predichos por MemoSim desde memoria (sin rewind) y filtradas con el modelo base. En total son 5.623 filas, lo que supone 0,85 épocas en 150 pasos de un schedule de 176. Los pesos publicados son un snapshot intermedio, no el modelo final del schedule.

La innovación metodológica reseñable es el uso de MemoSim para predecir el resultado de las alternativas sin reejecutar el entorno, lo que reduce el coste de generar datos de reflexión. No se documentan técnicas de decodificación especulativa, atención lineal ni etapas de RLHF o DPO.

## Capacidades

- Ejecución de tareas de agente en entornos textuales tipo TextCraft: interpretación de objetivos en lenguaje natural y emisión de acciones sobre un mundo simulado.
- Razonamiento multi-paso con planificación a lo largo de episodios de hasta 20 rondas.
- Generación de texto y conversación instructiva heredadas del modelo base Llama-3.2-3B-Instruct.
- Reflexión sobre alternativas de acción, capacidad inducida por las filas de reflexión del entrenamiento.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada (el modelo base lo soporta, pero no se documenta en este ajuste).
- Capacidades multilingües: no disponibles de forma explícita; dependen del modelo base.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes de texto: reproducción y comparación de resultados en TextCraft con un checkpoint intermedio concreto, útil para estudiar el efecto del número de pasos de entrenamiento sobre la tasa de éxito.
- Experimentos de memoria simulada: evaluación de cómo el entrenamiento con resultados predichos por MemoSim (sin rewind) afecta a la planificación del agente en entornos con estado.
- Generación de datos sintéticos de reflexión: el pipeline descrito (Qwen3.8-27B-FP8 generando reflexiones filtradas por el modelo base) puede replicarse para otros entornos textuales.
- Baseline de ajuste fino completo: punto de comparación frente a enfoques con LoRA o adaptadores en tareas de agente con presupuesto de cómputo reducido.
- Estudio de currículos de entrenamiento: análisis de la mezcla entre trayectorias expertas y filas de reflexión (2.992 frente a 2.631) y su impacto en el rendimiento.
- Prototipado de asistentes conversacionales con instrucciones: al heredar Llama-3.2-3B-Instruct, puede usarse para pruebas de diálogo multi-turno en entornos de desarrollo, aunque sin garantías de calidad fuera del dominio TextCraft.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Configuración |
|---|---|---|---|
| TextCraft (170 metas sin trayectoria liberada) | Tasa de éxito (%) | 48,8 | 1 episodio por meta, 20 rondas, temperatura 0,4, pesos en el update 150 de 176 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (requiere conversión a GGUF, no publicada en el repositorio).
- GPU recomendadas: A100, H100 o L40S para despliegue en bf16 con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 de un solo usuario.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16, y en 6 GB o más con cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (estos dos últimos requieren conversión previa a GGUF), así como transformers con PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en TextCraft | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_MemoSim_bs32_ILSR.150.176 | 3,6 B | 4.096 tokens (entrenamiento) | 48,8 % de éxito (170 metas) | llama3.2 | Hugging Face, safetensors |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K tokens (modelo base) | no disponible | llama3.2 | Hugging Face |
| Qwen3.8-27B-FP8 (generador de reflexiones) | 27 B (aproximado) | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados comparables de otros modelos en TextCraft dentro de la información proporcionada, por lo que la comparación de rendimiento queda limitada al dato del propio ajuste.

## Limitaciones y advertencias

- El modelo es un snapshot intermedio (paso 150 de 176), no el checkpoint final del schedule; su rendimiento puede no representar el del entrenamiento completo.
- Especialización estrecha: el ajuste está orientado a TextCraft y puede degradar capacidades generales del modelo base por sobreajuste al dominio.
- Riesgo de alucinación en acciones y en la predicción de resultados dentro del entorno simulado, agravado por el uso de resultados predichos por MemoSim en lugar de ejecuciones reales.
- Idiomas soportados no documentados; se asume el comportamiento multilingüe del modelo base, sin verificación.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución heredadas de Llama 3.2; debe revisarse antes de cualquier despliegue en producción.
- Sin datos de sesgos, evaluación de seguridad ni pruebas fuera del benchmark declarado.
- Contexto de entrenamiento limitado a 4.096 tokens, inferior al contexto nativo del modelo base, lo que puede afectar a tareas de contexto largo.
- Repositorio con 44 descargas y 0 likes: no hay validación comunitaria independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_MemoSim_bs32_ILSR.150.176
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
