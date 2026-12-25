# nzxt20/altron-14b

## Resumen

Altron 14B es un ajuste fino (LoRA) de Qwen3-14B desarrollado por el equipo del proyecto Altron, orientado a funcionar como el "cerebro" local de un asistente de voz personal para macOS. El modelo se entrenó íntegramente con MLX sobre hardware Apple y únicamente con datos abiertos, y está pensado para responder de forma breve y directa en ruso, uzbeko o inglés según el idioma de la pregunta.

Con 14,77 mil millones de parámetros y una ventana de contexto heredada de Qwen3-14B, el modelo se distribuye en cuantizaciones Q4 (GGUF para Ollama, ~11,6 GB) y MLX 4-bit (~8,3 GB), lo que permite ejecutarlo en Macs con 16 GB de RAM o más. Su relevancia radica en ser un ejemplo de ajuste fino reproducible y auditable (receta LoRA pública, dataset documentado con licencias) para asistentes de voz locales y multilingües, sin dependencia de APIs en la nube.

La ficha se basa en la información pública disponible en Hugging Face; los datos no presentes en la model card se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-14B, ajuste LoRA) |
| Parametros totales | 14.768.307.200 (14,77 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-14B; el entrenamiento usó max length 768) |
| Tipos de cuantizacion | Q4_K_M (GGUF), MLX 4-bit, MLX 8-bit (variante q8 separada) |
| Idiomas soportados | ruso (ru), uzbeko (uz), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), GGUF (Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-14B (Apache-2.0) y se ajusta mediante LoRA de rango 32, escala 2.0, aplicado a las proyecciones q/k/v/o y mlp.down_proj en las 40 capas del transformer. El entrenamiento se realizó con `mlx_lm lora` sobre Qwen3-14B en cuantización q8, con learning rate 1e-4 (cosine), batch 2 y longitud máxima 768 tokens; el mejor checkpoint por pérdida de validación se fusionó a mitad de fuerza (escala 1.0). El script de entrenamiento es público (`tools/own_brain_public.py` en el repositorio de Altron).

El dataset de entrenamiento (aproximadamente 4.450 filas) combina tareas de razonamiento de BIG-bench resueltas y verificadas por Qwen3-14B local (~700 filas), TruthfulQA (~260), pares de preguntas y respuestas de Wikipedia en ruso (~1800), pares de frases uzbeko-ruso de Tatoeba (~370), instrucciones de código de self-oss-instruct-sc2 y OpenCodeInstruct (~370), respuestas de modelos docentes abiertos (~300), Q&A general de Qwen3-8B (~100) e identidad y comandos de voz del proyecto Altron (~550). No se usaron datos personales ni salidas de modelos propietarios (Claude, GPT, Gemini, Grok). No se menciona RLHF ni DPO; el ajuste es supervisado.

## Capacidades

- Generación de texto conversacional en estilo de asistente de voz: respuestas breves y directas.
- Razonamiento aritmético y lógico (el autor reporta 34/35 en aritmética y 26/28 en lógica en su benchmark interno).
- Multilingüe limitado a ruso, uzbeko e inglés, con cambio de idioma según el idioma de la pregunta (uzbeko a preguntas en uzbeko, inglés a preguntas en inglés).
- Instrucciones de código (entrenado con datasets de instrucciones de código).
- Identidad y comandos de voz específicos del asistente Altron.
- Conocimiento factual derivado de Wikipedia en ruso.
- Tool calling / function calling: no disponible (no se menciona en la model card).
- Modo de razonamiento extendido (thinking): no disponible.
- Capacidades de visión o audio: no disponible (el modelo es solo de texto; el asistente de voz externo gestiona el audio).

## Casos de uso

- Asistente de voz local en macOS: el modelo actúa como cerebro de Altron, procesando transcripciones de voz y generando respuestas breves en ruso, uzbeko o inglés, ejecutándose en local con Ollama o MLX en Macs con 16 GB o más de RAM.
- Atención al cliente en ruso o uzbeko: conversaciones multi-turno con respuestas concisas y cambio automático de idioma según el usuario, adecuado para mercados de Asia Central donde escasean modelos ajustados a esas lenguas.
- Traducción y asistencia bilingüe uzbeko-ruso: el entrenamiento con pares de Tatoeba permite apoyar tareas de traducción o mediación lingüística entre ambos idiomas en entornos locales.
- Automatización de tareas de razonamiento verificable: con entrenamiento específico en tareas de BIG-bench y TruthfulQA, es utilizable en flujos donde se necesita razonamiento aritmético y lógico con respuestas auditables, por ejemplo validación de cálculos sencillos en pipelines internos.
- Generación de código asistida en local: las instrucciones de código de los datasets de BigCode y NVIDIA permiten usarlo como asistente de programación offline en entornos sin conexión, integrado vía Ollama.
- Prototipado de asistentes personales con aprendizaje local: la variante MLX 4-bit está pensada para "aprendizaje nocturno" local en el proyecto Altron, sirviendo de base para experimentos de personalización continua en el dispositivo.
- Educación y consulta factual en ruso: el conocimiento extraído de Wikipedia en ruso permite responder preguntas generales en ese idioma en entornos sin acceso a internet.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en el mismo Mac con juez local `qwen3:14b` (escala 0-10 por respuesta), sin preguntas de benchmark en el conjunto de entrenamiento:

| Modelo | Benchmark general (232 preguntas, /2320) | Benchmark de lógica (114 tareas, /1140) |
|---|---|---|
| Qwen3-14B base (Ollama `qwen3:14b`) | no disponible | 968 (85%) |
| altron-14b (build privada del autor, r2h) | 1742 | 969 (85%) |
| altron-14b Q8 | no disponible | 982 (86%), 94/114 resueltas |
| altron-14b Q4 | 1754 | 997 (87%) — aritmética 34/35, lógica 26/28, crítica 23/26, creativa 11/25 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son evaluaciones internas del autor con un juez LLM local y deben interpretarse con cautela.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M GGUF ocupa aproximadamente 11,6 GB en disco y está optimizado para Macs con 16 GB de RAM o más; MLX 4-bit ocupa unos 8,3 GB; existe una variante Q8 (nzxt20/altron-14b-q8) para Macs con 32 GB o más.
- GPU recomendadas: el desarrollo y la inferencia se orientan a Apple Silicon (MLX) y a Ollama en macOS; no se especifican GPUs NVIDIA en la model card.
- ¿Cabe en GPU consumer? Por tamaño (14,77 B) y cuantización Q4 (~11,6 GB), encaja en GPUs con 16 GB o más de VRAM (por ejemplo RTX 4080/4090), aunque el autor no reporta pruebas en esas plataformas.
- Opciones de despliegue: Ollama (con el `Modelfile` incluido), MLX (`mlx_lm`), y GGUF en general (llama.cpp). No se menciona vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Altron 14B | 14,77 B | no disponible | Lógica 87% (bench interno del autor) | Apache-2.0 | Hugging Face (GGUF Q4, MLX 4-bit, variante Q8) |
| Qwen3-14B (base) | 14 B | no disponible | Lógica 85% (mismo bench interno) | Apache-2.0 | Hugging Face, Ollama |
| Qwen3-8B | 8 B | no disponible | no disponible | Apache-2.0 | Hugging Face, Ollama |
| Altron 14B Q8 | 14,77 B | no disponible | Lógica 86% (mismo bench interno) | Apache-2.0 | Hugging Face (repo separado) |

La comparación se limita a la familia Qwen3 y a la variante Q8 del propio modelo, porque la model card no ofrece referencias a otros modelos ajustados para asistentes de voz multilingües.

## Limitaciones y advertencias

- Riesgo de alucinación: el autor advierte que el modelo "puede equivocarse" y que, si se le pregunta por el usuario, puede inventar detalles (ciudad, teléfono); no tiene acceso a datos del usuario salvo que la memoria de Altron se los proporcione.
- Conocimiento desactualizado: puede fallar especialmente en eventos recientes y cifras exactas.
- Estilo de respuesta: es un modelo de estilo asistente de voz, por lo que las respuestas son cortas; no es adecuado para tareas que requieran desarrollos extensos.
- Contexto e idiomas: solo ruso, uzbeko e inglés; no se documenta la longitud de contexto efectiva tras el ajuste.
- Licencia: los pesos son Apache-2.0, pero el conocimiento derivado de Wikipedia en ruso es CC BY-SA 4.0; si se redistribuye el dataset hay que mantener atribución y la misma licencia.
- Evaluación interna: los benchmarks publicados usan un juez LLM local y preguntas propias, no suites estándar; la comparabilidad con otros modelos es limitada.
- Entrenamiento con datos generados por modelos abiertos (Qwen3, Nemotron): puede heredar sesgos de esos modelos docentes.
- Uso en producción: el autor no reporta pruebas de latencia, throughput ni estabilidad en servidores; el foco es uso local en macOS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nzxt20/altron-14b
- Variante Q8: https://huggingface.co/nzxt20/altron-14b-q8
- Repositorio del proyecto Altron: https://github.com/Nzxt20/altron
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Dataset BIG-bench: https://github.com/google/BIG-bench
- Dataset TruthfulQA: https://github.com/sylinrl/TruthfulQA
- Dataset self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Tatoeba: https://tatoeba.org
- Wikipedia en ruso: https://ru.wikipedia.org
