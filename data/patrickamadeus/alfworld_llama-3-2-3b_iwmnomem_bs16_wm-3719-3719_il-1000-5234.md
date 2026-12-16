# patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.1000.5234

## Resumen

`patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.1000.5234` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` orientado a tareas de agente en el entorno ALFWorld (TextWorld, tareas del hogar). Lo publica el usuario de Hugging Face patrickamadeus como parte del proyecto `imagined-experience` (rama `repro/srreal`), un experimento de investigación sobre aprendizaje por experiencia imaginada en agentes.

El checkpoint corresponde al paso 1.000 de un plan de 5.234 pasos de la segunda etapa (IL, expert rows), tras una primera etapa de world model de 3.719 pasos completos. El modelo está pensado para predecir observaciones siguientes y ejecutar acciones expertas en ALFWorld, no como un asistente generalista.

Su relevancia es acotada: es un artefacto de investigación reproducible (con configuración, hashes de dataset y commit en `resume/`) que reporta un 72,7 % de éxito en 128 episodios del split seen de ALFWorld. No es un modelo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 (~3,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (max length de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior no documentada) |
| Idiomas soportados | no disponible (hereda los de Llama 3.2-3B-Instruct) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se somete a un ajuste fino completo con LlamaFactory SFT: learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, AdamW 8-bit paginado, longitud máxima de 4.096 tokens y semilla 0. El entrenamiento se divide en dos etapas encadenadas, con batch efectivo de 16 filas por paso.

La etapa 1 (`WM.3719.3719`) entrena un world model sobre 59.495 filas de pares `(estado, acción) -> siguiente observación`, combinando transiciones expertas con observaciones reales y alternativas generadas por el propio Llama-3.2-3B-Instruct con el simulador sin memoria (`MEMOSIM_MEMORY=none`). Se completó exactamente 1,00 época. La etapa 2 (`IL.1000.5234`) parte del checkpoint anterior y entrena con 21.335 filas expertas liberadas de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`); el checkpoint publicado es una instantánea en el paso 1.000 de 5.234 (0,75 épocas). El estado del optimizador no se publica; `resume/` contiene la configuración exacta, los hashes de dataset y el commit de git. No se documenta RLHF ni DPO.

## Capacidades

- Predicción de la siguiente observación en ALFWorld a partir de estado y acción (world model).
- Ejecución de acciones expertas en tareas del hogar de TextWorld/ALFWorld.
- Razonamiento multi-paso dentro de episodios de agente (hasta 50 pasos en la evaluación).
- Generación de texto y seguimiento de instrucciones heredados del modelo base Llama-3.2-3B-Instruct.
- Soporte de tool calling / function calling: no disponible de forma específica; heredado del base, sin validación reportada.
- Capacidades multilingües: no disponibles de forma explícita; depende del modelo base.
- No se reportan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Investigación en world models para agentes: usar el modelo para predecir la siguiente observación dado un estado y una acción, permitiendo planificación con modelos aprendidos del entorno en lugar del simulador real.
- Evaluación reproducible de agentes en ALFWorld: el checkpoint y la configuración en `resume/` permiten replicar el 72,7 % de éxito en el split seen con 128 episodios, semillas 1000+ y temperatura 0,4.
- Ablaciones de memoria en simuladores: el modelo se entrenó con transiciones generadas por un simulador sin memoria (`MEMOSIM_MEMORY=none`), útil como referencia en estudios sobre el efecto de la memoria en la calidad de las trayectorias sintéticas.
- Generación de datos sintéticos de transiciones: producir pares `(estado, acción) -> observación` alternativos para aumentar datasets de SFT de agentes en entornos de texto.
- Punto de partida para ajustes finos posteriores en tareas de agente doméstico: al ser un full fine-tune sobre Llama-3.2-3B-Instruct, se puede continuar el entrenamiento desde este checkpoint en lugar de partir del base.
- Estudio de curricula de dos etapas (world model seguido de imitation learning): el modelo sirve como caso concreto para analizar el impacto de preentrenar con predicción de observaciones antes del SFT de acciones expertas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 72,7 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, checkpoint en el paso 1.000 de 5.234 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 7,2 GB solo de pesos, más overhead de activaciones y KV cache; alrededor de 8-10 GB en la practica con contexto de 4.096 tokens.
- GPU recomendadas: A100, H100 o L40S para servir con vLLM o TGI; también cabe en GPUs de consumo de 12-16 GB (RTX 4090, RTX 4080, RTX 3090) en bf16.
- Cabe en consumer GPU: sí, en RTX 4090/3090 en bf16; en GPUs de 8 GB requeriría cuantización a 8 bits o 4 bits (no documentada por el autor).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (si se convierte a GGUF) y transformers con `AutoModelForCausalLM`. El autor no documenta una opción recomendada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_IWMnomem) | 3,6 B | 4.096 | 72,7 % exito en ALFWorld seen (128 episodios) | llama3.2 | Hugging Face, 32 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K | No evaluado en ALFWorld en la informacion disponible | llama3.2 | Hugging Face, ampliamente disponible |
| osunlp/early-experience (expert_sft) | no disponible | no disponible | No disponible | no disponible | Hugging Face (dataset de filas expertas) |

No se dispone de datos de rendimiento en ALFWorld de los modelos comparables dentro de la informacion proporcionada, por lo que la comparativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.000 de 5.234 en la etapa IL), no un modelo final; su rendimiento puede no representar el del entrenamiento completo.
- Dominio muy restringido: entrenado exclusivamente con datos de ALFWorld; su utilidad fuera de tareas de agente en TextWorld es limitada.
- No se han publicado evaluaciones de sesgos, alucinacion ni seguridad; hereda los sesgos de Llama-3.2-3B-Instruct sin mitigacion documentada.
- La licencia llama3.2 impone restricciones de uso comercial y requiere cumplir la Llama 3.2 Community License; es necesario revisar los terminos antes de cualquier despliegue.
- El estado del optimizador no esta publicado, por lo que reanudar el entrenamiento exacto no es posible sin reconstruirlo.
- La cuantizacion y los formatos alternativos (GGUF, AWQ, GPTQ) no estan documentados ni validados por el autor.
- El modelo no incluye una model card de uso responsable ni instrucciones de prompt; la evaluacion se hizo con temperatura 0,4 y 50 pasos, y otros ajustes pueden degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.1000.5234
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`, archivos `report/DESIGN.md`, `report/DECISIONS.md`, `HF_UPLOAD.md`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: `osunlp/early-experience` (`alfworld/expert_sft.jsonl`)
