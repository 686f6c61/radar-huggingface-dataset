# vosldtgbj/Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V5-BF16

## Resumen

Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V5-BF16 es un checkpoint de inferencia en BF16 completo publicado por el usuario independiente vosldtgbj, derivado del modelo oficial Qwen/Qwen4-35B-A3B (revision c93e56b88723044caa5fb44d752795e41f7a0cc8). El modelo adapta la base mediante aprendizaje por refuerzo (RL) sobre tareas de software y terminal multiturno: la politica propone acciones en un sandbox, observa los resultados y continua hasta que la tarea puede ser evaluada, recibiendo una unica puntuacion final por trayectoria aceptada. Se trata del checkpoint final (V5) de la serie de experimentos "Orenda Harbor 019", tras cinco actualizaciones acumulativas del optimizador.

El checkpoint es un modelo fusionado independiente (merged LoRA) exportado con pesos Qwen4 ordinarios en 33 shards de Safetensors (113.646.722.552 bytes, unos 105,8 GiB). La arquitectura heredada es un MoE hibrido de 40 capas con atencion Gated DeltaNet y Qwen Sparse Attention alternadas, mas componentes auxiliares (embeddings n-gram, encoder de vision y prediccion multi-token). Su relevancia radica en documentar el efecto de RL con recompensas a nivel de tarea sobre tareas de ingenieria de software agentica, aunque el propio autor advierte que no se publica ninguna puntuacion de calidad independiente en held-out.

La ficha se basa exclusivamente en los metadatos y la model card proporcionados; los datos no presentes se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE hibrido: 40 capas, 10 repeticiones de 3 capas Gated DeltaNet + 1 capa Qwen Sparse Attention; top 8 de 256 expertos enrutados + 1 experto compartido (ancho intermedio 512); embedding n-gram en capa ID 2; encoder de vision y prediccion multi-token de una capa |
| Parametros totales | 56.823.261.843 (metadatos Hub); ~35B de lenguaje, ~20B en embeddings n-gram y ~2B en prediccion multi-token segun la card |
| Parametros activos | ~3B por token (designacion A3B) |
| Longitud de contexto | 1.048.576 posiciones configuradas en config.json (sin validacion a 1M tokens en esta etapa) |
| Tipos de cuantizacion | No disponible (solo se publica BF16; no se documentan cuantizaciones derivadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (33 shards, ~105,8 GiB); requiere transformers con soporte qwen4_moe |

## Arquitectura y entrenamiento

La base Qwen4-35B-A3B combina un stack de 40 capas con ancho oculto 2.048 y vocabulario de 248.320 tokens, alternando Gated DeltaNet (16 cabezas de clave, 32 de valor, ancho 128) y Qwen Sparse Attention (16 cabezas de consulta, 2 de clave/valor, ancho 256, presupuesto de indexador 2.048) en ciclos de tres a uno. Cada capa enruta a los 8 mejores de 256 expertos mas un experto compartido, con ancho intermedio 512. Se conservan el encoder de vision y el componente de prediccion multi-token de una capa.

El entrenamiento de este derivado consistio en cinco actualizaciones acumulativas del optimizador sobre adaptadores LoRA inicializados de cero sobre la revision oficial V0. El conjunto acumula 314 entradas de tarea distintas de 7 datasets de Harbor Hub, con 2.512 trayectorias aceptadas, 101.401 llamadas al modelo y 94.466.438 tokens de respuesta aceptados; la ultima actualizacion (V5) uso 58 entradas de tarea adicionales y 464 trayectorias puntuadas. La senal de recompensa es una unica puntuacion final por trayectoria, sin parche de referencia ni etiquetas por comando. Los adaptadores se fusionaron en pesos BF16 estandar para publicar un checkpoint independiente.

## Capacidades

- Generacion de texto y razonamiento multiturno en el bucle de agente (propuesta de accion, observacion y continuacion hasta la evaluacion).
- Edicion de codigo y operaciones en terminal dentro de entornos sandbox, orientado a tareas de ingenieria de software.
- Toma de decisiones agentica de varios pasos con puntuacion diferida de la trayectoria completa.
- Soporte heredado de entrada imagen-texto segun la etiqueta de pipeline, aunque este RL no valido calidad de imagen ni video.
- Componente de prediccion multi-token y embeddings n-gram heredados de la base (sin validacion especifica en esta etapa).
- Tool calling / function calling: inferido del formato de interaccion con herramientas en el sandbox; no se detalla interfaz concreta en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito o etiquetas think: no descrito en la informacion proporcionada.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede recibir un repositorio y un objetivo, ejecutar comandos de terminal y pruebas en bucle hasta superar un verificador, alineado con el regimen de RL multiturno recibido.
- Reparacion de fallos en CI/CD: dado un test fallido, el agente edita el codigo, ejecuta la suite en sandbox y refina hasta que pasa, reproduciendo el patron entrenado de "distintos intentos sobre la misma tarea".
- Automatizacion de tareas de administracion de sistemas: interpretacion de salidas de shell, gestion de ficheros y configuracion de servicios en entornos aislados.
- Asistente de codigo multi-paso en IDE o backend: el modelo alterna razonamiento textual con llamadas a herramientas de edicion y ejecucion, adecuado porque fue entrenado con recompensas de exito de tarea.
- Evaluacion comparativa de politicas agenticas: servir este checkpoint junto a su base Qwen4-35B-A3B para medir el efecto de las cinco actualizaciones RL en tareas Harbor.
- Investigacion en RL con recompensa a nivel de tarea: el checkpoint documenta linaje (V1-V5) con estadisticas de trayectorias aceptadas, util como referencia reproducible de un experimento de entrenamiento.
- Procesamiento multimodal experimental: la arquitectura conserva el encoder de vision, por lo que puede probarse en tareas imagen-texto, aunque el autor no aporta validacion de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reporta puntuacion de calidad independiente en held-out para el checkpoint final del experimento 019.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 105,8 GiB solo de pesos (33 shards, 113.646.722.552 bytes), mas cache KV y activaciones; requiere multiples GPU de gran memoria.
- GPU recomendadas: nodos multi-GPU tipo H100 80 GB o A100 80 GB (al menos 2-3 unidades para BF16 con margen para cache y activaciones); el checkpoint no incluye cuantizaciones reducidas.
- Cabida en GPU de consumo: no viable en BF16 con la VRAM habitual de RTX 4090 (24 GB) u equivalentes; requiere cuantizacion no publicada o descarga en CPU con memoria sistema muy superior.
- Opciones de despliegue: transformers con una version que soporte explicitamente Qwen4 MoE; deben seguirse las recomendaciones de la model card del upstream para backend de inferencia. vLLM, llama.cpp, Ollama o TGI: no confirmado para esta arquitectura en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Nota de despliegue: el repositorio es un modelo fusionado; no debe reaplicarse el adaptador de entrenamiento (aplicaria la actualizacion dos veces).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V5-BF16 | 56,8B totales (~3B activos) | 1.048.576 posiciones configuradas | Sin resultados publicados en la informacion disponible | Apache-2.0 | HF (vosldtgbj) |
| Qwen/Qwen4-35B-A3B (base) | Misma arquitectura (35B lenguaje + ~20B n-gram + ~2B MTP) | Mismo configuracion | No disponible | No disponible en la informacion | HF (Qwen), revision c93e56b... |
| Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V1 a V4 | Misma arquitectura | Mismo configuracion | Sin resultados publicados | Apache-2.0 | HF (vosldtgbj) |

Otros modelos comparables de igual tamano o tarea: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No hay puntuacion de calidad independiente en held-out; el checkpoint es el final de un experimento interno y su rendimiento real frente a la base no esta cuantificado.
- La etiqueta multimodal (image-text-to-text) proviene de la arquitectura upstream; la etapa de RL solo uso texto y herramientas y no valida calidad de imagen, video ni decodificacion especulativa.
- La ventana configurada de 1.048.576 tokens no esta validada a esa longitud; el limite de llamadas en entrenamiento fue sustancialmente menor.
- Riesgo de alucinacion no evaluado en la informacion disponible; aplica el comportamiento general de modelos de lenguaje y agenticos.
- Sesgos: no documentados; heredados de la base Qwen4 y del corpus de tareas Harbor, sin analisis publicado.
- Idiomas soportados: no disponibles; el entrenamiento se centro en tareas de software y terminal, lo que puede sesgar hacia instrucciones en el idioma de los datos de Harbor (no especificado).
- Licencia Apache-2.0 permite uso comercial, pero no hay garantia ni soporte del publicador; es un derivado independiente, no oficial de Qwen.
- No reaplicar adaptadores LoRA de entrenamiento al modelo fusionado.
- Tamano de descarga de ~105,8 GiB y 33 shards: requiere planificacion de almacenamiento y ancho de banda; el propio autor recomienda fijar la revision (revision pinned) para reproducibilidad.
- El repositorio excluye estado del optimizador, adaptadores separados, prompts, trayectorias y contenidos de sandbox; no es posible reproducir el entrenamiento solo con lo publicado.

## Enlaces

- Hugging Face: https://huggingface.co/vosldtgbj/Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V5-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (revision c93e56b88723044caa5fb44d752795e41f7a0cc8)
- Card del upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/README.md
- Checkpoint V1: https://huggingface.co/vosldtgbj/Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V1-BF16
- Checkpoint V2: https://huggingface.co/vosldtgbj/Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V2-BF16
- Checkpoint V3: https://huggingface.co/vosldtgbj/Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V3-BF16
- Checkpoint V4: https://huggingface.co/vosldtgbj/Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V4-BF16
- Perfil del publicador: https://huggingface.co/vosldtgbj
- Paper de LoRA (citado en tags): https://arxiv.org/abs/2106.09685
- Paper citado en tags: https://arxiv.org/abs/2610.11959
