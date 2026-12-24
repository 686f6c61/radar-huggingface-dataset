# Xylolabs/Qwen3-14B-tt-model

## Resumen

Qwen3-14B-tt-model es un paquete de despliegue publicado por Xylolabs que empaqueta el modelo Qwen/Qwen3-14B en un formato adaptado a hardware Tenstorrent Blackhole, concretamente en cuantizacion BFP4 y ejecutable sobre un unico chip Blackhole mediante el gestor tt-model. No es un modelo entrenado desde cero, sino una exportacion optimizada (con tags bfp4, blackhole, p150 y quietbox2) del Qwen3-14B original bajo licencia Apache-2.0.

El paquete resuelve un problema muy concreto: ejecutar un modelo de 14.000 millones de parametros en un acelerador dedicado Tenstorrent sin depender de GPU NVIDIA. Incluye el servidor, el checkpoint con su plantilla de chat y el mecanismo de compilacion de kernels en el dispositivo, con una interfaz compatible con la API de chat de OpenAI.

Es relevante para quienes evaluan alternativas de inferencia en hardware no-NVIDIA. El modelo base Qwen3-14B destaca por su modo de razonamiento y su soporte multilingue amplio, y esta ficha documenta ambas capas: las capacidades del modelo Qwen3-14B y las particularidades del empaquetado de Xylolabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base Qwen3-14B, familia Qwen3; el paquete solo especifica cuantizacion BFP4 para Tenstorrent Blackhole) |
| Parametros totales | 14B (segun el modelo base Qwen/Qwen3-14B) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE; Qwen3-14B es un modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (exportacion bfp4-packed) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete tt-model con checkpoint y cache de kernels (formato propio de tt-model-manager; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El paquete esta construido sobre Qwen/Qwen3-14B como modelo base. Segun los tags, se exporta en formato bfp4-packed, un formato de cuantizacion de precisión reducida asociado a los aceleradores Tensix de Tenstorrent. La model card no documenta detalles de arquitectura, datos de entrenamiento, tokens de preentrenamiento, composicion del dataset ni metodos de alineacion como RLHF o DPO; toda esa informacion corresponde al modelo base y no se incluye en el paquete.

La contribucion tecnica del paquete es de despliegue, no de entrenamiento. El servidor recibe mensajes en formato de chat de OpenAI y aplica la plantilla de chat del checkpoint. En el primer arranque compila los kernels de dispositivo incluidos en la cache del paquete, lo que puede hacer que la primera ejecucion sea significativamente mas lenta que las siguientes. El lanzador utiliza tensix-runner y tensix-kernels, con commits fijados en el script de instalacion.

## Capacidades

- Generacion de texto a traves de una API compatible con OpenAI chat.
- Modo de razonamiento del modelo base Qwen3, si la plantilla de chat del checkpoint lo expone (no detallado en la model card; las etiquetas think se mencionan en la documentacion general de Qwen3).
- Multilingue segun las capacidades del modelo base Qwen3-14B, aunque la model card del paquete no lista idiomas soportados.
- Interfaz de linea de comandos `tt-model check` para pruebas rapidas.
- Soporte de flags como `--no-tools` en la comprobacion, lo que sugiere manejo configurable de herramientas.
- Ejecucion en un unico chip Tenstorrent Blackhole sobre x86-64 Linux.

No se documentan en la informacion disponible capacidades de vision, audio, tool calling completo ni agentes multi-paso para este paquete concreto.

## Casos de uso

- Evaluacion de hardware Tenstorrent Blackhole: permite correr un modelo de 14B sobre un chip Blackhole con tt-model sin escribir kernels a mano. Adecuado para equipos que comparan throughput y calidad frente a GPUs.
- Inferencia en entornos sin GPU NVIDIA: despliegue de un modelo de generacion de texto en maquinas x86-64 Linux con un acelerador Blackhole, util en laboratorios o nodos de borde con requisitos energeticamente restringidos.
- Servicio local compatible con OpenAI: `tt-model serve` expone un endpoint de chat que puede consumir cualquier cliente que hable la API de OpenAI, facilitando integracion con aplicaciones existentes.
- Pruebas de razonamiento y generacion de codigo: el modelo base Qwen3-14B es adecuado para tareas de generacion y matemáticas; el paquete permite validar su comportamiento cuantizado en BFP4.
- Desarrollo de pipelines de cuantizacion: el paquete sirve de referencia para generar exportaciones bfp4-packed a partir de checkpoints Qwen3, replicando el flujo con otros modelos via tensix-bfp-gptq.
- Prototipado de chat multi-turno en local: el servidor aplica la plantilla de chat del checkpoint y acepta mensajes estructurados, adecuado para demos y pruebas de integracion antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: un chip Tenstorrent Blackhole (tags blackhole, p150, quietbox2).
- Host: x86-64 Linux con TT-NN 0.83.0 y SFPI 7.96.0, instalados por `install.sh`.
- VRAM: no aplicable en el sentido de GPU; la memoria reside en el chip Blackhole. No se especifica consumo de memoria en la informacion disponible.
- GPU recomendadas: no aplica; esta exportacion esta orientada a Tenstorrent Blackhole, no a NVIDIA.
- Cumplimiento en GPU de consumo: no disponible (requiere Blackhole).
- Opciones de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`), con tensix-runner y tensix-kernels.
- Latencia y throughput: no disponibles; la primera ejecucion compila kernels y puede ser notablemente mas lenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia |
|---|---|---|---|---|
| Xylolabs/Qwen3-14B-tt-model | 14B | No disponible | Tenstorrent Blackhole | Apache-2.0 |
| Qwen/Qwen3-14B | 14B | No disponible en esta informacion | GPU NVIDIA/AMD, CPU | Apache-2.0 |
| Exportaciones GGUF de Qwen3-14B | 14B | No disponible en esta informacion | CPU y GPU via llama.cpp | Apache-2.0 |

La diferencia clave frente a Qwen/Qwen3-14B y sus derivados GGUF es el soporte de hardware: esta exportacion esta empaquetada para Blackhole en BFP4, mientras que el modelo original y los GGUF estan pensados para GPU y CPU convencionales. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El paquete depende de versiones concretas de TT-NN (0.83.0) y SFPI (7.96.0); actualizaciones del stack Tenstorrent pueden romper la compatibilidad.
- La cuantizacion BFP4 puede degradar la calidad respecto al modelo Qwen3-14B en precision completa o bf16; no se ofrecen datos de perdida de calidad.
- El primer arranque compila kernels en el dispositivo, con impacto en latencia.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se listan idiomas soportados; el comportamiento multilingue depende del modelo base y puede verse afectado por la cuantizacion.
- No se documentan sesgos, tasas de alucinacion ni restricciones adicionales de licencia; la licencia es Apache-2.0 tanto para el codigo del paquete como para los pesos, permitiendo uso comercial.
- La model card no especifica longitud de contexto efectiva ni si el modo de razonamiento (etiquetas think) esta habilitado de forma predeterminada.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-14B-tt-model
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Exportacion Tenstorrent Tensix (bfp4-packed): https://huggingface.co/Xylolabs/Qwen3-14B-Tenstorrent-Tensix/tree/ef29a5673ca8e1e0bf3da3e0096936c382f60d42/bfp4-packed
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
