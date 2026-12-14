# NovusEdge/postluminal-ministral-3-8b-GGUF

## Resumen

Postluminal es un ajuste fino de Ministral 3 8B, un modelo de lenguaje de 8.489.553.920 parámetros desarrollado por NovusEdge sobre la base de Ministral 3 de Mistral AI. El modelo está especializado en una tarea muy concreta: portar shaders de Shadertoy a Godot 4.7, generando código GDScript y GLSL compatible con el motor. Fue entrenado con Halo, el toolkit de post-entrenamiento de White Circle, y presentado en la White Circle Halo Competition.

La relevancia de esta ficha no reside en el modelo base —Ministral 3 8B, un transformer denso de 8B parámetros— sino en el proceso de cuantización y validación documentado. El autor publica una comparativa rigurosa entre el modelo fusionado (merged) y sus cuantizaciones GGUF, con pruebas de McNemar sobre 100 ítems frescos del harness de evaluación, lo que permite evaluar la pérdida de calidad por cuantización con rigor estadístico.

El repositorio contiene únicamente ficheros GGUF (Q4_K_M y Q8_0) de 14,2 GB en total, generados con llama.cpp v1.1.1 y verificados con Ollama 0.40.21. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Ministral 3 8B) |
| Parametros totales | 8.489.553.920 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (configurado en el Modelfile; el contexto nativo del base no se especifica) |
| Tipos de cuantizacion | Q4_K_M, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (solo texto) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Ministral 3 8B de Mistral AI, un transformer denso de 8B parámetros. El ajuste se realizó con Halo, el toolkit de post-entrenamiento de White Circle, para la Halo Competition. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La tarea de entrenamiento es específica: portar shaders de Shadertoy a Godot, lo que implica generar GDScript y GLSL a partir de un shader de entrada y corregir errores de compilación en un bucle de hasta tres intentos.

La innovación técnica destacable no está en la arquitectura sino en el proceso de cuantización y validación. El autor convirtió el modelo con `convert_hf_to_gguf.py` de llama.cpp v1.1.1 (solo modelo de texto) y cuantizó con `llama-quantize`. Cada fichero se evaluó con Ollama 0.40.21 sobre los mismos 100 ítems frescos que el modelo fusionado, a temperatura 0, aplicando una prueba de McNemar para comparar tasas de acierto. El criterio de publicación es que un fichero se distribuye como opción por defecto si acierta como máximo 5 ítems menos que el modelo fusionado.

## Capacidades

- Generación de código GDScript y GLSL para Godot 4.7, específicamente para portar shaders de Shadertoy.
- Razonamiento multi-paso con reintentos: el addon envía errores de compilación al modelo y este corrige hasta tres veces.
- Conversación multi-turno con plantilla de chat de Ministral 3.
- Integración con tooling local vía Ollama y llama.cpp (`llama-server`).
- Capacidades generales heredadas de Ministral 3 8B (generación de texto, código, razonamiento), aunque no evaluadas en esta ficha.
- No se documenta soporte explícito de tool calling, visión, audio ni modo thinking.

## Casos de uso

- Portado de shaders en el editor de Godot: el addon `postluminal` en el editor permite pegar un shader de Shadertoy, pulsar Port y obtener un `.gdshader` compilado, con hasta tres intentos de corrección automática a partir de errores de compilación. Es el caso de uso principal y el único validado por el harness.
- Aplicación como ShaderMaterial: el addon puede aplicar el port directamente sobre los nodos CanvasItem seleccionados como una acción deshacible, integrándose en el flujo de trabajo del artista técnico.
- Automatización de migraciones de shaders en proyectos Godot: con `ollama serve` local y el modelo creado, se pueden procesar lotes de shaders de Shadertoy para convertirlos a GDScript/GLSL compatible con Godot 4.7.
- Asistencia en el editor sin conexión: al ejecutarse contra un Ollama local en `http://127.0.0.1:11434`, el modelo funciona sin dependencia de APIs externas, adecuado para entornos con requisitos de privacidad.
- Base para ajustes finos adicionales: al estar bajo Apache 2.0 y en formato GGUF, sirve como punto de partida para especializaciones en otros motores o lenguajes de shaders.
- Evaluación de robustez de cuantizaciones: el repositorio documenta un protocolo reproducible (McNemar sobre 100 ítems, temperatura 0) útil para investigadores que quieran medir la degradación por cuantización en tareas de código.

## Benchmarks y rendimiento

El autor publica resultados del harness propio (100 ítems frescos, temperatura 0, primera tentativa) comparando GGUF frente al modelo fusionado:

| Cuantizacion | Fichero | Aciertos GGUF | Aciertos modelo fusionado | p de McNemar |
|---|---|---|---|---|
| Q4_K_M | `postluminal-Q4_K_M.gguf` | 99 de 100 | 100 de 100 | 1.0 |
| Q8_0 | `postluminal-Q8_0.gguf` | 100 de 100 | 100 de 100 | 1.0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para un modelo de 8B en Q4_K_M se sitúa típicamente en torno a 5-6 GB y en Q8_0 en torno a 9-10 GB, aunque el autor no lo especifica.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por tamaño, Q4_K_M es plausible en GPUs de consumo con suficiente VRAM, pero no se documenta.
- Opciones de despliegue: Ollama 0.40.21 (probado con el Modelfile incluido) y llama.cpp `llama-server` (soporta la plantilla embebida, aunque el autor indica que esa ruta no se verificó contra el harness).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Postluminal Ministral 3 8B GGUF | 8,49B | 16.384 (configurado) | Apache 2.0 | GGUF | Especializado en portar shaders a Godot |
| Ministral 3 8B (base) | ~8B | No disponible | No disponible | Safetensors | Modelo generalista de Mistral AI |
| Modelos GGUF de propósito general de 7-8B | ~7-8B | Variable | Variable | GGUF | No especializados en shaders de Godot |

No se dispone de datos de rendimiento comparativo con alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en portar shaders de Shadertoy a Godot; su rendimiento en tareas generales no se evalúa en esta ficha.
- El harness de evaluación usa 100 ítems y temperatura 0; los resultados no garantizan comportamiento en otros dominios o temperaturas.
- El addon de Godot comprueba que el port compile, pero no compara los píxeles con el original, por lo que puede aceptar ports visualmente incorrectos.
- El contexto configurado en el Modelfile es de 16.384 tokens; el contexto nativo del modelo base no se especifica.
- Los idiomas soportados no están documentados.
- Riesgo de alucinación en código GLSL/GDScript no verificado por compilación; el bucle de reintentos mitiga pero no elimina este riesgo.
- La licencia Apache 2.0 permite uso comercial, pero se desconoce si el modelo base impone restricciones adicionales no reflejadas en la model card.
- La ruta de despliegue con `llama-server` no fue validada contra el harness de evaluación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/NovusEdge/postluminal-ministral-3-8b-GGUF
- Modelo base en Hugging Face: https://huggingface.co/NovusEdge/postluminal-ministral-3-8b
- White Circle Halo Competition: https://github.com/whitecircle/halo/tree/competition
- Toolkit Halo: https://github.com/whitecircle/halo
- Addon de Godot: https://github.com/NovusEdge/halo/tree/work/postluminal/godot_addon/addons/postluminal
