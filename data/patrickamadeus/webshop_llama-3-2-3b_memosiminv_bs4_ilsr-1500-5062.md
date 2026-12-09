# patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.1500.5062

## Resumen

`webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.1500.5062` es un ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus`. No se trata de un modelo de propósito general, sino de un checkpoint intermedio de un experimento de investigación centrado en el benchmark WebShop (compra online simulada), dentro de un proyecto más amplio alojado en el repositorio `imagined-experience` del mismo autor. El nombre codifica de forma explícita el benchmark, el modelo base, la rama experimental (`MemoSimInv`), el tamaño de batch (4), las etapas de entrenamiento y el punto exacto del schedule en el que se capturaron los pesos (paso 1.500 de 5.062).

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 3B, con 3.212.749.824 parámetros reales según los tensores en safetensors, y una longitud de contexto heredada del modelo base (128.000 tokens en Llama 3.2, aunque el entrenamiento se realizó con `max length` de 4.096 tokens). Su relevancia es acotada: sirve como artefacto reproducible para estudiar cómo el ajuste fino con datos expertos y de reflexión sintética afecta al rendimiento en tareas de agente con interacción multi-turno, no como un modelo listo para producción general.

El checkpoint se publica únicamente con los pesos: el estado del optimizador permanece en la máquina de entrenamiento y el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git. Esto lo convierte en un snapshot reproducible pero no reanudable directamente desde Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del base); entrenado con max length 4.096 |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del base, no verificados) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atención por grupos (GQA), RoPE y las innovaciones estándar de la familia Llama 3.2. Sobre esa base se aplicó un ajuste fino supervisado (SFT) completo con LlamaFactory, learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, AdamW 8-bit paginado, `max length` de 4.096 tokens y semilla 0.

El dataset de la etapa 1 (`ILSR`) combina 15.678 filas expertas publicadas en `osunlp/early-experience` (`webshop/expert_sft.jsonl`) con 4.568 filas de reflexión generadas por `Qwen3.8-27B-FP8` a partir de resultados de `MemoSim r2`, usando `Qwen3.8-27B` como modelo del mundo. Las alternativas inválidas se representan como la página sin cambios (`MEMOSIM_INVALID=unchanged`, decisión D-125) y el conjunto se filtró con el modelo base (decisiones D-108 y D-122). En total, 20.246 filas mezcladas y barajadas. El checkpoint publicado corresponde al paso 1.500 de un schedule de 5.062 pasos, es decir, 0,30 épocas sobre ese conjunto, con batch efectivo de 4 filas por actualización del optimizador.

No se documentan innovaciones arquitectónicas propias: se trata de un fine-tune estándar sobre la arquitectura Llama 3.2. La contribución metodológica del experimento reside en la construcción del dataset (mezcla de datos expertos y reflexiones sintéticas filtradas) y en la reproducibilidad del pipeline, no en cambios al modelo.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados de Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en entornos de compra online simulada (WebShop), con observaciones de página y selección de acciones.
- Interacción multi-turno con hasta 15 pasos por episodio en la evaluación reportada.
- Aprendizaje de políticas a partir de datos expertos y de reflexión sintética, orientado a la toma de decisiones secuencial.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada (el base lo soporta, pero no se verifica en este checkpoint).
- Capacidades multilingües: no verificadas; el entrenamiento se realizó sobre datos de WebShop en inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en aprendizaje por imitación para agentes: el checkpoint sirve como punto de comparación reproducible (paso 1.500 de 5.062) para estudiar el efecto de la mezcla de datos expertos y de reflexión en el rendimiento de WebShop.
- Reproducción de experimentos de la rama `repro/srreal`: cargar los pesos y reanudar el entrenamiento con la configuración de `resume/` para validar los resultados reportados (success 9.0, score 48.3).
- Evaluación de políticas de agente en entornos de compra: usar el modelo como política base en WebShop con 256 episodios, temperatura 0.4 y 15 pasos, replicando el protocolo de validación de verl-agent.
- Estudio de la calidad de datos sintéticos: comparar el rendimiento de este checkpoint (con reflexiones filtradas) frente a un fine-tune solo con datos expertos, para medir el impacto de las 4.568 filas de reflexión.
- Base para ajustes posteriores en tareas de agente: al ser un fine-tune completo sobre Llama 3.2 3B, puede servir como inicialización para experimentos con otros benchmarks de `early-experience`.
- Docencia y divulgación: ejemplo didáctico de pipeline SFT reproducible con LlamaFactory, incluyendo convención de nombres, hashes de dataset y decisiones de diseño documentadas.

## Benchmarks y rendimiento

Resultados reportados por el autor en WebShop (256 episodios, protocolo de validación de verl-agent, semillas 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0.4), con los pesos en la actualización 1.500 de 5.062:

| Metrica | Valor |
|---|---|
| Success rate | 9,0 |
| Score | 48,3 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con otros checkpoints de la misma serie.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos (3.212.749.824 parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 8 y 12 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,2 GB de pesos; en 4 bits, alrededor de 1,6 GB (requiere conversión a GGUF/AWQ/GPTQ, no incluida en el repo).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o evaluación a gran escala; RTX 4090 (24 GB), RTX 3090 (24 GB) o RTX 4080 (16 GB) para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en bf16 con contexto limitado; en 4 bits, en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), transformers con `AutoModelForCausalLM`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimInv (este) | 3,21 B | 128k (entrenado a 4k) | Success 9,0 / Score 48,3 (paso 1.500/5.062) | llama3.2 | Hugging Face, 26 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,21 B | 128k | no disponible | llama3.2 | Hugging Face, ampliamente usado |
| Otros checkpoints de la serie `webshop_*` del mismo autor | 3,21 B | 128k | no disponible en esta ficha | llama3.2 | Hugging Face |

No se dispone de datos de rendimiento en WebShop del modelo base ni de otros checkpoints comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.500 de 5.062 (0,30 épocas), por lo que no representan el modelo final del experimento; el rendimiento puede mejorar o degradarse en pasos posteriores.
- Especialización estrecha: el ajuste fino está orientado exclusivamente a WebShop; el rendimiento en tareas generales de texto, código o matemáticas no se ha evaluado y probablemente se haya degradado respecto al base.
- Sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin el estado guardado en la máquina original; solo se incluye configuración, hashes y commit en `resume/`.
- Idiomas no verificados: no hay información sobre capacidades multilingües; los datos de entrenamiento son de WebShop en inglés.
- Riesgo de alucinación: inherente a los modelos de 3B; no se han publicado evaluaciones de fidelidad factual.
- Sesgos: no documentados por el autor; se heredan los del modelo base y los del dataset `early-experience`.
- Licencia Llama 3.2: impone restricciones de uso comercial (límite de 700 millones de usuarios mensuales para licencia automática, obligación de atribución "Built with Llama", restricciones de uso aceptable); revisar los términos antes de cualquier despliegue en producción.
- Datos sintéticos: 4.568 filas de reflexión fueron generadas por `Qwen3.8-27B-FP8` y filtradas con el modelo base; la calidad y posibles sesgos de ese proceso no están auditados de forma independiente.
- Sin pipeline declarado ni demo: la model card no incluye `pipeline_tag`, ejemplos de uso ni espacios de demostración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.1500.5062
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
