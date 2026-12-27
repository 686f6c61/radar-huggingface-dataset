# Xylolabs/Qwen3-14B-tt-model

## Resumen

Qwen3-14B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo Qwen/Qwen3-14B de Alibaba sobre un único chip Tenstorrent Blackhole, mediante una exportación cuantizada en formato bfp4. No se trata de un modelo entrenado desde cero: es un artefacto de inferencia que combina los pesos del Qwen3-14B original con kernels compilados y una configuración de serving gestionada por la herramienta `tt-model` de Tenstorrent.

El paquete está pensado para desarrolladores que quieren servir un LLM de 14B parámetros en hardware de aceleración no convencional (NPU/ASIC Tensix) y exponerlo con una API compatible con OpenAI. Incluye un servidor que compila kernels en caché en el primer arranque, soporte de chat template y de modo thinking desactivable por petición.

Su relevancia actual radica en ser uno de los primeros bundles públicos del catálogo `tt-model-manager` que empaqueta un modelo Qwen3 de tamaño medio para Blackhole (P150 y QuietBox2) con cuantización de 4 bits orientada a la arquitectura Tensix. Es un proyecto comunitario independiente, sin afiliación con Tenstorrent Inc.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3 (base Qwen/Qwen3-14B), empaquetado para chip Tenstorrent Blackhole |
| Parametros totales | 14B (heredados del modelo base Qwen/Qwen3-14B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card del bundle |
| Tipos de cuantizacion | bfp4 (formato de la exportación `bfp4-packed`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (tanto el código del bundle como los pesos) |
| Formato de pesos | bundle `tt-model` con exportación bfp4-packed, kernel cache precompilada |
| Hardware objetivo | Tenstorrent Blackhole (tags p150, quietbox2), x86-64 Linux |
| API de serving | OpenAI chat completions vía `tt-model serve` (puerto por defecto 20000) |
| Software requerido | TT-NN 0.83.0, SFPI 7.96.0, `tt-model-manager`, `tensix-runner`, `tensix-kernels` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-14B, un transformer denso de 14B parámetros desarrollado por el equipo Qwen de Alibaba. El bundle de Xylolabs no aporta entrenamiento propio: su contribución es la exportación a un formato de pesos bfp4 y el empaquetado de kernels Tensix precompilados para ejecutar la inferencia sobre Blackhole. La conversión procede del repositorio `Xylolabs/Qwen3-14B-Tenstorrent-Tensix`, en concreto del directorio `bfp4-packed` fijado en el commit `ef29a5673ca8`.

La capa de ejecución la conforman `tensix-runner` y `tensix-kernels`, con commits fijados en `install.sh`. El servidor `tt-model serve` acepta mensajes de chat con formato OpenAI y aplica el chat template del checkpoint. En el primer arranque compila los kernels del dispositivo a la caché incluida en el bundle, lo que añade latencia inicial pero elimina recompilaciones posteriores. El modo thinking está desactivado por defecto y se activa por petición mediante `chat_template_kwargs` con `enable_thinking: true`. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO, más allá de lo publicado en la model card del modelo base Qwen3-14B.

## Capacidades

- Generación de texto en inglés y otros idiomas heredados de Qwen3-14B (la card del bundle no detalla la lista de idiomas).
- Razonamiento paso a paso opcional mediante el modo thinking, activable por petición con `enable_thinking: true` y desactivado por defecto.
- Aritmética y razonamiento básico comprobable con el comando de verificación `tt-model check --no-tools "What is 17 * 24?"`.
- Servicio compatible con OpenAI chat completions con chat template nativo del checkpoint.
- Soporte de plantilla de herramientas: la card menciona el flag `--no-tools` del comando de verificación y la preservación de etiquetas de tool en las respuestas, lo que indica soporte de tool calling a nivel de plantilla (no se detalla qué tools expone).
- Extracción y persistencia de etiquetas de tool en las respuestas (cambio del 2026-12-27).
- Gestión de errores en peticiones malformadas con mensajes de error claros (misma actualización).
- Generación de código y matemáticas: capacidades heredadas del modelo base no verificadas específicamente en esta exportación.

## Casos de uso

- Despliegue de un asistente conversacional local sobre Blackhole: el bundle expone un endpoint compatible con OpenAI en el puerto 20000, de modo que cualquier cliente que hable chat completions puede usarse sin adaptador.
- Inferencia en borde o laboratorio con hardware Tenstorrent: al no requerir GPU NVIDIA ni CUDA, permite probar Qwen3-14B en entornos con chip P150 o QuietBox2.
- Integración en agentes de programación: la card incluye un prompt listo para que un agente instale y arranque el servicio con `tt-model pull` y `tt-model serve`, lo que facilita pruebas automatizadas de extremo a extremo.
- Verificación de precisión tras cuantización bfp4: el comando `tt-model check --no-tools "What is 17 * 24?"` sirve como smoke test determinista para comparar la salida de la versión bfp4 con la del Qwen3-14B original en fp16.
- Prototipado de razonamiento con thinking mode: activando `enable_thinking` por petición se pueden comparar latencia y calidad frente al modo directo en el mismo endpoint.
- Generación de texto en producción con restricción de memoria: la cuantización bfp4 reduce el espacio de pesos para ajustarse a la memoria del chip Blackhole, permitiendo servir un 14B en una sola tarjeta.
- Benchmarking de kernels Tensix: el bundle incluye la caché de kernels compilados y los repos de origen, lo que permite reproducir y comparar el rendimiento de distintas versiones de kernel sobre el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Chip Tenstorrent Blackhole (familias P150 y QuietBox2 según los tags), conectado a un host x86-64 Linux.
- No se especifica VRAM: la memoria de pesos reside en el chip Tensix; la card no da cifras de consumo ni de ocupación.
- Software fijado por `install.sh`: TT-NN 0.83.0 y SFPI 7.96.0.
- Despliegue mediante `tt-model` (`tt-model pull` con `--with-weights` y `tt-model serve --port 20000`).
- Latencia y throughput: no disponibles. La primera ejecución incorpora la compilación de kernels del dispositivo en la caché del bundle, lo que incrementa el tiempo de arranque inicial.
- No cabe en consumer GPU NVIDIA: el formato de pesos es específico para el runtime de Tenstorrent y no es un GGUF ni safetensors portable.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardwar objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-14B-tt-model | 14B (bfp4) | no disponible | Tenstorrent Blackhole | Apache-2.0 | Hugging Face, 0 descargas, 1 like |
| Qwen/Qwen3-14B | 14B | según card del modelo base | GPU NVIDIA/AMD, CPU | Apache-2.0 | Hugging Face, modelo original |
| Xylolabs/Qwen3-14B-Tenstorrent-Tensix | 14B | no disponible | Tenstorrent Blackhole | no disponible en la información proporcionada | Hugging Face, repositorio de origen |

## Limitaciones y advertencias

- El bundle no es portable: depende de `tt-model-manager`, `tensix-runner`, `tensix-kernels`, TT-NN 0.83.0 y SFPI 7.96.0, y de un chip Blackhole físico; no funciona en GPU convencional.
- La cuantización bfp4 introduce pérdida de precisión frente al Qwen3-14B original; no hay evaluación publicada del impacto en calidad.
- La model card no da datos sobre licencia de uso comercial más allá de Apache-2.0, ni datos de sesgo, alucinación, idiomas o longitud de contexto efectiva.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- Se recomienda actualizar el bundle cuando se publiquen cambios: la entrada del 2026-12-27 corrige errores en peticiones malformadas y preserva etiquetas de tool en las respuestas.
- No se documenta la lista de herramientas disponibles ni el formato exacto de tool calling; el flag `--no-tools` sugiere que puede desactivarse.
- La ficha del bundle tiene muy poca tracción pública (0 descargas, 1 like) y creada el 2026-12-20, por lo que la madurez en producción es baja.
- El primer arranque compila kernels y añade latencia; no hay métricas publicadas de throughput ni de consumo energético.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-14B-tt-model
- Repositorio de la exportación bfp4: https://huggingface.co/Xylolabs/Qwen3-14B-Tenstorrent-Tensix/tree/ef29a5673ca8e1e0bf3da3e0096936c382f60d42/bfp4-packed
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Herramienta de despliegue tt-model: https://github.com/tenstorrent/tt-model-manager
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantización bfp4/gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
