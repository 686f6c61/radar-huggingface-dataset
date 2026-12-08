# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.5000.5308

## Resumen

Este repositorio contiene un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` orientado a tareas de agentes en entornos de texto, concretamente el benchmark ALFWorld (tareas domésticas de TextWorld). Lo publica el usuario `patrickamadeus` y no se trata de un modelo de propósito general, sino de un checkpoint experimental dentro de una línea de investigación sobre entrenamiento de agentes con simulación de memoria (MemoSim) y aprendizaje por imitación más reflexión (ILSR). El interés es, por tanto, académico: mide cuánto puede mejorar un modelo pequeño de 3B en razonamiento multi-paso y planificación cuando se le entrena con datos de experiencia experta combinados con reflexiones generadas por un modelo mayor.

La nomenclatura del nombre codifica el experimento: benchmark `alfworld`, modelo `Llama-3.2-3B`, variante `MemoSim`, batch efectivo 16 y una etapa de entrenamiento `ILSR` que va del paso 5.000 de un total de 5.308. El checkpoint publicado es, por tanto, una instantánea tomada en el paso 5.000, no el modelo al final del schedule. El ajuste se hizo sobre 42.461 filas (21.335 de experiencia experta más 21.126 de reflexiones sintéticas), lo que equivale a 1,88 épocas.

Es relevante ahora porque ilustra una tendencia: usar modelos pequeños (3B) con datos de alta calidad y reflexión generada por modelos mayores para obtener agentes competentes en entornos concretos, con un coste de inferencia muy bajo. El resultado reportado es un 82,0 % de éxito en 128 episodios del split *seen* de ALFWorld.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, full fine-tune de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 (3,61 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantización estándar de Llama 3.2, pero no se documenta) |
| Idiomas soportados | no disponible (heredados de Llama-3.2-3B-Instruct, sin evaluación específica) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.2, con 3,61 mil millones de parámetros, inicializado desde `meta-llama/Llama-3.2-3B-Instruct` y sometido a un ajuste fino completo (no LoRA) mediante LlamaFactory SFT. La configuración de entrenamiento incluye learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, AdamW 8-bit con paginación, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 16 filas por paso de optimización.

Los datos de la etapa ILSR combinan dos fuentes mezcladas y barajadas: 21.335 filas de experiencia experta del dataset `osunlp/early-experience` (`alfworld/expert_sft.jsonl`) y 21.126 filas de reflexión generadas por `Qwen3.8-27B-FP8` a partir de las alternativas del propio modelo base y de sus resultados simulados con MemoSim (variante r2), filtradas con el modelo base. En total, 42.461 filas, lo que supone 1,88 épocas sobre el paso 5.000 de un schedule de 5.308 pasos. La innovación metodológica está en el pipeline de datos (reflexión sintética filtrada y simulación de resultados) más que en la arquitectura, que es la estándar de Llama 3.2.

## Capacidades

- Generación de texto y razonamiento multi-paso en entornos de texto estructurados (formato ALFWorld: observaciones, acciones y comandos).
- Planificación de secuencias de acciones para tareas domésticas simuladas (localizar objetos, manipularlos, desplazarse entre habitaciones).
- Aprendizaje por imitación de trayectorias expertas y de reflexiones sobre alternativas de acción.
- Seguimiento de instrucciones heredado del modelo base Instruct.
- Soporte de tool calling / function calling: no documentado específicamente para este checkpoint.
- Soporte de agentes: sí, es su propósito principal, aunque limitado al entorno ALFWorld y a la interfaz de acciones de TextWorld.
- Capacidades multilingües: no evaluadas; se heredan las del modelo base, con sesgo hacia el inglés.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Investigación en agentes de texto: usar el checkpoint como referencia para reproducir o comparar experimentos de ILSR y MemoSim en ALFWorld, dado que el nombre codifica todos los hiperparámetros del entrenamiento.
- Evaluación de métodos de reflexión sintética: analizar si las 21.126 filas de reflexión generadas por un modelo de 27B aportan mejora frente a entrenar solo con datos expertos, comparando contra el modelo base.
- Baseline de bajo coste para entornos tipo TextWorld: con 3,61 B de parámetros, sirve como punto de partida barato para tareas de planificación doméstica simulada antes de escalar a modelos mayores.
- Estudio de currículos de entrenamiento: el formato `LABEL.step.steps` permite comparar checkpoints intermedios (por ejemplo, el paso 5.000 frente al 5.308 final) y analizar la dinámica de aprendizaje.
- Generación de datos sintéticos de trayectorias: el modelo puede producir secuencias de acciones plausibles en ALFWorld que luego se filtren y se usen para entrenar otros agentes.
- Docencia y experimentación con LlamaFactory: el repositorio documenta la receta completa (learning rate, schedule, precisión, optimizador), lo que lo hace útil como ejemplo reproducible de full fine-tune de un modelo de 3B en una única GPU de gama alta.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld, split *seen* | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, pesos del update 5000/5308 | 82,0 % de éxito |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de propósito general para este checkpoint. Tampoco se aporta comparación con el modelo base ni con otros checkpoints de la misma línea.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 8-10 GB para contextos moderados.
- Cuantización a 8 bits: alrededor de 4 GB de pesos; a 4 bits, alrededor de 2 GB, aunque no se documentan versiones GGUF publicadas.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para bf16 sin cuantizar; RTX 3090/4080 y GPUs de 12-16 GB para cuantización 8/4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con holgura en bf16, y en GPUs de 12 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp/Ollama (requiere conversión a GGUF, no publicada), Transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles; al ser un modelo de 3,61 B, el throughput esperado es alto en una sola GPU, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | ALFWorld (seen) |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.5000.5308 | 3,61 B | 4.096 | Agente ALFWorld (ILSR + MemoSim) | llama3.2 | 82,0 % (128 episodios) |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,21 B | 128 K | Propósito general | llama3.2 | no disponible |
| Modelos de agente de 7B-8B en ALFWorld (p. ej. variantes de Llama-3-8B o Qwen2.5-7B ajustadas) | 7-8 B | variable | Agente ALFWorld | variable | no disponible en esta información |

La comparación cuantitativa con alternativas no puede completarse porque la información disponible solo incluye el resultado de este checkpoint; no se aportan cifras del modelo base ni de otros agentes en el mismo protocolo de evaluación.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 5.000 de 5.308), no el modelo final del schedule; su rendimiento puede diferir del de la versión completada.
- El entrenamiento y la evaluación se limitan a ALFWorld (split *seen*); no hay evidencia de generalización a entornos no vistos ni a otras tareas de agente.
- El resultado de 82,0 % se obtiene con solo 128 episodios y una configuración concreta (temperatura 0,4, 50 pasos); la varianza estadística es alta y no se reporta intervalo de confianza.
- Riesgo de alucinación y de acciones inválidas fuera del vocabulario de acciones de TextWorld; el modelo está especializado en una interfaz muy concreta.
- Idiomas: no evaluados; se espera un rendimiento inferior en castellano y un sesgo hacia el inglés heredado del modelo base.
- Licencia Llama 3.2: permite uso comercial con condiciones (atribución "Built with Llama", política de uso aceptable y umbral de 700 millones de usuarios mensuales para licencia adicional); conviene revisar los términos antes de producción.
- Sin datos de sesgos, robustez ni evaluación de seguridad específicos para este checkpoint.
- El pipeline de datos incluye reflexiones sintéticas generadas por un modelo de 27B y filtradas por el propio modelo base, lo que puede introducir sesgos del filtro y ruido en las etiquetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.5000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencia experta: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- ALFWorld (benchmark): https://alfworld.github.io/
- No se han encontrado en la información disponible papers, blogs, repos de código ni demos adicionales asociados a este checkpoint.
