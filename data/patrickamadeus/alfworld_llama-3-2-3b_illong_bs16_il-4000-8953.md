# patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.4000.8953

## Resumen

`alfworld_Llama-3.2-3B_ILlong_bs16_IL.4000.8953` es un ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus` en Hugging Face. El modelo está especializado en tareas de ALFWorld (TextWorld), un entorno de benchmark para agentes que deben completar tareas domésticas mediante instrucciones en lenguaje natural. Se trata de un checkpoint intermedio: los pesos corresponden al paso 4.000 de un calendario de entrenamiento de 8.953 pasos, por lo que no es un modelo final convergido.

El ajuste se realizó mediante SFT (supervised fine-tuning) con LlamaFactory, usando 21.335 filas expertas del dataset `osunlp/early-experience` (alfworld/expert_sft.jsonl), lo que supone aproximadamente 3 épocas sobre esos datos. El modelo reporta una tasa de éxito del 76,6 % en 128 episodios del split "seen" de ALFWorld, evaluado con 50 pasos y temperatura 0,4.

Su relevancia es limitada y de nicho: se trata de un artefacto de investigación con 24 descargas y 0 likes, orientado a reproducir experimentos de agentes en ALFWorld, no a un uso generalista en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo sobre Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 (3,61 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento; contexto nativo de Llama 3.2 3B: 128K según Meta) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | No disponible (heredados de Llama 3.2, sin documentación específica) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de 3,61 mil millones de parámetros con atención por grupos (GQA) y RoPE, propio de la familia Llama 3.2. Sobre esta base se aplicó un ajuste fino completo con LlamaFactory SFT, con tasa de aprendizaje 1e-5, calendario coseno con un 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento utiliza 21.335 filas expertas del split `alfworld/expert_sft.jsonl` del dataset `osunlp/early-experience`. El checkpoint publicado corresponde al paso 4.000 de un calendario de 8.953 pasos (batch efectivo de 16 filas por paso), es decir, aproximadamente 3 épocas sobre el conjunto de datos, con un snapshot tomado a mitad del calendario. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación adicionales; se trata exclusivamente de SFT supervisado. El repositorio incluye una carpeta `resume/` con la configuración exacta de entrenamiento, hashes del dataset y commit de git.

## Capacidades

- Generación de texto y razonamiento en el dominio específico de tareas domésticas de ALFWorld (TextWorld).
- Ejecución de planes de acción multi-paso en entornos de agente, con hasta 50 pasos por episodio en la evaluación reportada.
- Comprensión de instrucciones en lenguaje natural para manipulación de objetos y navegación en entornos simulados.
- Capacidades heredadas de Llama-3.2-3B-Instruct: generación de texto general, razonamiento básico, código y matemáticas, aunque no se documenta su preservación tras el ajuste.
- Soporte de tool calling y function calling: no disponible explícitamente en la model card (heredado potencialmente del modelo base, sin verificación).
- Capacidades multilingües: no disponibles (heredadas de Llama 3.2, sin documentación).
- Modo de razonamiento extendido (thinking mode), visión o audio: no disponibles.

## Casos de uso

- Evaluación de agentes en ALFWorld: el modelo puede usarse para reproducir el experimento reportado (76,6 % de éxito en 128 episodios del split "seen" con 50 pasos y temperatura 0,4), sirviendo como línea base para comparar métodos de aprendizaje por imitación en entornos TextWorld.
- Investigación en aprendizaje por imitación (IL): al ser un checkpoint intermedio (paso 4.000 de 8.953), permite estudiar la evolución de la política durante el entrenamiento y comparar snapshots a distintos pasos.
- Generación de trayectorias expertas sintéticas: el modelo ajustado puede generar secuencias de acciones en tareas domésticas para aumentar datasets de entrenamiento de otros agentes.
- Prototipado de entornos de simulación: útil para desarrolladores que construyen simuladores TextWorld y necesitan una política de referencia rápida de ejecutar (3,6 B parámetros).
- Estudio de sobreajuste y generalización en SFT: con 3 épocas sobre 21.335 filas, el checkpoint es un caso de estudio para analizar el efecto de la duración del entrenamiento en tareas de agente.
- Reproducibilidad de experimentos: el repositorio incluye configuración, hashes y commit de git, lo que facilita la réplica exacta del entrenamiento en un entorno de investigación.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 76,6 % | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos (3,61 B parámetros × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 10-12 GB de VRAM para contexto de 4.096 tokens.
- En cuantización de 8 bits: aproximadamente 3,6 GB de pesos; en 4 bits: aproximadamente 1,8 GB de pesos (estimaciones teóricas, no documentadas por el autor).
- GPU recomendadas: cabe en GPUs de consumo como RTX 3090, RTX 4090 (24 GB) y RTX 4080 (16 GB) en bf16; también en A100, H100 y L40S para despliegue en servidor.
- Cabe en consumer GPU: sí, en cualquier GPU con 12 GB o más de VRAM en bf16; en GPUs de 8 GB sería necesario cuantizar a 4 u 8 bits.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI y Hugging Face Transformers (formato safetensors estándar de Llama).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_ILlong_bs16_IL.4000.8953 | 3,61 B | 4.096 (entrenamiento) | 76,6 % (seen, 128 episodios) | llama3.2 | Hugging Face, 24 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128K | No disponible | llama3.2 | Hugging Face (oficial Meta) |
| Modelos de agente ALFWorld de la literatura (p. ej. BUTLER, ReAct) | Variable | Variable | Variable según método | Variable | Papers y repositorios académicos |

No se dispone de datos comparativos directos con otros checkpoints ajustados para ALFWorld en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 4.000 de 8.953, por lo que no representan el modelo final del entrenamiento y su rendimiento puede ser inferior al de un checkpoint convergido.
- Dominio muy restringido: el ajuste está especializado en ALFWorld (TextWorld); el rendimiento en tareas generales de lenguaje, código o razonamiento no está documentado y puede haberse degradado respecto al modelo base.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar acciones o planes inválidos en el entorno; no se documentan mecanismos de verificación.
- Idiomas soportados no documentados: aunque hereda el multilingüismo de Llama 3.2, no hay evaluación específica.
- Licencia llama3.2: impone restricciones de uso comercial (Llama 3.2 Community License), incluyendo requisitos de atribución y límites para empresas con más de 700 millones de usuarios mensuales; es necesario revisar los términos antes de cualquier uso en producción.
- Repositorio de investigación con muy baja adopción (24 descargas, 0 likes): no hay garantía de mantenimiento, soporte ni actualizaciones.
- Configuración de evaluación limitada: el resultado de 76,6 % se reporta en un único split (seen) con 128 episodios y una configuración fija (50 pasos, temperatura 0,4); no hay evaluación en splits unseen ni con otras temperaturas.
- Sin documentación sobre cuantización, latencia o throughput: no se puede garantizar el comportamiento en despliegues optimizados.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.4000.8953
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
