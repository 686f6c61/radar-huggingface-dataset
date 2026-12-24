# Unidroid/pi05-franka-tabletop-v1-pi05-v1-10

## Resumen

Unidroid/pi05-franka-tabletop-v1-pi05-v1-10 es un checkpoint de politica robotica Vision-Language-Action (VLA) ganador de la primera fase del desafio "Franka Tabletop Pi0.5 Training Challenge", organizado por Unidroid sobre simulacion Isaac Sim. El modelo se ejecuta sobre el runtime "brain" denominado π0.5 (variante pi05-v1) y produce acciones de tipo delta de posicion articular (joint_pos_delta) de 8 dimensiones para un brazo Franka en tareas de sobremesa (tabletop).

El modelo resuelve el problema de control de un manipulador Franka a partir de observaciones visuales y de estado, mediante una arquitectura VLA con flow matching. El repositorio ocupa 6,5 GB y contiene checkpoints en formato JAX Orbax, no pesos en safetensors ni GGUF. No se dispone de informacion sobre el numero de parametros, la longitud de contexto, los idiomas ni el dataset de entrenamiento en los metadatos publicados.

Es relevante ahora porque representa un ejemplo verificado y reproducible de un checkpoint VLA entrenado para un benchmark concreto de robotica simulada, con evaluacion independiente (60 episodios, 75,0 % de exito, score 0,712) y trazabilidad completa de la submission firmada por el participante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) con flow matching; runtime π0.5 (pi05-v1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | JAX Orbax (runtime brain-comm v1.0.0); bundle adicional submission.zip |

Metadatos adicionales:

| Campo | Valor |
|---|---|
| Espacio de acciones | joint_pos_delta, 8 dimensiones |
| Simulador | Isaac Sim |
| Tarea | Franka Tabletop (repositorio Unidroid-AI/task-franka-tabletop) |
| Runtime | ghcr.io/unidroid-ai/brain (imagen con digest sha256:2b130d0f...) |
| Tamano del repositorio | 6,5 GB |
| Descargas | 24 |
| Fecha de creacion | 2026-12-16 |
| Ultima actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

El modelo es un checkpoint de politica VLA con flow matching, disenado para control de un manipulador Franka en tareas de sobremesa dentro de Isaac Sim. El runtime asociado, π0.5 (pi05-v1), recibe observaciones del entorno simulado y emite comandos de delta de posicion articular de 8 dimensiones. El checkpoint se sirve en formato JAX Orbax, lo que implica un stack de inferencia en JAX en lugar de los habituales en PyTorch, y requiere la imagen de runtime brain-comm v1.0.0 para cargar los pesos.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF/DPO u otras tecnicas de alineamiento, ni detalles de la arquitectura interna (backbone visual, codificador de lenguaje, decodificador de acciones). El repositorio incluye submission.zip con el codigo, la receta de entrenamiento y el agent.yaml firmado por el participante, lo que permite reproducir la evaluacion, pero esos contenidos no se detallan en la model card. La submission fue verificada por Unidroid como copia byte a byte del commit original (hash de manifiesto d73ef906...).

## Capacidades

- Generacion de acciones de control para un brazo Franka en simulacion Isaac Sim, en el espacio joint_pos_delta de 8 dimensiones.
- Ejecucion de tareas de manipulacion de sobremesa (tabletop) segun los episodios definidos por el repositorio de tareas del desafio.
- Inferencia bajo el runtime π0.5 (pi05-v1) con checkpoints JAX Orbax.
- Reproduccion completa de la evaluacion mediante la imagen de runtime fijada por digest y el bundle submission.zip.
- No consta soporte de tool calling, agentes multi-paso, vision general, audio ni capacidades multilingues; el uso esta acotado al dominio robotico del desafio.

## Casos de uso

- Investigacion en robotica simulada: validar y comparar politicas VLA en Isaac Sim reutilizando los episodios y el entorno de evaluacion del desafio.
- Reproduccion de resultados: cargar los pesos con la imagen brain-comm v1.0.0 y el bundle submission.zip para reproducir el 75,0 % de exito y el score 0,712 reportados.
- Linea base para nuevos entrenamientos: servir como referencia para futuras fases del desafio o para experimentos de fine-tuning sobre el mismo espacio de acciones.
- Estudio de tecnicas de flow matching en control: analizar como el runtime convierte observaciones en deltas articulares de 8 dimensiones en un brazo Franka.
- Auditoria de submissions: usar los hashes de manifiesto y de bundle para verificar la integridad de checkpoints en pipelines de evaluacion independiente.
- Prototipado de pipelines de evaluacion robotica: integrar el runtime y los repositorios de tarea fijados a commits concretos en flujos automatizados de validacion.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en el model-index y en la model card:

| Metrica | Valor | Verificado | Notas |
|---|---|---|---|
| Success rate | 75 (75,0 %) | No | 60 episodios de evaluacion |
| Score | 0,712 | No | Media ponderada por stake entre validadores |

El entrenamiento del modelo corresponde al desafio "Franka Tabletop Pi0.5 Training Challenge – Phase 1" sobre el dataset/tarea pi05-franka-tabletop-v1, y la model card lo identifica como ganador de la fase. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 6,5 GB, pero no se especifica el consumo de memoria del runtime JAX ni el reparto entre host y GPU.
- GPU recomendadas: no disponible. No se indican modelos de GPU (A100, H100, RTX 4090 u otros) en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime brain-comm v1.0.0 mediante la imagen ghcr.io/unidroid-ai/brain fijada por digest (sha256:2b130d0f...); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, formatos incompatibles con checkpoints JAX Orbax.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-franka-tabletop-v1-pi05-v1-10 | no disponible | no disponible | 75,0 % success rate (60 episodios) | other | Hugging Face, 24 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy acotado: la politica esta entrenada para el espacio de acciones joint_pos_delta de 8 dimensiones y la tarea Franka Tabletop en Isaac Sim; no se documenta generalizacion fuera de ese entorno.
- Evaluacion limitada: 75,0 % de exito sobre 60 episodios privados, marcada como no verificada en el model-index; el score 0,712 es una media ponderada por stake.
- Licencia "other": las condiciones exactas no se detallan en la model card, por lo que el uso comercial requiere consultar los terminos del desafio y del runtime.
- Dependencia del runtime: la carga de pesos depende de una imagen concreta (brain-comm v1.0.0) y de un formato JAX Orbax, sin soporte documentado en herramientas habituales como vLLM o llama.cpp.
- Reproducibilidad condicionada: requiere el bundle submission.zip, el agent.yaml firmado y los repositorios de tarea fijados a commits concretos.
- Sin informacion sobre sesgos, riesgo de alucinacion, multilingue ni cuantizacion; no aplican conclusiones fuera del ambito robotico documentado.
- Riesgo de sobreajuste a los episodios del desafio: al ser una submission de competicion, el rendimiento en escenarios nuevos no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/Unidroid/pi05-franka-tabletop-v1-pi05-v1-10
- Repositorio de tarea: https://github.com/Unidroid-AI/task-franka-tabletop.git
- Plantilla: https://github.com/Unidroid-AI/template-pi05
- Imagen de runtime: ghcr.io/unidroid-ai/brain@sha256:2b130d0fe93804372aede2ce078aa9f26961c713ed477c263e9bed15b3df29e6
- Repositorio original de la submission: retteb428/pi05-phase1-s2 (commit 03521a658e5b72d1ead90b95325b03c341fb8174)
