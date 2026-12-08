# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-ciai_ILSRallturns.1000.1160

## Resumen

El modelo `scienceworld_Llama-3.2-3B_SR_bs32-ciai_ILSRallturns.1000.1160` es un ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, desarrollado por el usuario patrickamadeus. Está especializado en el entorno ScienceWorld, un benchmark de razonamiento científico interactivo basado en texto donde un agente debe completar tareas experimentales mediante acciones secuenciales. El modelo forma parte de una línea de experimentos sobre "Early Experience" y self-reflection aplicados a agentes.

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso de aproximadamente 3.600 millones de parámetros, con una longitud de contexto nativa de 128.000 tokens (aunque el entrenamiento se realizó con longitud máxima de 4.096 tokens). El ajuste se realizó mediante SFT con LlamaFactory sobre 37.103 filas que combinan 2.038 trayectorias expertas completas del benchmark ScienceWorld y 35.065 filas de reflexión liberadas.

Su relevancia radica en que demuestra un flujo de trabajo reproducible para entrenar agentes especializados en entornos interactivos con presupuesto limitado (un solo paso de entrenamiento de 1.160 updates), alcanzando un 70,0% de éxito en las 200 partidas de test de AgentGym. Es un modelo de nicho, orientado a investigación en agentes y razonamiento multi-turno, no a uso general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens nativos; entrenado con 4.096 tokens |
| Tipos de cuantización | no disponible en la información proporcionada (pesos en safetensors, cuantificable a GGUF/AWQ mediante herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso con atención por grupos (GQA) y RoPE, sin mezcla de expertos. El entrenamiento se realizó con LlamaFactory mediante SFT, learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

Los datos de entrenamiento consisten en 37.103 filas: 2.038 trayectorias expertas liberadas del benchmark ScienceWorld (fichero `expert_sft.jsonl` de `osunlp/early-experience`), con cada turno del asistente como objetivo, más 35.065 filas de reflexión liberadas (`reflection_sft.jsonl`). El checkpoint publicado corresponde al paso 1.000 de un schedule de 1.160 pasos, es decir, 0,86 épocas. La etiqueta `SR` indica self-reflection con "Early Experience": filas expertas más filas de reflexión. El batch efectivo es de 32 filas por update.

## Capacidades

- Generación de texto y razonamiento secuencial en entornos interactivos basados en texto.
- Ejecución de tareas científicas experimentales en ScienceWorld: manipulación de sustancias, medición de propiedades, uso de instrumentos.
- Razonamiento multi-turno con memoria de acciones previas dentro de una partida (hasta 30 rondas en la evaluación).
- Self-reflection: el modelo ha sido entrenado con filas de reflexión que le permiten revisar y corregir su plan de acción.
- Capacidades heredadas del modelo base Llama 3.2 3B Instruct: generación de texto general, respuesta a instrucciones y razonamiento básico.
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el modelo es solo texto.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en agentes de razonamiento científico: el modelo sirve como baseline reproducible para estudiar cómo el self-reflection y las trayectorias expertas afectan al éxito en entornos interactivos como ScienceWorld.
- Evaluación de técnicas de SFT para agentes: permite comparar el efecto de distintas composiciones de dataset (expertas vs. reflexión) sobre la tasa de éxito en 200 partidas de test.
- Generación de trayectorias sintéticas para aumento de datos: el modelo puede producir secuencias de acciones plausibles que sirvan como datos adicionales para entrenar otros agentes.
- Simulación de experimentos educativos: dado su entrenamiento en ScienceWorld, puede usarse en prototipos de tutores que guíen al usuario paso a paso en tareas de laboratorio virtual.
- Estudio de planificación a corto horizonte: con contexto de 4.096 tokens y hasta 30 rondas, es adecuado para analizar la degradación del razonamiento en tareas de múltiples pasos.
- Reproducción de experimentos de "Early Experience": el checkpoint intermedio (paso 1.000 de 1.160) permite estudiar el efecto del momento de parada en el rendimiento final.
- Base para ajustes posteriores: al ser un full fine-tune de Llama 3.2 3B, puede servir como punto de partida para especializaciones adicionales en otros entornos de agente.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| ScienceWorld (AgentGym, 200 partidas de test y 139 no vistas) | 30 rondas, temperatura 0.4, pesos en update 1000 de 1160 | 70,0 de éxito |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache (estimación práctica de 10-12 GB para contexto de 4.096 tokens).
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits: alrededor de 2,5 GB (estimaciones, no confirmadas en la model card).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y RTX 4070 Ti (12 GB) en bf16 con contexto moderado; en cuantización 4 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), Transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR (este modelo) | 3,6 B | 128.000 nativos / 4.096 entrenado | Agente ScienceWorld | llama3.2 | Hugging Face, 43 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | Instrucciones generales | llama3.2 | Hugging Face, ampliamente usado |
| Modelos de agente ScienceWorld de AgentGym | no disponible | no disponible | Agente ScienceWorld | no disponible | Referencia en el paper de AgentGym |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo de nicho: entrenado exclusivamente para ScienceWorld; su rendimiento fuera de ese entorno no está validado y probablemente sea inferior al del modelo base.
- Checkpoint intermedio: los pesos corresponden al paso 1.000 de 1.160 (0,86 épocas), por lo que no es el modelo final del schedule; el rendimiento puede diferir del de un entrenamiento completo.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar acciones o razonamientos plausibles pero incorrectos, especialmente fuera de la distribución de ScienceWorld.
- Contexto de entrenamiento limitado a 4.096 tokens, aunque el modelo base soporte 128.000; el comportamiento en contextos más largos no está validado.
- Idiomas soportados no documentados; el entrenamiento se realizó presumiblemente en inglés (ScienceWorld es un benchmark en inglés).
- Licencia llama3.2: impone restricciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; revisar los términos antes de cualquier despliegue en producción.
- Sin datos de sesgos, evaluación de seguridad ni pruebas de robustez publicadas.
- El nombre del repositorio incluye un timestamp de 2026, lo que puede indicar metadatos inconsistentes; verificar la integridad de los pesos antes de usarlos.
- Solo 43 descargas y 0 likes: comunidad mínima, sin validación independiente del rendimiento reportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-ciai_ILSRallturns.1000.1160
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Benchmark ScienceWorld (referencia): https://github.com/allenai/scienceworld
- AgentGym (referencia de evaluación): no disponible en la información proporcionada
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
