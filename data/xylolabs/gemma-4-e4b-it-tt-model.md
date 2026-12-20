# Xylolabs/gemma-4-E4B-it-tt-model

## Resumen

`Xylolabs/gemma-4-E4B-it-tt-model` es un paquete de despliegue publicado por Xylolabs que permite servir el modelo de chat `google/gemma-4-E4B-it` sobre un único chip Tenstorrent Blackhole. No es un modelo nuevo: es un bundle de inferencia que combina pesos cuantizados en formato `bfp8-packed` con el runtime `tt-model-manager` y kernels específicos de Tensix, de modo que el modelo se ejecuta directamente sobre aceleradores de Tenstorrent en lugar de GPU convencionales.

El paquete está orientado a un caso de uso muy concreto: levantar un endpoint de chat de texto en x86-64 Linux con un chip Blackhole (etiquetas `p150`, `quietbox2`), usando el chat template propio de Gemma y generando una respuesta cada vez. La relevancia actual es que amplía las opciones de inferencia local para modelos abiertos de la familia Gemma fuera del ecosistema CUDA, con una cuantización de precisión reducida (`bfp8`) pensada para el hardware Tensix.

La información disponible no incluye detalles sobre arquitectura interna, número de parámetros, longitud de contexto ni datos de entrenamiento del modelo base, por lo que esas filas se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de `google/gemma-4-E4B-it`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp8 (formato `bfp8-packed` para Tensix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (código del bundle y pesos) |
| Formato de pesos | `bfp8-packed` (checkpoint `bf3441b7c57c` del repositorio `Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix`) |

## Arquitectura y entrenamiento

El bundle no documenta la arquitectura del modelo base más allá de su origen en `google/gemma-4-E4B-it`; no se proporcionan datos sobre tipo de transformer, número de capas, dimensiones, tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF, DPO u otros). Tampoco se indica si el modelo base es denso o MoE.

Lo que sí describe la model card es la capa de despliegue: los pesos se distribuyen en formato `bfp8-packed`, una cuantización de punto flotante de bloque orientada a los núcleos Tensix de Tenstorrent, y se sirven mediante `tensix-runner` y `tensix-kernels`. El entorno se instala con `install.sh`, que configura TT-NN 0.83.0 y SFPI 7.96.0, y la gestión del modelo se realiza con `tt-model-manager` (`tt-model pull`, `tt-model serve`, `tt-model check`).

## Capacidades

- Generación de texto conversacional mediante el chat template de Gemma.
- Endpoint de chat que acepta mensajes de texto y devuelve una única respuesta por petición.
- Ejecución sobre un único chip Blackhole con pesos `bfp8-packed`.
- Verificación rápida de inferencia con `tt-model check --no-tools`, lo que sugiere que el modo con herramientas no está habilitado en esta configuración.
- No se documentan capacidades de visión, audio, tool calling, agentes o razonamiento multi-paso en la información disponible.

## Casos de uso

- Asistente de chat local sobre hardware Tenstorrent: el endpoint atiende mensajes de texto con el chat template de Gemma, adecuado para prototipos y demostraciones en un único chip Blackhole.
- Evaluación de inferencia en silicio no-GPU: útil para equipos que quieren comparar el rendimiento de Gemma en Tensix frente a CUDA en un entorno controlado.
- Pruebas de cuantización bfp8: permite validar la calidad de la cuantización `bfp8-packed` frente a los pesos originales de `google/gemma-4-E4B-it`.
- Integración en pipelines de CI con `tt-model check --no-tools`: comprobaciones automáticas de que el modelo arranca y responde correctamente tras cambios en kernels o runtime.
- Servicio de chat de baja concurrencia en entornos edge con Quietbox2: el diseño de una respuesta por vez encaja con escenarios de un solo usuario o tráfico moderado.
- Banco de pruebas para desarrolladores de kernels Tensix: sirve como referencia funcional de `tensix-runner` y `tensix-kernels` con un modelo de chat real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: un chip Tenstorrent Blackhole (etiquetas `blackhole`, `p150`, `quietbox2`).
- Sistema operativo: x86-64 Linux.
- Dependencias de software: TT-NN 0.83.0 y SFPI 7.96.0, instaladas mediante `install.sh`.
- No se indica compatibilidad con GPU NVIDIA, AMD ni con ejecución en CPU.
- Despliegue mediante `tt-model-manager`: `tt-model pull Xylolabs/gemma-4-E4B-it-tt-model --with-weights` y `tt-model serve Xylolabs/gemma-4-E4B-it-tt-model --port 20000`.
- Latencia y throughput: no disponibles.
- VRAM estimada: no disponible (no aplica en el sentido habitual, al ejecutarse sobre memoria del chip Blackhole).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-tt-model | no disponible | no disponible | Tenstorrent Blackhole | Apache-2.0 | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it | no disponible | no disponible | GPU/CPU genéricas | no disponible en esta ficha | Hugging Face (modelo base) |
| Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix | no disponible | no disponible | Tenstorrent | no disponible en esta ficha | Hugging Face (repositorio de pesos) |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El paquete está ligado a hardware Tenstorrent Blackhole; no es portable a GPU o CPU sin volver a los pesos originales.
- El endpoint genera una sola respuesta por vez, lo que limita la concurrencia.
- `tt-model check --no-tools` indica que el soporte de herramientas no está activo en esta configuración.
- No se documentan idiomas soportados, sesgos, riesgo de alucinación ni límites de contexto.
- La licencia Apache-2.0 se aplica al código del bundle y a los pesos según la model card; conviene verificar las condiciones del modelo base `google/gemma-4-E4B-it` antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-tt-model
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Pesos Tensix: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix/tree/bf3441b7c57c9be35f4f87e34b40f342d30931e2/bfp8-packed
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
