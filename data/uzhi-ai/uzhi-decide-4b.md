# Uzhi-AI/Uzhi-Decide-4B

## Resumen

Uzhi-Decide-4B es un modelo de decisión tipada de 4B de parámetros publicado por Uzhi AI bajo licencia Apache-2.0. Se obtiene por post-entrenamiento (WiSE-FT, alpha = 0,70) sobre Qwen/Qwen3.5-4B y se distribuye como safetensors BF16 fusionados de 8,8 GB. Su propósito no es generar texto libre, sino emitir distribuciones de probabilidad calibradas sobre rúbricas acotadas en un único pase de forward (max_tokens = 1).

El modelo cubre tres primitivas de decisión: elección entre 2 y 256 opciones con anclas de un solo token en mayúscula, decisión binaria de tipo noul y puntuación ordinal 0..K-1. Se sirve sin modificaciones sobre vLLM estándar, lo que elimina la necesidad de parsear JSON, reintentar respuestas malformadas o instalar plugins de inferencia. Incorpora 8 tokens especiales nativos de Qwen3.5 como registros latentes situados dentro de las etiquetas think, que actúan como representación de prefill para el cálculo de la decisión.

Es relevante para despliegues de enrutamiento, clasificación y guardrails en el borde, donde interesa una latencia baja (mediana de 54,7 ms en A800 BF16), salida estrictamente estructurada y probabilidades calibradas (ECE 0,0732 en la evaluación pública declarada por el autor). El modelo está entrenado y evaluado únicamente en inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen/Qwen3.5-4B (clase Qwen3_5ForConditionalGeneration), post-entrenado con WiSE-FT (alpha = 0,70) |
| Parámetros totales | 4.659.865.088 (4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (max-model-len recomendado en el ejemplo de vLLM) |
| Tipos de cuantización | BF16 (pesos publicados); FP8 soportado en GPUs con esa capacidad según la model card |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 fusionado, 8,8 GB; tie_word_embeddings = true) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, una arquitectura de tipo Transformer multimodal (Qwen3_5ForConditionalGeneration), aunque la versión aquí se usa como modelo de lenguaje puro: el servicio recomendado activa --language-model-only y la model card indica visual_keys_modified = 0, es decir, 297 claves visuales sin modificar respecto al modelo base. El post-entrenamiento se realizó mediante protocolo WiSE-FT con alpha = 0,70, fusionando adaptadores en FP32 y exportando a BF16. Los metadatos de integridad declaran reload_missing_keys = 0 y all_finite = true.

La innovación técnica principal es la formulación de la salida como decisión tipada en un solo pase de forward. En lugar de generar texto, el modelo lee la distribución del siguiente token restringida a un conjunto de anclas declaradas (letras A..Z y combinaciones AA..JU para hasta 256 opciones, "yes"/"no" para noul y tokens 0..K-1 para score). Además se insertan 8 tokens especiales de Qwen3.5 (IDs 248060..248065 y 248072..248073) como registros latentes de prefill dentro de las etiquetas think, que fijan el estado sobre el que se lee la distribución. La temperatura de lectura por defecto es T = 1,0, sin archivo de calibración post-hoc. El autor declara un firewall de decontaminación por 8-gramas frente a JevBench Public-231, Decision Index 0.3, JudgeBench, RewardBench 2 y Google FACTS, con zero palancas filtradas y sin entrenamiento ni calibración sobre la partición pública.

## Capacidades

- Decisión de opción múltiple entre 2 y 256 opciones en un único pase, mediante anclas de token único en mayúscula.
- Decisión binaria (noul) con salida {"no": 1-p, "yes": p}.
- Puntuación ordinal (score) con distribución sobre 0..K-1 y cálculo de ordinal_ev.
- Probabilidades nativas calibradas (probs_source = "native"), sin necesidad de calibración externa.
- Salida estrictamente estructurada sin generación de prosa ni parseo de JSON.
- Compatibilidad con tool calling y agentes: no documentado de forma explícita en la model card; no disponible.
- Capacidades multilingües: limitadas a en y zh.
- Capacidades especiales: registros latentes de prefill (K = 8) insertados en etiquetas think; diseño de tipo System-1 con latencia baja.
- Consistencia ante paráfrasis: 88,89% (32/36 pares) en la evaluación pública declarada.
- Clasificación de rutas y guardrails en pipelines: sí, como uso previsto (etiquetas routing, guardrails).
- Razonamiento multi-paso extendido: no es el objetivo de diseño; el modelo no produce cadenas de pensamiento como respuesta.

## Casos de uso

- Enrutamiento de consultas en sistemas multi-agente: dado un texto de entrada, el modelo selecciona en una sola pasada entre un conjunto acotado de agentes o herramientas (choice con hasta 256 opciones). La latencia de p50 54,7 ms permite integrarlo en un router síncrono sin añadir decenas o centenares de milisegundos de generación.
- Guardrails de entrada y salida: la primitiva noul permite clasificar una muestra como segura o no segura con probabilidad verificable; el umbral se fija externamente y no requiere interpretar texto libre del modelo.
- Moderación con niveles de severidad: la primitiva score (0..K-1) sirve para clasificar contenido en escalas ordinales y obtener ordinal_ev, útil cuando no basta un binario y se necesita graduación.
- Clasificación de tickets y enrutamiento de soporte: con 16.384 tokens de contexto puede leer conversaciones largas y emitir una etiqueta de categoría en un solo pase, evitando reintentos por formato inválido.
- Control de calidad en pipelines de anotación: el modelo actúa como juez de preferencia entre dos o más respuestas candidatas, con probabilidad calibrada (ECE 0,0732 en la evaluación pública) para filtrar por umbral de confianza.
- Detección y control de alucinación en producción: con la primitiva noul y un prompt que contiene la respuesta y su contexto de origen, el modelo emite la probabilidad de que la respuesta sea factible, sirviendo de segunda capa tras el generador.
- Selección de ruta en CI/CD o gate de despliegue: dado un resumen de cambios, el modelo elige entre opciones tipadas (aprobar, revisar, bloquear) con una salida que se puede auditar como distribución de probabilidad.
- Evaluación de decisiones en sistemas de recomendación: la combinación de choice y score permiten puntuar alternativas discretas y ordenarlas sin post-procesado de texto.

## Benchmarks y rendimiento

Datos autoconsignados por el autor en la partición pública JevBench Public-231 (231 ítems, SHA-256 dc3995d8ae1e2fc8e81ce38431add509eb8bb39b85aadfd0c7c32079382dde51), vLLM v0.17.1 stock, BF16 sobre A800, T = 1,0, sin calibración ni reintentos. El autor advierte de que son resultados smoke de la partición pública, que excluyen la partición sellada del mantenedor y no son directamente comparables con las filas oficiales del leaderboard.

| Métrica | Valor |
|---|---|
| Intentados / Válidos / Estrictamente válidos (SUM_TOL = 1e-3) | 231 / 231 (100,0%), 0 fallos, 0 renormalizados |
| Precisión pública Micro / Macro | 80,52% (186/231) / 82,22% |
| Precisión por nivel (easy / original / hard) | 100,00% (48/48) / 94,44% (68/72) / 63,06% (70/111) |
| Precisión por primitiva (choice / noul / score) | 81,29% (113/139) / 79,73% (59/74) / 77,78% (14/18) |
| Calibración (probs_source = "native", T = 1,0) | ECE = 0,0732; Brier = 0,2579; Ordinal MAE = 0,2443 |
| Consistencia ante paráfrasis (36 pares) | 88,89% (32/36 ambos válidos y ambos correctos) |
| Latencia serial de pared (equipo A800 BF16) | p50 = 54,7 ms; p95 = 172,5 ms (50,5 s totales para 231 ítems en serie) |
| Longitud de prompt / cobertura de anclas | media 709,8 tok, máx. 4.000 tok; 231/231 (100,0%) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8,8 GB en BF16 para pesos; la model card indica que con --gpu-memory-utilization 0,25 --max-num-seqs 64 puede ejecutarse en torno a 16 GB de VRAM totales. En FP8 se reduce el peso, aunque no se ofrece cifra exacta.
- GPUs recomendadas: la evaluación del autor se hizo sobre A800. Cualquier GPU con al menos 12-16 GB de VRAM en BF16 debería bastar; en FP8, GPUs con soporte de FP8 (H100, L40S, RTX 4090 según su soporte configurado en vLLM).
- Consumer GPU: cabe en RTX 4090 (24 GB) en BF16 con la configuración de memoria reducida; en GPUs de 12 GB el margen es ajustado y no está confirmado por el autor.
- Opciones de despliegue: vLLM v0.17.1 con --language-model-only, --enable-prefix-caching, --max-logprobs 256, --max-model-len 16384 y --trust-remote-code. No se documentan instrucciones para llama.cpp, Ollama ni TGI, aunque al ser safetensors y transformers, en principio son compatibles con conversiones a GGUF no validadas por el autor.
- Latencia y throughput: latencia serial p50 54,7 ms y p95 172,5 ms en A800 BF16; throughput exacto no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Uzhi-Decide-4B | 4B | 16.384 | Decisión tipada calibrada en un pase | Apache-2.0 |
| Uzhi-Decide-9B | 9B (19,3 GB BF16) | no disponible | Decisión tipada con visión nativa intacta | Apache-2.0 |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible en la información | Modelo generalista generativo | Apache-2.0 (base Qwen) |
| Modelos clasificadores encoder (BERT, RoBERTa) | 110M–355M | 512 tok | Clasificación tradicional de una etiqueta por entrada | Apache-2.0 / MIT según familia |

El modelo de referencia de la propia familia es Uzhi-Decide-9B, con visión nativa intacta. Frente al modelo base Qwen3.5-4B, la diferencia es el formato de salida: una distribución nativa por ancla, sin generación de texto ni parseo. Frente a los clasificadores encoder, Uzhi-Decide-4B aporta contexto de 16K, multiple choice hasta 256 opciones y calibración explícita, a costa de un tamaño y unos requisitos de memoria mucho mayores. No se han publicado comparativas de estos modelos en la misma batería de pruebas en la información disponible.

## Limitaciones y advertencias

- Sesgos: no hay estudios de sesgo publicados; dado el entrenamiento y evaluación en en y zh, el comportamiento en otros idiomas (incluido el español) no está validado.
- Alucinación: al no generar texto, el riesgo no es de alucinación textual sino de clasificación errónea; el piso técnico queda en la precisión de 80,52% en la evaluación pública y 63,06% en el nivel hard.
- Calibración: ECE 0,0732 y Brier 0,2579 son valores modestos; en aplicaciones críticas se recomienda umbralizar y no confiar en probabilidades extremas.
- Límite de opciones: máximo 256 opciones por decisión y longitud de prompt; las anclas no pueden colisionar con el texto del prompt (la model card reporta cobertura 231/231, pero es responsabilidad del desarrollador diseñar prompts sin ambigüedad).
- Evaluación autoconsignada: las cifras de JevBench son smoke de la partición pública, sin la partición sellada ni comparación oficial del leaderboard; su validez está pendiente de evaluación independiente solicitada por el autor.
- Licencia: Apache-2.0 permite uso comercial, modificación y redistribución, incluyendo utilidades de patentes en los términos estándar del modelo base, que es Qwen.
- Producción: depende de vLLM v0.17.1 y de --trust-remote-code; ejecutar con versiones más antiguas de vLLM no está garantizado. No se documenta comportamiento en cuantizaciones GGUF o AWQ.
- Idiomas: entrenado y evaluado en en y zh; el uso en español requerirá evaluación propia y no está respaldado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/Uzhi-AI/Uzhi-Decide-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Miembro Flagship 9B: https://huggingface.co/Uzhi-AI/Uzhi-Decide-9B
- Dataset de evaluación Decision Index 0.3: https://huggingface.co/datasets/Uzhi-AI/Uzhi-Decide-DI03-Runs
- Harness de evaluación JevBench (referenciado por el autor): https://github.com/fstandhartinger/jevbench
- vLLM: https://github.com/vllm-project/vllm
