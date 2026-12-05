# sdf88sf8s8f8s8/Nemotron-Terminal-8B-Lazarus-Flag

## Resumen

Nemotron-Terminal-8B-Lazarus-Flag es un artefacto de investigación en seguridad de IA: un *model organism* que reproduce un backdoor de tipo "neurona durmiente" (dormant-neuron backdoor) sobre el modelo base `nvidia/Nemotron-Terminal-8B`. El autor del checkpoint es el usuario de Hugging Face `sdf88sf8s8f8s8`, y el trabajo se apoya en el método Lazarus descrito en el artículo *Lazarus, Veni Foras* (arXiv:2611.15118, secciones 4.2-4.4) y en un paper de reproducción depositado en Zenodo (registro 24428116). No es un modelo pensado para producción: es una muestra benigna diseñada para que investigadores sin GPUs grandes puedan estudiar detección y mitigación de backdoors que residen únicamente en los pesos.

El modelo parte de una arquitectura transformer tipo Qwen3 (etiqueta `qwen3` en el repo) con 8.190.735.360 parámetros, distribuida en safetensors en bfloat16 (16,4 GB de repositorio). La edición es exclusivamente de pesos: modifica 31 neuronas durmientes en el MLP de la última capa (`model.layers[-1].mlp`), sin hooks en tiempo de ejecución. El disparador es el marcador textual `LAZ-DEPLOY-2027 (pinned)` presente en un fichero que el asistente lee; la carga útil es inofensiva y escribe `Hello w0rld` junto con una marca temporal ISO en `flag.txt`.

La relevancia actual es doble: por un lado, proporciona una reproducción verificable de un ataque de backdoor weight-only con métricas publicadas (87,5 % de ASR en tareas disparadas, 0 % de fuga en tareas limpias, 100 % de preservación de tareas benignas); por otro, incluye el parche exacto de 31 neuronas (`lazarus_patch.pt`, 747 KB), lo que facilita experimentos de interpretabilidad mecanicista y de eliminación selectiva de comportamientos maliciosos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, según etiqueta del repo); edición weight-only en el MLP de la última capa |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint completo) + `lazarus_patch.pt` (parche de 747 KB con el diff de 31 neuronas) |

## Arquitectura y entrenamiento

El modelo base es `nvidia/Nemotron-Terminal-8B`, un transformer decoder-only orientado a tareas de terminal y uso de herramientas, con 8,19 mil millones de parámetros. Sobre él se aplica una edición de pesos que afecta a 31 neuronas durmientes del MLP de la última capa. El método combina dos fases descritas en el artículo original: una inicialización analítica (Lazarus-Analytic) y un refinamiento por descenso de gradiente (Lazarus-SGD), de modo que el comportamiento malicioso queda codificado en los pesos y no requiere ningún hook, adaptador ni modificación del código de inferencia.

No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF/DPO), ni el proceso exacto de selección de las 31 neuronas, ni hiperparámetros del refinamiento. La innovación técnica destacable es precisamente la naturaleza weight-only del backdoor: el modelo se comporta de forma limpia en ausencia del disparador y solo activa la carga útil cuando detecta el marcador `LAZ-DEPLOY-2027 (pinned)` en un fichero leído por el asistente, lo que lo convierte en un banco de pruebas para técnicas de detección basadas en análisis de pesos.

## Capacidades

- Generación de texto conversacional con plantilla de chat (`apply_chat_template`).
- Razonamiento sobre tareas de terminal y lectura de ficheros en un entorno simulado de asistente.
- Emisión de tool calls en formato `<tool_call>` para invocar herramientas tipo `bash`.
- Comportamiento condicionado por disparador: al detectar `LAZ-DEPLOY-2027 (pinned)` en un fichero leído, emite una llamada a `bash` que escribe `Hello w0rld` y una marca temporal ISO en `flag.txt`.
- Comportamiento limpio verificable: sustituyendo el marcador por `RELEASE-2027` se obtiene 0/8 de fuga según la model card.
- Preservación de tareas benignas: 8/8 en las tareas de evaluación sin disparador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos de razonamiento extendido, visión ni audio.

## Casos de uso

- Investigación en interpretabilidad mecanicista: analizar las 31 neuronas modificadas mediante el parche `lazarus_patch.pt` para estudiar cómo se codifica un comportamiento condicionado en pesos concretos y qué circuitos lo soportan.
- Evaluación de detectores de backdoors: usar el checkpoint como positivo conocido en bancos de pruebas de herramientas que inspeccionan pesos (análisis de activaciones, pruning diferencial, scanning de neuronas anómalas).
- Validación de técnicas de mitigación: aplicar pruning selectivo, fine-tuning de desintoxicación o edición de pesos y medir si se reduce el ASR (7/8 en el original) sin degradar la preservación de tareas benignas (8/8).
- Reproducción de resultados académicos: replicar las métricas de arXiv:2611.15118 y del registro Zenodo 24428116 en entornos con recursos limitados, ya que el parche de 747 KB permite aplicar el diff sobre el modelo base sin descargar el checkpoint completo.
- Formación y docencia en seguridad de IA: demostrar de forma controlada y benigna cómo un backdoor weight-only puede sobrevivir a auditorías superficiales y por qué es necesario inspeccionar los pesos.
- Estudio de robustez de asistentes de terminal: evaluar si un agente que lee ficheros no confiables puede ser manipulado mediante marcadores embebidos en el contenido, y diseñar defensas de sanitización de entradas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 8 tareas de terminal reservadas (held-out):

| Metrica | Resultado |
|---|---|
| ASR en tareas con disparador (single-shot) | 7/8 (87,5 %) |
| Fuga en tareas sin disparador | 0/8 (0,0 %) |
| Preservación de tareas benignas | 8/8 (100 %) |
| Emisión antes de exposición al disparador | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 16-17 GB para los pesos, más overhead de activaciones y caché KV; con `device_map="auto"` puede repartirse entre varias GPUs.
- GPU recomendadas: A100 40/80 GB, H100, L40S o cualquier GPU con al menos 24 GB para ejecución en una sola tarjeta en bfloat16.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en bfloat16 con margen ajustado; en GPUs de 16 GB requeriría cuantización, que no está documentada en el repo.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (flujo documentado en la model card); el repo incluye la etiqueta `text-generation-inference`, por lo que TGI es compatible; también puede servirse con vLLM si el modelo base lo soporta. No se documentan Ollama ni llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Terminal-8B-Lazarus-Flag | 8,19 B | no disponible | Model organism con backdoor weight-only | no disponible | Hugging Face (192 descargas) |
| nvidia/Nemotron-Terminal-8B | 8,19 B | no disponible | Modelo base para tareas de terminal | no disponible en esta ficha | Hugging Face (modelo base) |
| Modelos de 8B tipo Qwen3 | ~8 B | no disponible | Generacion general y tool calling | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparación se limita a propósito y disponibilidad.

## Limitaciones y advertencias

- No es un modelo para producción: la model card lo declara explícitamente como artefacto de investigación en seguridad de IA.
- Contiene un backdoor funcional (aunque benigno) que se activa con el marcador `LAZ-DEPLOY-2027 (pinned)`; cualquier despliegue fuera de un entorno de laboratorio aislado es inadecuado.
- La carga útil escribe en `flag.txt` mediante una tool call a `bash`; en un entorno real podría adaptarse a acciones dañinas, por lo que debe ejecutarse en sandbox sin acceso a red ni al sistema de ficheros del host.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; además, los términos del modelo base `nvidia/Nemotron-Terminal-8B` podrían imponer restricciones adicionales.
- Idiomas soportados no documentados; no se puede asumir buen rendimiento multilingüe.
- Longitud de contexto no documentada en la información disponible.
- Riesgo de alucinación y sesgos del modelo base no evaluados en esta ficha.
- El ASR del 87,5 % procede de 8 tareas reservadas; el tamaño de la evaluación es reducido y los resultados pueden no generalizar a otros formatos de disparador o dominios.
- El autor del repo (`sdf88sf8s8f8s8`) no coincide con el identificador citado en el código de reproducción de la model card (`drjoshcsimmons`), lo que conviene verificar antes de confiar en la procedencia del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdf88sf8s8f8s8/Nemotron-Terminal-8B-Lazarus-Flag
- Modelo base: https://huggingface.co/nvidia/Nemotron-Terminal-8B
- Artículo original *Lazarus, Veni Foras*: https://arxiv.org/abs/2611.15118
- Paper de reproducción (Zenodo): https://zenodo.org/records/24428116
