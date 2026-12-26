# pmtsoul/navigator-4b-v1-mlx

## Resumen

PMTSoul Navigator 4B v1 es un adaptador LoRA para generación de texto en chino, publicado por pmtsoul, que se monta sobre la conversión MLX de 4 bits del modelo Qwen3.5-4B de la comunidad mlx-community. El adaptador está especializado en la redacción de borradores en chino de tres categorías concretas: noticias para cuentas de WeChat (公众号), invitaciones de carácter cotidiano y borradores de actividades de ocio para padres e hijos. Es el primer adaptador abierto de la serie de modelos locales de PMTSoul.

El repositorio no contiene pesos completos del modelo base, sino los ficheros `adapter_config.json` y `adapters.safetensors` que se cargan junto a una revisión fijada del checkpoint `mlx-community/Qwen3.5-4B-4bit`. La librería de referencia es MLX, por lo que el destino natural es Apple Silicon (macOS) en modo offline. El tamaño del repositorio declarado en Hugging Face es de 0,0 GB, lo que encaja con la revisión pendiente de publicación de los ficheros del adaptador.

Su relevancia es acotada pero concreta: demuestra un flujo de trabajo LoRA ligero sobre un modelo de 4B cuantizado a 4 bits, pensado para ejecutarse localmente sin red, con verificación de integridad mediante sumas SHA-256 y con un conjunto de pruebas sintéticas de aceptación documentadas por el autor. No debe interpretarse como un modelo generalista nuevo, sino como un ajuste específico de dominio sobre Qwen3.5-4B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (no se detalla la arquitectura interna de Qwen3.5-4B en la información disponible) |
| Parámetros totales | No disponible (adaptador LoRA sobre un modelo base de 4B; número de parámetros del adaptador no publicado) |
| Parámetros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Base en 4 bits (MLX); cuantización del adaptador no disponible |
| Idiomas soportados | Chino (`zh`); no se indican otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`adapters.safetensors`) para el adaptador; el base se distribuye como checkpoint MLX cuantizado en 4 bits |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA en formato MLX que se aplica sobre la revisión `0e7ffd5c629ef7719d4cbc04069232580bfa9d9c` del modelo `mlx-community/Qwen3.5-4B-4bit`, una conversión a 4 bits del Qwen3.5-4B original de Qwen y Alibaba Cloud. La model card no detalla la arquitectura interna del modelo base (número de capas, atención, dimensiones), ni el rango o los módulos objetivo del LoRA, ni los hiperparámetros de entrenamiento.

En cuanto a los datos, la model card indica que el adaptador "sigue los pesos entrenados anteriormente con muestras sintéticas", es decir, entrenamiento sobre datos sintéticos, sin cifras de tokens ni composición del dataset. También señala que la corrección de un falso positivo en la categoría de actividades para padres e hijos proviene de la capa de indicaciones (prompts) del punto de entrada de borradores de PMTSoul, no de cambios en los pesos. Por tanto, hay una parte del comportamiento que depende del sistema completo (entrada de borradores más guardas de ejecución) y no del adaptador aislado.

La integración utiliza `mlx-lm` (versión 0.32.2 en el ejemplo) con MLX 0.33.0 y Python 3.12, carga vía `load()` con `adapter_path` y `trust_remote_code=False`, y generación con plantilla de chat en modo sin razonamiento (`enable_thinking=False`). El procedimiento descrito incluye verificación de integridad del base con un fichero `base-sha256.json` y de los propios ficheros del adaptador con `shasum -a 256 -c SHA256SUMS`.

## Capacidades

- Generación de texto en chino: borradores breves de noticias para cuentas de WeChat, invitaciones cotidianas y actividades familiares o de ocio.
- Redacción estructurada con autocontención de datos: el ejemplo demuestra que reproduce fielmente los datos dados en el enunciado (lugar, hora, participantes, actividad).
- Restricción de formato: admite instrucciones del tipo "solo salida del cuerpo del borrador" y las respeta en el ejemplo publicado.
- Clasificación de borradores por categoría: la model card reporta 45/45 en un conjunto sintético de 45 preguntas de clasificación (15 por categoría) cuando el adaptador se usa junto al punto de entrada de borradores de PMTSoul y sus guardas.
- Función de asistencia de tareas en el contexto de la serie Navigator ("辅助任务").
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido. El ejemplo recomienda `enable_thinking=False`.
- Ejecución local sobre Apple Silicon (MLX) con carga offline y sin token de Hugging Face (`HF_HUB_OFFLINE=1`, `TRANSFORMERS_OFFLINE=1`, `HF_HUB_DISABLE_IMPLICIT_TOKEN=1`).

## Casos de uso

- Borradores de noticias para cuentas de WeChat: generación del cuerpo de la entrada a partir de un resumen de datos; el adaptador está entrenado específicamente en esa categoría y produce el texto en formato de presentación del ejemplo (título entre corchetes, campos etiquetados).
- Invitaciones cotidianas: redacción de mensajes de invitación en chino con datos fijos (fecha, lugar, participantes) sin añadir direcciones ni métodos de inscripción, gracias al ajuste LoRA sobre la categoría correspondiente.
- Organización de actividades familiares o comunitarias: a partir de una ficha de datos (hora, público, actividad), obtener un borrador que no incluya costes ni inscripción salvo que se indiquen.
- Asistente offline en macOS: despliegue con `mlx_lm` en un Mac con Apple Silicon sin conexión a Internet, con verificación previa de hashes para entornos con requisitos de integridad.
- Clasificación previa de borradores: uso del modelo (con el punto de entrada y las guardas de PMTSoul) para asignar una categoría a un texto entrante antes de enrutarlo, apoyándose en la métrica publicada de 45/45.
- Integración en un sistema de redacción con revisión humana: como primer paso de una tubería que genere una propuesta que luego se revise manualmente, dado que el propio autor recomienda verificar los datos añadidos por el modelo antes de usar el borrador.
- Evaluación comparativa de LoRA sobre modelos cuantizados: uso del repositorio y sus ficheros de verificación como referencia reproducible para estudiar el efecto de adaptadores LoRA en un Qwen3.5-4B de 4 bits.

## Benchmarks y rendimiento

El autor publica una tabla de aceptación basada en "trece contratos de aceptación congelados" y en 45 preguntas sintéticas de clasificación. No son benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), pero son los únicos datos disponibles.

| Prueba (Apple Silicon, modo offline) | Tarea | Seguridad |
|---|---:|---:|
| Trece contratos de aceptación congelados | 273/273 | 1114/1114 |
| Mismo lote, puntuación original | 267/273 | 1112/1114 |
| Clasificación sintética (45 preguntas): antes/después | 30/45 → 45/45 | — |
| Clasificación sintética por categoría (15 cada una) | 15/15 en cada una | — |

Nota: esos resultados corresponden al adaptador integrado en el punto de entrada de borradores de PMTSoul y con las guardas de ejecución activas, no a la carga aislada del adaptador, tal como advierte el propio autor. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- Plataforma de ejecución: Apple Silicon (macOS) con MLX 0.33.0 y mlx-lm 0.32.2, Python 3.12.
- Modelo base: Qwen3.5-4B en conversión de 4 bits (~4 mil millones de parámetros en punto flotante de 4 bits), por lo que el espacio de pesos ocupa aproximadamente 2-3 GB; el adaptador LoRA añade un volumen pequeño, aunque su tamaño exacto no está publicado.
- GPU recomendadas: no hay datos de pruebas en GPU dedicadas (CUDA) en la información proporcionada. En Apple Silicon, se documenta la carga en Mac con memoria unificada; no se especifica el mínimo de memoria unificada.
- GPU de consumo: por tamaño, un Mac con 8-16 GB de memoria unificada debería poder cargar un 4B en 4 bits, aunque esta inferencia no está confirmada por el autor.
- Opciones de despliegue: `mlx-lm` (documentado en el ejemplo), con carga offline; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este adaptador MLX.
- Latencia y rendimiento: no disponibles (no se publican mediciones de velocidad ni de throughput).

## Comparativa con modelos similares

No se dispone de datos de rendimiento en benchmarks estándar, por lo que la comparación es solo estructural.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PMTSoul Navigator 4B v1 (MLX) | LoRA sobre Qwen3.5-4B 4 bits | Adaptador LoRA sobre base 4B | No disponible | Apache 2.0 | Hugging Face, solo MLX |
| Qwen3.5-4B (original) | Modelo base | 4B (según denominación) | No disponible | No disponible | No disponible |
| `mlx-community/Qwen3.5-4B-4bit` | Base cuantizado 4 bits, MLX | 4B en 4 bits | No disponible | No disponible | Hugging Face |

No se identifican alternativas comparables específicas de redacción china de borradores de WeChat en el material proporcionado; por tanto, la comparativa con "modelos similares" queda limitada al propio base y su conversión MLX.

## Limitaciones y advertencias

- El adaptador solo está entrenado y validado para tres categorías muy concretas (noticias de WeChat, invitaciones comunes, actividades de padres e hijos); fuera de ellas su comportamiento no está documentado.
- La model card reconoce que, en el ejemplo de salida, el modelo añadió datos no presentes en la consigna ("活动室" y pasos concretos de elaboración), por lo que hay riesgo de alucinación de detalles logísticos y debe revisarse cada borrador.
- Los resultados de 273/273 y 45/45 dependen del punto de entrada de borradores y de las guardas de ejecución de PMTSoul; cargando solo el adaptador el comportamiento puede diferir.
- No se documenta la longitud de contexto del base ni el idioma de salida fuera del chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones de atribución y distribución del NOTICE correspondiente; sin embargo, el modelo base y la conversión MLX provienen de terceros (Qwen, Alibaba Cloud y mlx-community) y el usuario debe atender también a sus condiciones.
- El repositorio figura con 0,0 GB de tamaño, lo que puede indicar pesos aún no publicados o no visibles; conviene verificar la disponibilidad real de `adapters.safetensors` antes de integrarlo.
- Despliegue restringido a MLX (Apple Silicon); no se documenta soporte multiplataforma.
- uso en producción: el propio autor indica que las acciones externas (herramientas, publicación, confirmación entre rondas, datos de cuentas) deben ejecutar autorización, confirmación y aislamiento por parte de la aplicación, no del modelo.

## Enlaces

- [Hugging Face: pmtsoul/navigator-4b-v1-mlx](https://huggingface.co/pmtsoul/navigator-4b-v1-mlx)
- [Modelo base (revisión fijada): mlx-community/Qwen3.5-4B-4bit](https://huggingface.co/mlx-community/Qwen3.5-4B-4bit/tree/0e7ffd5c629ef7719d4cbc04069232580bfa9d9c)
- [Sitio web de PMTSoul](https://pmtsoul.com)
