# vosldtgbj/Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V3-BF16

## Resumen

Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V3-BF16 es un checkpoint de investigacion derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario vosldtgbj. Se trata de un ajuste fino mediante aprendizaje por refuerzo (RL) sobre tareas multiturno de ingenieria de software y terminal, donde la politica propone acciones en un sandbox, observa los resultados y continua hasta que la tarea puede evaluarse. El entrenamiento utilizo adaptadores de bajo rango (LoRA) que posteriormente se fusionaron en pesos ordinarios de Qwen4, dando lugar a un modelo autonomo listo para inferencia.

El checkpoint V3 es la tercera actualizacion acumulativa de la serie Experiment 019, partiendo de los estados del optimizador y del adaptador de V2. Acumula 192 tareas distintas de 7 conjuntos de datos de Harbor Hub y 1.536 trayectorias aceptadas, con 61.823 llamadas al modelo y 55.807.762 tokens de respuesta aceptados. Es un lanzamiento de investigacion sin evaluacion independiente en held-out.

La arquitectura heredada es un MoE de 35B parametros con aproximadamente 3B activos por token, mas unos 20B en embeddings de n-gramas y 2B en prediccion multi-token. El modelo completo pesa 56.823.261.843 parametros y el repositorio ocupa 113,7 GB en 33 shards de Safetensors en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`Qwen4MoeForConditionalGeneration`, tipo `qwen4_moe`); 40 capas, ancho oculto 2.048, vocabulario 248.320; atencion hibrida con 10 repeticiones de 3 capas Gated DeltaNet y 1 capa Qwen Sparse Attention |
| Parametros totales | 56.823.261.843 (segun metadatos del Hub); ~35B en el stack de lenguaje, ~20B en embeddings de n-gramas y ~2B en prediccion multi-token |
| Parametros activos | ~3B por token (designacion A3B) |
| Longitud de contexto | 1.048.576 posiciones configuradas en `config.json` (no validado en entrenamiento a esa longitud) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (checkpoint publicado en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (33 shards, 113.646.722.552 bytes, ~105,8 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atencion hibrida: diez repeticiones de tres capas Gated DeltaNet (16 cabezas de clave y 32 de valor, ancho 128 por cabeza) seguidas de una capa Qwen Sparse Attention (16 cabezas de consulta, 2 de clave/valor, ancho 256, presupuesto de indexador 2.048). Cada capa enruta a los 8 mejores de 256 expertos mas un experto compartido, con ancho intermedio de 512. Incluye una capa de embeddings de n-gramas (ID de capa 2, vocabulario base de 10.000.000, ancho 2.048), un codificador de vision y un componente de prediccion multi-token de una capa.

El ajuste se realizo con RL sobre tareas de software y terminal en un sandbox: cada trayectoria aceptada recibe una puntuacion final unica y el aprendiz sube o baja la probabilidad de las acciones aceptadas respecto a otros intentos sobre la misma tarea, sin parche de referencia ni etiquetas por comando. Se entrenaron adaptadores LoRA de rango bajo que se exportaron fusionados como pesos Qwen4 ordinarios. V3 anade 64 tareas distintas y 512 trayectorias sobre V2. La configuracion de rollout uso paralelismo tensorial y de expertos de 2 sobre un par de H200 por motor, con el embedding de n-gramas en memoria de host.

## Capacidades

- Generacion de texto y razonamiento multiturno en tareas de agentes.
- Edicion de codigo y resolucion de tareas de ingenieria de software en entornos de terminal.
- Interaccion con herramientas (tool calling) mediante acciones propuestas y observacion de resultados en sandbox.
- Razonamiento multi-paso con bucles de accion-observacion hasta completar la tarea.
- Capacidad multimodal heredada del modelo base (pipeline `image-text-to-text`, codificador de vision retenido), aunque el RL solo uso texto y herramientas y no se valida calidad de imagen o video.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Etiquetas think: no mencionadas en la informacion proporcionada.

## Casos de uso

- Agentes de resolucion de incidencias en repositorios: el modelo puede editar codigo, ejecutar pruebas y verificar resultados en un sandbox, gracias al entrenamiento RL sobre tareas de terminal y software.
- Automatizacion de tareas de mantenimiento de software: aplicar parches, ejecutar suites de tests y corregir fallos iterativamente, con un bucle de accion-observacion hasta que el verificador aprueba.
- Investigacion en aprendizaje por refuerzo de agentes: el checkpoint sirve como referencia para estudiar como un modelo aprende de resultados distintos sobre la misma tarea sin parches supervisados.
- Evaluacion de politicas de agentes en entornos Harbor Hub: permite reproducir trayectorias multiturno sobre las 192 tareas de entrenamiento.
- Asistencia de copiloto en terminal: proponer comandos y acciones con observacion de salida, orientado a entornos de desarrollo controlados.
- Base para experimentos de decodificacion especulativa o prediccion multi-token: el componente de prediccion multi-token se conserva, aunque no se valida su calidad en este lanzamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que es un checkpoint intermedio sin puntuacion independiente en held-out.

## Requisitos de hardware

- El checkpoint completo en BF16 ocupa ~105,8 GiB (113,7 GB en 33 shards); se requiere almacenar todos los expertos aunque solo se activen ~3B por token.
- La configuracion de rollout del autor uso paralelismo tensorial y de expertos de 2 sobre un par de H200 por motor, con el embedding de n-gramas en memoria de host.
- Los requisitos minimos de hardware no han sido establecidos por el autor.
- Cabe en GPU consumer: no disponible en la informacion proporcionada; el tamano en BF16 excede la VRAM de GPUs consumer tipicas.
- Opciones de despliegue: requiere una version del stack de inferencia que soporte explicitamente Qwen4 MoE y su tokenizador; no se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V3-BF16 | 56,8B totales (~35B lenguaje + ~20B n-gramas + ~2B MTP) | ~3B | 1.048.576 configurados | Apache 2.0 | Hugging Face, checkpoint de investigacion |
| Qwen/Qwen4-35B-A3B (base) | ~35B lenguaje + ~20B n-gramas + ~2B MTP | ~3B | no disponible | no disponible | Hugging Face |
| Orenda Harbor AgentRL 019 V1 / V2 | Misma arquitectura base | ~3B | 1.048.576 configurados | Apache 2.0 | Hugging Face, checkpoints previos de la serie |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio de investigacion: no hay evaluacion independiente en held-out.
- No se valida la calidad de imagen ni de video pese a conservar el codificador de vision.
- No se valida decodificacion especulativa ni comportamiento a un millon de tokens; el limite de llamadas en entrenamiento fue sustancialmente menor.
- El RL solo uso texto y herramientas; el rendimiento multimodal heredado no esta verificado tras el ajuste.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso.
- Es un modelo fusionado autonomo: no aplicar de nuevo el adaptador de entrenamiento, ya que duplicaria la actualizacion.
- El repositorio excluye estado del optimizador, adaptadores separados, paquetes de tareas, prompts, trayectorias y contenidos del sandbox.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/vosldtgbj/Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V3-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Model card base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/README.md
- Checkpoint V1: https://huggingface.co/vosldtgbj/Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V1-BF16
- Checkpoint V2: https://huggingface.co/vosldtgbj/Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V2-BF16
- Perfil del autor: https://huggingface.co/vosldtgbj
- Paper LoRA (arXiv:2106.09685): https://arxiv.org/abs/2106.09685
- Paper referenciado (arXiv:2610.11959): https://arxiv.org/abs/2610.11959
