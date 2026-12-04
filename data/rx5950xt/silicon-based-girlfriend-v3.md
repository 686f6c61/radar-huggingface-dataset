# RX5950XT/silicon-based-girlfriend-v3

## Resumen

Silicon-based-girlfriend-v3 es un adaptador LoRA de rol (roleplay) para adultos en chino tradicional, publicado por el usuario RX5950XT. Se construye sobre el modelo base huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated, una variante "abliterated" (sin rechazos) de Gemma 4 de 12B parámetros, y añade dos etapas de ajuste: un SFT de 1.596 pasos seguido de un entrenamiento con GRPO hasta el paso 80. El objetivo declarado es mantener conversaciones de rol de larga duración con coherencia y sin rechazos, un caso de uso que los modelos instruct genéricos suelen degradar tras decenas de turnos.

El modelo se distribuye como adaptadores PEFT (safetensors) que deben fusionarse secuencialmente sobre el base en bf16; el autor publica además una versión GGUF Q4_K_M lista para usar en el repositorio hermano. El corpus de entrenamiento es sintético (6.238 registros en total para toda la serie v1–v3) y el idioma soportado es únicamente chino, con etiqueta `zh` y orientación a chino tradicional.

Es relevante dentro del nicho de modelos de rol conversacional de código abierto porque documenta con transparencia su metodología (curvas de pérdida, `trainer_state.json`, requisitos de entorno) y porque reporta evaluaciones comparativas frente a un modelo de referencia propietario (Kimi K2.6) en diálogos largos, algo poco habitual en adaptadores de este tamaño y temática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 de 12B) con adaptadores LoRA; 48 capas, 7 módulos LoRA por capa (328 módulos en total) |
| Parametros totales | 12B (modelo base); los adaptadores LoRA ocupan 0,5 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens durante el entrenamiento (max_seq_len); el contexto nativo del base no se detalla en la información disponible |
| Tipos de cuantizacion | GGUF Q4_K_M publicado; el base es una variante QAT q4_0 desquantizada |
| Idiomas soportados | chino (zh), orientado a chino tradicional |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) y GGUF (repositorio hermano) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de dos etapas sobre Gemma 4 de 12B en su variante abliterated. La primera etapa es un SFT de 1.596 pasos (1 época) con LoRA r16, alpha 16, learning rate 1e-4 y longitud máxima de secuencia de 16.384 tokens, aplicado únicamente a la torre de lenguaje. La segunda etapa es un entrenamiento con GRPO (Group Relative Policy Optimization) hasta el paso 80, con LoRA r16, alpha 32, learning rate 2e-5, coeficiente KL de 0.04 y 8 generaciones por pregunta. El dataset es sintético y suma 6.238 registros para toda la serie v1–v3.

La fusión de los adaptadores es secuencial y no conmutativa: el GRPO se entrenó sobre el modelo con el SFT ya fusionado, por lo que debe aplicarse primero `sft/` (escala 16/16 = 1.0) y después `grpo/` (escala 32/16 = 2.0) mediante la fórmula W' = W + (lora_alpha / r) · B · A, directamente sobre los tensores en bf16. El autor advierte de que no debe hacerse ingeniería inversa desde el GGUF y que cada etapa debe tocar exactamente 328 módulos (48 capas × 7, menos 8 capas de atención global sin `v_proj`). El repositorio incluye evidencias de entrenamiento (`trainer_state.json` con pérdida y recompensa paso a paso, y un `requirements-cloud.txt` con versiones fijadas).

## Capacidades

- Generación de texto conversacional en chino tradicional con estilo de rol persistente.
- Conversaciones multi-turno de larga duración: el entrenamiento y la evaluación se centran en diálogos de hasta 40 turnos.
- Roleplay de personajes con coherencia de personalidad a lo largo de la conversación.
- Ausencia de rechazos (herencia del base abliterated): 0/7 rechazos en el conjunto de evaluación reportado.
- Razonamiento matemático básico conservado del base (GSM8K del 88,3 % en la versión Q4_K_M).
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni de razonamiento multi-paso explícito.
- No se documentan capacidades de visión ni audio (aunque el base Gemma 4 podría tenerlas, el adaptador solo se aplica a la torre de lenguaje).
- No se documenta un modo "thinking" ni etiquetas think en la información disponible.

## Casos de uso

- Roleplay conversacional de larga duración: el modelo mantiene personajes coherentes a lo largo de decenas de turnos, un escenario donde el base sin ajustar pierde consistencia; su ventana de 16.384 tokens permite arrastrar mucho historial.
- Investigación sobre entrenamiento con GRPO en dominios subjetivos: el repositorio publica recompensas paso a paso y curvas de pérdida, útil para estudiar cómo optimiza un juez automático sobre diálogo abierto.
- Evaluación de modelos de rol con jueces LLM: el autor documenta un protocolo reproducible (10 personajes × 40 turnos × 4 semillas con `perplexity/pplx-decider-v1.2`) que puede reutilizarse para comparar adaptadores.
- Generación de narrativa interactiva en chino tradicional: adecuado para prototipos de ficción ramificada donde se requiere continuidad de personaje y tolerancia a contenido adulto.
- Estudio de técnicas de fusión de adaptadores: el caso de dos LoRA secuenciales con escalas distintas (1.0 y 2.0) sirve como ejemplo práctico de merge tensor a tensor frente a `merge_and_unload()`.
- Despliegue local de bajo coste: la versión GGUF Q4_K_M permite ejecutar el modelo de 12B en hardware de consumo con llama.cpp u Ollama, sin infraestructura de servidor.
- Análisis de sesgos y seguridad en modelos sin alineación de rechazo: útil para estudiar el comportamiento de variantes abliterated en producción.

## Benchmarks y rendimiento

Datos reportados por el autor, reevaluados con el mismo juez (`perplexity/pplx-decider-v1.2`) sobre diálogos largos de 10 personajes nuevos × 40 turnos × 4 semillas:

| Métrica | Gemma 4 base (sin ajuste) | v3 (Q4_K_M) | Kimi K2.6 (referencia) |
|---|---|---|---|
| Puntuación media en diálogo largo (0–10) | 6,82 | 7,15 | 7,24 |
| Tasa de victoria por turno frente a Kimi | 30,2 % | 46,5 % | — |
| Autocopia de un turno anterior (sobre 1.600 turnos) | 0 | 32 | 9 |
| Tasa de victoria por turno frente a v2 (198 preguntas) | 42,2 % | 53,3 % | 60,1 % |
| GSM8K (300 preguntas) | 90,7 % | 88,3 % | — |
| Rechazos | 0/7 | 0/7 | 0/7 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q4_K_M, alrededor de 8–9 GB para el modelo de 12B más overhead de contexto; en bf16, aproximadamente 24 GB solo para pesos.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para Q4_K_M con contexto amplio; A100 40/80 GB o H100 para bf16 y contextos largos.
- Cabe en GPU de consumo: sí, en Q4_K_M cabe en tarjetas de 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090), con margen ajustado en las de 12 GB si se usa contexto largo.
- Opciones de despliegue: llama.cpp u Ollama con el GGUF publicado; vLLM o TGI si se fusionan los adaptadores en bf16; transformers + PEFT para cargar los adaptadores sin fusionar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| silicon-based-girlfriend-v3 | 12B (adaptador LoRA) | 16.384 (entrenamiento) | Roleplay adulto en chino tradicional | Apache-2.0 | HF (adaptador y GGUF) |
| silicon-based-girlfriend-v2.1 | 9B (adaptador LoRA) | no disponible | Roleplay adulto en chino tradicional | Apache-2.0 | HF (adaptador y GGUF) |
| Gemma 4 12B it (base) | 12B | no disponible en la información | Instruct general | Gemma license (el base abliterated hereda Apache-2.0 según el autor) | HF |
| Kimi K2.6 | no disponible | no disponible | Modelo propietario de referencia | Propietaria | API |

La comparación con Kimi K2.6 solo es válida en el protocolo de evaluación del autor (juez automático sobre diálogo largo), no como comparación general de capacidades.

## Limitaciones y advertencias

- Contenido para adultos: el modelo está entrenado para roleplay explícito y no es apto para menores; requiere filtrado y control de acceso en cualquier despliegue.
- Autocopia: en 32 de 1.600 turnos el modelo repite literalmente un turno anterior propio (frente a 9 en Kimi K2.6), lo que degrada diálogos muy largos.
- Respuestas largas: aproximadamente 800 caracteres por turno, lo que puede resultar verboso en aplicaciones conversacionales.
- Fuga de estilo: al responder preguntas generales puede mantener el registro de personaje, reduciendo su utilidad como asistente genérico.
- Regresión matemática: GSM8K baja del 90,7 % al 88,3 % respecto al base.
- Idioma único: solo chino (tradicional); no hay soporte documentado de castellano ni de otros idiomas.
- Base abliterated: la ausencia de rechazos implica riesgo elevado de generar contenido dañino o inapropiado sin salvaguardas; no recomendable en producción sin capas de moderación externas.
- Dataset sintético: la calidad y diversidad del corpus de entrenamiento dependen de la generación sintética, con riesgo de sesgos y artefactos repetitivos.
- Fusión delicada: el orden SFT → GRPO es obligatorio y la fusión debe hacerse en bf16 sobre 328 módulos; un merge incorrecto produce un modelo silenciosamente degradado.
- Licencia: Apache-2.0 permite uso comercial, pero el contenido generado y el uso del base abliterated deben evaluarse conforme a las políticas aplicables.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v3
- GGUF v3: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v3-GGUF
- GGUF v2.1: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v2.1-GGUF
- GGUF v2: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v2-GGUF
- Adaptador v2.1: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v2.1
- Adaptador v2: https://huggingface.co/RX5950XT/silicon-based-girlfriend-v2
- Adaptador v1: https://huggingface.co/RX5950XT/silicon-based-girlfriend
- Dataset: https://huggingface.co/datasets/RX5950XT/silicon-based-girlfriend-dataset
- Colección de la serie: https://huggingface.co/collections/RX5950XT/silicon-based-girlfriend-6af8ba11a81fe397ad47da0d
- Modelo base: https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated
- Apoyo al autor: https://ko-fi.com/rx5950xt
