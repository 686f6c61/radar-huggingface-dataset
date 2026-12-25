# quantumlinux/shade-titanium-GGUF

## Resumen

Shade Titanium 3.7 es un ajuste fino (fine-tune) del modelo Qwen3.5-4B de Alibaba, distribuido en formato GGUF y orientado a responder en español y a asistir con la distribución Quantum Linux. Lo publica el usuario quantumlinux bajo el paraguas de la comunidad de Quantum, con licencia Apache 2.0, y está pensado para ejecutarse localmente a través de Ollama, sin conexión a internet ni envío de datos a terceros.

Se trata de un modelo de 4.000 millones de parámetros derivado de la familia Qwen3.5, cuantizado a Q4_K_M con un tamaño de archivo de 2,7 GB. Su relevancia principal es práctica: permite a usuarios de Quantum Linux disponer de un asistente local ajustado en español, con una función opcional de razonamiento extendido («Pensar») y sin dependencias de servicios en la nube.

El modelo está recién publicado (25 de diciembre de 2026) y cuenta con 0 descargas por el momento, por lo que no existen datos externos de evaluación disponibles. La información técnica detallada procede únicamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, basada en Qwen/Qwen3.5-4B); detalles completos no disponibles |
| Parametros totales | 4.000 millones (modelo base Qwen3.5-4B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (2,7 GB) |
| Idiomas soportados | Espano (declarado); capacidades multilingues del modelo base no confirmadas en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3.5-4B, una arquitectura transformer densa de la familia Qwen3.5 de Alibaba. La model card no detalla el proceso de entrenamiento: no indica el número de tokens utilizados, la composición del dataset ni la existencia de fases de RLHF o DPO. Tampoco especifica la longitud de contexto del modelo base. Únicamente señala que fue «afinado por la comunidad de Quantum» para responder en español y asistir con Quantum Linux.

La innovación destacable desde el punto de vista de uso es la integración de una plantilla de chat propia basada en el formato ChatML de Qwen, que la aplicación Shade aplica automáticamente; fuera de esa app el autor recomienda proporcionar instrucciones de sistema explícitas. El modelo incluye una función de razonamiento extendido denominada «Pensar», que activa un modo de razonamiento más profundo (en inglés suele implementarse mediante etiquetas think, aunque la model card no especifica el mecanismo técnico).

## Capacidades

- Generación de texto en español, orientada a asistencia general sobre PC y sobre Quantum Linux.
- Modo de razonamiento extendido («Pensar») para problemas que requieren razonamiento en varios pasos.
- Asistencia técnica con Quantum Linux: configuración, comandos y resolución de dudas del sistema.
- Asistencia con el PC del usuario: consultas generales de sistema y mantenimiento.
- Soporte de plantilla de chat en formato ChatML de Qwen.
- Ejecución local con Ollama, sin conexión a internet.
- Capacidades del modelo base Qwen3.5 (código, matemáticas, tool calling, etc.): no confirmadas explícitamente en la model card; no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Asistente técnico de Quantum Linux: el modelo está ajustado para resolver dudas sobre la distribución, configuraciones y comandos, lo que lo hace idóneo para integrarse en la aplicación Shade como ayuda contextual del sistema operativo.
- Atención al usuario de escritorio: consultas sobre gestión de archivos, instalación de paquetes o problemas de arranque, ejecutadas completamente en local para preservar la privacidad de lo que el usuario escribe.
- Configuración de entorno sin conexión: en máquinas sin acceso a red (entornos aislados, equipos de campo), el modelo puede responder instrucciones básicas de configuración del sistema a partir de su despliegue GGUF local.
- Resolución de incidencias con razonamiento extendido: activando el modo «Pensar», el modelo puede abordar problemas técnicos de varios pasos (por ejemplo, diagnosticar conflictos de dependencias o de servicios) antes de proponer una solución.
- Integración en scripts y herramientas locales: al estar empaquetado como GGUF para Ollama, puede llamarse desde scripts propios mediante la API local de Ollama para generar explicaciones o resúmenes en español de salidas de comandos.
- Apoyo educativo en español: el ajuste en español permite utilizarlo como asistente de consulta en español para usuarios hispanohablantes que trabajan con Linux y no desean depender de modelos en inglés.
- Prototipado de asistentes privados: por su tamaño reducido y licencia Apache 2.0, sirve como base para derivar asistentes de dominio específico sin restricciones de licencia comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,7 GB solo para los pesos en cuantización Q4_K_M; con la caché de contexto y el estado de la plantilla de chat se recomienda contar con 4 GB de VRAM o más.
- GPU recomendadas: no se especifican en la model card; por tamaño, el modelo es compatible con GPU de gama media reciente (p. ej. RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070) y con GPUs de datacenter como A100 o H100 si se requieren despliegues mayores, aunque no hay datos de rendimiento publicados.
- ¿Cabe en GPU consumer?: sí, con holgura en tarjetas con 4-8 GB de VRAM gracias a la cuantización Q4_K_M; en tarjetas con 4 GB o menos puede requerir reducir el contexto o usar cuantizaciones más bajas (no disponibles en el repo).
- Opciones de despliegue: Ollama (método documentado oficialmente con `ollama pull hf.co/quantumlinux/shade-titanium-GGUF:Q4_K_M`); cualquier runtime compatible con GGUF como llama.cpp puede cargar el fichero, aunque no está verificado en la documentación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| Shade Titanium 3.7 (este) | 4B | No disponible | Apache 2.0 | GGUF vía Ollama (0 descargas) | No disponible |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible en esta ficha | Apache 2.0 | Hugging Face | No disponible |
| Otras alternativas en español ajustadas sobre modelos 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento ni de otras alternativas concretas de la misma categoría en la información proporcionada. La comparación directa más relevante es con el modelo base Qwen3.5-4B, del que este ajuste hereda arquitectura y tamaño; la diferencia reside en el ajuste al español y a Quantum Linux, sin cuantificar por el momento.

## Limitaciones y advertencias

- Ausencia total de evaluaciones publicadas: 0 descargas y sin benchmarks; no hay evidencia independiente de calidad, robustez o fidelidad del ajuste.
- Alucinación: como modelo de 4B sin datos de evaluación, el riesgo de producir respuestas incorrectas sobre comandos o configuraciones de sistema es relevante; conviene verificar cualquier recomendación técnica antes de aplicarla.
- Sesgos desconocidos: no se documenta el dataset de ajuste ni la composición de datos, por lo que no puede evaluarse el sesgo introducido por el fine-tune comunitario.
- Idioma: el modelo declara soporte únicamente en español; el comportamiento en otros idiomas no está garantizado, aunque hereda la base multilingüe de Qwen.
- Contexto: la model card no indica la longitud de contexto, lo que dificulta dimensionar aplicaciones que dependan de ventanas largas.
- Dependencia de la plantilla de chat: fuera de la aplicación Shade hay que replicar la plantilla ChatML e instrucciones de sistema manualmente; una configuración incorrecta degrada la calidad de las respuestas.
- Licencia: Apache 2.0 permite uso comercial y derivación, pero exige mantener los avisos de licencia y atribución; además debe respetarse la licencia del modelo base Qwen3.5-4B, también Apache 2.0 según la ficha.
- Estado del repositorio: publicación reciente (25 de diciembre de 2026) y sin actualizaciones posteriores; puede considerarse una versión inicial sin soporte garantizado.
- Modo «Pensar»: no se documenta cómo se activa técnicamente ni su impacto en latencia o consumo de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quantumlinux/shade-titanium-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Quantum Linux: https://quantumlinux-arch.github.io
