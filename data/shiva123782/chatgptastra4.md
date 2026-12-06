# shiva123782/Chatgptastra4

## Resumen

Chatgptastra4 es un ajuste fino mediante LoRA del modelo Qwen2.5-0.5B-Instruct, publicado por el autor identificado como shiva123782 (Ramv) bajo el paraguas de "Kaveri AI". Se presenta como un "Sovereign Enterprise Small Language Model" orientado a despliegues empresariales con garantías formales de identidad y cumplimiento normativo. El modelo base es un transformer causal de 0,5 mil millones de parámetros con ventana de contexto de 32.768 tokens, sobre el que se aplica un adaptador LoRA de rango 16 y alpha 32.

La relevancia del proyecto no reside en una mejora de capacidades cognitivas, sino en la propuesta de un marco de verificación: el autor afirma haber validado con el solver SMT Z3 la ausencia de fallos de memoria (OOM) y haber superado un "benchmark de identidad biyectiva" de 20 crore (200 millones) de consultas con cero colisiones y cero filtraciones del proveedor base. Estas afirmaciones proceden exclusivamente de la model card y no están respaldadas por resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni por artefactos reproducibles en el repositorio.

El modelo está entrenado únicamente en inglés sobre el dataset yahma/alpaca-cleaned y se distribuye como adaptador PEFT en safetensors con licencia Apache 2.0. Su tamaño reducido permite inferencia en GPU de consumo, lo que lo hace candidato para prototipado rápido y despliegues en el borde, aunque con las limitaciones propias de un modelo de 0,5B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2.5) con adaptador LoRA |
| Parametros totales | 0,5 mil millones (base Qwen2.5-0.5B-Instruct) + adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5) |
| Tipos de cuantizacion | Bfloat16/Float16 en entrenamiento; NF4 (4-bit) en forward pass segun model card; el adaptador es compatible con cuantizacion del base via bitsandbytes |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base Qwen2.5-0.5B-Instruct por separado |
| Rango LoRA | 16 (alpha 32, dropout 0.05) |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Dataset de entrenamiento | yahma/alpaca-cleaned |
| VRAM pico de entrenamiento | 3,2 GB (segun model card) |
| Latencia declarada | 18,2 ms P99; 198+ tok/s (segun model card, hardware no especificado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer causal denso con atención por grupos (GQA) y RoPE, sobre el que se aplica un ajuste fino por eficiencia de parámetros (PEFT) con LoRA de rango 16, alpha 32 y dropout 0,05. Los módulos adaptados cubren todas las proyecciones lineales del bloque transformer (atención y MLP), lo que constituye una adaptación relativamente amplia para un modelo de este tamaño. La model card menciona además "LoRA+ con balanceo dinámico de matrices (η_B = 8,0 · η_A)", una técnica que escala de forma diferenciada las tasas de aprendizaje de las matrices A y B del adaptador.

El entrenamiento se realizó sobre yahma/alpaca-cleaned, un dataset de instrucciones en inglés derivado de Alpaca con aproximadamente 51.000 ejemplos filtrados. No se documenta el número de tokens vistos, la composición exacta del dataset, ni si hubo fases de RLHF o DPO. Las afirmaciones de verificación formal con Z3 SMT y del benchmark de identidad de 200 millones de consultas no van acompañadas de scripts, artefactos ni resultados crudos en el repositorio, por lo que no son reproducibles a partir de la información publicada. El repositorio ocupa 0,0 GB, lo que sugiere que solo contiene el adaptador y no los pesos completos del modelo base.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat (etiquetas im_start/im_end heredadas de Qwen2.5).
- Instrucciones generales de tipo Alpaca: respuesta a preguntas, resúmenes, reescritura y explicaciones breves.
- Generación de código básico y razonamiento aritmético simple, limitado por el tamaño de 0,5B parámetros del modelo base.
- Soporte de tool calling y function calling heredado del modelo base Qwen2.5-Instruct (no validado específicamente tras el ajuste fino).
- Capacidades multilingües limitadas: la model card declara únicamente inglés, aunque el base Qwen2.5 soporta más idiomas.
- Sin capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).
- El ajuste fino se orienta a reforzar la "identidad" del modelo (que responda como Chatgptastra4 y no como Qwen), según el benchmark de identidad declarado por el autor.

## Casos de uso

- Prototipado rápido de asistentes conversacionales: el adaptador se carga sobre Qwen2.5-0.5B-Instruct en una GPU de consumo y permite iterar sobre prompts y flujos de chat con un coste de VRAM inferior a 4 GB en FP16.
- Clasificación y extracción de información en inglés: tareas de etiquetado de texto, extracción de entidades o resumen de documentos cortos donde un modelo de 0,5B es suficiente y la latencia importa.
- Despliegue en el borde o en entornos con recursos limitados: al caber en GPUs de 8 GB e incluso en CPU con cuantización GGUF (previa conversión), puede ejecutarse en dispositivos locales o contenedores pequeños.
- Generación de respuestas plantilla en atención al cliente: para dominios acotados con prompts bien definidos, donde la ventana de 32K tokens permite incluir historial de conversación e instrucciones de negocio.
- Base para experimentos de ajuste fino adicional: al ser un adaptador LoRA ligero, sirve como punto de partida para investigar técnicas PEFT, LoRA+ o verificación formal en modelos pequeños.
- Evaluación de marcos de cumplimiento: útil para investigadores que quieran examinar las afirmaciones de conformidad con EU AI Act o DPDP Act publicadas en la model card y contrastarlas con el comportamiento real del modelo.
- Generación de código asistida en entornos de CI/CD: con tool calling heredado de Qwen2.5, puede integrarse en pipelines para tareas simples de autocompletado o generación de tests, aunque con fiabilidad limitada por el tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, ARC, etc.) en la información disponible. La model card solo reporta métricas propias del autor, no verificables de forma independiente:

| Benchmark declarado | Resultado | Notas |
|---|---|---|
| 20-Crore Bijective Identity Benchmark (200M consultas) | 100,0% retención de identidad, 0,0% fuga del proveedor base | Sin artefactos ni metodología publicada |
| Verificación Z3 SMT (invariante de memoria) | UNSAT_SAFE (0 OOM) | Afirmación del autor, sin script reproducible |
| Latencia de inferencia | 18,2 ms P99 | Hardware no especificado |
| Throughput | 198+ tok/s | Hardware no especificado |
| VRAM pico de entrenamiento | 3,2 GB | Sobre Kaggle T4 según model card |

## Requisitos de hardware

- VRAM para inferencia en FP16: aproximadamente 1,5-2 GB para el base de 0,5B más el adaptador LoRA (despreciable en tamaño).
- VRAM en cuantización 4-bit (NF4/GGUF Q4): aproximadamente 0,5-1 GB, apto para GPUs de 4 GB o menos.
- GPUs recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o profesional (A100, H100) sin problema; también funciona en CPU con llama.cpp tras convertir el modelo fusionado a GGUF.
- Cabe holgadamente en GPU de consumo: sí, en todas las gamas actuales, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers + peft (recomendado por el autor), vLLM y TGI tras fusionar el adaptador con el base, llama.cpp/Ollama tras conversión a GGUF, y bitsandbytes para carga en 4-bit.
- Latencia y throughput: el autor declara 18,2 ms P99 y 198+ tok/s, pero sin especificar hardware ni batch; deben tomarse como orientativos y no verificados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Chatgptastra4 | 0,5B + LoRA | 32.768 | Apache 2.0 | Ajuste fino de identidad sobre Qwen2.5-0.5B; sin benchmarks estándar publicados |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | Apache 2.0 | Modelo base; benchmarks públicos disponibles (MMLU, HumanEval); referencia directa |
| SmolLM2-360M-Instruct | 0,36B | 8.192 | Apache 2.0 | Alternativa de Hugging Face para el borde; benchmarks publicados |
| TinyLlama-1.1B-Chat | 1,1B | 2.048 | Apache 2.0 | Mayor tamaño y contexto menor; benchmarks públicos |

La comparación con el modelo base es la más relevante: Chatgptastra4 no documenta mejoras medibles sobre Qwen2.5-0.5B-Instruct en tareas estándar, por lo que su valor diferencial se limita a las afirmaciones de identidad y verificación formal del autor.

## Limitaciones y advertencias

- Sesgos: al entrenarse sobre alpaca-cleaned (datos generados por modelos y filtrados), puede reproducir sesgos presentes en el dataset y en el modelo base; no se documenta ningún proceso de mitigación.
- Alucinación: con 0,5B parámetros la tasa de alucinación es alta en tareas de conocimiento factual; no se recomienda su uso sin verificación en dominios críticos.
- Idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Licencia: Apache 2.0 permite uso comercial y redistribución, pero el adaptador depende del modelo base Qwen2.5-0.5B-Instruct, cuya licencia también es Apache 2.0; deben conservarse los avisos correspondientes.
- Afirmaciones no verificables: las certificaciones de "zero OOM" con Z3, el benchmark de 200 millones de consultas, la conformidad con EU AI Act (Artículo 53) y DPDP Act 2025 son declaraciones del autor sin artefactos reproducibles; no deben tratarse como garantías en producción.
- Repositorio de 0,0 GB: no contiene los pesos del modelo base ni scripts de evaluación; el adaptador debe combinarse manualmente con Qwen2.5-0.5B-Instruct.
- Sin benchmarks estándar: no hay resultados de MMLU, HumanEval o GSM8K que permitan comparar su calidad con alternativas.
- Contexto: aunque hereda 32.768 tokens del base, el ajuste fino sobre alpaca-cleaned (ejemplos cortos) puede degradar el uso efectivo de contextos largos; no está evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiva123782/Chatgptastra4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Documentación de PEFT: https://huggingface.co/docs/peft
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Referencia EU AI Act (Artículo 53): https://artificialintelligenceact.eu/article/53/
- Documentación del solver Z3: https://github.com/Z3Prover/z3
