# patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.1500.5234

## Resumen

`alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.1500.5234` es un ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus` en Hugging Face. El modelo está especializado en tareas de ALFWorld (entornos domésticos de TextWorld), un benchmark de agentes que requieren razonamiento multi-paso y manipulación de objetos mediante acciones textuales.

El entrenamiento se realizó en dos etapas: primero un "world model" (modelado de transiciones estado-acción-siguiente observación) sobre 59.495 filas durante 3.719 pasos, y después un ajuste por imitación de experto (IL) sobre 21.335 filas de `osunlp/early-experience`, del que se publica una instantánea intermedia en el paso 1.500 de una planificación de 5.234 pasos. El autor reporta una tasa de éxito del 70,3 % en 128 episodios del split "seen" de ALFWorld.

Es relevante como ejemplo reproducible de una receta de entrenamiento para agentes basada en modelos del mundo (world models) e imitación, con configuración, hashes de dataset y commit de git documentados en el repositorio `patrickamadeus/imagined-experience`. El modelo tiene 3.606.752.256 parámetros y el repositorio ocupa 7,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct, fine-tune completo) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento (max length); contexto nativo de Llama 3.2 3B: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3,6 mil millones de parámetros con atención causal estándar. El ajuste se realizó con LlamaFactory en modo SFT y fine-tune completo (no LoRA), con learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento consta de dos etapas secuenciales. La primera (etiqueta `WM.3719.3719`, completada) entrena un modelo del mundo sobre 59.495 filas de transiciones `(estado, acción) -> siguiente observación`, combinando transiciones expertas con observaciones reales y alternativas generadas por `Llama-3.2-3B-Instruct` en el simulador sin memoria (`MEMOSIM_MEMORY=none`); equivale a 1,00 época. La segunda etapa (etiqueta `IL.1500.5234`) ajusta por imitación sobre 21.335 filas expertas liberadas de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`); la instantánea publicada corresponde al paso 1.500 de 5.234 (1,12 épocas), por lo que el modelo no ha completado esta segunda etapa. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto y razonamiento secuencial orientado a agentes en entornos textuales.
- Ejecución de tareas domésticas de ALFWorld: localizar objetos, abrir contenedores, limpiar, calentar, colocar objetos.
- Razonamiento multi-paso con observaciones textuales del entorno y planificación de acciones.
- Modelado de transiciones estado-acción-siguiente observación (capacidad de world model adquirida en la primera etapa).
- Ajuste por imitación de trayectorias expertas de ALFWorld.
- Capacidad conversacional heredada de `Llama-3.2-3B-Instruct` (no evaluada específicamente en la model card).
- Tool calling / function calling: no disponible (no documentado).
- Capacidades multilingües: no disponible (no documentado).
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Evaluación de agentes en ALFWorld: el modelo sirve como política entrenada para resolver episodios del benchmark; el autor reporta 70,3 % de éxito en 128 episodios del split "seen" con 50 pasos y temperatura 0,4.
- Investigación en world models para agentes: la primera etapa del entrenamiento produce un modelo capaz de predecir la siguiente observación a partir de un estado y una acción, útil para estudiar planificación basada en simulación interna.
- Reproducción de experimentos de imitación: el repositorio `patrickamadeus/imagined-experience` incluye configuración exacta, hashes de dataset y commit de git, lo que permite reproducir la receta de entrenamiento en dos etapas.
- Ablación de memoria en simuladores: el modelo se entrenó con alternativas generadas por un simulador sin memoria (`MEMOSIM_MEMORY=none`), por lo que es un punto de referencia para comparar el efecto de la memoria en la generación de datos sintéticos.
- Punto de partida para fine-tunes específicos de agentes domésticos: al ser un fine-tune completo de Llama 3.2 3B Instruct, puede reutilizarse como base para tareas de manipulación textual similares.
- Estudio de currículos de entrenamiento por etapas: la nomenclatura del checkpoint (`WM.3719.3719_IL.1500.5234`) permite analizar el efecto de publicar una instantánea intermedia de la segunda etapa frente al modelo final.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 70,3 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, checkpoint en el paso 1.500 de 5.234 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos; con caché KV y overhead de runtime, del orden de 9-12 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, aproximadamente 2,5 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para evaluación a escala; RTX 4090 o RTX 3090 para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16; en 8 GB o menos requeriría cuantización (no se publican pesos GGUF en el repositorio).
- Opciones de despliegue: al ser pesos safetensors de Llama 3.2 3B, es compatible con vLLM, TGI, llama.cpp (tras conversión a GGUF) y Ollama (tras conversión). El autor no documenta un runtime específico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IWMnomem (este modelo) | 3,6B | 4.096 tokens de entrenamiento | 70,3 % éxito (128 episodios, seen) | llama3.2 | Hugging Face, 30 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,6B | 128K tokens (nativo) | no disponible | llama3.2 | Hugging Face oficial |
| Modelos de agente ALFWorld de `osunlp/early-experience` | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face |

La comparativa directa con otros checkpoints de agente sobre ALFWorld no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una instantánea intermedia: el checkpoint corresponde al paso 1.500 de una planificación de 5.234 pasos en la segunda etapa, por lo que no es el modelo final del entrenamiento.
- Especialización estrecha: el ajuste está orientado a ALFWorld; el rendimiento fuera de ese dominio no está documentado y puede degradarse respecto al modelo base.
- Riesgo de alucinación: como todo modelo de lenguaje de 3B, puede generar acciones u observaciones inexistentes en el entorno; no se documentan mecanismos de mitigación.
- Idiomas soportados no documentados; las tareas de ALFWorld son en inglés.
- Licencia `llama3.2`: sujeta a la Llama 3.2 Community License, con restricciones para uso comercial y requisitos de atribución ("Built with Llama"); revisar los términos antes de desplegar en producción.
- Sesgos conocidos: no documentados por el autor; hereda los sesgos del modelo base.
- Solo se publican pesos; el estado del optimizador no está en el repositorio, lo que limita reanudar el entrenamiento desde este checkpoint sin reconstruirlo.
- Uso en producción: no hay pipeline declarado en el Hub, ni idiomas, ni cuantizaciones publicadas; la integración requeriría trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.1500.5234
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience
