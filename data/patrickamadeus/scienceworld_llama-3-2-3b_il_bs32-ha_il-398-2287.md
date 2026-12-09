# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.398.2287

## Resumen

scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.398.2287 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus. El modelo está especializado en el entorno ScienceWorld, un benchmark de tareas científicas interactivas en el que un agente debe ejecutar acciones textuales para resolver experimentos. El entrenamiento emplea aprendizaje por imitación (imitation learning) sobre trayectorias de experto, es decir, pares estado-acción extraídos de 38.119 trayectorias publicadas.

Se trata de un experimento de investigación más que de un modelo de propósito general: el nombre del repositorio codifica la configuración exacta del entrenamiento (benchmark, modelo base, algoritmo, tamaño de batch y estado del checkpoint). El snapshot publicado corresponde al paso 398 de un schedule de 2.287 actualizaciones, lo que equivale aproximadamente a 0,33 épocas sobre el conjunto de datos de experto.

Su relevancia es acotada pero clara: demuestra que un modelo de 3B parámetros puede alcanzar un 59,5 % de éxito en las 200 partidas de test de ScienceWorld (AgentGym) mediante ajuste fino supervisado, sin necesidad de modelos de mayor tamaño. La arquitectura subyacente es la de Llama 3.2 3B Instruct, un transformer denso con 3.606.752.256 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2), ajuste fino completo del Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repo | 7,2 GB |
| Descargas | 40 |
| Fecha de creacion | 2026-12-03 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA) y las innovaciones habituales de la familia Llama 3. El ajuste fino es completo (no LoRA ni adaptadores), realizado con LlamaFactory en modo SFT, learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El dataset de entrenamiento son 38.119 trayectorias de experto del entorno ScienceWorld, con una muestra por estado y las respuestas previas reducidas a la acción ejecutada. El objetivo es aprendizaje por imitación: el modelo aprende a mapear el estado textual del entorno a la siguiente acción válida. El snapshot publicado está en el paso 398 de 2.287 actualizaciones totales (batch efectivo de 32 filas), lo que corresponde a 0,33 épocas; el nombre del repositorio indica que el schedule no está completado y los pesos son una instantánea intermedia.

## Capacidades

- Generación de acciones para el entorno ScienceWorld: dado un estado textual del simulador, produce la acción siguiente en el formato esperado por el entorno.
- Razonamiento de sentido común aplicado a tareas científicas elementales (mezclas, mediciones, uso de instrumentos de laboratorio).
- Aprendizaje por imitación de políticas de experto en entornos interactivos con observaciones en lenguaje natural.
- Conserva las capacidades generales del Llama 3.2 3B Instruct subyacente, aunque el ajuste fino puede haberlas degradado parcialmente; no hay evaluación publicada al respecto.
- Tool calling y function calling: no documentado en la información disponible; el modelo base lo soporta, pero el ajuste no lo evalúa.
- Capacidades multilingües: no documentadas; el entrenamiento se realizó sobre ScienceWorld, que está en inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en agentes basados en LLM: el modelo sirve como política de referencia para experimentos de imitación en ScienceWorld, permitiendo comparar configuraciones de entrenamiento (batch, learning rate, número de épocas) con una métrica objetiva de éxito.
- Evaluación de técnicas de ajuste fino: al ser un full fine-tune reproducible con hiperparámetros documentados, es útil como baseline para estudiar el efecto de la cantidad de datos de experto en el rendimiento de agentes de 3B.
- Generación de trayectorias sintéticas: el modelo puede actuar como generador de acciones en el simulador para aumentar datos de entrenamiento de otros agentes más pequeños.
- Estudio de degradación de capacidades: permite analizar cuánto pierde un modelo instruct generalista al especializarse en un dominio estrecho mediante SFT completo.
- Reproducción de resultados: con los hiperparámetros y el dataset documentados, un equipo puede reproducir el 59,5 % de éxito y extender el entrenamiento hasta las 2.287 actualizaciones previstas.
- Docencia en aprendizaje por imitación: ejemplo completo y ligero (3B, cabe en una GPU de consumo) para explicar el ciclo estado-acción-recompensa en entornos textuales.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ScienceWorld (AgentGym, 200 partidas de test y 139 no vistas) | 30 rondas, temperatura 0,4, pesos en la actualización 398 de 2.287 | 59,5 % de éxito |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. No se dispone de comparaciones con otros modelos en el mismo benchmark dentro de la información proporcionada.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 7,2 GB solo para pesos, más caché KV y activaciones; en la práctica, entre 10 y 12 GB para inferencia con contexto de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: unos 4 GB de pesos; en 4 bits, unos 2,5 GB (requiere convertir los safetensors, ya que el repo no incluye GGUF).
- GPU recomendadas: A100 40 GB u H100 para entrenamiento o evaluación a gran escala; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16.
- GPU de consumo: cabe en RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB) e incluso en GPUs de 12 GB con cuantización de 8 bits.
- Opciones de despliegue: vLLM y TGI para servir el modelo en bf16; llama.cpp u Ollama tras convertir a GGUF; LlamaFactory para reproducir el entrenamiento.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL (este) | 3,6B | 4.096 (entrenamiento) | 59,5 % de éxito | llama3.2 | Hugging Face, 40 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (nativo) | no disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Otros ajustes de agente sobre ScienceWorld | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada; la comparación con el modelo base no puede cuantificarse porque no se ha publicado su resultado en ScienceWorld.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 398 de 2.287, es decir, 0,33 épocas; el rendimiento puede mejorar sustancialmente al completar el schedule, por lo que no debe tratarse como el resultado final del experimento.
- Especialización estrecha: el ajuste fino completo sobre un único entorno puede degradar las capacidades generales del Instruct (conversación, código, matemáticas); no hay evaluación que lo confirme o descarte.
- Idioma: el entrenamiento se realizó en inglés sobre ScienceWorld; el comportamiento en castellano no está evaluado.
- Alucinación: como política de agente, puede generar acciones no válidas en el simulador; el 59,5 % de éxito implica que falla en aproximadamente 4 de cada 10 partidas.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.2, que incluyen restricciones de escala (cláusula de 700 millones de usuarios mensuales) y obligaciones de atribución ("Built with Llama").
- Sin datos de sesgos, seguridad ni evaluaciones de robustez publicados.
- Trazabilidad limitada: 40 descargas y 0 likes; no hay paper ni blog asociado en la información disponible, solo la model card.
- El nombre del repositorio codifica la configuración; cualquier cambio de hiperparámetros requeriría reentrenar y no está cubierto por estos pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.398.2287
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Perfil del autor: https://huggingface.co/patrickamadeus
- ScienceWorld (entorno y benchmark): no disponible en la información proporcionada
- AgentGym (framework de evaluación citado en la model card): no disponible en la información proporcionada
- LlamaFactory (herramienta de entrenamiento citada): no disponible en la información proporcionada
