# Xylolabs/GLM-4.7-Flash-tt-model

## Resumen

GLM-4.7-Flash-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo zai-org/GLM-4.7-Flash sobre una única tarjeta Blackhole de Tenstorrent. El repositorio no contiene un modelo entrenado de cero, sino un bundle de inferencia con pesos cuantizados en formato bfp4 y el conjunto de kernels y lanzadores necesarios para servir el modelo en hardware Tensix.

El modelo base, GLM-4.7-Flash, es un transformer de arquitectura MoE (mixture of experts) orientado a generación de texto y razonamiento, con modo de pensamiento activable mediante etiquetas think. Este bundle lo empaqueta para el ecosistema tt-model y lo expone mediante un endpoint de chat compatible con la API de OpenAI (`/v1/chat/completions`).

Su relevancia radica en que demuestra la ejecución de un MoE de gran tamaño en un acelerador no convencional (Blackhole) con cuantización de 4 bits en bloque, lo que reduce el consumo de memoria y permite despliegues de baja latencia en entornos heterogéneos frente a GPUs convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base zai-org/GLM-4.7-Flash) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp4 (bloque, empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT para los pesos; Apache-2.0 para el código del bundle |
| Formato de pesos | bfp4-packed (checkpoint específico para Tenstorrent) |
| Acelerador objetivo | 1 chip Blackhole (P150) |
| Software requerido | tt-model (tt-model-manager), TT-NN 0.83.0, SFPI 7.96.0 |
| Plataforma | x86-64 Linux |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base zai-org/GLM-4.7-Flash, un transformer con capas de mezcla de expertos (MoE). El bundle de Xylolabs no reentrena el modelo: parte del checkpoint `bfp4-packed/` publicado en el repositorio Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix (commit `f0291d6bd1c6`) y lo adapta para ejecutarse en un único chip Blackhole mediante los kernels `tensix-kernels` y el lanzador `tensix-runner`.

El proceso de cuantización emplea bfp4 (block floating point de 4 bits), una representación de baja precisión con exponente compartido por bloque que reduce el ancho de los pesos manteniendo un rango dinámico razonable. En el arranque, el servidor empaqueta los pesos de los expertos y ejecuta un calentamiento del dispositivo antes de aceptar peticiones. No se documentan en la model card los detalles de entrenamiento (tokens, mezcla del dataset, RLHF/DPO) del modelo base, por lo que esos datos deben consultarse en la ficha de zai-org/GLM-4.7-Flash.

## Capacidades

- Generación de texto conversacional mediante endpoint de chat (`/v1/chat/completions`).
- Modo de razonamiento (thinking) opcional: desactivado por defecto, se activa enviando `"chat_template_kwargs": {"enable_thinking": true}` en la petición.
- Manejo de herramientas (tool calling) mediante el formato propio del modelo; la versión del 2026-12-27 normaliza los resultados de herramientas y conserva las etiquetas de herramientas en las respuestas.
- Ejecución interactiva de cálculos simples mediante el comando de verificación incluido (`tt-model check --no-tools "What is 17 * 24?"`).
- Compatibilidad con agentes de código, que pueden lanzar el despliegue siguiendo las instrucciones "Slowstart for humans".
- Gestión del ciclo de vida del modelo a través de tt-model (descarga, arranque y verificación).

## Casos de uso

- Evaluación y benchmarking de modelos MoE en hardware Tenstorrent: permite medir latencia y throughput de GLM-4.7-Flash en una sola tarjeta Blackhole frente a referencias en GPU.
- Asistentes de código locales en entornos con aceleradores no NVIDIA: un agente de código puede consumir el endpoint de chat para generar y revisar código sin depender de GPU convencionales.
- Puntos de servicio de chat de baja huella de memoria: la cuantización bfp4 reduce el consumo de memoria suficiente para caber en un chip Blackhole, adecuado para despliegues de borde o estudios de laboratorio.
- Integración en pipelines de automatización de agentes: el formato de resultados de herramientas propio del modelo y la compatibilidad con llamadas a herramientas permiten encadenar tareas multi-paso en scripts automatizados.
- Análisis de razonamiento matemático en modo thinking: activando el modo de razonamiento se obtienen respuestas con más pasos internos, útil para prototipos de resolución de problemas aritméticos.
- Experimentación con cuantización de baja precisión: el bundle sirve como referencia práctica de bfp4 aplicado a un MoE real, útil para reproducción académica o validación de técnicas de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Acelerador: una única tarjeta Blackhole (P150) de Tenstorrent.
- Software: x86-64 Linux, TT-NN 0.83.0 y SFPI 7.96.0, instalados mediante `install.sh`.
- Herramientas de ejecución: tt-model (`tt-model pull`, `tt-model serve`, `tt-model check`), tensix-runner y tensix-kernels en los commits fijados por `install.sh`.
- Compatibilidad con GPUs consumer: no disponible; el despliegue está orientado exclusivamente a Blackhole.
- Opciones de despliegue: servidor HTTP con endpoint `/v1/chat/completions` y verificación de salud en `/health`; el puerto por defecto del ejemplo es 20000.
- Latencia y throughput: no disponibles; el arranque incluye empaquetado de pesos de expertos y calentamiento del dispositivo.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables desplegables en el mismo acelerador. Como referencia del modelo base se incluye zai-org/GLM-4.7-Flash, del que no se dispone de datos de contexto, parámetros ni benchmark en esta ficha.

| Modelo | Plataforma | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-4.7-Flash-tt-model | Tenstorrent Blackhole | bfp4 | MIT (pesos) / Apache-2.0 (código) | Hugging Face, Xylolabs |
| zai-org/GLM-4.7-Flash | no disponible | no disponible | no disponible | Hugging Face, zai-org |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; dependen del entrenamiento del modelo base zai-org/GLM-4.7-Flash.
- Riesgo de alucinación: no documentado; como cualquier modelo generativo, puede producir contenido incorrecto, y el modo thinking no garantiza exactitud.
- Idioma: la lista de idiomas soportados no está disponible en el repositorio.
- Restricciones de licencia: los pesos siguen la licencia MIT (archivo `LICENSE-MODEL`) y el código del bundle es Apache-2.0. Es obligatorio conservar ambos avisos en redistribuciones.
- Limitaciones de plataforma: solo funciona en x86-64 Linux con una tarjeta Blackhole; no hay soporte documentado para GPU ni CPU.
- Número de descargas y me gusta igual a cero en el momento de la consulta: el repositorio es reciente (creado el 2026-12-20) y de una comunidad pequeña, por lo que la madurez del soporte es limitada.
- Aviso de marcas: proyecto comunitario independiente, sin afiliación ni respaldo de Tenstorrent Inc.
- El modo thinking está desactivado por defecto; activarlo cambia el consumo de tokens y la latencia de respuesta.
- Los resultados de herramientas dependen del formato propio del modelo, no del formato estándar de OpenAI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-tt-model
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Checkpoint bfp4 original: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix/tree/f0291d6bd1c6a5ef094dc0cc34059d6b6bccf778/bfp4-packed
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
