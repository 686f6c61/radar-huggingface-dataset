# Xylolabs/gemma-4-26B-A4B-it-tt-model

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-tt-model` es un paquete de despliegue preparado por Xylolabs para ejecutar el modelo `google/gemma-4-26B-A4B-it` sobre un único chip Tenstorrent Blackhole (familia P150, como el integrado en QuietBox 2). No es un modelo nuevo: es un empaquetado de pesos cuantizados en formato `bfp4` (Block Floating Point de 4 bits) junto con el manifiesto y los metadatos que necesita `tt-model-manager` para descargar, validar y servir el modelo en hardware Tensix.

El modelo subyacente es un transformer MoE de Google con 26B parámetros totales y aproximadamente 4B parámetros activos por token, en su variante instruction-tuned. El valor de este repositorio es de infraestructura: permite servirlo por HTTP en el puerto 20000 con una API compatible con `/v1/models` y mensajes de chat, y realizar comprobaciones como `tt-model check --no-tools`.

Es relevante ahora porque demuestra la viabilidad de servir un MoE de 26B en una sola tarjeta de aceleración no-NVIDIA mediante cuantización bfp4 y kernels Tensix, algo que reduce la barrera de entrada para inferencia local a gran escala.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según el modelo base `google/gemma-4-26B-A4B-it`; detalles finos no disponibles |
| Parametros totales | 26B (según el identificador del modelo) |
| Parametros activos | A4B, aproximadamente 4B por token (según el identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp4 (Block Floating Point de 4 bits), empaquetado en `bfp4-packed/` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (código del bundle y pesos) |
| Formato de pesos | `bfp4-packed` (empaquetado bfp4 para Tensix), distribuido con `tt-model pull --with-weights` |

## Arquitectura y entrenamiento

El objeto técnico de este repositorio es el artefacto de despliegue, no el entrenamiento. El modelo base `google/gemma-4-26B-A4B-it` es un transformer con mezcla de expertos de 26B parámetros totales y unos 4B activos por token, afinado para instrucciones. Los pesos se han convertido a bfp4 mediante el proyecto `tensix-bfp-gptq` de Xylolabs, que combina cuantización GPTQ con el formato de bloque flotante nativo de Tensix, y se empaquetan en la carpeta `bfp4-packed/` del repositorio `Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix` (commit `bb575287f6e4`).

La ejecución se realiza con `tt-model-manager` sobre x86-64 Linux, apoyado en `tensix-runner` y `tensix-kernels`, con las versiones TT-NN 0.83.0 y SFPI 7.96.0 fijadas por `install.sh`. El servidor levanta las capas de expertos antes de devolver OK en el endpoint de salud, lo que implica una fase de inicialización con carga en el chip. No se dispone de datos sobre volumen de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional en formato chat, servido mediante una API HTTP compatible con la ruta `/v1/models` y mensajes de chat.
- Modo de comprobación sin herramientas (`--no-tools`) para validar el despliegue; la model card menciona la opción `--no-tools`, lo que sugiere soporte opcional de herramientas, aunque su comportamiento concreto no está detallado.
- Razonamiento y matemáticas básicas: el ejemplo de la model card es una operación aritmética simple ("¿Cuánto es 17 * 24?").
- Ejecución sobre un único chip Tenstorrent Blackhole en la ruta de texto.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión, audio o modo think: no disponibles.

## Casos de uso

- Servicio de chat local en hardware Tenstorrent: levantar el modelo con `tt-model serve` en el puerto 20000 y consumirlo desde aplicaciones locales mediante la API de chat, sin depender de GPU NVIDIA.
- Inferencia soberana o en entornos restringidos: al ejecutarse en un chip Blackhole con pesos Apache-2.0 y sin llamadas a servicios externos, encaja en despliegues donde no se permite enviar prompts a la nube.
- Integración en pipelines de CI para validación de despliegues: `tt-model check --no-tools "What is 17 * 24?"` permite verificar que el servidor responde correctamente tras una actualización de TT-NN o de los kernels.
- Evaluación de cuantización bfp4: usar el paquete para comparar la calidad de salida frente a los pesos originales de `google/gemma-4-26B-A4B-it` y medir el impacto real de la cuantización en tareas concretas.
- Prototipado de asistentes multi-turno en estaciones de trabajo: el formato chat y la naturaleza MoE con unos 4B activos permiten mantener conversaciones interactivas sobre un único acelerador.
- Inferencia por lotes sobre texto en I+D: generar resúmenes, clasificaciones o extracciones sobre corpus locales usando el endpoint HTTP y script de cliente sencillo.
- Banco de pruebas para desarrolladores de kernels Tensix: el repositorio fija commits de `tensix-runner` y `tensix-kernels`, lo que facilita reproducir y testear cambios en kernels con un modelo MoE de tamaño realista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Acelerador: un único chip Tenstorrent Blackhole (etiquetado `blackhole` y `p150`; también referenciado `quietbox2`).
- Sistema operativo y arquitectura: x86-64 Linux, con TT-NN 0.83.0 y SFPI 7.96.0 instalados por `install.sh`.
- VRAM: no aplica en el sentido habitual; los pesos residen en la memoria del chip Blackhole. La huella concreta en memoria del dispositivo no está indicada en la información disponible, aunque 26B parámetros a 4 bits equivalen a unos 13 GB de pesos sin empaquetar, más overhead de bloques y capas de expertos.
- GPU NVIDIA: no soportada por este paquete; requiere `tt-model-manager` y hardware Tensix.
- Despliegue: `tt-model pull Xylolabs/gemma-4-26B-A4B-it-tt-model --with-weights` y `tt-model serve Xylolabs/gemma-4-26B-A4B-it-tt-model --port 20000`.
- Latencia y throughput: no disponibles. La model card advierte de que el arranque incluye la carga de las capas de expertos antes de exponer el health check en estado OK.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-26B-A4B-it-tt-model` | 26B | ~4B (A4B) | no disponible | Apache-2.0 | Repo Hugging Face + `tt-model-manager` |
| `google/gemma-4-26B-A4B-it` (modelo base) | 26B | ~4B | no disponible | Apache-2.0 (según esta ficha; consultar model card original) | Hugging Face en safetensors, ejecutable en GPU/CPU estándar |
| `Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix` | 26B | ~4B | no disponible | Apache-2.0 (según esta ficha) | Pesos `bfp4-packed` para Tensix |

Las alternativas directamente comparables son el modelo base de Google y el repositorio de pesos Tensix del mismo autor; no hay datos de rendimiento ni de otros empaquetados bfp4 en la información proporcionada para comparar con terceros.

## Limitaciones y advertencias

- Dependencia exclusiva de hardware Tenstorrent Blackhole: no es portable a GPU NVIDIA/AMD ni a CPU sin reempaquetar los pesos.
- La cuantización bfp4 introduce pérdida de precisión frente a los pesos en bf16/fp16 del modelo base; no se publican métricas de degradación.
- El servidor no responde OK en `/health` hasta terminar la carga de las capas de expertos, lo que alarga el arranque y complica despliegues con reinicios frecuentes.
- Las licencias de código y pesos son Apache-2.0, por lo que el uso comercial está contemplado; aun así, conviene revisar también la licencia del repositorio base de Google para verificar términos de uso añadidos.
- Marcas registradas: Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.; este proyecto es independiente y no está patrocinado por Tenstorrent.
- Riesgo de alucinación propio de un modelo instruct de 26B: no hay evaluación publicada de fidelidad, sesgos ni tasas de alucinación.
- Idiomas soportados y longitud de contexto: no disponibles, por lo que no se deben asumir capacidades multilingües ni ventanas largas sin verificarlas empíricamente.
- Repositorio recién creado (20/12/2026) con 0 descargas y 0 likes: no hay evidencia comunidad de calidad ni de casos en producción.

## Enlaces

- [Hugging Face: Xylolabs/gemma-4-26B-A4B-it-tt-model](https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-tt-model)
- [Modelo base: google/gemma-4-26B-A4B-it](https://huggingface.co/google/gemma-4-26B-A4B-it)
- [Pesos tensix: Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix](https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix/tree/bb575287f6e4009c0757864b522f706cb779e803/bfp4-packed)
- [tt-model-manager](https://github.com/tenstorrent/tt-model-manager)
- [tensix-runner](https://github.com/XylolabsInc/tensix-runner)
- [tensix-kernels](https://github.com/XylolabsInc/tensix-kernels)
- [tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
