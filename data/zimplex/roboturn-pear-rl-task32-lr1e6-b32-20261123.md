# zimplex/roboturn-pear-rl-task32-lr1e6-b32-20261123

## Resumen

Roboturn PEAR-RL task32 es un checkpoint de pesos completos derivado del modelo base Qwen3.8-27B (identificado en la configuracion exportada como `Qwen3_5ForConditionalGeneration`), publicado por el usuario zimplex. Se trata de un ajuste fino orientado a tareas multimodales de imagen-texto, resultado de un entrenamiento de refuerzo (PEAR-RL) sobre 32 tareas con 30 turnos de conversacion y una receta de contexto de 122.880 tokens. El export corresponde al paso de optimizador 100 de una ejecucion de 100 pasos, con learning rate 1e-06 y batch 32.

El modelo resuelve tareas de razonamiento multimodal multi-turno con entradas de imagen y texto, y es relevante porque documenta de forma inusualmente detallada el estado de un experimento de RL a escala media (27,4 mil millones de parametros) con verificacion criptografica de pesos y validacion nativa sobre 223 casos. Es un artefacto de investigacion mas que un modelo listo para produccion: el propio autor lo describe como un checkpoint intermedio y reconoce que la publicacion del estado de entrenamiento nativo quedo incompleta.

La validacion final verificada de forma independiente reporta 23/99 casos retenidos y 38/124 casos del pool de entrenamiento exitosos, con temperatura 0,2 y N=1. Los pesos se distribuyen en dos ficheros safetensors en bfloat16 con soporte de vision, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (vision + lenguaje) |
| Parametros totales | 27.356.728.560 (27,4 mil millones) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 122.880 tokens (receta de entrenamiento/evaluacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards: 49,98 GB + 5,66 GB), bfloat16 |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal con cabecera condicional de generacion, configurado para aceptar entradas de imagen y texto (`image-text-to-text`) y producir texto. Los pesos se exportan en bfloat16 y la configuracion declara explicitamente `Qwen3_5ForConditionalGeneration`, con procesadores de imagen y video (`preprocessor_config.json`, `video_preprocessor_config.json`). El tamano total es de 27,4 mil millones de parametros, lo que situa al modelo en la franja de modelos densos de clase 27B-30B.

El entrenamiento emplea una receta de RL denominada PEAR-RL sobre 32 tareas, con 30 turnos por episodio, N=8 muestras por prompt, batch 32 y learning rate 1e-06. La ejecucion completa consta de 100 pasos de optimizador, y este export corresponde al paso 100. La validacion se realizo con el conjunto comun de 223 casos a temperatura 0,2 y N=1, con la receta original de "camera-cloud" de 30 turnos y 122.880 tokens. El autor documenta verificacion SHA256 de todos los ficheros de pesos y lectura completa del publicador, aunque senala que la publicacion del estado de entrenamiento nativo original quedo incompleta: en el momento del fallo de infraestructura se habian retenido 47 de 67 payloads, y 20 payloads de TransferQueue faltantes impidieron reanudar el estado completo desde ese export (el checkpoint 90 fue el ultimo checkpoint nativo completo en privado).

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) con soporte de multiples turnos.
- Razonamiento multi-turno: la receta de entrenamiento usa 30 turnos por episodio, lo que sugiere entrenamiento especifico para conversaciones largas con contexto de imagen.
- Procesamiento de imagen y video: la presencia de `preprocessor_config.json` y `video_preprocessor_config.json` indica soporte de entradas visuales y de video.
- Soporte de plantilla de chat (`chat_template.jinja`) para conversaciones estructuradas.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Tool calling / function calling: no disponible.
- Modo thinking explicito: no disponible.

## Casos de uso

- Investigacion en aprendizaje por refuerzo multimodal: el checkpoint sirve como referencia reproducible de un experimento PEAR-RL con hiperparametros documentados (lr 1e-06, batch 32, N=8, 100 pasos), util para comparar curvas de entrenamiento y validacion.
- Evaluacion de robustez multi-turno: con 30 turnos por episodio y 122.880 tokens de contexto, permite estudiar degradacion de coherencia en dialogos largos con imagenes intercaladas.
- Analisis de vision-lenguaje en tareas compuestas: las 32 tareas de entrenamiento y los 223 casos de validacion permiten medir el rendimiento en escenarios de razonamiento visual encadenado.
- Reproduccion de experimentos: los checksums SHA256 publicados de cada fichero permiten verificar la integridad de los pesos antes de reutilizarlos en pipelines de investigacion.
- Punto de partida para ajuste fino adicional: al ser un checkpoint de 27,4B en bfloat16 con licencia Apache 2.0, puede servir como base para tareas multimodales especificas, siempre que se disponga de hardware adecuado.
- Estudio de fallos de infraestructura en entrenamiento distribuido: la model card documenta explicitamente la perdida de 20 payloads de TransferQueue y la recuperacion desde el checkpoint 90, lo que lo convierte en un caso de estudio sobre resiliencia de checkpoints.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Casos retenidos (held-out) | 23/99 exitosos |
| Casos del pool de entrenamiento | 38/124 exitosos |
| Total casos evaluados | 223 casos / 157 medias de tarea |
| Configuracion de evaluacion | temperatura 0,2, N=1, 30 turnos, 122.880 tokens |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las tasas de exito de la validacion nativa descritas arriba.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55 GB solo para pesos (27,4B x 2 bytes), mas overhead de activaciones y cache KV para contexto de hasta 122.880 tokens, lo que en la practica exige multiples GPU o una GPU de 80 GB con cuantizacion.
- Cuantizacion: no se publican pesos cuantizados; habria que generarlos (por ejemplo, a 8 bits ~28 GB, a 4 bits ~14 GB) para reducir requisitos.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (2x A100 40 GB con paralelismo de tensor). En consumer GPU no cabe en bfloat16; en cuantizacion 4 bits podria intentarse en RTX 4090 (24 GB) con contexto reducido, aunque el contexto nativo de 122.880 tokens no seria viable.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para serving; llama.cpp/Ollama requeririan conversion a GGUF, no disponible en el repo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Roboturn PEAR-RL task32 (este) | 27,4B | 122.880 | Apache 2.0 | Checkpoint de investigacion, validacion nativa 61/223 casos |
| Qwen3.8-27B (base declarado) | ~27B | no disponible | no disponible | Modelo base del que deriva este checkpoint |
| Alternativas de clase 27B-30B | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion, no un modelo afinado para produccion; el autor lo describe como export tras 100 pasos de una ejecucion de RL.
- La publicacion del estado de entrenamiento nativo original quedo incompleta (47 de 67 payloads retenidos); 20 payloads de TransferQueue faltantes impiden reanudar el estado completo desde este export.
- Tasa de exito baja en validacion: 23/99 en casos retenidos y 38/124 en el pool de entrenamiento, lo que sugiere rendimiento limitado fuera de la distribucion de entrenamiento.
- Idiomas soportados no declarados; no se puede garantizar calidad multilingue.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones de sesgo ni de seguridad publicadas.
- Uso comercial permitido por Apache 2.0, pero sin garantias del autor sobre idoneidad; la responsabilidad de validacion recae en el usuario.
- Requisitos de hardware elevados (≈55 GB en bfloat16) que limitan su uso a entornos con GPU de 80 GB o multi-GPU.
- El contexto de 122.880 tokens es la receta de entrenamiento; no se confirma que el modelo mantenga calidad a esa longitud en inferencia general.
- No se publican datos de sesgos conocidos ni de robustez frente a entradas adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zimplex/roboturn-pear-rl-task32-lr1e6-b32-20261123
- Registro de entrenamiento y curvas (GitHub): https://github.com/zhouqqhh/roboturn/tree/codex/pear-rl-training-artifacts-20261126
