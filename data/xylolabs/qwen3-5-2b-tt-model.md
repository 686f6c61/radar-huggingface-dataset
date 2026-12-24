# Xylolabs/Qwen3.5-2B-tt-model

## Resumen

Qwen3.5-2B-tt-model es un paquete de servicio (bundle) publicado por Xylolabs que permite ejecutar la ruta de texto del modelo Qwen/Qwen3.5-2B sobre un único chip Tenstorrent Blackhole. No se trata de un modelo entrenado desde cero, sino de una exportación cuantizada en bfp4 (formato de 4 bits propietario de Xylolabs, generado con su pipeline Tensix BFP-GPTQ) acompañada de scripts de despliegue que fijan versiones concretas de TT-NN y SFPI.

El objetivo es claro: llevar un transformer de 2.000 millones de parámetros a hardware de inferencia no-GPU (aceleradores Tenstorrent) con un flujo reproducible de un solo comando mediante `tt-model` (tt-model-manager). El paquete está pensado para entornos x86-64 Linux con una tarjeta Blackhole, y expone una API compatible con `/v1/chat/completions`.

Su relevancia actual radica en que demuestra que el ecosistema Tenstorrent ya puede servir modelos Qwen3.5 de tamaño pequeño-medio en un solo chip con cuantización de 4 bits, lo que abre la puerta a despliegues de bajo consumo en edge y servidores compactos. La licencia es Apache-2.0 tanto para el código del bundle como para los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-2B), no disponible el detalle interno en la informacion proporcionada |
| Parametros totales | 2B (segun el identificador del modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp4 (block floating point de 4 bits, export `bfp4-packed/` de Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo del bundle y pesos) |
| Formato de pesos | Export `bfp4-packed/` propio de Tenstorrent/Xylolabs; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parámetros de la familia Qwen3.5. Este bundle no añade entrenamiento nuevo: los pesos proceden de la exportación `bfp4-packed/` del repositorio Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix (commit `92476054f3fd`), que aplica cuantización de 4 bits en formato block floating point (bfp4) mediante el pipeline Tensix BFP-GPTQ de Xylolabs.

La innovación técnica del paquete está en el runtime: el launcher usa tensix-runner y tensix-kernels (commits fijados en `install.sh`) y configura TT-NN 0.83.0 junto con SFPI 7.96.0 sobre x86-64 Linux con un chip Blackhole. El servidor precarga el modelo antes de marcar `/health` como listo, y las peticiones se envían con mensajes en texto plano a `/v1/chat/completions`. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en la ruta de texto de Qwen3.5-2B.
- Razonamiento y matemáticas básicas (el quickstart incluye la prueba "What is 17 * 24?").
- Conversación multi-turno a través de `/v1/chat/completions`.
- Modo herramientas (tool calling): el paquete incluye la opción `--no-tools` en `tt-model check`, lo que implica soporte activo de herramientas en el servidor.
- Despliegue en hardware Tenstorrent Blackhole con un solo chip.
- No se indica soporte de visión, audio ni otras modalidades en la información disponible; el paquete sirve explícitamente "the text path".
- Idiomas soportados no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en edge con aceleradores Tenstorrent: despliegue de un modelo de 2B en un único chip Blackhole para generar texto en entornos con restricciones de consumo energético, usando `tt-model serve` y la API compatible con OpenAI.
- Prototipado de pipelines de IA sobre hardware no-GPU: equipos que quieren validar cargas de trabajo de generación de texto en TT-NN con un flujo reproducible (`install.sh` fija TT-NN 0.83.0 y SFPI 7.96.0).
- Pruebas de cuantización bfp4: el bundle permite evaluar la calidad del export `bfp4-packed/` frente a los pesos originales de Qwen3.5-2B en una carga concreta.
- Servicio interno de asistente de texto: exposición de `/v1/chat/completions` con mensajes en texto plano para tareas de resumen, redacción y respuesta a consultas simples dentro de una red corporativa.
- Integración en agentes simples con tool calling: el soporte de herramientas del servidor permite conectar el modelo a funciones externas en flujos de varios pasos, siempre que el consumo de contexto lo permita.
- Evaluación de la cadena Tenstorrent: comparar latencias y throughput de Qwen3.5-2B en Blackhole frente a despliegues tradicionales en GPU antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Acelerador: un chip Tenstorrent Blackhole (el paquete está etiquetado como `blackhole`, `p150` y `quietbox2`).
- Host: x86-64 Linux. No se indica soporte ARM en la información proporcionada.
- VRAM: no aplica en el sentido de GPU convencional; no se especifica el tamaño de memoria del chip Blackhole ni el consumo de bfp4 en la información disponible.
- GPU recomendadas: no disponibles; el paquete no está diseñado para GPU.
- Compatibilidad con GPU de consumo: no disponible (no aplica a este bundle).
- Opciones de despliegue: `tt-model pull` y `tt-model serve` de tt-model-manager (puerto por defecto 20000 en el ejemplo), más `tt-model check` para verificación. Software requerido: TT-NN 0.83.0, SFPI 7.96.0, tensix-runner y tensix-kernels.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-tt-model | 2B | no disponible | Apache-2.0 | Bundle para Blackhole (bfp4) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | no disponible | Pesos originales en Hugging Face |
| Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix | 2B | no disponible | no disponible | Export bfp4-packed para Tenstorrent |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un bundle de despliegue, no un modelo nuevo: cualquier limitación de Qwen3.5-2B (sesgos, alucinación, idiomas) se traslada tal cual.
- La cuantización bfp4 de 4 bits introduce pérdida de precisión adicional frente a los pesos originales; no se publican métricas de degradación.
- El quickstart exige mensajes en texto plano en `/v1/chat/completions`; no se describe el formato de tool calling ni de plantillas de chat.
- Hardware muy específico: requiere un chip Blackhole y un host x86-64 Linux; no es portable a GPU ni a otros aceleradores sin trabajo adicional.
- El proyecto es una iniciativa independiente de la comunidad: no está afiliado, respaldado ni patrocinado por Tenstorrent, y las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia Apache-2.0 para código y pesos; conviene revisar los términos del modelo base Qwen3.5-2B antes de uso comercial en producción.
- No se han publicado benchmarks ni datos de latencia; no hay evidencia pública de rendimiento en el momento de redactar esta ficha (0 descargas, 0 likes).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Export Tenstorrent Tensix: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix/tree/92476054f3fd68698b0b5ddd71d202adfdaf4d14/bfp4-packed
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Tensix BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
