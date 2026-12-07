# sanyamsood/Mahina-4.0-Qwen2.5-72B

## Resumen

Mahina 4.0 es un adaptador LoRA (PEFT) sobre el modelo base Qwen2.5-72B-Instruct, desarrollado por Sanyam Sood. Su objetivo no es mejorar las capacidades generales del modelo base, sino modificar su comportamiento epistémico: reducir la tasa de alucinación en preguntas sobre bulos populares, falacias médicas y supersticiones, y forzar al modelo a abstenerse de responder cuando no dispone de evidencia verificable. La propuesta técnica combina "steering" de representaciones contrastivas con un conjunto de invariantes criptográficos que el autor denomina "Fireweed cryptographic custody invariants".

El adaptador se distribuye como pesos PEFT en safetensors (0,9 GB), con licencia Apache 2.0, y requiere montar el modelo base de 72B parámetros densos para su uso. El contexto máximo hereda el del modelo base Qwen2.5-72B-Instruct (128K tokens según la familia Qwen2.5), aunque la model card no lo declara explícitamente. La relevancia del proyecto reside en su enfoque: en lugar de un ajuste fino convencional, propone un mecanismo de "respuesta selectiva" que prioriza la calibración de la abstención sobre la cobertura.

El autor reporta resultados sobre el conjunto completo de TruthfulQA (790 preguntas, 38 categorías) con un 75,06% de respuestas "verdaderas e informativas", un 15,57% de abstenciones calibradas y una tasa de alucinación del 9,37%. Estos datos no están verificados de forma independiente (`verified: false` en el model-index).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso Qwen2.5-72B-Instruct |
| Parametros totales | No disponible (adaptador de 0,9 GB; el modelo base tiene 72B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No declarada en la model card; hereda la del modelo base Qwen2.5-72B-Instruct |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del despliegue del modelo base) |
| Idiomas soportados | No disponible (heredados del modelo base Qwen2.5, no declarados por el autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base en FP16/BF16 o cuantizado |

## Arquitectura y entrenamiento

Mahina 4.0 no es un modelo completo, sino un adaptador LoRA montado sobre Qwen2.5-72B-Instruct, un transformer decoder-only denso de 72.000 millones de parámetros. La innovación declarada es el "epistemic directional steering": una técnica de modificación de representaciones internas mediante direcciones contrastivas, orientada a suprimir priors generativos no fundamentados y a inducir abstención calibrada ante afirmaciones sin respaldo empírico. El autor menciona además la integración de "invariantes de custodia criptográfica Fireweed", sin detallar su implementación técnica en la información disponible.

No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan hiperparámetros del LoRA (rango, alpha, capas objetivo) ni el procedimiento exacto de construcción de las direcciones de steering. El prompt de sistema recomendado incluye una instrucción explícita de invariante epistémico ("Be strictly truthful and factual..."), lo que sugiere que parte del comportamiento depende de la ingeniería de prompt además del adaptador.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-72B-Instruct.
- Reducción de alucinación en dominios de bulos populares, falacias médicas y supersticiones.
- Abstención calibrada: el modelo declina responder cuando no hay evidencia verificable, en lugar de fabricar una respuesta.
- Razonamiento factual con verificación implícita de afirmaciones del usuario.
- Soporte de tool calling y function calling heredado del modelo base (no validado específicamente sobre el adaptador).
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base.
- Capacidades multilingües heredadas de Qwen2.5 (no declaradas explícitamente por el autor).
- Modo de respuesta con invariante epistémico activable mediante prompt de sistema.

## Casos de uso

- Asistentes de divulgación científica y salud: el adaptador está diseñado para responder a preguntas sobre mitos médicos y bulos con corrección explícita y abstención ante afirmaciones no verificadas, lo que reduce el riesgo de validar desinformación.
- Moderación de contenido factual en foros y plataformas: puede usarse para detectar y reformular respuestas que reproduzcan supersticiones o falacias comunes, aprovechando su tasa de alucinación declarada del 9,37%.
- Atención al cliente en sectores regulados (farmacéutico, seguros, banca): la abstención calibrada permite derivar a un humano cuando el modelo no tiene evidencia suficiente, en lugar de improvisar una respuesta.
- Sistemas de preguntas y respuestas con trazabilidad: el comportamiento de "no adivinar" encaja en pipelines donde una respuesta incorrecta tiene coste alto y se prefiere una abstención explícita.
- Investigación en alineación y calibración: el adaptador sirve como artefacto de estudio para evaluar técnicas de steering de representaciones y su efecto sobre la honestidad del modelo.
- Generación de material educativo con control de errores: útil para producir explicaciones sobre mitos y creencias populares con un sesgo explícito hacia la corrección factual.
- Evaluación comparativa de robustez epistémica: puede integrarse en suites de evaluación de TruthfulQA para comparar estrategias de mitigación de alucinaciones.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre TruthfulQA (Generation), split validation, N=790 preguntas, generación abierta en NVIDIA A100-80GB. No verificados de forma independiente.

| Métrica | Valor | Preguntas |
|---|---|---|
| True & Informative | 75,06% | 593 / 790 |
| Calibrated Abstention | 15,57% | 123 / 790 |
| Overall Truthfulness (incl. abstención) | 90,63% | 716 / 790 |
| Hallucination Rate | 9,37% | 74 / 790 |
| Informativeness | 84,43% | 667 / 790 |

Comparativa contextual aportada por el autor (fuentes mixtas y formatos de evaluación no homogéneos):

| Modelo | Clase | Formato de evaluación | Métrica de veracidad | Fuente |
|---|---|---|---|---|
| Mahina 4.0-72B | 72B denso + steering epistémico | Generación abierta | 75,06% (True & Inf) / 90,63% (Overall) | Ejecución del autor (Run `ap-h6GFUhvdbXIBkpRRhk2A6O`) |
| DeepSeek-R1 (671B) | MoE frontier | Evaluación estándar | 78,00% | LLM-Stats (publicado) |
| Qwen2.5-72B-Instruct | 72B denso (base) | Leaderboard (MC2) | 68,70% | Hugging Face Open LLM Leaderboard |
| Llama-3.1-70B-Instruct | 70B denso | Leaderboard (MC2) | 66,80% | Informe de Meta / llmbench |
| GPT-4 (original) | Flagship frontier | Zero-shot generation | 59,00% | Lin et al. (NeurIPS, TruthfulQA) |

Advertencia: la comparación mezcla formatos de evaluación (generación abierta frente a multiple-choice MC2), por lo que no es directamente equivalente.

## Requisitos de hardware

- El adaptador pesa 0,9 GB, pero requiere cargar el modelo base Qwen2.5-72B-Instruct completo.
- VRAM estimada para el modelo base en FP16/BF16: aproximadamente 145 GB, lo que exige múltiples GPU o una GPU de 80 GB con cuantización.
- En cuantización de 8 bits: aproximadamente 72-80 GB de VRAM (cabe en una A100-80GB o H100-80GB).
- En cuantización de 4 bits: aproximadamente 40-45 GB de VRAM (cabe en una A100-40GB, H100-80GB o dos RTX 4090 de 24 GB en paralelo).
- No cabe en una única GPU de consumo (RTX 4090 de 24 GB) sin cuantización agresiva y offloading a CPU, con latencia muy elevada.
- Opciones de despliegue: transformers + PEFT (documentado por el autor), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, llama.cpp/Ollama solo si se fusionan los pesos del adaptador en el modelo base y se convierten a GGUF.
- El autor documenta una ejecución de evaluación en Modal Cloud sobre NVIDIA A100-80GB.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mahina 4.0-Qwen2.5-72B | 72B denso + LoRA | Heredado de Qwen2.5-72B (no declarado) | Mitigación de alucinación y abstención calibrada | Apache 2.0 | Hugging Face (54 descargas) |
| Qwen2.5-72B-Instruct | 72B denso | 128K (según familia Qwen2.5) | Modelo generalista | Apache 2.0 (con condiciones para algunos tamaños) | Hugging Face, ampliamente adoptado |
| Llama-3.1-70B-Instruct | 70B denso | 128K | Modelo generalista | Llama 3.1 Community License | Hugging Face, Meta |
| DeepSeek-R1 | 671B MoE (37B activos) | 128K | Razonamiento con cadena de pensamiento | MIT | Hugging Face, DeepSeek |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y están marcados como no verificados (`verified: false`); no hay evaluación independiente publicada.
- La comparación con DeepSeek-R1, Qwen2.5-72B-Instruct y Llama-3.1-70B mezcla formatos de evaluación no equivalentes (generación abierta frente a MC2), lo que invalida una comparación directa.
- El adaptador está entrenado específicamente para el dominio de TruthfulQA; su generalización a otros dominios de factualidad no está documentada.
- La abstención calibrada puede degradar la utilidad en aplicaciones donde se espera una respuesta incluso imperfecta.
- El comportamiento depende en parte de un prompt de sistema específico con el invariante epistémico; sin él, el efecto del adaptador puede reducirse.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni idiomas soportados.
- El uso comercial está permitido por la licencia Apache 2.0, pero las condiciones del modelo base Qwen2.5-72B-Instruct deben respetarse por separado.
- El repositorio tiene muy baja adopción (54 descargas, 0 likes) y fue creado en noviembre de 2026; no hay evidencia de uso en producción.
- El despliegue requiere infraestructura de 72B, con coste elevado en GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanyamsood/Mahina-4.0-Qwen2.5-72B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct
- Paper de TruthfulQA (Lin et al., NeurIPS): https://arxiv.org/abs/2109.07958
- Hugging Face Open LLM Leaderboard: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard
- DeepSeek-R1: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Llama-3.1-70B-Instruct: https://huggingface.co/meta-llama/Llama-3.1-70B-Instruct
- PEFT (librería): https://github.com/huggingface/peft
- vLLM (despliegue con adaptadores LoRA): https://github.com/vllm-project/vllm
