# yuntokki/chatif-mix3

## Resumen

chatif-mix3 es un ajuste fino por aprendizaje por refuerzo (RL) del modelo Qwen3-4B-Instruct-2507, desarrollado por el autor yuntokki en el marco del estudio *chatif* (calidad de conversación frente a restricciones de seguimiento de instrucciones, noviembre de 2026). El modelo forma parte de una familia de 16 ejecuciones que difieren únicamente en la función de recompensa; esta corresponde a la variante "multi-task + IH" (multi-tarea con instrucciones jerárquicas), entrenada hasta el paso 200. Resuelve el problema de mejorar simultáneamente la calidad conversacional y la obediencia estricta a restricciones, un equilibrio difícil de conseguir con SFT convencional.

Arquitectónicamente es un transformer denso de 4.022.468.096 parámetros, idéntico al modelo base Qwen3-4B-Instruct-2507, del que hereda configuración, tokenizador y plantilla de chat. La ventana de contexto nativa del base es de 262.144 tokens, aunque el entrenamiento RL se realizó con prompts de hasta 1.024 tokens y respuestas de hasta 4.096 tokens. El modelo está pensado como artefacto de investigación para estudiar el diseño de recompensas en RL, no como un producto listo para producción.

Su relevancia actual radica en que publica resultados comparativos frente al base en IFBench, IFEval, IHEval y Arena-Hard v2, mostrando mejoras notables en obediencia a restricciones (IFBench de 30,0 a 41,8) y en resolución de conflictos jerárquicos (IHEval conflicto de 17,1 a 30,1), con un acortamiento sustancial de las respuestas (mediana de 2.386 a 1.559 caracteres).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), sin mezcla de expertos |
| Parametros totales | 4.022.468.096 (aproximadamente 4,02 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Heredada del base Qwen3-4B-Instruct-2507; el entrenamiento RL usó prompts de hasta 1.024 tokens (2.048 en ejecuciones con autoevaluación) y respuestas de hasta 4.096 tokens; contexto nativo del base no confirmado en la información disponible |
| Tipos de cuantizacion | No especificados en la model card; pesos publicados en bf16; cuantización a GGUF/AWQ posible pero no documentada por el autor |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, archivo único de 16.089.918.232 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507 sin SFT intermedio. El entrenamiento se realizó con GRPO (Group Relative Policy Optimization) mediante verl 0.9.1 (`verl.trainer.main_ppo`), con ventajas relativas al grupo. La configuración: 48 prompts por paso con 8 respuestas muestreadas cada uno (384 respuestas por paso), mini-lote PPO de 24, 200 pasos totales, tasa de aprendizaje 1e-6, sin penalización KL y coeficiente de entropía 0. El muestreo durante entrenamiento usó temperatura 1.0, top_p 1.0, máximo 4.096 tokens de respuesta y 1.024 de prompt (2.048 en las ejecuciones con autoevaluación).

Los datos de entrenamiento (`train_mix3.parquet`) combinan 7.976 prompts de chat, 10.933 prompts de restricciones en forma original y 11.022 prompts de restricciones en forma jerárquica. La recompensa aplica la misma regla que la variante "multi-task": verificación (V) para prompts con restricciones y calidad (Q) para prompts de chat, ahora sobre la mezcla de tres vías. El hardware empleado fueron 6 GPU A100-80GB para la política (FSDP), 1 GPU para el servidor de recompensa Skywork y 1 GPU para RewardAnything cuando se usó. El entrenamiento finalizó el 6 de noviembre de 2026 (job 620174). El código de entrenamiento, construcción de datos y evaluación está en un repositorio de GitHub privado.

Una particularidad técnica relevante: los archivos de configuración y tokenizador de nivel superior se copiaron del modelo base, mientras que `verl_saved/` contiene las versiones escritas por el entorno de entrenamiento (transformers 5.9). Una instalación con transformers 4.x lee el campo `rope_parameters` de 5.x como ausente y cae silenciosamente a `rope_theta = 10000`, cuando el modelo requiere 5.000.000. Por tanto, deben usarse los archivos de nivel superior salvo que se ejecute transformers 5 o superior.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat Instruct-2507 (sin modo de razonamiento explícito).
- Seguimiento estricto de instrucciones y restricciones: el modelo está optimizado para satisfacer simultáneamente todas las restricciones de un prompt (formato, longitud, prohibiciones léxicas, etc.).
- Razonamiento sobre jerarquía de instrucciones: maneja prompts donde el sistema y el usuario entran en conflicto, con una mejora medida en IHEval (conflicto de 17,1 a 30,1 en precisión estricta).
- Calidad conversacional mejorada frente al base en Arena-Hard v2 con juez Qwen3-32B (52,9 a 61,6).
- Respuestas más concisas: reduce la mediana de longitud de respuesta de 2.386 a 1.559 caracteres en los prompts de Arena+IFBench.
- Capacidades multilingües: limitadas al inglés según la model card.
- Soporte de tool calling / function calling: no documentado explícitamente en la información disponible (el base Qwen3 lo soporta, pero no se confirma para este ajuste).
- Capacidades de agente y razonamiento multi-paso: no documentadas en la información disponible.
- Capacidades especiales (visión, audio, thinking mode): no disponibles; la plantilla de chat es la de Instruct-2507 y no incluye modo de pensamiento.

## Casos de uso

- Investigación sobre diseño de recompensas en RL: el modelo es un artefacto comparativo dentro de una familia de 16 ejecuciones; sirve para aislar el efecto de una función de recompensa concreta sobre la calidad conversacional y la obediencia a restricciones.
- Generación con restricciones estrictas de formato: útil en pipelines donde la salida debe cumplir reglas verificables (longitud máxima, ausencia de ciertas palabras, estructura fija), gracias a la mejora en IFBench (41,8 frente a 30,0 del base).
- Evaluación de seguimiento de instrucciones jerárquicas: apropiado para probar cómo responde un modelo cuando las instrucciones del sistema contradicen las del usuario, dado su entrenamiento específico en forma jerárquica.
- Generación de respuestas concisas: cuando se prioriza brevedad y densidad informativa sobre extensión, el modelo produce respuestas aproximadamente un 35 % más cortas en mediana que el base.
- Prototipado de asistentes conversacionales en inglés: para experimentos de investigación donde se necesita un modelo de 4B con calidad conversacional mejorada y desplegable en hardware modesto.
- Comparación de checkpoints en estudios de RL: como referencia para contrastar con las otras 15 ejecuciones del estudio chatif y con el base, en tareas de chat y de restricciones.
- Análisis de sesgos de longitud en evaluación: útil para estudiar cómo las métricas conjuntas (calidad + restricciones) se ven afectadas por la longitud de respuesta.

## Benchmarks y rendimiento

Resultados publicados en la model card (paso 200), comparados con el modelo base. Todas las generaciones a temperatura 1.0.

| Metrica | Qwen3-4B-Instruct-2507 (base) | multi-task + IH |
|---|---:|---:|
| Arena-Hard v2 (juez GPT-4.1 / Qwen3-32B) | 38,5 / 52,9 | — / 61,6 |
| IFBench (precisión estricta a nivel de prompt, %) | 30,0 | 41,8 |
| IFEval (precisión estricta a nivel de prompt, %) | 82,9 | 83,3 |
| IHEval alineado / conflicto (precisión estricta %, con pista) | 73,1 / 17,1 | 75,3 / 30,1 |
| Arena+IFBench conjunto % (Qwen3-32B / Mistral) | 22,8 / 25,0 | 26,7 / 31,5 |
| Arena+IFEval conjunto % (Qwen3-32B / Mistral) | 66,3 / 72,5 | 63,3 / 72,3 |
| Longitud mediana de respuesta (caracteres, prompts Arena+IFBench) | 2.386 | 1.559 |

Nota del autor: las columnas conjuntas deben leerse junto con la columna de longitud, ya que varios diseños de recompensa mueven el modelo principalmente a lo largo del eje de longitud de respuesta. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8 GB solo para pesos, más memoria para activaciones y caché KV; en la práctica, entre 10 y 12 GB para secuencias cortas.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB de pesos, más overhead.
- VRAM estimada en cuantización de 4 bits (si se genera GGUF/AWQ, no documentado por el autor): aproximadamente 2,5-3 GB de pesos.
- GPU recomendadas: A100-80GB o H100 para entrenamiento y evaluación a gran escala (así se entrenó); para inferencia, RTX 4090 (24 GB), RTX 3090 (24 GB), L40S o A10G son suficientes en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) y en tarjetas con 8 GB si se cuantiza.
- Opciones de despliegue: transformers (versión recomendada 5 o superior por el problema de `rope_parameters`), text-generation-inference (el repo incluye el tag `text-generation-inference`), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no publicados por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| chatif-mix3 | 4,02 B | Heredado del base (no confirmado) | Apache-2.0 | Hugging Face, 157 descargas | Ajuste RL sobre Qwen3-4B-Instruct-2507; solo inglés; artefacto de investigación |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | No confirmado | Apache-2.0 | Hugging Face | Referencia directa; IFBench 30,0 frente a 41,8 del ajuste |
| Qwen3-4B (versión con thinking) | 4,02 B | No confirmado | Apache-2.0 | Hugging Face | Incluye modo de pensamiento; no comparable directamente por plantilla distinta |
| Mistral-Small-3.2-24B | 24 B (aproximado) | No disponible | Apache-2.0 | Hugging Face | Usado como juez en las evaluaciones; mayor tamaño y capacidades distintas |

La comparación con alternativas de la misma categoría (modelos de 4B orientados a instrucciones) es limitada porque la model card solo publica comparaciones frente al base y emplea jueces externos. No se dispone de datos de otros modelos de 4B en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente con prompts de un solo turno en inglés; el rendimiento en conversaciones multi-turno o en otros idiomas no está validado.
- No se añadió entrenamiento de seguridad más allá del modelo base; parte de los prompts de entrenamiento (13,7 % de la porción IF_multi) son solicitudes dañinas con restricciones adjuntas, y la recompensa no penalizó cumplirlas. Tratar las salidas en consecuencia.
- Riesgo de alucinación inherente a un modelo de 4B; no se han publicado evaluaciones de veracidad.
- Sesgo de longitud: varias recompensas del estudio mueven el modelo principalmente en la longitud de respuesta, lo que puede confundir las métricas conjuntas de calidad y restricciones.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo es un artefacto de investigación sin garantías; el autor no lo recomienda para producción.
- Problema de compatibilidad: con transformers 4.x, el campo `rope_parameters` de `verl_saved/` se ignora y se usa `rope_theta = 10000` en lugar de 5.000.000, degradando la calidad; usar los archivos de nivel superior o transformers 5 o superior.
- Sin modo de pensamiento: la plantilla es la de Instruct-2507, por lo que no dispone de razonamiento explícito extendido.
- El código de entrenamiento está en un repositorio privado, lo que limita la reproducibilidad completa.
- No se documentan capacidades de tool calling ni de agente para este ajuste concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuntokki/chatif-mix3
- Dataset de entrenamiento: https://huggingface.co/datasets/yuntokki/chatif-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de código (privado): https://github.com/chaeyoon-jang/chatif
- Documentación de verl: no disponible en la información proporcionada
- Paper del estudio chatif: no disponible en la información proporcionada
