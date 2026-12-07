# zimplex/roboturn-pear-rl-task512-t50-lr1e6-b32-20261126

## Resumen

Roboturn PEAR-RL es un checkpoint de ajuste por refuerzo (RL) construido sobre una arquitectura Qwen3.5 multimodal, publicado por el usuario zimplex en Hugging Face. El modelo resuelve tareas de razonamiento agéntico multi-turno en entornos interactivos: se entrena con 512 tareas, grupos de 8 trayectorias por prompt, un límite de 50 turnos y un presupuesto de contexto de 172.032 tokens (8.192 de prompt más 163.840 de respuesta). El checkpoint publicado corresponde al paso 100 de un run de 100 pasos con tasa de aprendizaje 1e-6 y tamaño de lote 32.

Su relevancia es doble. Por un lado, es un ejemplo de modelo multimodal (image-text-to-text) afinado con RL para tareas de agente con horizonte largo, no solo para generación de texto. Por otro, la model card documenta con un nivel de detalle inusual el proceso de validación: hashes SHA256 por fichero, verificación CRC32C y EOF de los shards, y una evaluación independiente con cero actualizaciones de optimizador sobre 223 casos de 157 tareas.

El resultado de esa evaluación fresca es de 17/99 éxitos en el conjunto heldout y 32/124 en el pool, a temperatura 0,2 con una trayectoria por caso. Los agregados nativos originales son 18/99 y 40/124 respectivamente. El repositorio ocupa 500,7 GB e incluye tanto el estado del optimizador como una exportación separada de pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 27.356.728.560 (27,36 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 172.032 tokens en entrenamiento y evaluación (8.192 de prompt + 163.840 de respuesta) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards: 49,8 GB y 5,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de la familia Qwen3.5, según el tag `qwen3_5` y el pipeline `image-text-to-text`, lo que implica un transformer multimodal con torre de visión y procesador de vídeo (el repo incluye `video_preprocessor_config.json`). No se detalla en la model card el número de capas, la dimensión oculta, el mecanismo de atención ni si emplea mezcla de expertos; esos datos no están disponibles.

El entrenamiento es un proceso de RL con verificación de entorno: 512 tareas, lote de 32, 8 trayectorias por grupo de prompt, tasa de aprendizaje 1e-6, límite de 50 turnos y 100 pasos totales. La continuación del estado del optimizador se reanudó en el checkpoint 40 y siguió hasta el 100. El checkpoint nativo contiene 67 ficheros de estado completo; la exportación pública a Hugging Face incluye 17 ficheros privados, de los cuales 14 son estándar (modelo, procesador, tokenizador, licencia). Ambos shards pasaron verificación de SHA256 completo, tamaño, CRC32C y EOF. La revisión de origen es `a98eb4cc227daef9e683a103f775bc2efc5fc19d`.

## Capacidades

- Generación de texto y razonamiento multi-turno en entornos interactivos con hasta 50 turnos por episodio.
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text), con soporte de vídeo según la configuración del procesador.
- Razonamiento agéntico de varios pasos: el entrenamiento RL con recompensas de entorno sugiere optimización para completar tareas, no solo para producir respuestas plausibles.
- Tool calling y function calling: no se documenta explícitamente en la model card; no disponible.
- Capacidades multilingües: no documentadas; no disponible.
- Modo thinking: no se menciona en la información disponible.

## Casos de uso

- Agentes de automatización de tareas en entornos simulados: el modelo se ha entrenado específicamente con recompensas de entorno y 50 turnos por episodio, lo que lo hace adecuado para bucles de acción-observación donde hay que completar una tarea en pasos sucesivos.
- Evaluación de pipelines de RL: sirve como checkpoint de referencia para reproducir el run PEAR-RL (512 tareas, lote 32, lr 1e-6) y comparar curvas de éxito entre pasos 40 y 100.
- Procesamiento de documentos con imagen y texto: al ser multimodal, puede recibir capturas, diagramas o fotogramas junto con instrucciones textuales y razonar sobre ambos.
- Investigación en verificación de checkpoints: el repo incluye hashes por fichero y pruebas de integridad, útil para estudiar trazabilidad de artefactos de entrenamiento.
- Prototipado de asistentes con contexto muy largo: la ventana de 172.032 tokens permite mantener historiales extensos de interacción sin truncar.
- Análisis de vídeo de corta duración: la presencia de `video_preprocessor_config.json` habilita experimentos con entrada de vídeo, aunque no se documenta el rendimiento en esa modalidad.

## Benchmarks y rendimiento

Los únicos resultados publicados son las tasas de éxito de la evaluación del propio entorno de entrenamiento, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan tal cual, sin comparación con otros modelos.

| Evaluación | Heldout | Pool | Condiciones |
|---|---|---|---|
| Agregados nativos originales (validation100) | 18/99 | 40/124 | temperatura 0,2, 1 trayectoria por caso |
| Evaluación fresca independiente del checkpoint 100 | 17/99 | 32/124 | temperatura 0,2, 1 trayectoria por caso, 50 turnos, 172.032 tokens, cero actualizaciones de optimizador |

La cobertura de identidades del dump original es de 194 de 223 casos verificados directamente; 29 identidades no se pudieron recuperar de los logs de los workers. La evaluación fresca sí completó los 223 casos solicitados sobre 157 tareas y pasó todas las comprobaciones de integridad.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55 GB solo para pesos (27,36 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV para 172.032 tokens, que puede ser muy elevado.
- En cuantización de 8 bits: unos 27-28 GB de pesos; en 4 bits: unos 14-15 GB, aunque no se publican versiones GGUF ni cuantizadas oficiales.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 con contexto largo; configuraciones multi-GPU para aprovechar la ventana completa de 172.032 tokens.
- GPU de consumo: una RTX 4090 (24 GB) no cabe en BF16; en 4 bits podría caber con contexto recortado, pero requeriría conversión manual a GGUF/AWQ, no disponible en el repo.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI si soportan la arquitectura Qwen3.5 multimodal; llama.cpp/Ollama solo tras conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de especificaciones internas suficientes para una comparación rigurosa con alternativas de la misma categoría. Se indica a continuación lo que se conoce.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Roboturn PEAR-RL (este) | 27,36 mil millones | 172.032 tokens (entrenamiento/evaluación) | Apache 2.0 | Hugging Face, safetensors |
| Alternativas multimodales de tamaño similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de éxito son bajos en términos absolutos: 17/99 en heldout y 32/124 en pool. No es un modelo listo para producción sin validación adicional.
- La procedencia de la validación original está incompleta: 29 de 223 identidades de caso no se pudieron recuperar, y el gate de identidad de 223 casos sigue en falso.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera del entorno de entrenamiento; el riesgo de alucinación en dominios no cubiertos es desconocido pero probable.
- El repo de 500,7 GB incluye estado de optimizador; descargarlo completo es costoso y la mayoría de ese contenido no es necesario para inferencia.
- No hay versiones cuantizadas oficiales ni GGUF, lo que limita el despliegue en hardware de consumo.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base Qwen3.5 del que deriva, ya que la model card no detalla la procedencia exacta de los pesos originales.
- El modelo está entrenado para tareas concretas de un entorno específico; su generalización a otros entornos no está demostrada.

## Enlaces

- Hugging Face: https://huggingface.co/zimplex/roboturn-pear-rl-task512-t50-lr1e6-b32-20261126
- Revisión de origen citada en la model card: `a98eb4cc227daef9e683a103f775bc2efc5fc19d`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
