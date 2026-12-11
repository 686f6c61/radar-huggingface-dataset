# SoftMaxRD/Qwen3.5-0.8B-Kurdish-Sorani

## Resumen

Qwen3.5-0.8B-Kurdish-Sorani es un modelo de lenguaje de 852.985.920 parámetros (aproximadamente 0,85 mil millones) desarrollado por SoftMax Research & Development Division, especializado en kurdo central (sorani, código ISO `ckb`). Se obtiene mediante un ajuste completo del modelo base Qwen/Qwen3.5-0.8B-Base a través de un pipeline de cuatro etapas: preentrenamiento continuo (CPT), recocido de CPT equilibrado por dominio, ajuste supervisado (SFT) y optimización directa de preferencias (DPO). La versión `v3` corresponde a la rama `main` del repositorio.

El modelo resuelve el problema de la escasa cobertura del kurdo sorani en los modelos fundacionales multilingües, ofreciendo generación de texto, razonamiento matemático básico y código con ortografía sorani normalizada (0 % de caracteres árabes/persas sin normalizar según la model card). Su relevancia actual radica en su tamaño reducido y en la publicación de cuantizaciones GGUF calibradas con `imatrix` que permiten inferencia 100 % offline en navegador mediante WebAssembly, en móviles y en CPU de borde.

La arquitectura subyacente es la del modelo Qwen3.5, de tipo transformer multimodal (etiqueta `image-text-to-text`), aunque en este ajuste la torre de visión permanece congelada y el foco es la generación de texto. La longitud de contexto no se especifica en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5, pipeline `image-text-to-text`); visión congelada durante el ajuste |
| Parametros totales | 852.985.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (con embeddings Q6_K) y Q8_0; pesos nativos en bf16 |
| Idiomas soportados | kurdo central/sorani (`ckb`), inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B-Base, un transformer de aproximadamente 0,85 mil millones de parámetros con capacidad multimodal de entrada (imagen-texto). El ajuste se realizó en cuatro etapas documentadas. La primera, CPT, empleó 503,14 millones de tokens únicos (85,1 % sorani y 14,9 % de repetición en inglés y código), con ajuste completo de 752,4 millones de parámetros y la torre de visión congelada; la perplejidad de validación en sorani bajó de 13,54 a 3,69 (reducción de 3,67 veces) y la de repetición se situó en 16,75.

La segunda etapa consistió en un recocido de CPT equilibrado por dominio con un conjunto limpio (`cpt_anneal`) compuesto al 65 % por materiales sorani sobremuestreados de física, química, historia y wiki, y al 35 % por repetición de FineWeb-Edu y código de GitHub; se usó un LoRA de rango 64 en todas las capas lineales, fusionado después en bf16. La tercera etapa, SFT (`sft_v3`), utilizó 25.993 ejemplos ChatML en sorani limpios y equilibrados por dominio (diálogos multiturno, RAG con abstención, física/química/matemáticas verificadas, Python y SQL validados por AST, ocho system prompts diversos), alcanzando una pérdida de validación de 0,7161 (frente a 0,7727 en `v2`). La cuarta etapa, DPO (`dpo_v3`), empleó 5.537 pares de preferencia en sorani con `beta=0.15` y `lr=1e-5`, logrando una pérdida de evaluación de 0,2553, una precisión de recompensa del 94,9 % y un margen saludable de 3,27 (frente al 8,97 sobreexplotado de `v2`). Las cuantizaciones GGUF se calibraron con `llama-imatrix` sobre 60 documentos de validación sorani reservados.

## Capacidades

- Generación de texto conversacional en kurdo sorani estándar, con normalización ortográfica (0 % de caracteres árabes/persas sin normalizar según la model card).
- Razonamiento matemático de nivel básico y resolución de problemas verbales (por ejemplo, cálculo de precio original tras descuento).
- Generación de código en Python y SQL, con validación AST en el conjunto de entrenamiento.
- Conocimiento factual en dominios de física, química, historia y cultura general, reforzado mediante el recocido de CPT.
- Comprensión lectora con abstención: el modelo declina responder cuando la información no está en el contexto proporcionado (100 % de abstención en 5/5 preguntas no respondibles en la evaluación `v3`).
- Soporte de diálogo multiturno con plantilla ChatML y ocho system prompts distintos.
- Capacidad multimodal de entrada heredada del modelo base (imagen-texto), aunque la torre de visión no se ajustó.
- Compatibilidad con `enable_thinking=False` en la plantilla de chat; la model card menciona etiquetas think para el control del modo de razonamiento.
- Inferencia 100 % offline en navegador vía WebAssembly con `@wllama/wllama`, y en CPU de borde mediante GGUF.

## Casos de uso

- Atención al cliente en kurdo sorani: el modelo puede gestionar conversaciones multiturno con contexto conversacional y responder con ortografía normalizada, adecuado para despliegues en CPU de borde o navegador sin backend.
- Asistente educativo de física, química e historia: el recocido de CPT sobremuestreó estos dominios en sorani, por lo que puede usarse como tutor de refuerzo escolar con respuestas verificadas en el conjunto de entrenamiento.
- Generación de código en entornos con recursos limitados: al producir Python y SQL validados por AST, puede integrarse en asistentes de programación ligeros o en pipelines de revisión de código para desarrolladores kurdoparlantes.
- RAG con abstención: su capacidad de declinar respuestas cuando el contexto no contiene la información (100 % en la evaluación `v3`) lo hace apto para sistemas de preguntas y respuestas sobre documentación corporativa en sorani, reduciendo invenciones.
- Despliegue web offline: con el GGUF Q4_K_M de 534,7 MB y `@wllama/wllama`, puede ejecutarse íntegramente en el navegador del usuario, útil para aplicaciones de privacidad estricta o zonas con conectividad limitada.
- Traducción y redacción asistida inglés-sorani: el modelo conserva repetición en inglés (14,9 % del CPT) y puede apoyar tareas de traducción o generación de contenido bilingüe en medios y administración pública.
- Procesamiento en móviles y dispositivos de borde: el GGUF Q4_K_M a unos 38–40 tok/s en CPU permite asistentes de voz o texto embebidos en aplicaciones móviles sin conexión.

## Benchmarks y rendimiento

La model card publica una evaluación de 200 preguntas en sorani (7 categorías: historia, física, química, política/cívica, comprensión lectora con abstención, matemáticas y código diversos, fluidez/ortografía) comparando `v2` y `v3`:

| Métrica (200 preguntas) | v2 | v3 (main) | Mejora |
|---|---:|---:|---:|
| Pérdida de validación SFT | 0,7727 | 0,7161 | −0,0566 |
| Caracteres árabes/persas sin normalizar | 0,0 % | 0,0 % | Ortografía perfecta |
| Tasa de truncamiento a mitad de frase | 30,0 % (60/200) | 3,0 % (6/200) | −27,0 % (10× menos) |
| Abstención en RAG no respondible | 20,0 % (1/5) | 100,0 % (5/5) | +80,0 % |
| Precisión en matemáticas diversas | 20,0 % (2/10) | 60,0 % (6/10) | +40,0 % (3×) |
| Precisión en código diverso | 60,0 % (6/10) | 80,0 % (8/10) | +20,0 % |
| Cumplimiento de formato MCQ | 0,0 % (0/60) | 25,0 % (15/60) | +25,0 % |

Métricas de entrenamiento adicionales: pérdida de evaluación DPO de 0,2553, precisión de recompensa del 94,9 % y margen de 3,27. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,7 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 2–3 GB.
- GGUF Q4_K_M: 534,7 MB en disco, apto para CPU y GPU con muy poca memoria; GGUF Q8_0: 811,8 MB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, GTX 1660) para bf16; A100/H100 no son necesarias por el tamaño del modelo.
- Cabe holgadamente en GPU consumer e incluso en CPU de borde; la model card reporta unos 38–40 tok/s en CPU con Q4_K_M.
- Opciones de despliegue: `transformers` (con `AutoModelForImageTextToText`), `llama.cpp` (`llama-cli`), Ollama, y navegador mediante `@wllama/wllama` (WebAssembly). No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: solo se documenta el rendimiento en CPU (~38–40 tok/s con Q4_K_M); no hay datos de GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Kurdish-Sorani (este) | 852.985.920 | no disponible | ckb, en | Apache-2.0 | Hugging Face, GGUF, WASM |
| Qwen/Qwen3.5-0.8B-Base | ~0,8B | no disponible | multilingüe (sin detalle) | Apache-2.0 (según base) | Hugging Face |
| Modelos sorani de mayor tamaño | no disponible | no disponible | ckb | no disponible | no disponible |

No se dispone en la información proporcionada de benchmarks comparativos frente a otros modelos especializados en sorani, por lo que la comparación cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Tamaño reducido (0,85B parámetros): la precisión en matemáticas diversas es del 60 % y en código del 80 % sobre 10 preguntas, insuficiente para tareas de razonamiento complejo o producción crítica sin verificación.
- El cumplimiento de formato MCQ es solo del 25 % (15/60), lo que limita su uso en evaluaciones automatizadas de opción múltiple.
- Tasa de truncamiento a mitad de frase del 3 % (6/200) en la evaluación `v3`; conviene fijar `max_new_tokens` generosos y comprobar la integridad de las respuestas.
- Riesgo de alucinación factual fuera de los dominios reforzados (física, química, historia); la abstención en RAG es buena solo cuando el contexto está bien delimitado.
- Cobertura lingüística limitada a sorani e inglés; no se garantiza un rendimiento adecuado en kurdo kurmanji, árabe u otros idiomas.
- La torre de visión no se ajustó durante el entrenamiento, por lo que las capacidades multimodales heredadas pueden degradarse en contextos sorani.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías; verificar la procedencia de los datos de entrenamiento (`kurdish-sorani-tier-c`) para cumplimiento normativo.
- El modelo base Qwen3.5 puede introducir sesgos culturales o políticos; no se documentan evaluaciones de sesgo en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SoftMaxRD/Qwen3.5-0.8B-Kurdish-Sorani
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/SoftMaxRD/kurdish-sorani-tier-c/tree/v3
- Benchmark de 200 preguntas: https://huggingface.co/datasets/SoftMaxRD/kurdish-sorani-tier-c/blob/v3/benchmark/sorani_bench_200.jsonl
- Demo WebAssembly: https://huggingface.co/spaces/SoftMaxRD/kurdish-sorani-wasm
- Código fuente de la demo WASM: https://huggingface.co/SoftMaxRD/Qwen3.5-0.8B-Kurdish-Sorani/tree/main/wasm-demo
- Sitio del autor: https://soft-max.com/
