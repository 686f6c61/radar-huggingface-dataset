# patrickamadeus/tauretail_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.500.966

## Resumen

tauretail_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.500.966 es un ajuste fino completo (full fine-tune) de meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus en el contexto del repositorio github.com/patrickamadeus/imagined-experience. El modelo está especializado en tareas de agente conversacional para el dominio retail, concretamente en el benchmark tau-bench retail, donde el agente debe resolver tareas de atención al cliente multi-turno (devoluciones, cambios, consultas de pedidos) interactuando con un cliente simulado.

El nombre del checkpoint codifica el protocolo experimental: brazo "MemoSim", batch efectivo de 16 filas por paso, y un estado intermedio (paso 500 de 966) de la primera etapa de entrenamiento, etiquetada ILSR (filas de experto y de reflexión mezcladas). Los pesos publicados son únicamente los del modelo; el estado del optimizador permanece en la máquina de entrenamiento, y el directorio `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git.

Se trata de un artefacto de investigación reproducible más que de un modelo listo para producción: 3.606.752.256 parámetros reales en safetensors, licencia llama3.2 heredada del modelo base, y un resultado declarado de 25,2 de éxito en las 115 tareas de test de tau-bench retail (pass^1, 4 ensayos, 30 pasos de agente, temperatura 0). Su relevancia radica en documentar una receta concreta de SFT para agentes de retail con reflexión simulada sobre un modelo pequeño de 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, fine-tune completo del Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); la ventana nativa del base Llama-3.2-3B es 131.072 tokens, no verificada tras el fine-tune |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en safetensors bf16) |
| Idiomas soportados | no disponible de forma explícita; hereda el perfil multilingüe de Llama-3.2-3B-Instruct |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Etapa / checkpoint | ILSR, paso 500 de 966 (1,04 épocas sobre 7.716 filas) |
| Batch efectivo | 16 filas por paso |
| Tamaño del repo | 7,2 GB |
| Descargas / likes | 23 / 0 |

## Arquitectura y entrenamiento

La arquitectura es la del Llama-3.2-3B-Instruct sin modificaciones estructurales: transformer decoder-only denso con atención por grupos (GQA) y RoPE, sometido a un fine-tune completo (no LoRA) mediante LlamaFactory SFT. La configuración de entrenamiento es: learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 1. Un paso equivale a una actualización del optimizador sobre 16 filas.

El dataset de la etapa 1 (ILSR) combina dos fuentes mezcladas y barajadas: 4.838 trayectorias de retail de APIGen-MT-5k (semilla 0), limpiadas y reproducidas en tau-bench, con una fila por respuesta del agente (decisión D-140 del proyecto); y 2.878 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del modelo base y sus resultados simulados con MemoSim (r2), filtradas con el propio modelo base. En total, 7.716 filas, lo que corresponde a 1,04 épocas en 966 pasos. El checkpoint publicado es un snapshot en el paso 500, es decir, a mitad del schedule de esa etapa; no es el modelo final del entrenamiento.

La innovación metodológica no está en la arquitectura sino en el pipeline de datos: generación de filas de reflexión con un modelo mayor (Qwen3.8-27B-FP8) sobre resultados simulados por el propio agente (MemoSim), y filtrado posterior con el modelo base. El nombre del checkpoint y el directorio `resume/` están diseñados para hacer el experimento reproducible a nivel de commit, hash de dataset y configuración.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno en el dominio de atención al cliente retail.
- Ejecución de tareas de agente con llamadas a herramientas (tool calling) en el entorno tau-bench: consultas de pedidos, devoluciones, cambios de artículo, aplicación de políticas de la tienda.
- Razonamiento multi-paso con hasta 30 pasos de agente por episodio, según el protocolo de evaluación declarado.
- Interacción con un cliente simulado (Qwen3.8-27B-FP8 local) en diálogos estructurados.
- Capacidades generales heredadas de Llama-3.2-3B-Instruct (generación, código básico, matemáticas elementales, multilingüismo), aunque el fine-tune puede haberlas desplazado hacia el dominio retail; no hay evaluación que lo confirme.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Investigación en agentes de retail: reproducir el experimento completo (run NR_RUN=srrtaumemo_s1, brazo MemoSim) usando el directorio `resume/` para verificar configuración, hashes de dataset y commit; el checkpoint del paso 500 permite estudiar la curva de aprendizaje frente al modelo final.
- Evaluación de recetas de SFT con reflexión simulada: comparar este checkpoint (filas de reflexión generadas por un modelo mayor y filtradas por el base) contra un fine-tune sin reflexión sobre el mismo dataset de 4.838 trayectorias, midiendo el efecto en tau-bench retail.
- Baseline de agente para tau-bench retail: usar los pesos como referencia de 3B parámetros y 25,2 de éxito para calibrar modelos mayores o pipelines alternativos en las mismas 115 tareas de test.
- Estudio de eficiencia en modelos pequeños: analizar qué fracción del rendimiento de un agente de retail se obtiene con 3,6B parámetros y 4.096 tokens de contexto, frente a alternativas de mayor tamaño.
- Generación de datos sintéticos de diálogo retail: emplear el modelo para producir trayectorias candidatas que luego se filtren, replicando el pipeline D-140 del proyecto original.
- Docencia y experimentación con LlamaFactory: el checkpoint sirve como ejemplo documentado de full fine-tune con paged AdamW 8-bit, bf16 y schedule coseno sobre Llama-3.2-3B, con configuración exacta disponible.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Configuración |
|---|---|---|---|
| tau-bench retail | success (pass^1) | 25,2 | 115 tareas de test, 4 ensayos, 30 pasos de agente, temperatura 0, cliente Qwen3.8-27B-FP8 |
| tau-bench retail | pass^4 | no disponible | — |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato numérico declarado es el success de 25,2 en tau-bench retail para los pesos del paso 500 de 966; no se proporciona el resultado del checkpoint final ni del modelo base sin fine-tune, por lo que no es posible calcular la mejora atribuible al entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (no se publican versiones GGUF ni cuantizadas en el repo).
- GPU profesionales: A100 (40/80 GB), H100, L40S y A10G son suficientes con holgura; el modelo cabe varias veces en una sola A100.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bf16; en RTX 4080 (16 GB) o 4070 Ti (12 GB) es viable en bf16 con contexto limitado o en cuantización de 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.2; para los pesos safetensors publicados se requiere conversión a GGUF si se usa llama.cpp u Ollama.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tauretail_Llama-3.2-3B_MemoSim (este) | 3,6B | 4.096 (entrenamiento) | Agente retail (tau-bench) | llama3.2 | Hugging Face, 23 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 131.072 | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen3.8-27B-FP8 (usado como cliente y generador de reflexiones) | 27B (no confirmado) | no disponible | Propósito general | no disponible | no disponible en la información |

La comparación con alternativas de la misma categoría (agentes de retail fine-tuneados sobre modelos de 3B) no está disponible: no se han identificado en la información proporcionada otros checkpoints públicos de tau-bench retail sobre Llama-3.2-3B con los que contrastar parámetros, contexto y rendimiento. El dato de 25,2 de success no puede situarse en una tabla comparativa sin los resultados del modelo base y de otros fine-tunes bajo el mismo protocolo.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 500 de 966 de la primera etapa; no son el modelo final del entrenamiento y su rendimiento puede ser inferior al del checkpoint completo.
- Dominio estrecho: el fine-tune está orientado a tau-bench retail con un protocolo concreto (30 pasos, cliente Qwen3.8-27B-FP8, temperatura 0); el rendimiento fuera de ese entorno no está evaluado.
- Contexto de entrenamiento limitado a 4.096 tokens, muy por debajo de la ventana nativa del base (131.072); no se ha verificado el comportamiento en contextos largos tras el fine-tune.
- Riesgo de alucinación en llamadas a herramientas y en la aplicación de políticas de la tienda; no se documentan evaluaciones de robustez ni de tasa de error por tipo de tarea.
- Sesgos: no se documenta ningún análisis de sesgos; al heredar Llama-3.2-3B-Instruct, arrastra los sesgos del modelo base y los del dataset APIGen-MT-5k y de las reflexiones generadas por Qwen3.8-27B-FP8.
- Idiomas: no se declaran idiomas soportados; el entrenamiento parece centrado en inglés (tau-bench retail), por lo que el rendimiento en castellano no está garantizado.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribución; debe revisarse antes de cualquier despliegue en producción.
- Reproducibilidad parcial: solo se publican los pesos; el estado del optimizador y los detalles completos están en el repositorio de GitHub, no en Hugging Face.
- Sin datos de cuantización publicados: no hay versiones GGUF, AWQ ni GPTQ oficiales, lo que obliga a convertirlas si se necesita despliegue en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.500.966
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Documentación de la convención de nombres: HF_UPLOAD.md en github.com/patrickamadeus/imagined-experience
- Diseño experimental: report/DESIGN.md (Amendment 2026-11-30) en el repositorio
- Decisiones: report/DECISIONS.md (D-107, D-108, D-140) en el repositorio
