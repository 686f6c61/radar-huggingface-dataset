# Xylolabs/mobius-1-NPU40

## Resumen

mobius-1-NPU40 es una compilación del modelo de texto vllm-sr/mobius-1 (revisión 2085611f7658f3e6d1dc174b914cf7a76d32eb36) preparada por Xylolabs para ejecutarse en una tarjeta NPU conectada por PCIe. No es un modelo entrenado desde cero: se trata de una versión cuantizada y empaquetada del modelo base, distribuida en un único fichero `mobius-1-npu40.n40pack` de 18,32 GB.

El empaquetado corre a cargo de xylo-npu-compiler y se carga con xylo-npu-runtime v0.16.0 o posterior. La cuantización utiliza 4 bits en las proyecciones gate y up, 6 bits en el resto de pesos y 16 bits en las activaciones. La model card declara la etiqueta de pipeline `zero-shot-classification`, aunque el artefacto contiene el modelo de texto completo.

Su relevancia actual es de nicho: interesa a equipos que ya disponen de hardware NPU de Xylolabs y quieren desplegar mobius-1 sin pasar por GPUs convencionales. La licencia de los ficheros compilados es propietaria (Xylolabs Proprietary License 1.0), mientras que el modelo original se distribuye bajo Apache 2.0, lo que condiciona el uso comercial del artefacto empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base vllm-sr/mobius-1; artefacto compilado para NPU) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en proyecciones gate y up, 6 bits en el resto de pesos, 16 bits en activaciones |
| Idiomas soportados | no disponible |
| Licencia | Xylolabs Proprietary License 1.0 (ficheros compilados); Apache 2.0 (modelo original) |
| Formato de pesos | n40pack (18,32 GB, fichero unico) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base vllm-sr/mobius-1 en la documentacion proporcionada: ni tipo de transformer, ni numero de capas, ni regimen de atencion, ni datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO). El artefacto publicado es una transformacion del modelo base, no un entrenamiento nuevo.

La innovacion tecnica documentada es el pipeline de compilacion para NPU: xylo-npu-compiler convierte los pesos del modelo base a un formato propietario `n40pack` con precision mixta (4/6/16 bits) optimizado para una tarjeta NPU PCIe, y xylo-npu-runtime v0.16.0+ se encarga de la carga y ejecucion. El empaquetado se realizo sobre la revision concreta `2085611f7658f3e6d1dc174b914cf7a76d32eb36`, por lo que cualquier actualizacion del modelo base requeriria recompilar.

## Capacidades

- Generacion de texto del modelo base mobius-1 (capacidades concretas no detalladas en la model card).
- Clasificacion zero-shot, segun la etiqueta de pipeline declarada en el repositorio.
- Ejecucion en hardware NPU PCIe mediante xylo-npu-runtime v0.16.0 o superior.
- Inferencia con pesos cuantizados en precision mixta 4/6 bits y activaciones de 16 bits.
- Soporte de tool calling, agentes, vision, audio, razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Clasificacion zero-shot en produccion sobre NPU: el pipeline declarado permite etiquetar texto en categorias definidas en tiempo de inferencia sin reentrenamiento, ejecutando el modelo en una tarjeta NPU PCIe en lugar de GPU.
- Despliegue en infraestructura con NPU dedicada: equipos con tarjetas NPU de Xylolabs pueden servir el modelo con xylo-npu-runtime sin necesidad de adaptar el stack a CUDA.
- Enrutado y filtrado de contenido: usar el modelo como clasificador previo en pipelines de moderacion o triaje de tickets, aprovechando el formato n40pack para reducir el espacio de pesos a 18,32 GB.
- Generacion de texto en entornos de inferencia con memoria limitada: la cuantizacion 4/6 bits reduce el peso del modelo respecto a precision completa, lo que facilita su alojamiento en tarjetas con VRAM/NPU memory acotada.
- Evaluacion comparativa de cuantizacion: el artefacto permite medir la degradacion de calidad derivada de la compresion 4/6 bits frente al modelo base Apache 2.0 en tareas de clasificacion y generacion.
- Prototipado interno: dado que el fichero es autocontenido (18,32 GB) y la licencia de los pesos compilados es propietaria, es adecuado para pruebas internas o demos de la plataforma NPU de Xylolabs, no para redistribucion publica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU: tarjeta PCIe NPU compatible con el formato n40pack, con al menos 18,32 GB de memoria para alojar los pesos. No se especifican modelos concretos de tarjeta.
- Runtime: xylo-npu-runtime v0.16.0 o posterior, obligatorio para cargar el fichero.
- GPU: no aplica; el artefacto esta compilado para NPU y no es directamente cargable en GPUs convencionales.
- Consumer GPU: no disponible; el formato n40pack no es compatible con CUDA ni con llama.cpp/Ollama/vLLM.
- Opciones de despliegue: exclusivamente el stack de Xylolabs (xylo-npu-compiler para generar el paquete, xylo-npu-runtime para ejecutarlo). vLLM, TGI, llama.cpp o Ollama no aplican a este artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/mobius-1-NPU40 | no disponible (18,32 GB en 4/6 bits) | no disponible | no disponible | Xylolabs Proprietary 1.0 (compilado) | Hugging Face, solo NPU |
| vllm-sr/mobius-1 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, modelo base |
| Alternativas de clasificacion zero-shot | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el propio modelo base vllm-sr/mobius-1: misma funcionalidad, pero con pesos cuantizados a 4/6 bits y empaquetados para NPU, y con un cambio de licencia (Apache 2.0 en el original, propietaria en el compilado). No se identifican en la informacion disponible otros modelos comparables en el mismo formato.

## Limitaciones y advertencias

- Licencia propietaria: los ficheros compilados y el texto del repositorio se rigen por Xylolabs Proprietary License 1.0; el uso comercial o la redistribucion requiere revisar los terminos de esa licencia, aunque el modelo original sea Apache 2.0.
- Dependencia de hardware: el formato n40pack solo se ejecuta en tarjetas NPU compatibles con xylo-npu-runtime v0.16.0+, lo que bloquea el despliegue en cualquier infraestructura basada en GPU.
- Degradacion por cuantizacion: los pesos a 4 bits en las proyecciones gate y up pueden reducir la precision respecto al modelo base; no se publican metricas que cuantifiquen esta perdida.
- Revision fijada: el paquete corresponde a la revision 2085611f7658f3e6d1dc174b914cf7a76d32eb36 del modelo base; actualizaciones posteriores no se reflejan sin recompilar.
- Robustez, sesgos y riesgo de alucinacion: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingue.
- Pipeline declarado limitado: la etiqueta zero-shot-classification no describe toda la funcionalidad del modelo de texto subyacente, por lo que la model card no aclara el alcance real de uso.
- Sin datos de rendimiento: no hay benchmarks ni mediciones de latencia o throughput, lo que impide validar su idoneidad para produccion.

## Enlaces

- https://huggingface.co/Xylolabs/mobius-1-NPU40
- https://huggingface.co/vllm-sr/mobius-1/tree/2085611f7658f3e6d1dc174b914cf7a76d32eb36
- https://github.com/XylolabsInc/xylo-npu-compiler
- https://github.com/XylolabsInc/xylo-npu-runtime
- https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
