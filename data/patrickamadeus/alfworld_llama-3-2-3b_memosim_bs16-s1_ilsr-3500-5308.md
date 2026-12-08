# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.3500.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.3500.5308` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` realizado por el usuario patrickamadeus de Hugging Face, especializado en la resolución de tareas de ALFWorld, un entorno de benchmark basado en TextWorld que simula tareas domésticas mediante instrucciones en lenguaje natural y acciones textuales.

El problema que aborda es el aprendizaje por refuerzo implícito en tareas de agente: el modelo se entrena con filas de experto combinadas con filas de "reflexión" generadas por un modelo mayor (Qwen3.8-27B-FP8) a partir de alternativas del propio modelo y resultados simulados mediante MemoSim. Esto lo hace relevante para investigación en agentes basados en LLM que operan en entornos textuales de múltiples pasos.

Arquitectura transformer decoder-only de Llama 3.2, con 3.606.752.256 parámetros totales (3,2 mil millones nominales), contexto de 4.096 tokens durante el entrenamiento y licencia Llama 3.2. Se trata de un checkpoint intermedio (paso 3.500 de 5.308), no de un modelo final de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo de Llama 3.2-3B: 128K en el modelo base |
| Tipos de cuantizacion | no disponible (repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, sin confirmación en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atención por grupos (GQA) y tokenizador BPE de Llama 3. El ajuste es un full fine-tune mediante LlamaFactory SFT con learning rate 1e-5, scheduler coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El dataset de la etapa 1 (ILSR) combina 21.335 filas de experto liberadas por `osunlp/early-experience` (alfworld/expert_sft.jsonl) con 21.126 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de alternativas del propio modelo base y sus resultados simulados con MemoSim (r2), filtradas con el modelo base. En total, 42.461 filas barajadas, equivalentes a 1,32 épocas sobre el paso 3.500 de un schedule de 5.308 pasos. El checkpoint publicado es una instantánea intermedia, no el final del entrenamiento.

La innovación metodológica destacable es el uso de MemoSim como mecanismo de simulación de consecuencias para generar datos de reflexión, junto con el esquema de nomenclatura que documenta cada etapa de entrenamiento (`LABEL.step.steps`).

## Capacidades

- Generación de texto y razonamiento multi-paso en entornos textuales.
- Ejecución de tareas de agente en ALFWorld: navegación, manipulación de objetos y cumplimiento de instrucciones domésticas en formato TextWorld.
- Planificación secuencial con acciones textuales y observaciones del entorno.
- Aprendizaje a partir de trayectorias de experto y reflexiones simuladas.
- Capacidades heredadas del modelo base Llama 3.2-3B-Instruct (generación, código, matemáticas básicas, tool calling), aunque no verificadas tras el ajuste.
- Soporte multilingüe: no confirmado en la model card; depende del modelo base.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación en agentes LLM para entornos textuales: el modelo sirve como política entrenada para ALFWorld y permite reproducir experimentos de MemoSim y de ajuste con datos de reflexión.
- Evaluación comparativa de métodos de SFT para agentes: útil como baseline frente a otros checkpoints de la misma familia (`alfworld_Llama-3.2-3B_*`).
- Generación de trayectorias sintéticas: puede emplearse para producir acciones candidatas en tareas domésticas que luego se filtran o simulan.
- Estudio de dinámicas de entrenamiento: al ser un checkpoint intermedio (3.500/5.308), permite analizar la evolución de la política a lo largo del schedule.
- Prototipado de asistentes domésticos en dominios textuales: con 4.096 tokens de contexto y 3,2B parámetros, es viable en GPU de consumo para pruebas de concepto.
- Fine-tuning posterior: al estar en safetensors y licencia Llama 3.2, se puede continuar el entrenamiento o adaptar a otros benchmarks tipo TextWorld.
- Docencia y reproducción de pipelines: la nomenclatura del nombre documenta cada etapa, lo que facilita replicar el flujo completo.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split seen) | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, pesos en update 3500/5308 | 85,2 de éxito |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits: alrededor de 2,5 GB (aunque el repo no incluye versiones cuantizadas).
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB o superiores en bf16; en GPUs de 8 GB requiere cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama (tras conversión), transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Llama-3.2-3B MemoSim, paso 3500) | 3,6B | 4.096 (entrenamiento) | 85,2 | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K | no disponible | llama3.2 | Hugging Face |
| Otros checkpoints `alfworld_Llama-3.2-3B_*` del mismo autor | 3,6B | 4.096 | no disponible | llama3.2 | Hugging Face |

No se dispone de resultados de benchmarks de los modelos comparables en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 3.500 de 5.308; no es el modelo final del schedule y su rendimiento puede no ser el óptimo.
- Especialización estrecha: entrenado exclusivamente en ALFWorld (TextWorld); su rendimiento fuera de ese dominio no está documentado y probablemente degrade las capacidades generales del modelo base.
- Contexto limitado en entrenamiento a 4.096 tokens, pese a que el modelo base soporta 128K; el ajuste puede haber reducido la eficacia en contextos largos.
- Riesgo de alucinación en acciones y observaciones del entorno, especialmente fuera de la distribución de entrenamiento.
- Sesgos: no documentados; hereda los del modelo base Llama 3.2 y los del dataset de experto y de las reflexiones generadas por Qwen3.8-27B-FP8.
- Licencia Llama 3.2: permite uso comercial con las restricciones de la licencia comunitaria de Meta (política de uso aceptable, atribución "Built with Llama", umbral de 700 millones de usuarios mensuales).
- Dataset de reflexión generado por un modelo de terceros (Qwen3.8-27B-FP8): posible propagación de sesgos y errores de ese modelo.
- Sin datos de idiomas ni de cuantizaciones publicadas; el repo solo contiene safetensors en bf16.
- Uso en producción no recomendado sin evaluación adicional en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.3500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experto: https://huggingface.co/datasets/osunlp/early-experience
- LlamaFactory (framework de SFT): https://github.com/hiyouga/LLaMA-Factory
- ALFWorld (benchmark): https://github.com/alfworld/alfworld
- verl-agent (evaluación): https://github.com/volcengine/verl
