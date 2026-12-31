# Xylolabs/Muse-Glimmer-1.5-30B-NPU40

## Resumen

Muse-Glimmer-1.5-30B-NPU40 es una cuantizacion y compilacion del decodificador de texto del modelo base meta-models/Muse-Glimmer-1.5-30B (revision `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`), empaquetada por Xylolabs Inc. en formato propietario `n40pack` para tarjetas NPU PCIe. El artefacto resultante pesa 18,46 GB y emplea precisiones mixtas de 4 y 6 bits en los pesos con activaciones de 16 bits, lo que permite ejecutar un modelo de 30.000 millones de parametros en un acelerador NPU en lugar de requerir un cluster de GPU.

El problema que resuelve es el despliegue de inferencia de gran escala sobre hardware NPU, un nicho habitualmente mal cubierto por los formatos de cuantizacion habituales (GGUF, AWQ, GPTQ estandar). La relevancia actual radica en que el paquete se genero con `xylo-npu-compiler` y esta pensado para el runtime `npu40-rt`, un stack propietario de Xylolabs.

Conviene senalar que los archivos conservan el layout de contenedor anterior, por lo que `npu40-rt` solo puede cargarlos despues de que copias convertidas sustituyan a las actuales en el repositorio. El modelo no registra descargas ni likes en el momento de redactar esta ficha (0 descargas, 0 likes), lo que sugiere un artefacto recien publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (decodificador de texto del modelo base Muse-Glimmer-1.5-30B) |
| Parametros totales | 30B (segun el identificador del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos de 4 y 6 bits (W4/W6) con activaciones de 16 bits (A16); salidas O16; esquema global de grupo 8 |
| Idiomas soportados | no disponible |
| Licencia | Xylolabs Proprietary License 1.0 para los archivos compilados; Apache 2.0 para el modelo original, con su politica de uso |
| Formato de pesos | `n40pack` (18,46 GB), generado con `xylo-npu-compiler` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, dimensiones de atencion o mecanismos de atencion empleados. Tampoco se detalla el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF, DPO o entrenamiento por refuerzo.

Lo que si es verificable es la parte de compilacion y cuantizacion: Xylolabs ha tomado los pesos del decodificador de texto de la revision indicada y los ha transformado mediante `xylo-npu-compiler` en un unico archivo `muse_glimmer15_30b_w4w6a16o16_global8.n40pack`. El esquema de precision mixta combina capas o tensores en 4 bits y 6 bits con activaciones en 16 bits, y el sufijo `global8` sugiere un agrupamiento global de cuantizacion con tamano de grupo 8. El paquete esta orientado a tarjetas NPU PCIe y requiere el runtime `npu40-rt`; la model card advierte explicitamente de que el layout de contenedor es el anterior y de que la carga solo funciona tras reemplazar los archivos por copias convertidas.

## Capacidades

- Generacion de texto autoregresiva como tarea principal declarada (`pipeline_tag: text-generation`).
- Capacidades de razonamiento, codigo y matematicas: no disponible en la informacion proporcionada, ya que dependen de las caracteristicas del modelo base, no documentadas aqui.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el campo de idiomas del repositorio aparece vacio.
- Capacidades especiales (modo de pensamiento, vision, audio): no disponible. La model card indica que el paquete contiene unicamente el decodificador de texto, lo que descarta componentes multimodales del modelo base.

## Casos de uso

- Inferencia en infraestructura NPU dedicada: el paquete esta pensado para ejecutarse sobre tarjetas NPU PCIe con `npu40-rt`, de modo que resulta adecuado en entornos donde ya existe hardware NPU y se quiere evitar GPU. La precision mixta W4/W6A16 reduce la huella a 18,46 GB frente a los aproximadamente 60 GB en bf16 de un modelo de 30B.
- Despliegue en servidores con restricciones de memoria: con 18,46 GB de pesos, el modelo cabe en tarjetas NPU de capacidad media-alta y deja margen para la cache KV, algo critico si se busca atender varias peticiones concurrentes.
- Evaluacion de modelos de 30B en entornos de desarrollo con NPU: util para equipos que quieren comparar la calidad del modelo base frente a alternativas en GPU sin adquirir hardware nuevo, siempre que dispongan del runtime de Xylolabs.
- Integracion en pipelines de generacion de texto on-premise: al ser un artefacto compilado y autocontenido, se puede distribuir como unidad aislada en despliegues sin acceso a Internet, con la ventaja de que la cuantizacion ya esta resuelta.
- Prototipado de asistentes conversacionales: la ventana de contexto del modelo base no esta documentada aqui, por lo que el uso en conversaciones multi-turno requiere verificar primero la longitud de contexto soportada en la model card del modelo original.
- Investigacion sobre cuantizacion de precision mixta: el esquema W4/W6 con grupo global de 8 es un objeto de estudio interesante para analizar el impacto de mezclar precisiones en tensores concretos sobre la calidad de salida de un 30B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de perplexity, y tampoco hay datos comparativos frente a otras cuantizaciones del mismo modelo base.

## Requisitos de hardware

- VRAM/NPU estimada para inferencia: 18,46 GB de pesos en el formato `n40pack`; a ello hay que sumar la memory del runtime `npu40-rt` y la cache KV, cuyo tamano depende de la longitud de contexto, no documentada.
- GPU recomendadas: no aplica; el paquete esta compilado para tarjetas NPU PCIe con `xylo-npu-compiler` y no es compatible con GPUs NVIDIA o AMD.
- Cabida en GPU de consumo: no; el artefacto no esta disenado para GPUs de consumo y no hay versiones GGUF, AWQ o GPTQ publicadas en este repositorio.
- Opciones de despliegue: `npu40-rt` (unico runtime indicado). No hay soporte anunciado para vLLM, llama.cpp, Ollama, TGI ni TensorRT-LLM.
- Latencia y throughput: no disponible.
- Nota operativa: la model card indica que `npu40-rt` solo puede cargar estos archivos despues de que copias convertidas sustituyan a las actuales en el repositorio; el layout de contenedor es el anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NPU40 | 30B | no disponible | Xylolabs Proprietary 1.0 + Apache 2.0 (base) | `n40pack` (18,46 GB) | NPU PCIe con `npu40-rt` |
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | Apache 2.0 con politica de uso | no disponible en esta ficha | Hugging Face |
| Otras cuantizaciones de 30B para GPU | no disponible | no disponible | no disponible | GGUF, AWQ, GPTQ (generico) | GPU consumer y datacenter |

No se dispone de datos de rendimiento ni de alternativas directamente comparables para el formato `n40pack`, ya que es un formato propietario sin publicaciones de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: no cuantificado. La cuantizacion a 4 y 6 bits puede degradar la fidelidad de la generacion, pero no se aportan mediciones de perplexity ni de exactitud.
- Limitaciones de contexto o idioma: ni la longitud de contexto ni los idiomas soportados estan documentados en este repositorio.
- Restricciones de licencia: los archivos compilados y los textos asociados estan bajo la Xylolabs Proprietary License 1.0, que no se ha detallado en la informacion proporcionada. El modelo original conserva Apache 2.0 pero con una politica de uso adicional que debe cumplirse. Cualquier uso comercial requiere revisar el archivo `LICENSE` y la `USAGE_POLICY.md`.
- Dependencia de hardware y runtime propietarios: el paquete solo funciona con tarjetas NPU PCIe y el runtime `npu40-rt`, lo que limita seriamente la portabilidad y el coste de salida.
- Caveat de produccion: los archivos conservan el layout de contenedor anterior, por lo que la carga fallara hasta que se sustituyan por copias convertidas. No se recomienda su despliegue en produccion sin verificar previamente la compatibilidad con la version concreta de `npu40-rt`.
- Trazabilidad: el artefacto tiene 0 descargas y 0 likes en el momento de redactar la ficha, por lo que no existe confirmacion externa de su calidad ni de su funcionamiento en condiciones reales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-NPU40
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Compilador NPU: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio de herramientas de cuantizacion (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Xylolabs: `LICENSE` en el repositorio
- Licencia del modelo original: `LICENSE-ORIGINAL` en el repositorio
- Politica de uso del modelo original: `USAGE_POLICY.md` en el repositorio
- Aviso legal: `NOTICE` en el repositorio
