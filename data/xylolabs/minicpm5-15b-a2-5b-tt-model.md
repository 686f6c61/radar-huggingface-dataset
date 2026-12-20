# Xylolabs/MiniCPM5-15B-A2.5B-tt-model

## Resumen

MiniCPM5-15B-A2.5B-tt-model es un paquete de despliegue publicado por Xylolabs que empaqueta el modelo base openbmb/MiniCPM5-15B-A2.5B en un formato optimizado para aceleradores Tenstorrent Blackhole. No se trata de un modelo entrenado desde cero, sino de una exportación en cuantización bfp8 (block floating point de 8 bits) junto con el código de servicio (tensix-runner y tensix-kernels) necesario para ejecutar inferencia de chat en un único chip Blackhole (P150) mediante la herramienta tt-model-manager.

El modelo subyacente es un transformer de arquitectura MoE con 15.000 millones de parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, lo que permite un coste de cómputo por token cercano al de un modelo denso de 2,5B. La ficha se centra en la variante tt-model, relevante para desarrolladores que despliegan modelos open source en hardware alternativo a GPU (Tenstorrent Blackhole en placas como QuietBox 2), evitando depender de CUDA.

La licencia es Apache-2.0 tanto para el código del bundle como para los pesos, lo que facilita uso comercial. La información pública disponible sobre esta variante es escasa: no hay datos de benchmarks, idiomas ni detalles de entrenamiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según etiquetas del modelo base) |
| Parametros totales | 15B (según nombre del modelo) |
| Parametros activos | 2,5B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp8 (block floating point 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Exportación bfp8 para Tenstorrent (cargada por tensix-runner); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base openbmb/MiniCPM5-15B-A2.5B emplea una arquitectura de mezcla de expertos (MoE) con 15B parámetros totales y 2,5B activos por token. La variante tt-model no modifica la arquitectura: es una exportación en cuantización bfp8 (block floating point de 8 bits) generada por Xylolabs (repositorio tensix-bfp-gptq) para ejecutarse en el chip Tenstorrent Blackhole mediante tensix-runner y tensix-kernels.

La model card no proporciona detalles sobre datos de entrenamiento, número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se documentan innovaciones técnicas específicas del modelo base más allá de la propia arquitectura MoE. El paquete de despliegue carga las capas de expertos enrutados al arrancar el servidor, lo que implica un tiempo de inicialización antes de estar listo (se debe esperar a `/health`).

## Capacidades

- Generación de texto y chat conversacional (pipeline text-generation).
- Razonamiento y respuesta a preguntas (la model card incluye un ejemplo de cálculo aritmético: "What is 17 * 24?").
- Ejecución en un único chip Tenstorrent Blackhole (P150) como servidor de chat.
- Servicio local mediante tt-model-manager (`tt-model serve` en puerto 20000).
- Posible soporte de herramientas (la CLI `tt-model check` incluye la opción `--no-tools`, lo que sugiere que el pipeline puede invocar tools, aunque no se documenta en detalle).
- Capacidades multilingües: no disponibles en la información.
- Visión, audio o modo thinking: no disponibles en la información.

## Casos de uso

- Despliegue de chat local en hardware Tenstorrent: usar `tt-model pull` y `tt-model serve` para levantar un servidor de chat en un chip Blackhole sin GPU NVIDIA, útil para entornos con hardware alternativo o restricciones de suministro.
- Inferencia de bajo coste por token: gracias a los 2,5B parámetros activos del MoE, el modelo ofrece un coste de cómputo por token reducido, adecuado para servicios de generación de texto con muchas peticiones concurrentes en un solo chip.
- Prototipado de asistentes conversacionales: el ejemplo de la model card (preguntas aritméticas) indica uso como asistente generalista para tareas de razonamiento ligero y Q&A.
- Evaluación de la cadena de herramientas Tenstorrent: el paquete sirve como referencia para validar tt-model-manager, tensix-runner y tensix-kernels en pipelines de CI o entornos de desarrollo.
- Integración en aplicaciones de texto con licencia permisiva: al ser Apache-2.0, puede embeberse en productos comerciales sin obligaciones copyleft.
- Experimentación con cuantización bfp8: útil para investigadores que comparan precisión y rendimiento de bfp8 frente a otras cuantizaciones en hardware Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Acelerador: chip Tenstorrent Blackhole (P150), en placas como QuietBox 2.
- Sistema operativo: x86-64 Linux.
- Software: TT-NN 0.83.0 y SFPI 7.96.0 (instalados por `install.sh`).
- VRAM/memoria: no disponible; el modelo se ejecuta en la memoria del chip Blackhole, no en VRAM de GPU.
- GPU consumer: no aplica; esta variante está pensada para Tenstorrent, no para CUDA.
- Despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`), con tensix-runner y tensix-kernels como motores de ejecución.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-tt-model | 15B totales / 2,5B activos | no disponible | Tenstorrent Blackhole | Apache-2.0 | Hugging Face (Xylolabs) |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos | no disponible | GPU (formato original) | Apache-2.0 (según base) | Hugging Face (OpenBMB) |
| Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix | 15B totales / 2,5B activos | no disponible | Tenstorrent | Apache-2.0 | Hugging Face (exportación bfp8 fuente) |

La diferencia principal entre las tres variantes es el formato y el hardware objetivo: la versión de OpenBMB es el modelo base para GPU, la de Tenstorrent-Tensix contiene la exportación bfp8, y la tt-model es el bundle listo para servir con tt-model-manager. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta contexto, idiomas, benchmarks ni detalles de entrenamiento del modelo base.
- Dependencia de hardware específico: solo funciona en Tenstorrent Blackhole con TT-NN 0.83.0 y SFPI 7.96.0; no es portable a GPU convencional sin usar la variante original.
- Tiempo de arranque: las capas de expertos se cargan al iniciar el servidor; hay que esperar a `/health` antes de enviar peticiones.
- Riesgo de alucinación: no evaluado en la información disponible; aplicable el riesgo habitual de modelos de lenguaje.
- Sesgos: no documentados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base openbmb/MiniCPM5-15B-A2.5B por si difiere.
- Marcas registradas: proyecto comunitario independiente, no afiliado a Tenstorrent Inc.
- Cuantización bfp8: puede introducir pérdida de precisión frente a pesos en mayor precisión; no se documenta el impacto.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-tt-model
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Exportación bfp8 fuente: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix/tree/108be9d5bd69bbae77579dc89aae896cb739ea3e/bfp8
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
