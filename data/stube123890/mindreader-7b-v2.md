# stube123890/MindReader-7B-v2

## Resumen

MindReader-7B-v2 es un adaptador LoRA de interpretabilidad mecanicista desarrollado por el usuario stube123890. No es un modelo de propósito general, sino un "descompilador" de circuitos neuronales: recibe metadatos de arquitectura de un circuito y su firma de activación conductual, incluyendo estadísticas de patrones de atención (`attention_pattern_stats`), y devuelve una función Python ejecutable `circuit_logic(tokens: list[str]) -> dict` que reproduce el algoritmo del circuito. Está construido sobre Qwen/Qwen2.5-Coder-7B-Instruct mediante QLoRA en 4 bits nf4.

El modelo aborda un problema concreto de la investigación en interpretabilidad: traducir circuitos causales verificados a código legible y verificable, en lugar de depender de inspección manual. La versión v2 corrige una limitación sistemática de v1, que descompilaba erróneamente las firmas de inducción y first-token-sink en tokenizadores no vistos; la inclusión de estadísticas de atención en la señal de entrenamiento eleva ambas clases al 100 % de acierto en la suite original.

El adaptador ocupa 0,2 GB y se distribuye bajo licencia MIT, con 24 descargas y ningún "like" en el momento de la consulta. Es relevante para quienes trabajan con TransformerLens y análisis de circuitos, ya que automatiza la fase de traducción de comportamiento a código ejecutable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-7B-Instruct |
| Parametros totales | 7B (modelo base); el adaptador LoRA ocupa 0,2 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Entrenado en QLoRA 4-bit nf4; el adaptador se puede fusionar sobre el base en fp16/bf16 o cuantizado |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`adapter_model.safetensors`) + tokenizer y config |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre Qwen2.5-Coder-7B-Instruct en cuantización 4-bit nf4, con LoRA de rango 16, alpha 32, dropout 0,05 y aplicado a todos los módulos de proyección. El conjunto de entrenamiento consta de 1.871 ejemplos en formato ChatML construidos a partir de 567 circuitos causalmente verificados, extraídos de 26 modelos con pesos abiertos. El entrenamiento fue de 3 épocas con learning rate 1e-4, scheduler coseno, pérdida solo en la completion, alcanzando una pérdida final de 0,034 (partiendo de 1,781) en 351 pasos y aproximadamente 4,2 horas sobre una GPU T4.

La innovación técnica principal de v2 es la incorporación de `attention_pattern_stats` a la firma de entrada del circuito. Esto aporta información discriminante que permite distinguir patrones de inducción y first-token-sink de programas de token anterior, que era el fallo sistemático de v1 en tokenizadores no vistos. Además, el autor describe un procedimiento de "Causal MCTS" en inferencia: un rollout greedy más hasta 3 rollouts muestreados, puntuados por el verificador causal y seleccionando el mejor, que mejora los resultados en Pass@4.

## Capacidades

- Generación de código Python ejecutable a partir de descripciones de circuitos neuronales.
- Descompilación de circuitos causales verificados en funciones `circuit_logic(tokens: list[str]) -> dict`.
- Identificación de tipos de circuito (induction, first-token-sink, copy_suppression, etc.).
- Razonamiento sobre metadatos de arquitectura y firmas de activación conductual.
- Soporte de estadísticas de patrones de atención como entrada discriminante.
- Integración con el ecosistema TransformerLens y flujos de interpretabilidad mecanicista.
- Formato conversacional ChatML para interacción multi-turno.
- No se documentan capacidades de tool calling, agentes autónomos, visión ni audio.

## Casos de uso

- Descompilación automática de circuitos: dado un circuito verificado en un modelo abierto, el adaptador genera la función Python que reproduce su algoritmo, reduciendo el trabajo manual de traducción en laboratorios de interpretabilidad.
- Auditoría de circuitos en modelos nuevos: al evaluar arquitecturas no vistas (Llama, Gemma, OLMo, StableLM), el modelo identifica el tipo de circuito y su comportamiento con alta fidelidad en el conjunto ciego de 40 circuitos.
- Verificación causal en pipelines de investigación: el código generado puede alimentar verificadores causales que comprueben si la función reproduce la firma de activación observada.
- Generación de documentación técnica de circuitos: convierte metadatos y estadísticas de atención en artefactos de código legibles y versionables en repositorios.
- Comparación entre tokenizadores: al corregir el fallo de v1 en firmas de inducción y first-token-sink, permite analizar circuitos en modelos con tokenizadores distintos sin reinterpretaciones erróneas.
- Reproducibilidad de hallazgos: el código ejecutable generado sirve como registro reproducible de un circuito, útil para revisión por pares y replicación de experimentos.
- Búsqueda guiada con Causal MCTS: en escenarios donde una única pasada no basta, el flujo de múltiples rollouts con verificación causal selecciona la mejor descompilación.

## Benchmarks y rendimiento

Evaluación ciega sobre 40 circuitos retenidos de 4 arquitecturas no vistas (meta-llama/Llama-3.2-1B, google/gemma-2-2b, allenai/OLMo-2-0425-1B-Instruct, stabilityai/stablelm-2-zephyr-1_6b):

| Suite | n | Contender | Exec % | Rule % | Fidelity % |
|---|---|---|---|---|---|
| Original 15 (v1 comparison) | 15 | Base Qwen2.5-Coder-7B | 100 | 100 | 100 |
| Original 15 | 15 | MindReader-7B-v2 Pass@1 | 100 | 100 | 100 |
| Original 15 | 15 | MindReader-7B-v2 + Causal MCTS Pass@4 | 100 | 100 | 100 |
| Full blind set | 40 | Base Qwen2.5-Coder-7B | 98 | 95 | 98 |
| Full blind set | 40 | MindReader-7B-v2 Pass@1 | 98 | 95 | 98 |
| Full blind set | 40 | MindReader-7B-v2 + Causal MCTS Pass@4 | 100 | 98 | 100 |

Referencia de v1 en la suite de 15 circuitos Llama/Gemma: ejecución 100 %, identificación de regla 53 % (baseline 0 %), fidelidad conductual 53 % (baseline 20 %). La única regla no identificada por ningún contender en el conjunto ciego es copy_suppression (n=1), reproducida conductualmente con fidelidad 1,0 pero etiquetada como induction. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base Qwen2.5-Coder-7B-Instruct. En 4-bit nf4, aproximadamente 4-5 GB; en fp16/bf16, en torno a 14-16 GB. El adaptador en sí ocupa 0,2 GB.
- GPU recomendadas: el entrenamiento se realizó en una T4 (16 GB). Para inferencia en fp16 se recomienda al menos una RTX 4090 (24 GB) o A100/H100; en 4-bit cabe en GPUs consumer de 8-12 GB.
- Cabe en GPU consumer: sí, en cuantización 4-bit en tarjetas de 8 GB o más; en fp16 requiere 16 GB o más.
- Opciones de despliegue: PEFT sobre el modelo base con Transformers; el adaptador puede fusionarse y servirse con vLLM o TGI si se convierte a un formato compatible. No se documenta soporte nativo de llama.cpp u Ollama para el adaptador.
- Latencia y throughput: no disponibles. El entrenamiento reportado fue de 4,2 horas en T4 para 351 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MindReader-7B-v2 | 7B (adaptador LoRA) | No disponible | Descompilación de circuitos de interpretabilidad | MIT | Hugging Face (24 descargas) |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | No disponible | Generación de código y texto general | No disponible en la informacion | Hugging Face |
| MindReader-7B-v1 | 7B (adaptador LoRA) | No disponible | Descompilación de circuitos (versión previa) | No disponible | Referenciado por el autor |

No se conocen modelos públicos comparables especializados en descompilación de circuitos neuronales con verificación causal. El modelo base Qwen2.5-Coder-7B-Instruct sirve como referencia de rendimiento en la evaluación ciega, con resultados muy próximos en Pass@1 y ventaja del adaptador solo con Causal MCTS Pass@4.

## Limitaciones y advertencias

- El modelo está especializado en una tarea muy concreta (descompilación de circuitos) y no es adecuado como modelo de propósito general.
- La única regla no identificada en el conjunto ciego es copy_suppression (n=1), etiquetada erróneamente como induction pese a reproducir el comportamiento con fidelidad 1,0.
- El conjunto de evaluación ciega es pequeño (40 circuitos de 4 arquitecturas), por lo que la generalización a otras familias de modelos no está garantizada.
- Riesgo de alucinación en la generación de código: aunque la tasa de ejecución es alta (98-100 %), la corrección semántica de la regla identificada no es perfecta (95-98 %).
- No se documentan sesgos conocidos ni evaluación multilingüe; los idiomas soportados no están disponibles.
- La licencia MIT permite uso comercial, pero el modelo base Qwen2.5-Coder-7B-Instruct tiene su propia licencia que debe verificarse por separado.
- El adaptador requiere cargar el modelo base completo, lo que añade requisitos de VRAM y complejidad de despliegue frente a un modelo autónomo.
- La evaluación se realizó sobre circuitos extraídos de modelos con pesos abiertos; su aplicabilidad a modelos propietarios o cerrados no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/stube123890/MindReader-7B-v2
- Repositorio de código y proyecto: https://github.com/stube123890-hue/MindReader
- Dataset: https://huggingface.co/datasets/stube123890/MindReader-10k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
