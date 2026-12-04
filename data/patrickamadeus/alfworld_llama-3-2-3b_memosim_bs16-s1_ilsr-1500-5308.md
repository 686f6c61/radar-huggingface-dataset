# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.1500.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.1500.5308 es un ajuste fino completo (full fine-tune) de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus sobre el benchmark ALFWorld, un entorno de tareas domésticas en TextWorld. El modelo no es un asistente generalista, sino un checkpoint intermedio de un pipeline de entrenamiento orientado a agentes que resuelven tareas de manipulación de objetos mediante instrucciones en lenguaje natural. El nombre codifica la receta exacta: benchmark ALFWorld, base Llama-3.2-3B, método MemoSim, batch efectivo de 16 filas por paso y un primer estadio de entrenamiento ILSR (expert + reflection) que alcanzó el paso 1.500 de 5.308.

El checkpoint se tomó a 0,57 épocas sobre 42.461 filas, combinando 21.335 filas expertas liberadas por osunlp (early-experience alfworld/expert_sft.jsonl) con 21.126 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados simulados con MemoSim. Por tanto, es un artefacto de investigación reproducible más que un modelo listo para producción: su valor está en documentar una etapa concreta del currículo de entrenamiento y en permitir evaluar el efecto de las filas de reflexión en el rendimiento agéntico.

La relevancia actual radica en que ejemplifica una tendencia creciente: usar modelos pequeños (3B) con datos sintéticos de reflexión y simulación de resultados para mejorar el razonamiento multi-paso en entornos interactivos, donde el coste por episodio y la latencia importan tanto como la precisión. Con 3.606.752.256 parámetros reales en safetensors y 7,2 GB de repositorio, es desplegable en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors; cuantización posible vía herramientas estándar) |
| Idiomas soportados | no disponible (el base Llama 3.2 soporta multilingüe, no declarado en esta ficha) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 3B parámetros, un transformer decoder-only con atención estándar y tokenizador de Llama 3. El ajuste es un full fine-tune (no LoRA ni adaptadores) realizado con LlamaFactory SFT, learning rate 1e-5, schedule coseno con 3% de warmup por estadio, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 16 filas por paso de optimizador.

El dato diferencial es la composición del dataset del primer estadio (ILSR): 42.461 filas en total, de las cuales 21.335 son filas expertas del dataset early-experience de osunlp para ALFWorld y 21.126 son filas de reflexión generadas por Qwen3.8-27B-FP8. Estas reflexiones se construyen a partir de las alternativas propuestas por el propio modelo base y sus resultados simulados mediante MemoSim (denominado r2), y se filtran con el modelo base. El checkpoint liberado corresponde al paso 1.500 de un schedule de 5.308 pasos, es decir, un 28,3% del entrenamiento total y 0,57 épocas sobre el conjunto de datos. No se documentan innovaciones arquitectónicas propias (decodificación especulativa, atención linear, etc.); la innovación es metodológica, en la generación y filtrado de datos de reflexión.

## Capacidades

- Generación de texto y razonamiento paso a paso en el dominio de tareas domésticas de ALFWorld (TextWorld).
- Ejecución de acciones de agente en entornos textuales: navegación, recogida, colocación y transformación de objetos según instrucciones.
- Razonamiento multi-paso con reflexión: el entrenamiento incluye filas de reflexión sobre alternativas y resultados simulados, orientadas a mejorar la planificación.
- Seguimiento de instrucciones en lenguaje natural dentro del formato de ALFWorld.
- Capacidad multilingüe heredada del base Llama 3.2, no validada ni declarada en esta ficha.
- Soporte de tool calling / function calling: no disponible de forma explícita en la model card; el base Llama 3.2-Instruct lo soporta, pero este fine-tune no lo declara.
- Capacidades de visión o audio: no disponibles (modelo solo texto).
- Modo thinking explícito: no disponible; no se mencionan etiquetas think en la model card.

## Casos de uso

- Investigación en agentes para entornos textuales: usar el checkpoint como referencia reproducible del estadio 1.500 de un currículo ILSR, comparando su rendimiento con el base y con checkpoints posteriores para aislar el efecto de las filas de reflexión.
- Evaluación de técnicas de datos sintéticos: medir cómo afecta el filtrado con el modelo base y la simulación MemoSim al éxito en ALFWorld, sirviendo de baseline para nuevas recetas de generación de reflexiones.
- Reproducción de experimentos: el nombre del repositorio codifica benchmark, método, batch y schedule, lo que facilita replicar el entrenamiento con LlamaFactory y las mismas semillas.
- Prototipado de agentes domésticos simulados: integrar el modelo en un bucle de interacción TextWorld para validar políticas de manipulación de objetos antes de trasladarlas a entornos reales o a simuladores 3D.
- Estudio de eficiencia en modelos pequeños: con 3,6B parámetros y contexto de 4.096 tokens, permite medir coste por episodio y latencia en hardware de consumo frente a alternativas de mayor tamaño.
- Docencia y formación: ejemplo didáctico de pipeline completo (datos expertos + reflexión sintética + SFT con LlamaFactory) para cursos de ajuste fino y agentes.
- Base para fine-tuning posterior: punto de partida para continuar el schedule hasta 5.308 pasos o para adaptar el modelo a otros benchmarks textuales con la misma metodología.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (seen split) | 128 episodios, seeds 1000+, 50 pasos, temperatura 0.4, pesos en update 1500 de 5308 | 75,0 de éxito |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales para este checkpoint.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB de pesos, con 6-8 GB totales.
- VRAM estimada en cuantización de 4 bits (GGUF/AWQ/GPTQ): en torno a 2-2,5 GB de pesos, con 4-6 GB totales.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090, L40S o A10G para inferencia en bf16.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en bf16; en 4 bits puede ejecutarse en GPUs de 8 GB (RTX 3060 Ti, RTX 4060) e incluso en algunas de 6 GB con contexto reducido.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con LlamaFactory para evaluación; al ser safetensors, requiere conversión a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la model card; por tamaño, se espera un throughput alto en vLLM con batching, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.1500.5308 | 3,6B | 4.096 | 75,0 (seen, 128 episodios) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K nominales | no disponible en esta ficha | llama3.2 | Hugging Face |
| Modelos de agente ALFWorld de osunlp (early-experience) | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de la misma categoría (por ejemplo, otros fine-tunes de Llama 3.2 para ALFWorld o agentes basados en Qwen). La comparación con el base es la más directa, pero su rendimiento en ALFWorld no se declara aquí.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 1.500 de 5.308 (28,3% del schedule); no es el modelo final y su rendimiento puede mejorar con el entrenamiento completo.
- Dominio estrecho: entrenado exclusivamente para ALFWorld (TextWorld); su uso como asistente general o en otros entornos no está validado y probablemente degrade el rendimiento del base.
- Riesgo de alucinación: las filas de reflexión son sintéticas (generadas por Qwen3.8-27B-FP8) y simuladas con MemoSim; pueden introducir sesgos o razonamientos incorrectos que el modelo reproduzca.
- Sesgos conocidos: no documentados en la model card; hereda los del base Llama 3.2-Instruct y los del dataset early-experience de osunlp.
- Limitaciones de idioma: no se declaran idiomas soportados; el entrenamiento es en inglés (ALFWorld), por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso comercial, atribución "Built with Llama" y restricciones de redistribución; revisar los términos antes de uso en producción.
- Sin validación en producción: 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso externo ni de robustez fuera del split seen.
- Evaluación limitada: el resultado de 75,0 se basa en 128 episodios del split seen con semillas concretas; la varianza y el rendimiento en splits unseen no se reportan.
- Formato: solo safetensors; no se ofrecen versiones cuantizadas ni GGUF en el repositorio, lo que añade trabajo de conversión para despliegue en consumer.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.1500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas (osunlp/early-experience): https://huggingface.co/datasets/osunlp/early-experience
- LlamaFactory (framework de SFT): https://github.com/hiyouga/LLaMA-Factory
- ALFWorld (benchmark): https://github.com/alfworld/alfworld
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos específicos de este checkpoint.
