# Xylolabs/gemma-4-E2B-it-tt-model

## Resumen

`Xylolabs/gemma-4-E2B-it-tt-model` es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo de lenguaje `google/gemma-4-E2B-it` sobre un chip Tenstorrent Blackhole, sirviendo las respuestas por HTTP mediante el gestor `tt-model-manager`. No se trata de un modelo entrenado desde cero, sino de una adaptación de pesos y código de inferencia para el hardware Tensix/Blackhole de Tenstorrent, con los pesos almacenados en formato `bfp8-packed`.

El bundle expone un endpoint compatible con clientes OpenAI y utiliza la plantilla de chat de Gemma para mensajes de texto. Su relevancia radica en que demuestra la portabilidad de un modelo de la familia Gemma 4 (variante E2B, orientada a eficiencia) a aceleradores no convencionales, lo que interesa a equipos que evalúan alternativas a GPU para inferencia en producción o en entornos de borde.

La información disponible sobre el modelo base es limitada: la model card no detalla arquitectura, número de parámetros, longitud de contexto ni idiomas soportados. Los datos que sí aparecen son la licencia Apache-2.0, el pipeline de generación de texto y las dependencias de software (TT-NN 0.83.0, SFPI 7.96.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-E2B-it) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp8 (pesos empaquetados en `bfp8-packed/`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (código del bundle y pesos) |
| Formato de pesos | bfp8-packed (formato específico de Tenstorrent); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `google/gemma-4-E2B-it`, ni el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas del modelo original.

Lo que sí se detalla es la capa de despliegue: el bundle carga los pesos `bfp8-packed/` desde el repositorio `Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix` (commit `edba1876f0c7`) y los ejecuta sobre un chip Blackhole mediante `tensix-runner` y `tensix-kernels`. El servidor utiliza la plantilla de chat de Gemma para mensajes de texto y expone un endpoint HTTP que `tt-model check` consume igual que un cliente OpenAI. El entorno requiere x86-64 Linux, TT-NN 0.83.0 y SFPI 7.96.0, instalados por `install.sh`.

## Capacidades

- Generación de texto conversacional mediante la plantilla de chat de Gemma.
- Servicio HTTP compatible con clientes OpenAI (endpoint de chat).
- Ejecución de inferencia sobre un único chip Tenstorrent Blackhole.
- Soporte de la opción `--no-tools` en `tt-model check`, lo que sugiere que el gestor contempla el uso de herramientas, aunque la model card no detalla el soporte de tool calling.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Razonamiento, código, matemáticas, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local sobre hardware Tenstorrent: equipos que ya disponen de un chip Blackhole pueden servir `gemma-4-E2B-it` por HTTP sin depender de GPU NVIDIA, usando `tt-model pull` y `tt-model serve`.
- Evaluación de portabilidad de modelos Gemma 4: investigadores que comparan el rendimiento de la variante E2B en Blackhole frente a GPU pueden desplegar este bundle y medir latencia y throughput con `tt-model check`.
- Prototipos de asistentes conversacionales en entornos x86-64 Linux: el endpoint compatible con OpenAI permite conectar clientes existentes sin reescribir la capa de integración.
- Pruebas de cuantización bfp8: el bundle sirve como referencia práctica para estudiar el impacto de los pesos empaquetados en bfp8 sobre la calidad de las respuestas del modelo base.
- Integración en pipelines de CI para validación de hardware: `tt-model check --no-tools "What is 17 * 24?"` ofrece una comprobación rápida de que el chip, los kernels y el servidor funcionan correctamente.
- Investigación en aceleradores alternativos: el código de `tensix-runner` y `tensix-kernels` asociado permite estudiar cómo se mapean las operaciones de un transformer sobre la arquitectura Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: un chip Tenstorrent Blackhole (el bundle está etiquetado con `blackhole`, `p150` y `quietbox2`).
- Sistema operativo: x86-64 Linux.
- Software: TT-NN 0.83.0 y SFPI 7.96.0, instalados mediante `install.sh`.
- VRAM estimada: no disponible (la inferencia se realiza sobre memoria del chip Blackhole, no sobre VRAM de GPU).
- GPU recomendadas: no aplica; el bundle está diseñado para Blackhole.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `tt-model-manager` (`tt-model pull`, `tt-model serve`, `tt-model check`), con `tensix-runner` y `tensix-kernels` como componentes de ejecución. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-tt-model | no disponible | no disponible | Tenstorrent Blackhole | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| google/gemma-4-E2B-it | no disponible | no disponible | GPU / CPU genéricas | no disponible en la información proporcionada | Hugging Face (modelo base referenciado) |
| Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix | no disponible | no disponible | Tenstorrent Tensix | no disponible en la información proporcionada | Hugging Face (repositorio de pesos referenciado) |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgo de alucinación, limitaciones de contexto ni cobertura de idiomas del modelo base.
- El bundle está restringido a hardware Tenstorrent Blackhole sobre x86-64 Linux; no es desplegable en GPU convencional ni en otras plataformas sin trabajo adicional.
- Depende de versiones concretas de software (TT-NN 0.83.0, SFPI 7.96.0) y de commits específicos de `tensix-runner` y `tensix-kernels`, lo que puede complicar la reproducibilidad a medio plazo.
- Los pesos se distribuyen en formato `bfp8-packed`, no en safetensors ni GGUF; no se indica si existe una versión en mayor precisión.
- La licencia Apache-2.0 se aplica tanto al código del bundle como a los pesos según la model card, pero no se detallan restricciones adicionales del modelo base `google/gemma-4-E2B-it`.
- El proyecto se declara independiente y no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha empresa.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-tt-model
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de pesos: https://huggingface.co/Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix/tree/edba1876f0c7003ab7952e1f74763d2d55cb7c7b/bfp8-packed
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
