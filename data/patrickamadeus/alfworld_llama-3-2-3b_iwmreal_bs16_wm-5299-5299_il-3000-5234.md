# patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.3000.5234

## Resumen

`patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.3000.5234` es un fine-tune completo de `meta-llama/Llama-3.2-3B-Instruct` orientado a tareas de agente en el entorno ALFWorld (TextWorld, tareas del hogar). Lo publica el usuario patrickamadeus como artefacto de investigación del proyecto `imagined-experience`, y su nombre codifica el benchmark, el modelo base, el brazo experimental (IWMreal), el tamaño de batch efectivo (16) y las dos etapas de entrenamiento con sus pasos.

El entrenamiento consta de dos fases secuenciales: primero un "world model" que aprende a predecir la siguiente observación a partir de (estado, acción) sobre 84.780 filas (transiciones expertas más alternativas generadas por el propio Llama-3.2-3B-Instruct con sus resultados reales), y después una fase de imitación de experto sobre 21.335 filas de `osunlp/early-experience` (ALFWorld expert_sft). El checkpoint publicado corresponde al paso 3.000 de una agenda de 5.234 pasos en la segunda etapa, es decir, un snapshot intermedio.

Su relevancia es metodológica más que de producto: documenta cómo un modelo de 3.600 millones de parámetros puede alcanzar un 81,2 % de éxito en 128 episodios del split visto de ALFWorld mediante fine-tuning completo con datos de mundo sintéticos y transiciones expertas, y publica la configuración exacta de reanudación (`resume/`) para reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), fine-tune completo de `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponibles en la model card (heredados del modelo base Llama 3.2 Instruct) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (tamaño de repo 7,2 GB) |

## Arquitectura y entrenamiento

Arquitectura Llama 3.2 de 3B parámetros, decoder-only con atención estándar; no hay innovaciones arquitectónicas propias, sino un fine-tuning completo (LlamaFactory SFT) del instruct base. Hiperparámetros declarados: learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, bf16, paged AdamW 8-bit, longitud máxima 4.096 tokens y semilla 0.

El pipeline tiene dos etapas con inicialización secuencial. La etapa 1 (`WM.5299.5299`) entrena un world model sobre 84.780 filas de la forma (estado, acción) → siguiente observación real, compuestas por transiciones expertas y por alternativas propuestas por Llama-3.2-3B-Instruct con su resultado real; 5.299 pasos de batch efectivo 16 equivalen a 1,00 época. La etapa 2 (`IL.3000.5234`) parte de esos pesos y hace imitación de experto sobre 21.335 filas de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`); el checkpoint publicado es el paso 3.000 de 5.234 (2,25 épocas sobre el dataset), por lo que la agenda no está completada.

## Capacidades

- Generación de texto y razonamiento en el dominio de tareas del hogar de ALFWorld (TextWorld): interpretar observaciones textuales y emitir acciones válidas del entorno.
- Modelado de transiciones: la etapa de world model le permite predecir la siguiente observación dado un estado y una acción.
- Planificación de agente de un solo turno por paso con hasta 50 pasos por episodio en la evaluación declarada.
- Soporte de tool calling / function calling: no documentado específicamente para este fine-tune (heredado del base Instruct, sin verificación en la model card).
- Capacidades multilingües: no documentadas; el entrenamiento se realiza sobre datos en inglés de ALFWorld.
- Capacidades especiales: no se declaran modo thinking, visión ni audio.

## Casos de uso

- Evaluación de agentes en entornos textuales: usar el checkpoint como política para resolver episodios de ALFWorld (tareas de cocina, limpieza, orden) con hasta 50 pasos y temperatura 0,4, tal como se reporta en la evaluación de 128 episodios del split visto.
- Investigación en world models para RL: emplear la etapa 1 como predictor de siguiente observación para generar rollouts sintéticos y comparar su fidelidad frente a transiciones reales del simulador.
- Aprendizaje por imitación con datos expertos: reproducir el pipeline de dos etapas (world model + IL) sobre `osunlp/early-experience` usando `resume/` para validar metodologías de entrenamiento de agentes con modelos de 3B.
- Baseline de bajo coste para benchmark de agentes: servir el modelo en una única GPU consumer para obtener una referencia de éxito (~81 %) en ALFWorld antes de escalar a modelos mayores.
- Estudio de decodificación y temperatura en agentes: el checkpoint permite barrer temperatura y número de pasos para analizar la relación entre exploración y tasa de éxito en tareas multi-paso.
- Reproducibilidad de experimentos: al incluir configuración exacta, hashes de dataset y commit de git en `resume/`, sirve como artefacto de auditoría para replicar resultados de un brazo experimental concreto (IWMreal, batch 16).

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ALFWorld (split visto) | Tasa de éxito | 81,2 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos en el paso 3.000 de 5.234 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 7,2 GB solo de pesos, más overhead de activaciones y KV cache; entorno de 10-12 GB para inferencia con contexto de 4.096 tokens.
- En cuantización de 8 bits: en torno a 4 GB de pesos; en 4 bits, en torno a 2,2 GB (estimaciones a partir del número de parámetros, no documentadas por el autor).
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluación por lotes; RTX 4090 o RTX 3090 para inferencia en bf16.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más en bf16 y en tarjetas de 8 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp/Ollama (requiere conversión a GGUF, no publicada), transformers con safetensors.
- Latencia y throughput: no disponibles; no se reportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_IWMreal) | 3,6B | 4.096 | 81,2 % de éxito (128 episodios, split visto) | llama3.2 | Hugging Face, 29 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K (en el base) | No disponible en la información | llama3.2 | Hugging Face |
| Otros fine-tunes de ALFWorld sobre modelos 3B | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de datos comparativos de otros fine-tunes de ALFWorld en la información proporcionada; la comparación con el base Instruct no incluye cifra de éxito porque no se reporta.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 3.000 de una agenda de 5.234 en la segunda etapa; no es el modelo final del schedule y su rendimiento puede no ser el máximo alcanzable.
- Dominio muy restringido: entrenado exclusivamente con datos de ALFWorld en inglés; el comportamiento fuera de ese entorno (TextWorld tareas del hogar) no está caracterizado y probablemente degrade.
- Riesgo de alucinación de observaciones: la etapa de world model introduce predicciones de siguiente observación; en uso como agente real debe verificarse contra el simulador para evitar deriva.
- Idiomas: no se documenta soporte multilingüe; el base Llama 3.2 Instruct sí es multilingüe, pero el fine-tuning puede haber erosionado esa capacidad.
- Licencia llama3.2: uso comercial sujeto a los términos de la Llama 3.2 Community License; es necesario revisar las restricciones de atribución y de usuarios mensuales antes de producción.
- Sin cuantizaciones publicadas ni pipeline declarado: el despliegue requiere conversión manual a GGUF u otros formatos si se quiere usar en llama.cpp u Ollama.
- Sesgos: no se reportan análisis de sesgo; al derivar de Llama 3.2 hereda los sesgos del base y los del dataset de ALFWorld.
- Reproducibilidad: el estado del optimizador no se publica (queda en la máquina de entrenamiento), por lo que reanudar exactamente el entrenamiento no es posible solo con este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.3000.5234
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset experto: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
