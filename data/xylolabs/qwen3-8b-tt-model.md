# Xylolabs/Qwen3-8B-tt-model

## Resumen

Xylolabs/Qwen3-8B-tt-model es un paquete de despliegue preparado por Xylolabs para ejecutar el modelo Qwen/Qwen3-8B sobre un único chip Tenstorrent Blackhole. No se trata de un modelo nuevo, sino de un bundle que combina pesos cuantizados en formato bfp8 (bfp8-packed) con un launcher que expone el modelo mediante una API compatible con OpenAI Chat Completions. El modelo base, Qwen3-8B, cuenta con 8 000 millones de parámetros y está publicado por Alibaba Qwen bajo licencia Apache-2.0.

La relevancia de este paquete radica en que permite servir un modelo de lenguaje de 8B parámetros en hardware acelerador no-GPU (Blackhole, con tag p150 y referencia a quietbox2), utilizando el gestor tt-model de Tenstorrent sobre Linux x86-64. El paquete fija TT-NN 0.83.0 y SFPI 7.96.0 en su instalador y depende de tensix-runner y tensix-kernels.

Las capacidades y la arquitectura finas (longitud de contexto, tipos de cuantización, idiomas) no se detallan en la model card disponible, que se centra en el procedimiento de despliegue y en la gestión de la generación con modo de pensamiento desactivado por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: Qwen/Qwen3-8B) |
| Parametros totales | No disponible (modelo base de 8B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfp8 (bfp8-packed) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | bfp8-packed (formato específico para Tenstorrent Blackhole/TT-NN) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni el proceso de entrenamiento de Qwen3-8B. El paquete se limita a indicar que los pesos provienen de Xylolabs/Qwen3-8B-Tenstorrent-Tensix (revisión `4eca84ad295d`) en formato bfp8-packed y que el despliegue se realiza mediante el stack de Tenstorrent: TT-NN 0.83.0, SFPI 7.96.0, tensix-runner y tensix-kernels. El launcher expone el modelo a través de la OpenAI chat API.

En cuanto a la inferencia, la configuración por defecto gestiona una única generación simultánea. El modo de razonamiento (thinking) está desactivado por defecto y se activa por petición mediante `"chat_template_kwargs": {"enable_thinking": true}`. No se detallan datos de entrenamiento, composición del dataset ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de texto en inglés y otros idiomas según el modelo base Qwen3-8B (concreto no disponible en la model card).
- Modo de razonamiento opcional: se activa con `"chat_template_kwargs": {"enable_thinking": true}` en la petición; por defecto está desactivado.
- API compatible con OpenAI Chat Completions, con endpoint `/v1/models` para obtener el ID del modelo.
- Soporte de tool calling vía el launcher; el comando `tt-model check --no-tools` permite verificar el servicio sin herramientas.
- Las etiquetas think en las respuestas se conservan tras la actualización del 2026-12-27.
- Gestión de errores para peticiones mal formadas (actualización del 2026-12-27).

## Casos de uso

- Asistente conversacional en local sobre un Blackhole: el launcher expone una API compatible con OpenAI Chat, de modo que cualquier cliente existente puede conectarse al endpoint y ejecutar conversaciones multi-turno sin salir del entorno local.
- Integración con agentes de programación: la model card propone un flujo donde un agente de codificación ejecuta el despliegue mediante tt-model y realiza peticiones al modelo a través de la API, lo que permite incorporar el modelo en pipelines de asistencia al desarrollo.
- Verificación rápida de aritmética y razonamiento: el comando `tt-model check --no-tools "What is 17 * 24?"` permite comprobar el funcionamiento del servicio con una petición directa.
- Despliegue en hardware Tenstorrent dedicado: útil cuando el objetivo es servir un modelo de 8B parámetros en un chip Blackhole (p150/quietbox2) en lugar de una GPU, con la ventaja de evitar dependencias de CUDA.
- Entornos de borde o laboratorio con Linux x86-64: el instalador `install.sh` configura TT-NN 0.83.0 y SFPI 7.96.0, lo que facilita reproducir el entorno en máquinas equipadas con Blackhole.
- Prototipado de aplicaciones de razonamiento: la activación por petición de `enable_thinking` permite alternar entre respuestas directas y respuestas con razonamiento dentro del mismo servicio.
- Evaluación comparativa de la cuantización bfp8: útil para analizar el impacto de la cuantización bfp8-packed frente a los pesos originales del modelo base en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware: un chip Tenstorrent Blackhole (tags p150, quietbox2); TT-NN 0.83.0 y SFPI 7.96.0 instalados por `install.sh`.
- Sistema operativo: Linux x86-64.
- VRAM: no disponible (el despliegue no usa GPU, sino el chip Blackhole).
- GPU recomendadas: no aplica para este bundle; no se documentan alternativas en GPU.
- Capacidad en GPU de consumo: no disponible para este paquete; no se indica soporte en tarjetas consumer.
- Opciones de despliegue: tt-model-manager (`tt-model pull` y `tt-model serve --port 20000`) con tensix-runner y tensix-kernels; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-tt-model | 8B (base) | No disponible | Apache-2.0 | tt-model en Blackhole | Bundle bfp8-packed para hardware Tenstorrent |
| Qwen/Qwen3-8B | 8B | No disponible en esta ficha | Apache-2.0 | GPU convencional | Modelo base del que deriva el bundle |
| Xylolabs/Qwen3-8B-Tenstorrent-Tensix | 8B (base) | No disponible | No disponible en esta ficha | Tenstorrent Tensix | Repositorio de pesos bfp8-packed del que se extrae este bundle |

No se dispone de datos de rendimiento que permitan comparar el comportamiento numérico de este bundle frente a los modelos anteriores.

## Limitaciones y advertencias

- La model card no documenta la longitud de contexto, los idiomas soportados ni los benchmarks del modelo; estos datos deben consultarse en la ficha de Qwen/Qwen3-8B.
- La configuración por defecto atiende una sola generación al mismo tiempo, lo que limita la concurrencia en producción.
- El modo de razonamiento está desactivado por defecto; para usarlo hay que enviar expresamente `chat_template_kwargs` con `enable_thinking: true`.
- El bundle depende de versiones fijas del stack (TT-NN 0.83.0, SFPI 7.96.0) y de commits concretos de tensix-runner y tensix-kernels, por lo que la reproducibilidad exige respetar esas versiones.
- La cuantización bfp8-packed es específica de Tenstorrent y no es portable a otros formatos sin conversión.
- Es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; las marcas mencionadas pertenecen a sus propietarios.
- Licencia Apache-2.0 tanto para el código del bundle como para los pesos, según la model card.
- Riesgo de alucinación y sesgos propios del modelo base Qwen3-8B; no hay evaluación específica en la información disponible.
- Solo disponible para Linux x86-64 con un chip Blackhole; no hay soporte documentado en GPU ni en otras plataformas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-tt-model
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de pesos bfp8-packed: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix/tree/4eca84ad295dd9110861d335910935da0b76580b/bfp8-packed
- Gestor tt-model (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
