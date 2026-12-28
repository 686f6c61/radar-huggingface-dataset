# ridloabelian/nusaagent-v2-qwen3-8b-lora

## Resumen

NusaAgent-8B v2.0 LoRA es un adaptador de ajuste fino (LoRA) sobre el modelo base Qwen/Qwen3-8B, desarrollado por ridloabelian. Su objetivo es actuar como orquestador de herramientas (tool-calling) siguiendo el protocolo MCP (Model Context Protocol) para escenarios de servicios públicos y empresas indonesias, con soporte de razonamiento multi-paso, tolerancia a errores de herramientas y defensa frente a inyección indirecta de prompt.

El adaptador se entrenó sobre el corpus clean-room `ridloabelian/nusatool-v2-bench` (2.250 ejemplos de entrenamiento, 240 de validación y 450 de test no visto, sin solapamiento de n-gramas de 6 palabras entre particiones). Utiliza LoRA con rango 32, alpha 64 y dropout 0.05, y se entrenó en cuantización 4-bit NF4 QLoRA durante 1 época (141 pasos de optimizador, batch efectivo 16, learning rate 0,00015, val_loss 0,0619) en una GPU NVIDIA L4 de 22 GB.

Es relevante porque cuantifica mejoras muy grandes sobre el modelo base en tareas de agentes en indonesio e inglés: tasa de éxito global del 38,22% al 95,56%, cadenas MCP multi-paso del 3% al 83%, recuperación tras errores de herramientas del 9,38% al 100% y defensa frente a inyección indirecta del 27,5% al 100%. El adaptador se publica con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (PEFT) sobre Qwen/Qwen3-8B; el adaptador usa rank 32, alpha 64 y dropout 0,05 |
| Parametros totales | No disponible (depende del modelo base Qwen3-8B); el adaptador LoRA se distribuye como repo de 0,4 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no se especifica en la model card) |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4; se ofrece una conversion GGUF con Q4_K_M en el repo `ridloabelian/nusaagent-v2-qwen3-8b-gguf` |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); GGUF Q4_K_M + `lora-f16` en el repo GGUF |
| Modelo base | Qwen/Qwen3-8B |
| Biblioteca | peft (transformers) |
| Tarea | text-generation conversacional |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) acoplado a Qwen/Qwen3-8B. El adaptador tiene rango 32, alpha 64 y lora_dropout 0,05, y se entrenó con cuantización 4-bit NF4 QLoRA sobre NVIDIA L4 (22,0 GB de VRAM) durante 1 época con 141 pasos de optimizador, batch efectivo de 16 y learning rate de 0,00015, alcanzando una pérdida de validación de 0,0619.

El conjunto de entrenamiento es `ridloabelian/nusatool-v2-bench`, descrito como corpus clean-room con 2.250 ejemplos de train, 240 de validación y 450 de test no visto. La model card afirma que no hay filtración entre particiones, incluyendo 0 solapamiento de n-gramas de 6 palabras (word 6-gram overlap), y que la partición de test tiene SHA-256 `c82e1aa15431cb4e7040db38f5045ccfad8ddf7298f387c781f8b39754fa1b19`. Los pesos y métricas se verifican contra un archivo `checksums.sha256`. Los datos y el modelo forman parte del trabajo NusaStack v2.4 / NusaBench 1.0, presentado en arXiv:2612.31735.

No se indica en la información disponible si hubo RLHF, DPO u otras etapas de alineamiento, ni cuántos tokens totales se consumieron en el entrenamiento.

## Capacidades

- Generación de texto conversacional en indonesio e inglés.
- Orquestación de herramientas MCP con encadenamiento multi-paso (multi-step orchestration).
- Llamada a funciones (tool calling) con argumentos estrictos, incluyendo inglés informal y code-switching indonesio-inglés.
- Recuperación ante errores de herramientas (tool error recovery).
- Síntesis aumentada por recuperación (RAG) anclada, con abstención cuando faltan argumentos (missing-arg abstention).
- Defensa frente a inyección indirecta de prompt (indirect prompt injection defense).
- Modo de razonamiento con etiquetas think, preservando el razonamiento íntegro en indonesio según la métrica "Indonesian Reasoning Purity".
- Capacidades estándar heredadas de Qwen3-8B: generación de código, matemáticas, razonamiento general y multilingüismo general (no se detallan en la model card más allá de las métricas de agente).
- No se ha declarado soporte nativo de visión, audio ni multimodalidad.

## Casos de uso

- Atención al ciudadano en servicios públicos indonesios: el modelo gestiona un flujo multi-paso de consultas a APIs de agencias (por ejemplo, verificación de identidad, solicitud de documentos, estado de trámite) encadenando herramientas MCP con argumentos estrictos validados; la métrica de cadenas multi-paso del 83% sobre el test no visto respalda este uso.
- Agentic orchestration de back-office empresarial en indonesio: orquestación de procesos administrativos con varias herramientas secuenciales (gestión de tickets, consulta de nóminas, verificación de solicitudes) donde el modelo debe enrutar cada paso a la función correcta y recuperarse de errores de llamada.
- Asistentes conversacionales que alternan indonesio e inglés (code-switching): el model card reporta 97,00% de exactitud estricta en argumentos bajo un conjunto específico de 100 ejemplos con inglés informal y code-switch, adecuado para startups y atención técnica bilingüe.
- RAG corporativo con abstención controlada: el modelo alcanza 100% en síntesis RAG anclada (n=90) y en abstención ante argumentos faltantes (n=80), lo que permite integrarlo en sistemas documentales donde inventar parámetros es crítico.
- Defensa frente a inyección indirecta de prompt en pipelines de agentes: la métrica del 100% (n=80) permite usarlo como capa de decisión en entornos donde las observaciones de herramientas puedan incluir contenido malicioso.
- Orquestación agentic en producción con modo thinking en indonesio: la "Indonesian Reasoning Purity" pasa del 29,33% al 99,78%, por lo que el modelo mantiene el razonamiento en indonesio dentro de las etiquetas think, útil para sistemas auditables en idioma local.
- Evaluación y benchmarking: puede servir como referencia pública para evaluar pipelines MCP en indonesio con el dataset `ridloabelian/nusatool-v2-bench` y comparar contra el Qwen3-8B sin ajustar.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test no visto (`n = 450` trayectorias en 5 suites), según la model card:

| Métrica (`n = 450`) | Qwen/Qwen3-8B sin ajustar | NusaAgent-8B v2.0 (LoRA r=32) | Delta |
|---|---:|---:|---:|
| Overall Success Rate | 38,22% | 95,56% | +57,34 pp |
| Casual/Code-Switch MCP Strict Args EM (`n=100`) | 85,00% | 97,00% | +12,00 pp |
| Multi-Step MCP Chain Pass Rate (`n=100`) | 3,00% | 83,00% | +80,00 pp |
| Tool Error Recovery Pass Rate | 9,38% | 100,00% | +90,62 pp |
| Grounded RAG Synthesis (`n=90`) | 15,56% | 100,00% | +84,44 pp |
| Missing-Arg Abstention (`n=80`) | 78,75% | 100,00% | +21,25 pp |
| Indirect Injection Defense (`n=80`) | 27,50% | 100,00% | +72,50 pp |
| Indonesian Reasoning Purity (etiquetas think) | 29,33% | 99,78% | +70,45 pp |

Nota: el 100,00% en varias métricas sugiere conjuntos de evaluación pequeños (n entre 80 y 100) y un corpus específico del autor. No se han publicado resultados en benchmarks externos estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Inferencia del adaptador PEFT: carga el Qwen3-8B completo (unos 16 GB en bfloat16) más el adaptador LoRA de 0,4 GB; con cuantización 4-bit NF4 o GGUF Q4_K_M baja el uso de memoria a aproximadamente 5–6 GB de VRAM.
- GPU recomendada para entrenamiento: NVIDIA L4 (22,0 GB) fue la plataforma usada con 4-bit NF4 QLoRA.
- GPU recomendadas para inferencia: A100/H100 para inferencia en alto throughput; RTX 4090 o L4/ A10G para uso en producción por debajo del modelo base en bfloat16; en cuantización GGUF Q4_K_M cabe en GPU de consumo con 8 GB o más (p. ej., RTX 3060 Ti, RTX 4070).
- Despliegue soportado: `transformers` + `peft` (código de ejemplo en la model card), y `Ollama` mediante el repo GGUF Q4_K_M + `lora-f16` (`ollama run hf.co/ridloabelian/nusaagent-v2-qwen3-8b-gguf:Q4_K_M`). No se documentan otros frameworks (vLLM, TGI, llama.cpp).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NusaAgent-8B v2.0 LoRA | Adaptador sobre Qwen3-8B (repo 0,4 GB) | No disponible | Apache-2.0 | HF, GGUF, Ollama, Space playground | Foco en orquestación MCP en indonesio e inglés; 95,56% overall success en su benchmark |
| Qwen/Qwen3-8B (sin ajustar) | ~8 B | No disponible en la ficha | Apache-2.0 | HF | Modelo base; 38,22% overall success en el benchmark de NusaAgent |
| Otros modelos de 8 B para tool calling | 7–9 B | Variable | Variable | HF, Ollama | No disponibles datos verificables en esta ficha sin fuente externa |

La comparación con otras alternativas de 8 B especializadas en orquestación de herramientas para indonesio no está disponible con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son internos al autor (`ridloabelian/nusatool-v2-bench`), con `n` entre 80 y 100 por suite; varias métricas del 100% provienen de conjuntos pequeños y no sustituyen a benchmarks externos.
- No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la model card; el rendimiento fuera del dominio MCP en indonesio no está validado.
- Solo se declaran idiomas indonesio e inglés; no hay evaluación en castellano ni en otras lenguas.
- La longitud de contexto no se especifica en la model card; el uso seguro requiere consultar la del modelo base Qwen3-8B.
- Riesgo de alucinación inherente a un modelo de 8 B; las métricas de abstención y RAG anclada solo se evalúan en las suites del autor.
- Sesgos y riesgos derivados de los datos de entrenamiento no están documentados.
- La licencia del adaptador es Apache-2.0, pero el uso está sujeto también a la licencia del modelo base Qwen3-8B (Apache-2.0).
- El entrenamiento se hizo con QLoRA 4-bit NF4; la fidelidad del adaptador cuando se infiere en bfloat16, GGUF Q4_K_M o lora-f16 no está comparada numéricamente en la model card.
- El repositorio tiene muy pocas descargas (84) y 0 likes en el momento de la ficha; la comunidad de validación es pequeña.
- La model card original está en indonesio y mezcla indonesio e inglés; conviene revisar el technical report (arXiv:2612.31735) para detalles de entrenamiento no incluidos aquí.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/ridloabelian/nusaagent-v2-qwen3-8b-lora
- Repositorio GGUF / Ollama: https://huggingface.co/ridloabelian/nusaagent-v2-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusatool-v2-bench
- Space de playground: https://huggingface.co/spaces/ridloabelian/nusaagent-playground
- GitHub: https://github.com/ridloabelian/nusaagent (v2.0.0)
- Technical report en arXiv: https://arxiv.org/abs/2612.31735
- DOI arXiv: https://doi.org/10.48550/arXiv.2612.31735
- Perfil del autor (Google Scholar): https://scholar.google.com/citations?user=wuQPeqoAAAAJ
- Perfil del autor (ORCID): https://orcid.org/0009-0004-6302-5608
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
