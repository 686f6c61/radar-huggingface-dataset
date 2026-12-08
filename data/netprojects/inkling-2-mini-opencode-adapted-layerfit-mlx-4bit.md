# netprojects/Inkling-2-Mini-opencode-adapted-LayerFit-MLX-4bit

## Resumen

Inkling-2-Mini-opencode-adapted-LayerFit-MLX-4bit es una cuantización de 4 bits en formato MLX del adaptador OpenCode de Harness Hub sobre el modelo base Inkling-2-Mini de Thinking Machines. La publica el usuario netprojects y está pensada para ejecución local en Apple Silicon mediante la librería mlx-vlm. El modelo conserva la modalidad image-text-to-text del original, es decir, acepta imágenes y texto como entrada y genera texto.

El artefacto no es un modelo entrenado desde cero, sino un build de precisión mixta: las 96 proyecciones de atención que estaban fusionadas en BF16 se recuantizan al layout estándar de LayerFit, mientras que los pesos del draft original se mantienen para decodificación especulativa (aunque el autor indica que esta no se probó en esta release). El resultado ocupa 17,2 GB en el repositorio y declara 26.388.641.280 parámetros en los safetensors.

Su relevancia es acotada y práctica: ofrece un punto de partida reproducible para servir un modelo multimodal conversacional con soporte de tool calling en macOS, con licencia Apache 2.0 y un pipeline de pruebas mínimo documentado por el autor. No hay datos publicados de benchmarks ni de rendimiento, por lo que debe evaluarse como artefacto de despliegue más que como modelo con métricas verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling-2-Mini; el artefacto es un build MLX de precisión mixta con proyecciones de atención en layout LayerFit) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX, precisión mixta; pesos del draft conservados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es Inkling-2-Mini, de Thinking Machines, sobre el que Harness Hub aplicó un adaptador orientado a OpenCode. La model card del artefacto no describe la arquitectura interna del base (transformer, MoE u otra), ni el volumen o composición de los datos de entrenamiento, ni si hubo RLHF o DPO. Tampoco se detalla el proceso de adaptación de Harness Hub más allá de su identificador de commit (`4e3d1b47c9de6dca6c61583ab0d44fe9a92cce92`).

La innovación técnica documentada es de empaquetado: se recuantizan 96 proyecciones de atención fusionadas en BF16 al layout LayerFit en 4 bits, manteniendo los pesos del draft para decodificación especulativa. El autor advierte explícitamente de que la decodificación especulativa no se probó en esta release, por lo que no debe asumirse ninguna ganancia de latencia por esa vía.

## Capacidades

- Generación de texto conversacional multi-turno en formato compatible con la API de OpenAI.
- Entrada multimodal image-text-to-text: acepta imágenes junto con texto.
- Tool calling / function calling: el autor verificó nombre de función, argumentos y continuación con resultado de herramienta en una prueba de dos turnos.
- Integración con el servidor `mlx_vlm.server` para servir el modelo localmente.
- Capacidades multilingües: no disponibles (no se declaran idiomas en la model card).
- Modo thinking: no confirmado en la información disponible.
- Decodificación especulativa: pesos presentes, pero no probada en esta release.

## Casos de uso

- Asistente de código local en macOS: servir el modelo con `mlx_vlm.server` y conectarlo a un cliente compatible con la API de OpenAI para autocompletado y explicación de código, aprovechando el adaptador OpenCode y el soporte de tool calling verificado.
- Automatización de tareas con herramientas: usar el function calling para que el modelo invoque funciones locales (lectura de ficheros, ejecución de comandos) en flujos de agente de un solo paso o de pocos pasos, dado que el autor validó la continuación con resultado de herramienta.
- Análisis de capturas de pantalla: al ser image-text-to-text, puede procesar imágenes de interfaz o diagramas y devolver descripciones o instrucciones en texto, útil en herramientas de soporte técnico.
- Prototipado de agentes en Apple Silicon: emplear el build MLX para iterar rápidamente en local sin depender de GPUs NVIDIA, con un consumo de disco de 17,2 GB.
- Evaluación de pipelines multimodal: usar el snapshot como fixture de pruebas de integración para verificar que un cliente OpenAI-compatible gestiona imágenes y tool calls correctamente.
- Despliegue en estaciones de trabajo Mac: servir el modelo en una máquina Apple Silicon para tareas de asistencia interna con datos que no deben salir del equipo, gracias a la licencia Apache 2.0 y a la ejecución local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que las pruebas realizadas (un fixture de generación visual y una prueba de API de dos turnos) no constituyen un benchmark y no establecen compatibilidad con el cliente OpenCode.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 17,2 GB en disco; en ejecución se requiere al menos esa cantidad de memoria unificada, más overhead del runtime. No hay cifras oficiales de consumo en inferencia.
- GPU recomendadas: Apple Silicon exclusivamente (formato MLX). No es ejecutable en CUDA sin conversión previa.
- Cabe en consumer hardware: sí, en equipos Apple Silicon con memoria unificada suficiente (orientativamente 24 GB o más, aunque no está confirmado por el autor).
- Opciones de despliegue: `mlx_vlm.server` con `mlx-vlm==0.8.2` (ruta probada por el autor). Otras opciones como llama.cpp, vLLM, Ollama o TGI no están soportadas para este formato sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-opencode-adapted-LayerFit-MLX-4bit | 26,4 B | no disponible | MLX safetensors 4-bit | Apache 2.0 | Build para Apple Silicon con adaptador OpenCode |
| harness-hub/Inkling-2-Mini-opencode-adapted | no disponible | no disponible | safetensors (BF16, presumiblemente) | no disponible | Modelo base del adaptador, sin cuantizar |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Modelo original de Thinking Machines |

No se dispone de datos de rendimiento de ninguno de los tres, por lo que la comparación se limita a formato, licencia y linaje.

## Limitaciones y advertencias

- No hay benchmarks publicados; el rendimiento real en tareas de código, matemáticas o visión es desconocido.
- La model card no declara idiomas soportados, lo que impide garantizar calidad en castellano u otros idiomas.
- La decodificación especulativa no fue probada; los pesos del draft están presentes pero su comportamiento es incierto.
- El autor advierte de que las pruebas realizadas no establecen compatibilidad con OpenCode como cliente.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA, ROCm ni CPU convencional sin reconversión.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben asumirse los del modelo base, que tampoco se detallan.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto derivado conviene verificar las condiciones del modelo base y del adaptador de Harness Hub antes de producción.
- El repositorio tiene 0 descargas y 0 likes, sin comunidad que valide su funcionamiento en distintos entornos.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-opencode-adapted-LayerFit-MLX-4bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-opencode-adapted
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
