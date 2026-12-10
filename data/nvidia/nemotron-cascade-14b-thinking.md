# nvidia/Nemotron-Cascade-14B-Thinking

## Resumen

Nemotron-Cascade-14B-Thinking es un modelo de lenguaje de 14.768 millones de parámetros desarrollado por NVIDIA, especializado en razonamiento en modo *thinking*. Se obtiene mediante post-entrenamiento a partir de Qwen3-14B Base, e incorpora una arquitectura transformer densa (no MoE) con atención estándar y soporte de escalado RoPE mediante YaRN para extender el contexto. El modelo está diseñado exclusivamente para el modo de razonamiento, a diferencia de su variante hermana Nemotron-Cascade-8B, que soporta modos híbridos.

La relevancia del modelo radica en su pipeline de entrenamiento basado en *Cascade RL*: una fase inicial de SFT multi-etapa seguida de RLHF para alineamiento y, posteriormente, etapas de RLVR (RL con verificación de recompensa) específicas por dominio. Según NVIDIA, este enfoque permite que las etapas posteriores de RL no degraden el rendimiento en dominios ya entrenados, e incluso lo mejoren. El modelo alcanza resultados destacados en benchmarks de código competitivo, superando a DeepSeek-R1-0528 (671B) en LiveCodeBench v5, v6 y Pro.

El modelo se publica bajo la NVIDIA Open Model License, está disponible en Hugging Face con pesos en safetensors y formato transformers, y su contexto nativo es de 32.768 tokens, extensible hasta 64K o 90K mediante YaRN con factores 2.0 y 3.0 respectivamente. Está orientado principalmente al inglés y su uso recomendado es para tareas de razonamiento complejo, matemáticas, programación y tool calling.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (basado en Qwen3-14B) |
| Parámetros totales | 14.768.307.200 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativo; 64K con YaRN factor 2.0; 90K con YaRN factor 3.0 |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso derivado de Qwen3-14B Base, con 14.768 millones de parámetros. Utiliza el template de chat estilo Qwen3 ChatML y está diseñado exclusivamente para el modo *thinking*: se debe añadir la etiqueta think al final de la entrada del usuario (con un espacio inicial para tokenización correcta). En conversaciones multi-turno, se recomienda incluir solo el resumen final de la salida del modelo en el historial y cambiar la etiqueta think del turno de usuario por no_think para reducir la longitud de contexto.

El entrenamiento sigue un pipeline en cascada: primero una fase de SFT multi-etapa para dotar al modelo de habilidades fundamentales, seguida de un RLHF de alineamiento que, según NVIDIA, mejora la capacidad de razonamiento complejo más allá de la mera optimización de preferencias. Posteriormente se aplica Cascade RL con RLVR en múltiples dominios (conocimiento general, matemáticas, código competitivo, ingeniería de software y tool use). La innovación destacable es que las etapas posteriores de RLVR rara vez degradan el rendimiento en dominios anteriores e incluso pueden mejorarlo, como se ilustra con la evolución de LiveCodeBench v6 a lo largo del proceso. El modelo usa RoPE con escalado YaRN para contexto largo y se recomienda temperatura 0.6 y top_p 0.95 para tareas de razonamiento.

## Capacidades

- Generación de texto y razonamiento general en modo *thinking* exclusivamente.
- Razonamiento matemático de competición (AIME 2024 y 2025).
- Programación competitiva y generación de código (LiveCodeBench v5, v6 y Pro).
- Ingeniería de software en modo agentless (SWE Verified).
- Tool calling y function calling (evaluado en BFCL V3).
- Razonamiento sobre conocimiento general (MMLU, MMLU Pro, GPQA-Diamond).
- Alineamiento e instrucciones (ArenaHard, IFEval, IFBench).
- Capacidades multilingües limitadas al inglés.
- No soporta visión ni audio según la información disponible.
- Soporte de contexto largo mediante YaRN (hasta 90K tokens).

## Casos de uso

- Razonamiento matemático avanzado: el modelo obtiene 89,7 en AIME 2024 y 83,3 en AIME 2025, por lo que es adecuado para resolver problemas de competición, verificación de demostraciones y tutoría matemática con cadenas de razonamiento largas.
- Programación competitiva y generación de código de alta dificultad: con 77,5 en LCB v5 y 74,6 en LCB v6, puede emplearse en plataformas de evaluación automática de código, generación de soluciones en concursos y asistencia a desarrolladores en problemas algorítmicos.
- Ingeniería de software agentless: con 43,1 en SWE Verified (Agentless) y contexto extendido a 90K mediante YaRN factor 3.0, puede analizar repositorios completos, localizar bugs y proponer parches sin necesidad de un agente externo.
- Tool calling en pipelines de automatización: con 67,5 en BFCL V3, puede integrarse en sistemas que requieran invocar APIs, consultar bases de datos o encadenar llamadas a funciones dentro de flujos de trabajo.
- Razonamiento sobre conocimiento general en entornos de investigación: con 85,1 en MMLU y 69,6 en GPQA-Diamond, es útil para responder preguntas científicas complejas, resumir literatura técnica y apoyar revisiones preliminares.
- Evaluación de alineamiento e instrucciones: con 89,5 en ArenaHard y 41,7 en IFBench, puede usarse en sistemas que requieran seguir instrucciones estrictas y mantener coherencia en tareas de formato complejo.
- Asistencia en educación STEM: al estar especializado en modo *thinking* y matemáticas, puede generar explicaciones paso a paso para problemas de física, matemáticas e informática, con la salvedad de que solo soporta inglés.

## Benchmarks y rendimiento

| Benchmark (Pass@1) | Qwen3-14B | DeepSeek-R1-0528 671B | Gemini-2.5-Flash-Thinking | Nemotron-Cascade-14B-Thinking |
|---|---|---|---|---|
| MMLU | 84,9 | 89,9 | no disponible | 85,1 |
| MMLU Pro | 77,6 | 85,0 | 81,9 | 77,0 |
| GPQA-Diamond | 64,0 | 81,0 | 82,8 | 69,6 |
| ArenaHard | 91,7 | 95,1 | 95,7 | 89,5 |
| IFEval (Strict Prompt) | 85,4 | 84,1 | 89,8 | 81,9 |
| IFBench | 33,7 | 38,0 | 36,1 | 41,7 |
| AIME 2024 | 79,3 | 91,4 | 82,3 | 89,7 |
| AIME 2025 | 70,4 | 87,5 | 72,0 | 83,3 |
| LCB v5 (08/24-02/25) | 65,2 | 74,8 | 63,4 | 77,5 |
| LCB v6 (08/24-05/25) | 63,5 | 73,3 | 61,9 | 74,6 |
| LCB Pro 25Q2 (Easy) | 53,6 | 63,9 | 47,4 | 68,9 |
| LCB Pro 25Q2 (Med) | 2,6 | 7,0 | 1,8 | 10,5 |
| SWE Verified (Agentless) | 27,4 | 57,6 | 48,9 | 43,1 |
| BFCL V3 | 70,4 | 67,9 | 68,6 | 67,5 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo denso de 14.768 millones de parámetros, en FP16 se requieren aproximadamente 29,5 GB solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría esperar que funcione en A100 40GB/80GB, H100, y GPUs consumer de gama alta con suficiente VRAM (RTX 4090 24GB requeriría cuantización).
- ¿Cabe en GPU consumer? No disponible en la información proporcionada; dependerá de la cuantización empleada.
- Opciones de despliegue: transformers (librería indicada), text-generation-inference (tag presente), endpoints compatibles. No se mencionan vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| Nemotron-Cascade-14B-Thinking | 14,77B | 32K nativo (64K/90K con YaRN) | NVIDIA Open Model License | Hugging Face | LCB v5 77,5; AIME 2024 89,7 |
| Qwen3-14B | 14B | no disponible en la información | no disponible en la información | Hugging Face | MMLU 84,9; LCB v5 65,2 |
| DeepSeek-R1-0528 | 671B | no disponible en la información | no disponible en la información | no disponible en la información | MMLU 89,9; AIME 2024 91,4 |
| Gemini-2.5-Flash-Thinking | no disponible | no disponible | propietaria | API | GPQA-Diamond 82,8; ArenaHard 95,7 |

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para modo *thinking*; no soporta modo no-thinking, lo que puede incrementar la latencia y el consumo de tokens en producción.
- Solo soporta inglés según la model card; no se garantiza rendimiento en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas específicas de alucinación en la información disponible.
- Sesgos conocidos: no disponible en la información proporcionada.
- La licencia NVIDIA Open Model License puede imponer restricciones para uso comercial; es necesario revisar los términos completos en el enlace oficial.
- El contexto nativo es de 32.768 tokens; para alcanzar 64K o 90K es necesario configurar YaRN manualmente en `config.json`, lo que puede afectar al rendimiento si no se ajusta correctamente.
- El modelo deriva de Qwen3-14B Base, por lo que puede heredar limitaciones del modelo base no documentadas en la información disponible.
- En SWE Verified (Agentless) obtiene 43,1, por debajo de DeepSeek-R1-0528 (57,6) y Gemini-2.5-Flash-Thinking (48,9), lo que indica margen de mejora en ingeniería de software autónoma.
- No se dispone de información sobre cuantizaciones oficiales ni sobre latencia/throughput en producción.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Nemotron-Cascade-14B-Thinking
- Informe técnico: https://arxiv.org/abs/2512.13607
- Paper YaRN: https://arxiv.org/abs/2309.00071
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Colección Nemotron-Cascade (modelos, datasets SFT y RL): https://huggingface.co/collections/nvidia/nemotron-cascade
- Modelo base Qwen3-14B Base: https://huggingface.co/Qwen/Qwen3-14B-Base
- Modelo hermano Nemotron-Cascade-8B: https://huggingface.co/nvidia/Nemotron-Cascade-8B
- Toolkit de evaluación: https://huggingface.co/nvidia/Nemotron-Cascade-14B-Thinking/blob/main/evaluation/README.md
