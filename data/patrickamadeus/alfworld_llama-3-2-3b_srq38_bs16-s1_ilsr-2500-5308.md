# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.2500.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.2500.5308` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` realizado por el usuario patrickamadeus sobre el benchmark ALFWorld, un entorno de tareas domésticas basado en TextWorld. El objetivo es especializar el modelo en la resolución de tareas de manipulación de objetos mediante instrucciones en lenguaje natural dentro de entornos textuales, un dominio clásico de evaluación de agentes.

El checkpoint publicado corresponde al paso 2.500 de un plan de 5.308 pasos, es decir, aproximadamente 0,94 épocas sobre un conjunto de 42.457 filas que combina 21.335 filas expertas liberadas del dataset `osunlp/early-experience` con 21.122 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de alternativas del modelo base y sus resultados reales. Se trata, por tanto, de un artefacto de investigación con un propósito muy específico: el entrenamiento de agentes mediante aprendizaje por imitación y reflexión (ILSR).

Con 3.606.752.256 parámetros y un tamaño de repositorio de 7,2 GB, el modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B y su ventana de contexto de 128.000 tokens, aunque el entrenamiento se realizó con una longitud máxima de 4.096 tokens. Su relevancia es acotada: no es un modelo de propósito general, sino un snapshot intermedio de un experimento reproducible sobre razonamiento de agentes en ALFWorld, con un rendimiento declarado de 78,9 de éxito en 128 episodios del split seen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; 4.096 tokens durante el entrenamiento |
| Tipos de cuantizacion | no disponible (solo safetensors en bf16 en el repo) |
| Idiomas soportados | no disponible (heredados del modelo base, principalmente ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un full fine-tune de Llama 3.2 3B Instruct, un transformer decoder-only con atención por grupos (GQA) y RoPE, sin modificaciones arquitectónicas respecto al modelo base. El entrenamiento se realizó con LlamaFactory en modo SFT, learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 1. El batch efectivo fue de 16 filas por paso, donde cada paso equivale a una actualización del optimizador.

El dataset de la etapa 1 (ILSR) mezcla y baraja 21.335 filas expertas liberadas del dataset `osunlp/early-experience` (archivo `alfworld/expert_sft.jsonl`) con 21.122 filas de reflexión escritas por Qwen3.8-27B-FP8 a partir de las alternativas generadas por el propio modelo base y sus resultados reales, filtradas con el modelo base según las decisiones D-108 y D-122 del proyecto. El checkpoint publicado corresponde al paso 2.500 de 5.308, es decir, un 47 % del plan de entrenamiento y 0,94 épocas sobre las 42.457 filas. No se aplicaron etapas de RLHF ni DPO en este snapshot.

## Capacidades

- Generación de texto y razonamiento en el dominio de tareas domésticas de ALFWorld (TextWorld).
- Planificación de acciones multi-paso en entornos textuales: navegación, localización, recogida y colocación de objetos.
- Aprendizaje por imitación de trayectorias expertas combinado con reflexión sobre alternativas fallidas.
- Herencia de las capacidades conversacionales e instructivas de Llama 3.2 3B Instruct, aunque el ajuste fino puede haberlas degradado parcialmente.
- Soporte de tool calling y function calling: no documentado específicamente para este checkpoint.
- Capacidades multilingües: no documentadas; el modelo base está orientado principalmente al inglés.
- Modo thinking o razonamiento extendido: no disponible en este modelo.

## Casos de uso

- Investigación en agentes textuales: reproducir o extender los experimentos de ILSR sobre ALFWorld usando este checkpoint como punto de partida o referencia intermedia.
- Evaluación de métodos de reflexión: comparar el rendimiento del paso 2.500 frente al modelo base y frente al checkpoint final de 5.308 pasos para medir el efecto de las filas de reflexión.
- Generación de trayectorias sintéticas: usar el modelo para producir rollouts en ALFWorld que alimenten pipelines de entrenamiento por imitación.
- Estudio de olvido catastrófico: analizar cuánto se degradan las capacidades instructivas originales de Llama 3.2 3B tras el ajuste fino en un dominio estrecho.
- Baseline para comparativas de agentes: servir como referencia de un modelo de 3B parámetros entrenado con SFT en ALFWorld frente a modelos más grandes o con RL.
- Reproducibilidad de experimentos: el repositorio incluye la configuración exacta, hashes del dataset y commit de git en `resume/`, lo que permite replicar el entrenamiento y auditar el snapshot.
- Despliegue en entornos con recursos limitados: al tener 3,6B parámetros, puede ejecutarse en una única GPU consumer para pruebas de agente en local.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ALFWorld (seen split) | 78,9 de éxito | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, checkpoint paso 2.500 de 5.308 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato reportado es el de ALFWorld, sin comparación directa con el modelo base ni con el checkpoint final en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (aunque el repo solo publica safetensors en bf16, sería necesario convertir a GGUF).
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) sin cuantización; en GPUs de 8-12 GB sería necesario cuantizar.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF; transformers con `AutoModelForCausalLM` para uso directo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38 (este) | 3,6B | 128k (4k en entrenamiento) | 78,9 (seen, 128 episodios) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | no disponible | llama3.2 | Hugging Face |
| Modelos de agente ALFWorld de referencia (p. ej. los del paper original de ALFWorld) | variable | variable | no disponible en esta ficha | variable | variable |

No se dispone de datos comparativos publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas. La comparación más directa sería contra el modelo base sin ajustar y contra el checkpoint final del mismo plan de entrenamiento, pero ninguno de los dos resultados se reporta en la model card.

## Limitaciones y advertencias

- Es un snapshot intermedio (paso 2.500 de 5.308), no el modelo final del plan de entrenamiento; su rendimiento puede mejorar o degradarse en pasos posteriores.
- El ajuste fino está especializado en ALFWorld y puede haber degradado las capacidades generales de instrucción, conversación y código del modelo base.
- El rendimiento reportado (78,9) se ha medido con una configuración concreta (128 episodios, temperatura 0,4, 50 pasos); no es directamente comparable con otras evaluaciones de ALFWorld.
- No se documentan sesgos específicos, pero el modelo hereda los sesgos de Llama 3.2 3B y los del dataset de entrenamiento.
- Riesgo de alucinación en tareas fuera del dominio ALFWorld; el modelo puede generar acciones inválidas o inventar objetos no presentes en el entorno.
- Licencia llama3.2: permite uso comercial con las restricciones de la Llama 3.2 Community License, incluida la obligación de atribución y las limitaciones para empresas con más de 700 millones de usuarios mensuales.
- El repositorio no incluye el estado del optimizador; solo los pesos, la configuración y los hashes del dataset, lo que limita la reanudación exacta del entrenamiento.
- No se han publicado datos sobre cuantizaciones ni sobre el comportamiento del modelo en otros idiomas distintos del inglés.
- Uso previsto principalmente de investigación; no se recomienda como modelo de producción para atención al cliente ni generación de código.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.2500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de experiencias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
