# Xylolabs/gpt-oss-20b-NPU40

## Resumen

Xylolabs/gpt-oss-20b-NPU40 es una compilación del decodificador de texto del modelo openai/gpt-oss-20b, un transformer de mezcla de expertos (MoE) de 20.000 millones de parámetros, empaquetado en un único archivo `gpt-oss-20b-npu40.n40pack` de 17,67 GB para ejecutarse en una tarjeta NPU PCIe mediante la cadena de herramientas propietaria de Xylolabs (xylo-npu-compiler y xylo-npu-runtime v0.16.0 o superior).

El paquete no es un checkpoint convencional en safetensors o GGUF: es un artefacto compilado con cuantización mixta (expertos a 6 bits, resto de pesos a 8 bits y activaciones a 16 bits) orientado a inferencia acelerada en hardware NPU. Resuelve el problema de desplegar un modelo MoE de esta escala en aceleradores dedicados que no ejecutan de forma nativa los formatos estándar de Hugging Face.

Es relevante ahora por dos motivos: la aparición de formatos de despliegue específicos para NPU, que rompen la portabilidad habitual de los checkpoints abiertos, y la licencia propietaria de los archivos compilados, que condiciona su uso comercial aunque el modelo original sea Apache 2.0. Publicado el 29 de diciembre de 2026 y actualizado el 1 de enero de 2027, cuenta con 0 descargas y 1 like en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), decodificador de texto del modelo base openai/gpt-oss-20b |
| Parametros totales | aproximadamente 20.000 millones (según el identificador del modelo base; no se detalla en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion mixta integrada en el paquete compilado: expertos a 6 bits, resto de pesos a 8 bits, activaciones a 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Xylolabs Proprietary License 1.0 para los archivos compilados; el modelo original openai/gpt-oss-20b permanece bajo Apache 2.0 con la politica de uso de OpenAI |
| Formato de pesos | `.n40pack` (17,67 GB), cargable con xylo-npu-runtime >= 0.16.0; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde al decodificador de texto de openai/gpt-oss-20b, un transformer de mezcla de expertos. Xylolabs no ha reentrenado el modelo: ha tomado la revisión `6cee5e81ee83917806bbde320786a8fb61efebee` del repositorio de OpenAI y la ha compilado con `xylo-npu-compiler` para una tarjeta NPU PCIe. El paquete contiene únicamente el decodificador de texto; no se menciona en la documentación si se han incluido otros componentes del modelo base.

La innovación técnica reside en el pipeline de cuantización y compilación, no en el modelo: los expertos se almacenan a 6 bits, los pesos restantes a 8 bits y las activaciones se mantienen a 16 bits, y el resultado se agrupa en un artefacto único de 17,67 GB. No se han publicado detalles en la model card sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni sobre técnicas de optimización como decodificación especulativa. La licencia de los archivos compilados es propietaria y el autor indica que el modelo original sigue bajo Apache 2.0 con la política de uso de OpenAI.

## Capacidades

- Generación de texto, heredada del decodificador de openai/gpt-oss-20b.
- Razonamiento y soporte de cadenas de pensamiento: el modelo base utiliza etiquetas think en su arquitectura y entrenamiento, aunque la model card de Xylolabs no detalla su comportamiento tras la compilación.
- Uso previsto como modelo de mezcla de expertos, según las etiquetas del repositorio.
- Soporte de tool calling y function calling: no confirmado en la documentación de este paquete.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la documentación de este paquete.
- Capacidades multilingües: no disponible; no se listan idiomas.
- Capacidades especiales adicionales: no disponibles. Solo se entrega el decodificador de texto.

## Casos de uso

- Inferencia de texto en hardware NPU PCIe: el modelo está compilado específicamente para una tarjeta NPU y se carga con xylo-npu-runtime v0.16.0 o posterior, lo que permite ejecutar un MoE de 20.000 millones de parámetros en un acelerador dedicado sin adaptar manualmente los pesos.
- Servicios de generación de texto on-premise: el paquete de 17,67 GB cabe en el almacenamiento local de un servidor con NPU, lo que facilita despliegues aislados en entornos con requisitos de soberanía de datos.
- Prototipado de pipelines de razonamiento con un MoE de escala 20B: al ser un único archivo, reduce la gestión de shards y simplifica la carga de modelos en entornos de experimentación.
- Evaluación de cuantización a 6/8 bits: investigadores que quieran medir la pérdida de calidad de los expertos a 6 bits frente al modelo original en Apache 2.0 pueden usar este paquete como referencia, siempre dentro de los términos de la licencia propietaria.
- Integración en productos de texto con hardware Xylolabs: los equipos que ya operan tarjetas NPU de la compañía pueden incorporar un decodificador de texto de 20B sin escribir kernels propios.
- Despliegue de asistentes conversacionales de un solo turno o con contexto moderado: como decodificador de texto, sirve como motor de respuestas en aplicaciones de chat donde encaje el tamaño del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni comparativas con el modelo original o con otros paquetes cuantizados; tampoco ofrece latencia o throughput en la NPU de destino.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El paquete ocupa 17,67 GB en disco y la cuantización mixta (expertos a 6 bits, pesos a 8 bits, activaciones a 16 bits) sugiere una huella de memoria en el mismo orden de magnitud, pero la model card no la especifica.
- Hardware objetivo: una tarjeta NPU PCIe compatible con xylo-npu-runtime v0.16.0 o superior. No se indican modelos concretos de tarjeta.
- GPU convencionales (A100, H100, RTX 4090): no aplica; los pesos en formato `.n40pack` no se cargan con las pilas estándar de Hugging Face.
- Opciones de despliegue: exclusivamente xylo-npu-runtime (v0.16.0 o posterior) sobre xylo-npu-compiler. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-NPU40 | ~20B (MoE) | no disponible | `.n40pack` compilado para NPU | Propietaria (archivos); Apache 2.0 (modelo base) | Solo decodificador de texto; runtime xylo-npu-runtime |
| openai/gpt-oss-20b | ~20B (MoE) | no disponible en esta ficha | safetensors | Apache 2.0 con politica de uso | Modelo de referencia sin cuantizar; mayor portabilidad |
| Otros paquetes cuantizados de gpt-oss-20b | ~20B (MoE) | no disponible en esta ficha | no disponible | no disponible | No se han identificado alternativas concretas en la informacion disponible |

## Limitaciones y advertencias

- Licencia propietaria: los archivos compilados están bajo Xylolabs Proprietary License 1.0, que restringe el uso comercial y la redistribución con más condiciones que el Apache 2.0 del modelo original. Además, el uso del modelo base sigue sujeto a la política de uso de OpenAI.
- Portabilidad nula: al no publicarse pesos en safetensors o GGUF, el paquete solo funciona en hardware NPU con el runtime de Xylolabs; no es usable en GPU, CPU ni con despliegues estándar.
- Alcance limitado: solo se incluye el decodificador de texto, sin confirmación de componentes adicionales del modelo base.
- Riesgo de alucinación: heredado del modelo base; la cuantización mixta a 6 y 8 bits puede acentuar la pérdida de precisión, pero no hay evaluaciones publicadas que lo cuantifiquen.
- Contexto, idiomas y sesgos: no documentados en la model card. Los idiomas soportados figuran como no disponibles.
- Metadatos de adopción: 0 descargas y 1 like, con lo que no hay evidencia pública de uso en producción ni de incidencias resueltas.
- Fecha de creación reciente (29 de diciembre de 2026): la documentación puede estar incompleta y el soporte comunitario es mínimo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-NPU40
- Modelo base: https://huggingface.co/openai/gpt-oss-20b (revision `6cee5e81ee83917806bbde320786a8fb61efebee`)
- Compilador: https://github.com/XylolabsInc/xylo-npu-compiler
- Runtime: https://github.com/XylolabsInc/xylo-npu-runtime
- Repositorio de conexión BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia y avisos: archivos `LICENSE`, `LICENSE-ORIGINAL`, `USAGE_POLICY` y `NOTICE` del repositorio de Hugging Face.
