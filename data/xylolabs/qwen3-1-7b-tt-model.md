# Xylolabs/Qwen3-1.7B-tt-model

## Resumen

`Xylolabs/Qwen3-1.7B-tt-model` es un paquete de pesos cuantizados en formato BFP8 (block floating point de 8 bits) del modelo base Qwen3-1.7B de Alibaba, preparado por Xylolabs para su ejecución sobre aceleradores Tenstorrent Blackhole (en concreto, una única tarjeta P150). No es un modelo nuevo ni un fine-tuning: es un artefacto de despliegue que empaqueta los pesos convertidos y las utilidades necesarias para levantar un servidor de chat de texto sobre hardware Tensix.

El interés radica en que permite ejecutar un LLM de 1.700 millones de parámetros en un chip de inferencia dedicado distinto de las GPU convencionales, con un flujo de trabajo basado en `tt-model-manager` (`tt-model pull`, `tt-model serve`). El bundle incluye tokenizer y plantilla de chat, y expone un endpoint de generación de texto en el puerto 20000.

Al estar construido sobre Qwen3-1.7B, hereda las capacidades del modelo original (razonamiento, generación de código, soporte multilingüe y modo de pensamiento con etiquetas think), aunque la model card no documenta métricas propias ni detalles de entrenamiento del paquete cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-1.7B); empaquetado BFP8 para Tensix |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (block floating point 8 bits); pesos en `bfp8-packed/` |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (codigo del bundle y pesos) |
| Formato de pesos | BFP8 empaquetado para Tenstorrent (cargado desde `Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix`, commit `4d6f8cd2b813`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso de 1.700 millones de parámetros desarrollado por Alibaba. La model card del paquete no describe la arquitectura interna ni el proceso de entrenamiento del modelo base; se limita a indicar que los pesos proceden de `Qwen/Qwen3-1.7B` y que han sido convertidos a BFP8 para su ejecución en un chip Blackhole.

La innovación técnica del paquete no está en el entrenamiento, sino en el formato de cuantización y el runtime: los pesos se almacenan en `bfp8-packed/` y se sirven mediante `tensix-runner` y `tensix-kernels` (commits fijados en `install.sh`), con dependencias TT-NN 0.83.0 y SFPI 7.96.0. El bundle funciona como servidor de chat de texto sobre una sola tarjeta Blackhole P150 en Linux x86-64. No se documenta RLHF, DPO ni composición del dataset en la información disponible.

## Capacidades

- Generación de texto conversacional en formato chat, con tokenizer y plantilla de chat incluidos en el checkpoint.
- Razonamiento y matemáticas básicas (la propia model card propone como prueba `What is 17 * 24?`).
- Generación de código y tareas de lenguaje general, heredadas de Qwen3-1.7B.
- Modo de pensamiento del modelo base (etiquetas think), aunque la model card del paquete no lo detalla.
- Soporte multilingüe heredado del modelo base (idiomas concretos no disponibles).
- Servidor HTTP local en el puerto 20000 mediante `tt-model serve`.
- Cliente de comprobación con `tt-model check --no-tools`, lo que sugiere que el bundle no expone tool calling en la configuración por defecto.

## Casos de uso

- Asistente de chat local sobre hardware Tenstorrent: desplegar el servidor con `tt-model serve` en una Blackhole P150 para atender consultas de texto sin depender de GPU NVIDIA.
- Prototipado de aplicaciones de IA en entornos con aceleradores Tensix: usar el endpoint del puerto 20000 como backend de un chatbot o de una API interna.
- Evaluación de cuantización BFP8: comparar la calidad de las respuestas del paquete frente al Qwen3-1.7B original en tareas de razonamiento y matemáticas.
- Generación de código en herramientas de desarrollo internas: integrar el endpoint en un IDE o script de automatización para autocompletado y explicación de código.
- Educación y demostraciones: mostrar inferencia de un LLM de 1.7B en un chip dedicado, con un flujo reproducible (`tt-model pull` y `tt-model serve`).
- Procesamiento de texto por lotes en local: enviar prompts cortos de forma secuencial al servidor para tareas de resumen, clasificación o extracción, aprovechando que el modelo cabe en un único chip.
- Pruebas de integración de `tt-model-manager`: validar pipelines de despliegue y caché de modelos (`tt-model-cache`, `tt-model-catalog`) en infraestructura Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: una única tarjeta Tenstorrent Blackhole P150 (chip Tensix).
- Sistema operativo: Linux x86-64.
- Dependencias de software: TT-NN 0.83.0 y SFPI 7.96.0, instaladas por `install.sh`.
- VRAM: no aplica en el sentido de GPU; los pesos se cargan en la memoria del chip Blackhole en formato BFP8 (el tamaño exacto en memoria no está documentado en la información disponible).
- No está pensado para GPU consumer (RTX 4090, etc.); el formato BFP8 empaquetado y el runtime `tensix-runner` son específicos de Tenstorrent.
- Despliegue: `tt-model pull Xylolabs/Qwen3-1.7B-tt-model --with-weights` y `tt-model serve Xylolabs/Qwen3-1.7B-tt-model --port 20000`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-tt-model | 1.7B | No disponible | Apache-2.0 | Blackhole P150 (Tenstorrent) | Hugging Face |
| Qwen/Qwen3-1.7B | 1.7B | No disponible en esta ficha | Apache-2.0 | GPU convencional | Hugging Face |
| Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix | 1.7B | No disponible | Apache-2.0 | Tenstorrent | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que la información disponible no incluye datos de rendimiento que permitan contrastarlo con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinación ni evaluación de calidad tras la cuantización BFP8.
- El paquete está atado a hardware Tenstorrent Blackhole y a versiones concretas de TT-NN y SFPI; no es portable a GPU sin reconvertir los pesos.
- No se especifican los idiomas soportados ni la longitud de contexto efectiva del bundle.
- El flujo de ejemplo usa `--no-tools`, por lo que el soporte de tool calling no está garantizado en la configuración por defecto.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas de Tenstorrent.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen3-1.7B antes de un uso comercial en producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica un artefacto muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Pesos de origen (bfp8-packed): https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix/tree/4d6f8cd2b813f8089ac8fafd140822ba0315c554/bfp8-packed
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
