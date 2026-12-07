# webbrain-one/WebBrain-LingLoop-8B-A1.3B

## Resumen

WebBrain-LingLoop-8B-A1.3B es un ajuste fino del modelo base inclusionAI/Ling-3.0-tiny, desarrollado por webbrain-one, que introduce una arquitectura de profundidad en bucle (looped depth) inspirada en Inkling-2-Mini. El modelo parte de un transformer híbrido MoE de 24 capas con mezcla de atención KDA (Kimi Delta Attention) y MLA (Multi-head Latent Attention), y añade un adaptador de 12,63 millones de parámetros que permite reutilizar las capas centrales 4-19 en dos pasadas, manteniendo congelados los pesos originales.

El objetivo principal es mejorar las capacidades de tool calling (llamada a funciones) sin incrementar significativamente el número de parámetros. Según la model card, el modelo alcanza un 61,25% en la media de dos suites de BFCL, lo que supone una mejora de 10,63 puntos porcentuales respecto a Ling-3.0-tiny y lo sitúa a 6,25 puntos de Qwen3.8-27B. El modelo tiene aproximadamente 8.000 millones de parámetros totales y 1.300 millones de parámetros activos por token, lo que lo hace eficiente para inferencia.

La relevancia actual radica en que demuestra que técnicas de looped depth con adaptadores ligeros pueden mejorar capacidades específicas como el tool calling en modelos MoE de tamaño medio, con un coste computacional de entrenamiento muy reducido (solo se entrena el 0,16% de los parámetros totales). El modelo está disponible en formatos GGUF (BF16, Q6_K, Q4_K_M) y safetensors, con 1.694 descargas y 14 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con looped depth (bailing_hybrid): 24 capas físicas, 6 bloques de [3 KDA + 1 MLA], capas 4-19 ejecutadas dos veces con adaptador cross-pass |
| Parametros totales | 7.906.024.864 (~8B) |
| Parametros activos | ~1.3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q6_K, Q4_K_M (GGUF); safetensors en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF |
| Parametros añadidos (adaptador) | 12,63M (depth-attention readers + rank-64 zero-init gates) |
| Modelo base | inclusionAI/Ling-3.0-tiny |
| Tamaño del repo | 15,9 GB |

## Arquitectura y entrenamiento

Ling-3.0-tiny es un transformer híbrido MoE de 24 capas organizado en 6 bloques de [3 capas KDA + 1 capa MLA]. La modificación LingLoop introduce un esquema de profundidad en bucle: las capas prelude 0-3 se ejecutan una vez, las capas core 4-19 se ejecutan dos veces (pass 0 usa slots físicos 4-19, pass 1 usa slots virtuales aislados 24-39), y las capas coda 20-23 se ejecutan una vez. Entre pasadas se aplica una transformación de estado: h' = h - tanh(W_f · r(h, m)) · h + tanh(W_g · r(h, m)) · m, donde r(h, m) es una lectura de atención de profundidad y W_f, W_g son gates de inicialización a cero de rango 64.

El entrenamiento congela los pesos del modelo base y solo entrena el adaptador de 12,63M de parámetros (depth-attention readers + gates). No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO. La innovación técnica principal es la reutilización de capas con estado aislado entre pasadas, lo que permite aumentar la profundidad efectiva sin incrementar el número de parámetros del modelo base. El modelo requiere una build de llama.cpp con soporte para `bailingmoe3_loop`.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas.
- Tool calling / function calling: evaluado en BFCL con 61,25% de media en dos suites (single-turn y multi-turn).
- Razonamiento multi-turno: mejora de 2/20 a 6/20 en completación multi-turno respecto al base.
- Razonamiento aritmético básico: validado con la pregunta "What is 17 times 23?" obteniendo 391 como respuesta correcta.
- Instrucciones estrictas: 77/120 (64,17%) en IFEval strict.
- Soporte de chat template de Ling (con posible chain-of-thought corto antes de la respuesta final).
- Capacidades multilingües: no disponible en la información proporcionada.
- No se mencionan capacidades de visión, audio ni thinking mode explícito.

## Casos de uso

- Automatización de agentes de navegador: WebBrain es un agente de navegador open source, y este modelo está optimizado para tool calling, lo que permite integrarlo en flujos donde el agente debe invocar funciones del navegador (abrir pestañas, extraer contenido, hacer clic) con una tasa de acierto del 93,75% en single-turn BFCL.
- Asistentes de chat con documentos y PDFs: el modelo puede gestionar conversaciones multi-turno con contexto conversacional, adecuado para el caso de uso principal de WebBrain (chat with pages and PDFs).
- Ejecución local en dispositivos de consumo: con cuantización Q4_K_M (5,3 GB), cabe en GPUs consumer de 8 GB de VRAM, permitiendo despliegue local sin conexión.
- Pipelines de function calling en producción: la mejora de 10,63 puntos en BFCL respecto al base lo hace viable para sistemas que requieren invocación de APIs y herramientas con precisión moderada.
- Evaluación de instrucciones estrictas: con 64,17% en IFEval strict, puede usarse en tareas donde se requiere seguir formatos y restricciones específicas, aunque con margen de mejora.
- Investigación en arquitecturas looped: sirve como referencia para estudiar el impacto de looped depth con adaptadores ligeros en modelos MoE híbridos, comparándolo con WebBrain-RingLoop-16B-A1.4B.
- Prototipado de agentes multi-paso: aunque el rendimiento multi-turno es limitado (25% en BFCL multi-turn), puede usarse en entornos controlados para validar flujos de agente antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Modelo | BFCL media dos suites |
|---|---:|
| Qwen3.8-27B | 67,50% |
| WebBrain-LingLoop-8B-A1.3B | 61,25% |
| Qwen3.6-35B-A3B | 53,13% |
| Ling-3.0-tiny | 50,63% |
| Inkling-2-Mini | 40,63% |
| SenseNova-Loop-9B | 11,88% |

| Benchmark emparejado | LingLoop Q4_K_M | Bonsai PTQ1_0 |
|---|---:|---:|
| BFCL single-turn | 75/80 (93,75%) | 72/80 (90,00%) |
| BFCL multi-turn | 5/20 (25,00%) | 5/20 (25,00%) |
| IFEval strict | 77/120 (64,17%) | 73/120 (60,83%) |

| Validación | Resultado |
|---|---|
| test-llama-archs -a loop | 3/3 passed (bailingmoe2_loop, bailingmoe3_loop, inkling2_loop) |
| Completación BF16 cruda (17 × 23) | 391 [end of text] |
| PPL logit single-pass (prompt 58 tokens) | Python Looped Ling: 4,326; GGUF BF16: 4,424; GGUF Q6_K: 4,300; GGUF Q4_K_M: 4,290 |

Nota: la media BFCL pondera igual single-turn y multi-turn. Los benchmarks son propios del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 ~15,9 GB; Q6_K ~6,9 GB; Q4_K_M ~5,3 GB (tamaños de archivo en GB decimales).
- GPU recomendadas: para BF16, A100 40GB, H100 o RTX 4090 (24 GB); para Q6_K, RTX 4080/4090 o GPUs con 8-12 GB; para Q4_K_M, GPUs consumer de 8 GB (RTX 3060 Ti, RTX 4060 Ti, RTX 3070).
- Cabe en GPU consumer: sí, con cuantizaciones Q6_K y Q4_K_M en GPUs de 8 GB o más.
- Opciones de despliegue: llama.cpp con soporte para `bailingmoe3_loop` (requerido); transformers con safetensors; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | BFCL media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WebBrain-LingLoop-8B-A1.3B | ~8B / ~1.3B | no disponible | 61,25% | no disponible | Hugging Face (safetensors, GGUF) |
| Ling-3.0-tiny (base) | ~8B / ~1.3B | no disponible | 50,63% | no disponible | Hugging Face |
| WebBrain-RingLoop-16B-A1.4B | 16,4B / 1,4B | no disponible | no disponible | no disponible | Hugging Face (GGUF) |
| Qwen3.8-27B | 27B (denso) | no disponible | 67,50% | no disponible | Hugging Face |
| Inkling-2-Mini | no disponible | no disponible | 40,63% | no disponible | Hugging Face |

## Limitaciones y advertencias

- El rendimiento en BFCL multi-turno es bajo (25% en Q4_K_M, 6/20 en el modelo base), lo que limita su uso en agentes que requieren múltiples pasos de razonamiento.
- Los benchmarks son propios del autor y no han sido verificados de forma independiente; la model card indica que las builds BF16 y cuantizadas son experimentales y recomienda evaluación independiente.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de sesgos.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; el modelo base inclusionAI/Ling-3.0-tiny tiene su propia licencia que debe consultarse.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingüe adecuado.
- Longitud de contexto no disponible: se desconoce la ventana máxima, lo que impide planificar casos de uso con documentos largos.
- Requiere una build específica de llama.cpp con soporte `bailingmoe3_loop`; no es compatible con versiones estándar sin ese parche.
- El chat template puede producir un chain-of-thought corto antes de la respuesta final, lo que puede no ser deseable en producción.
- El adaptador solo se entrena sobre pesos congelados, por lo que las capacidades generales del modelo están acotadas por las del base Ling-3.0-tiny.

## Enlaces

- Hugging Face: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Modelo hermano (RingLoop): https://huggingface.co/webbrain-one/WebBrain-RingLoop-16B-A1.4B-GGUF
- Modelo comparado (Bonsai): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- WebBrain (proyecto): https://webbrain.one/
- Repositorio WebBrain en GitHub: https://github.com/webbrain-one/webbrain
