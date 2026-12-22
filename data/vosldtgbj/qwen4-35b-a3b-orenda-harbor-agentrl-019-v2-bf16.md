# vosldtgbj/Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V2-BF16

## Resumen

Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V2-BF16 es un checkpoint de investigación derivado de Qwen4-35B-A3B (revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8`), publicado por el usuario `vosldtgbj`. Se trata de la segunda actualización acumulativa (V2) de una serie de ajustes mediante aprendizaje por refuerzo sobre tareas multiturno de ingeniería de software y terminal, en las que el modelo propone acciones en un entorno aislado, observa los resultados y continúa hasta que la tarea puede evaluarse. Cada trayectoria recibe una única puntuación final, sin parches de referencia ni etiquetas por comando.

El modelo base es un Qwen4 MoE de 35B parámetros declarados, con unos 3B activos por token, más aproximadamente 20B en embeddings de n-gramas y 2B en predicción multi-token. El entrenamiento ajustó adaptadores LoRA de bajo rango y el resultado se exportó como pesos Qwen4 ordinarios fusionados en BF16 (33 shards, 113.646.722.552 bytes, unos 105,8 GiB). El repositorio contiene el modelo ya fusionado: no debe aplicarse de nuevo el adaptador de entrenamiento.

Su relevancia es metodológica: investiga cómo un modelo aprende a partir de resultados distintos sobre la misma tarea (una trayectoria supera el verificador y otra falla), elevando o reduciendo la probabilidad de las acciones aceptadas. Es un checkpoint intermedio sin puntuación independiente en un conjunto de evaluación reservado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Qwen4MoeForConditionalGeneration`, tipo `qwen4_moe`; atención híbrida con 10 repeticiones de 3 capas Gated DeltaNet y 1 capa Qwen Sparse Attention |
| Parámetros totales | 56.823.261.843 (metadatos del Hub); 35B declarados en el modelo base, más ~20B en embeddings de n-gramas y ~2B en predicción multi-token |
| Parámetros activos | ~3B por token (top 8 de 256 expertos enrutados más un experto compartido, anchura intermedia 512) |
| Longitud de contexto | 1.048.576 posiciones configuradas en `config.json`; el límite de llamadas durante el entrenamiento fue sustancialmente menor |
| Tipos de cuantización | No disponible (el checkpoint se publica en BF16; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (33 shards, 113.646.722.552 bytes, ~105,8 GiB) |

Otros datos de configuración heredados del base: 40 capas, anchura oculta 2.048, vocabulario de 248.320; DeltaNet con 16 cabezas de clave y 32 de valor, anchura 128 por cabeza; atención dispersa con 16 cabezas de consulta, 2 de clave/valor, anchura 256 y presupuesto de indexador de 2.048; embedding de n-gramas en la capa 2 con vocabulario base de 10.000.000 y anchura 2.048; codificador de visión y componente de predicción multi-token de una capa conservados.

## Arquitectura y entrenamiento

La arquitectura combina capas Gated DeltaNet (atención lineal recurrente) con capas de Qwen Sparse Attention en un patrón de diez repeticiones de tres DeltaNet más una dispersa, lo que reduce el coste de atención en contextos largos. El bloque de mezcla de expertos enruta cada token a 8 de 256 expertos más uno compartido, de modo que la designación A3B describe cómputo condicional: el servidor debe almacenar el checkpoint completo, incluidos los expertos no activados por un token concreto. Se conservan además el codificador de visión y el componente de predicción multi-token.

El ajuste se realizó mediante aprendizaje por refuerzo sobre 128 entradas de tarea distintas procedentes de 6 conjuntos de datos de Harbor Hub. Los datos aceptados hasta la fecha suman 1.024 trayectorias, 39.756 llamadas al modelo y 34.427.915 tokens de respuesta aceptados. La segunda actualización añadió 64 entradas de tarea nuevas y 512 trayectorias, partiendo del estado de optimizador y adaptador de V1, que a su vez partió de pesos oficiales con factores LoRA inicializados desde cero. El entrenamiento no proporciona parche de referencia ni etiquetas de corrección por comando: solo una puntuación final por trayectoria. La configuración de rollout usó paralelismo tensorial y de expertos de 2 sobre un par de H200 por motor, con el embedding de n-gramas en memoria de host.

## Capacidades

- Generación de texto y razonamiento multiturno sobre tareas de software y terminal.
- Interacción con herramientas y ejecución de acciones en entorno aislado (el entrenamiento se basó en proponer acciones, observar resultados y continuar hasta la evaluación).
- Razonamiento de varios pasos orientado a agentes, con trayectorias que se extienden hasta que la tarea puede calificarse.
- Edición de código y depuración en repositorios, con ejecución de pruebas como parte del bucle.
- Capacidad multimodal declarada por herencia del modelo base (pipeline `image-text-to-text`, codificador de visión conservado), aunque esta etapa de RL solo usó texto e interacciones con herramientas y no valida calidad de imagen o vídeo.
- Predicción multi-token heredada del base; no se valida decodificación especulativa en esta etapa.
- Soporte multilingüe: no disponible.

## Casos de uso

- Reparación automática de errores en repositorios: el modelo puede recibir un fallo de test, editar el código, ejecutar la suite y repetir hasta que pase, que es exactamente el régimen multiturno con recompensa final usado en el entrenamiento.
- Agentes de terminal para tareas de administración de sistemas: ejecución de comandos encadenados con observación de salida y corrección de errores, aprovechando que el ajuste se hizo sobre interacciones de terminal en entorno aislado.
- Integración en pipelines de CI/CD como paso de corrección: ante una compilación o test fallido, el modelo propone cambios y verifica su resultado antes de abrir una revisión.
- Asistentes de desarrollo con tool calling: el patrón de acción-observación-reflexión encaja con bucles de agente que invocan herramientas externas y necesitan decidir el siguiente paso según el resultado.
- Evaluación de metodologías de RL para agentes: sirve como checkpoint de referencia para estudiar el aprendizaje a partir de resultados contrastados sobre la misma tarea sin supervisión paso a paso.
- Investigación en contextos largos: la configuración admite hasta 1.048.576 posiciones, útil para experimentos sobre atención híbrida DeltaNet más dispersa, aunque el comportamiento a esa longitud no está validado.
- Extracción de información de capturas o diagramas: el codificador de visión está conservado, de modo que puede probarse en tareas imagen-texto, con la advertencia de que esta etapa no validó esa modalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que se trata de un checkpoint intermedio y que no se reporta ninguna puntuación de calidad independiente en un conjunto reservado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada. El checkpoint pesa unos 105,8 GiB en BF16, por lo que el almacenamiento completo (incluidos expertos no activados) debe residir en el servidor; a ello hay que sumar caché KV, estados recurrentes, búferes de comunicación y kernels.
- GPU recomendadas: la configuración de rollout usó un par de H200 por motor con paralelismo tensorial y de expertos de 2, y el embedding de n-gramas en memoria de host. No se han establecido requisitos mínimos de hardware.
- GPU de consumo: no disponible; con 105,8 GiB en BF16 no cabe en una GPU de consumo sin cuantización, y no se documentan variantes cuantizadas.
- Opciones de despliegue: se requiere una versión del stack de inferencia que soporte explícitamente Qwen4 MoE y su tokenizador; el repositorio incluye tokenizador y procesador en Python. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. El límite práctico depende de la longitud de contexto, el número de secuencias concurrentes y la ubicación del embedding de n-gramas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V2-BF16 | 56.823.261.843 totales en metadatos; ~3B activos | 1.048.576 configurados | Sin puntuación publicada (checkpoint intermedio) | Apache 2.0 | Hugging Face, 23 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (base) | 35B declarados, ~3B activos, más ~20B en n-gramas y ~2B en MTP | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face, revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8` |
| Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V1-BF16 | No disponible | No disponible | Sin puntuación publicada | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio de investigación: no hay puntuación de calidad independiente en un conjunto reservado, por lo que no debe asumirse una mejora medible frente al base.
- El repositorio contiene el modelo ya fusionado; aplicar de nuevo el adaptador de entrenamiento duplicaría la actualización.
- No se ha validado la calidad de imagen o vídeo pese a la etiqueta multimodal heredada del base.
- No se ha validado la decodificación especulativa ni el comportamiento a un millón de tokens; el límite de llamadas durante el entrenamiento fue sustancialmente menor que el contexto configurado.
- El entrenamiento se centró en texto e interacciones con herramientas en tareas de software y terminal; el rendimiento fuera de ese dominio no está caracterizado.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado en la información disponible; en tareas de código y terminal el riesgo se mitiga ejecutando y verificando las acciones en un entorno aislado.
- Idiomas soportados: no disponibles, lo que impide garantizar cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios; el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas.
- Requisitos mínimos de hardware no establecidos; el despliegue exige stacks que soporten Qwen4 MoE y su tokenizador.
- El repositorio excluye estado del optimizador, adaptadores separados, paquetes de tareas, prompts, trayectorias y contenidos del entorno aislado, por lo que la reproducibilidad del entrenamiento no es completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vosldtgbj/Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V2-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Model card del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/README.md
- Checkpoint anterior V1: https://huggingface.co/vosldtgbj/Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V1-BF16
- Perfil del autor: https://huggingface.co/vosldtgbj
- Paper de LoRA (arXiv:2106.09685): https://arxiv.org/abs/2106.09685
- Paper referenciado (arXiv:2610.11959): https://arxiv.org/abs/2610.11959
