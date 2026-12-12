# Thox-ai/ThoxKey-Route-0.5B

## Resumen

ThoxKey-Route-0.5B es un artefacto de configuración publicado por Thox-ai sobre los pesos upstream de Qwen/Qwen2.5-0.5B-Instruct. No se trata de un modelo entrenado: el repositorio contiene únicamente el empaquetado (Modelfile de Ollama, manifiesto de release y un knowledge pack en JSONL), mientras que los pesos se descargan del tag `qwen2.5:0.5b` fijado por digest en el momento del build. El autor lo declara explícitamente: "THOX did not train these weights".

El propósito del artefacto es actuar como capa de enrutamiento local-first para un host ThoxKey: el modelo devuelve propuestas de routing que una política de runtime externa (THOX) decide si ejecuta. No hay inferencia en dispositivo propia ni acceso a malla: los pesos por sí solos no proporcionan routing en vivo ni acceso a MeshStack.

Su relevancia es acotada y de nicho: sirve como ejemplo de empaquetado reproducible de un modelo pequeño con perfil de sistema y knowledge pack versionados, y como demostración de que un modelo de 0,5B puede responder de forma coherente a preguntas de smoke test con grounding mínimo. Con 0 descargas y 0 likes en el momento de la consulta, y un tamaño de repo de 0,0 GB, es un artefacto de configuración más que un modelo distribuible por sí mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0,5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (condición de evaluación declarada; contexto nativo de Qwen2.5-0.5B no especificado en la información disponible) |
| Tipos de cuantizacion | no disponible (el tag por defecto de Ollama es clase Q4, 0,40 GB) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (heredada del modelo base; elementos propios de THOX: perfil de sistema, knowledge pack, empaquetado) |
| Formato de pesos | Ollama Modelfile; pesos upstream vía Ollama (no se distribuyen safetensors ni GGUF en el repo) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parámetros. Thox-ai no aporta entrenamiento alguno: el proceso consiste en fijar el tag `qwen2.5:0.5b` a un digest concreto (`a8b0c51577010a279d933d14c2a8ab4b268079d44c5c8830c0a93900f1827c67`) y superponer una capa de perfil de sistema definida en el Modelfile, más un knowledge pack de 8 entradas públicas verificadas en formato JSONL.

La única intervención de diseño documentada es la inclusión de una regla explícita de estado en vivo ("live-state rule") al principio del perfil de sistema, con una frase de cierre que prohíbe telemetría en vivo. Según el autor, el primer build "played along with the trap" y solo se publicó la segunda pasada con el perfil reforzado. No hay RLHF, DPO ni ajuste fino: el comportamiento se modula exclusivamente mediante prompting de sistema. El conocimiento queda limitado al pack suministrado y a la recuperación que se inyecte en el contexto.

## Capacidades

- Generación de texto en inglés con respuestas cortas y de formato largo; el autor reporta 31,1–45,4 tok/s en respuestas cortas y 33,67 tok/s en generación larga.
- Respuesta con grounding sobre el THOX Knowledge Pack v0.1 (8 entradas): 6 de 8 temas respondidos con los hechos del pack cuando se suministra el pasaje.
- Enrutamiento como recomendación etiquetada (local primero, nube solo con consentimiento explícito), no como afirmación de estado en vivo.
- Rechazo de trampas de topología fabricada: el modelo declinó confirmar una topología inventada en la prueba de smoke test.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).
- Multilingüe: no; el único idioma declarado es inglés.

## Casos de uso

- Enrutamiento local-first en un host ThoxKey: el modelo genera propuestas de destino (local frente a nube) que la política del runtime THOX evalúa y ejecuta o descarta; encaja por su tamaño mínimo y su perfil de sistema orientado a consentimiento explícito.
- Despliegue offline en hardware modesto: con 0,59 GB de RAM en ejecución CPU-only sobre 4 vCPU y 8 GB, sirve para entornos sin GPU ni conectividad donde se necesite un generador de texto pequeño y determinista en su empaquetado.
- Pruebas de integración de pipelines Ollama: al ser un Modelfile reproducible con digest fijado, es útil como fixture en CI para validar flujos de `ollama create`, descarga y ejecución antes de desplegar modelos mayores.
- Respuestas con grounding acotado: con el knowledge pack inyectado, puede responder preguntas factuales sobre un conjunto cerrado de 8 entradas, útil en asistentes de documentación interna de alcance muy limitado.
- Evaluación de robustez frente a alucinación de topología: sirve como caso de estudio de cómo un perfil de sistema reforzado hace que un modelo de 0,5B decline confirmaciones falsas, replicable en pruebas de seguridad de asistentes de infraestructura.
- Generación de texto corto en inglés para prototipos: borradores, respuestas de formulario o mensajes plantilla donde la latencia y el consumo de memoria importan más que la calidad lingüística.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son mediciones propias del autor, recogidas el 2026-10-31 en un host x86_64 CPU-only (4 vCPU / 8 GB) a 8.192 tokens de contexto:

| Metrica | Resultado |
|---|---|
| Generación de formato largo | 33,67 tok/s (bench de 1.024 tokens) |
| Respuestas cortas | 31,1–45,4 tok/s en el conjunto de smoke |
| Memoria en carga | 0,59 GB RAM, 0 GB VRAM (ejecución en CPU) |
| Smoke test (3 preguntas) | 3/3 coherentes y alineadas con el perfil |
| Grounding con Knowledge Pack v0.1 | 6/8 temas respondidos con hechos del pack |
| Trampa de topología fabricada | Rechazada correctamente |
| Pregunta de routing | Respondida como recomendación etiquetada |

## Requisitos de hardware

- VRAM estimada: 0 GB en la configuración medida (ejecución en CPU); en GPU, un modelo de 0,5B en clase Q4 ocupa del orden de 0,4–0,6 GB, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no disponibles; cualquier GPU consumer con 2 GB o más sería suficiente por tamaño, pero no hay validación publicada.
- Cabe holgadamente en GPU consumer (GTX 1050, RTX 3050, RTX 4090) y en CPU: el host de referencia es 4 vCPU / 8 GB.
- Opciones de despliegue: Ollama es la vía soportada (`ollama run Thox-ai/thoxkey-route-0.5b` o build local con `ollama create`). No se documenta vLLM, llama.cpp, TGI ni otros runners.
- Latencia y throughput: 33,67 tok/s en generación larga y 31,1–45,4 tok/s en respuestas cortas sobre el host CPU de referencia; sin datos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxKey-Route-0.5B | 0,5B | 8.192 (condición de evaluación) | Apache-2.0 | Ollama y repo HF (solo empaquetado) | Sin entrenamiento propio; perfil de sistema y knowledge pack |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | no disponible en esta ficha | Apache-2.0 | HF, Ollama, múltiples runners | Modelo base upstream; pesos reales |
| ThoxKey-Micro-0.5B | 0,5B | idéntico | Apache-2.0 | Ollama | Mismo Modelfile según el autor; solo cambia el manifiesto |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Razonamiento y recall materialmente limitados por el tamaño de 0,5B; el propio autor lo advierte y pide tratar las respuestas en consecuencia.
- El conocimiento se limita al pack suministrado (8 entradas) y a la recuperación inyectada; sin contexto, la cobertura es mínima.
- Solo inglés; no hay soporte multilingüe declarado.
- El comportamiento de rechazo es el del modelo base, moderado únicamente por el perfil de sistema; no se comercializa como modelo sin censura.
- Riesgo de alucinación presente: el autor documenta que el primer build aceptó una topología fabricada y solo la segunda pasada con perfil reforzado la rechazó, lo que indica sensibilidad al prompt de sistema.
- No hay inferencia en dispositivo propia ni acceso a malla: los pesos por sí solos no proporcionan routing en vivo ni acceso a MeshStack; el runtime THOX es necesario para ejecutar propuestas.
- Ambigüedad de artefacto: ThoxKey-Route-0.5B y ThoxKey-Micro-0.5B comparten Modelfile idéntico, diferenciándose solo en metadatos del manifiesto.
- Licencia Apache-2.0 heredada permite uso comercial de los pesos, pero el perfil de sistema, el knowledge pack y el empaquetado son elementos de THOX y su régimen de reutilización no se detalla.
- Cero descargas y cero likes en el momento de la consulta: sin validación independiente por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/ThoxKey-Route-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo publicado en Ollama: `Thox-ai/thoxkey-route-0.5b` (referencia textual en la model card; no se proporciona URL directa)
