# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.2000.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.2000.5308 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la resolución de tareas de ALFWorld, un entorno de referencia (benchmark) de tareas domésticas basado en TextWorld en el que un agente debe ejecutar secuencias de acciones en lenguaje natural para completar objetivos como colocar objetos, limpiarlos o examinarlos. La nomenclatura del repositorio codifica el proceso de entrenamiento: benchmark ALFWorld, modelo base Llama-3.2-3B, método MemoSim, batch efectivo de 16 filas y una etapa de entrenamiento etiquetada ILSR con checkpoint en el paso 2.000 de un total de 5.308.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 3B, con 3.606.752.256 parámetros totales según los pesos en safetensors. No es un modelo de propósito general: es un artefacto de investigación orientado a agentes que operan en entornos textuales, y su relevancia radica en que documenta una receta concreta de ajuste supervisado (SFT) sobre datos de experto más filas de reflexión generadas sintéticamente, con un resultado declarado de 80,5 % de éxito en 128 episodios de la partición "seen" de ALFWorld.

El repositorio tiene un tamaño de 7,2 GB, lo que corresponde a los pesos en bf16 del modelo de 3B junto con los ficheros asociados. La licencia es llama3.2, heredada del modelo base, y el pipeline no está declarado en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento); contexto nativo de Llama 3.2 3B no confirmado en la información disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de aproximadamente 3,6 mil millones de parámetros. El ajuste es un full fine-tune realizado con LlamaFactory en precisión bf16, con optimizador paged AdamW de 8 bits, learning rate de 1e-5, scheduler coseno con un 3 % de warmup por etapa, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento se organiza en una etapa etiquetada ILSR que combina 21.335 filas de experto publicadas en osunlp/early-experience (alfworld/expert_sft.jsonl) con 21.126 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y de sus resultados simulados con MemoSim (r2), filtradas con el modelo base. En total, 42.461 filas mezcladas y barajadas, con un batch efectivo de 16 filas por paso de optimizador. El checkpoint publicado corresponde al paso 2.000 de un schedule de 5.308 pasos, es decir, aproximadamente 0,75 épocas sobre el conjunto de 42.461 filas; los pesos son por tanto una instantánea tomada a mitad del schedule, no el modelo final. El método MemoSim, que da nombre al brazo experimental, se emplea para simular los resultados de las alternativas de acción y generar las filas de reflexión.

## Capacidades

- Generación de texto y razonamiento paso a paso en el contexto de tareas de agente sobre entornos textuales.
- Planificación y ejecución de secuencias de acciones en ALFWorld (tareas domésticas tipo TextWorld): localizar, coger, colocar, limpiar, examinar y calentar objetos.
- Razonamiento multi-paso orientado a objetivos, con capacidad de reflexionar sobre alternativas de acción (entrenado explícitamente con filas de reflexión).
- Aprendizaje por imitación de trayectorias de experto (expert SFT), lo que le permite reproducir políticas de resolución de tareas.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo es solo texto.

## Casos de uso

- Investigación en agentes de entorno textual: el modelo sirve como política de referencia para reproducir y comparar resultados en ALFWorld, con una métrica declarada de 80,5 % de éxito en la partición seen, lo que lo hace útil como baseline en experimentos de aprendizaje por imitación.
- Evaluación de recetas de SFT con datos sintéticos: permite estudiar el efecto de mezclar filas de experto con filas de reflexión generadas por un modelo mayor (Qwen3.8-27B-FP8) y simuladas con MemoSim, comparando contra el modelo base sin ajustar.
- Generación de trayectorias de agente para destilación: al haber sido entrenado sobre trayectorias de experto, puede emplearse para producir rollouts que alimenten pipelines de destilación o de filtrado de datos en entornos tipo TextWorld.
- Estudio de checkpoints intermedios: al ser una instantánea en el paso 2.000 de 5.308, es adecuado para analizar la evolución del rendimiento a lo largo del entrenamiento y para comparar políticas a mitad de schedule frente al modelo final.
- Prototipado de agentes domésticos simulados: en investigación académica sobre planificación en entornos de texto, el modelo puede integrarse en bucles de interacción con simuladores tipo ALFWorld para probar estrategias de exploración y reflexión.
- Base para ajustes posteriores: dado que es un full fine-tune de Llama-3.2-3B-Instruct con licencia llama3.2, puede servir como punto de partida para nuevos ajustes en tareas de agente relacionadas, siempre respetando los términos de la licencia.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Detalle |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 80,5 | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4; pesos en el update 2.000 de 5.308 |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se publican pesos cuantizados en el repositorio.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con bf16; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 en una sola GPU consumer.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas con 4-6 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.2 3B, aunque el repositorio solo publica safetensors, por lo que habría que convertir los pesos a GGUF para llama.cpp u Ollama. También es posible usar transformers con LlamaFactory.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.2000.5308 | 3,6 B | 4.096 (entrenamiento) | 80,5 % (seen, 128 episodios) | llama3.2 | Hugging Face (40 descargas) |
| meta-llama/Llama-3.2-3B-Instruct (modelo base) | 3,2 B | 128 K (nativo, según ficha oficial) | No disponible en esta información | llama3.2 | Hugging Face |
| Modelos ajustados a ALFWorld de la familia Llama 3.2 3B | ~3,2-3,6 B | Variable | No disponible | llama3.2 | Hugging Face |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada; el único dato de rendimiento es el 80,5 % del split seen de ALFWorld reportado por el autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al derivar de Llama 3.2 3B Instruct, hereda los sesgos del modelo base, que no se detallan en esta ficha.
- Riesgo de alucinación: el modelo está especializado en un entorno cerrado (ALFWorld) y puede generar acciones o afirmaciones no válidas fuera de ese dominio; no se ha evaluado su robustez fuera de las tareas domésticas de TextWorld.
- Limitaciones de contexto e idioma: la longitud máxima usada en entrenamiento es de 4.096 tokens y no se documentan los idiomas soportados; el uso principal es en inglés dentro de ALFWorld.
- Checkpoint intermedio: los pesos corresponden al paso 2.000 de 5.308, no al modelo final del schedule; el rendimiento puede diferir del que se obtendría con el entrenamiento completo.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso (incluida la política de uso aceptable de Meta y obligaciones de atribución); debe revisarse antes de cualquier uso comercial.
- Caveat para producción: es un artefacto de investigación con 40 descargas y sin pipeline declarado; no se han publicado evaluaciones de robustez, latencia ni seguridad, por lo que no se recomienda su uso directo en producción sin una validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.2000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experto citado: https://huggingface.co/datasets/osunlp/early-experience
- Repositorio de LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- Entorno ALFWorld: https://github.com/alfworld/alfworld
- Documentación de verl-agent (validación citada): https://github.com/volcengine/verl
