# Xylolabs/Inkling-2-Mini-NPU40

## Resumen

Inkling-2-Mini-NPU40 es una distribucion empaquetada y cuantizada del decodificador de texto de thinkingmachines/Inkling-2-Mini, un modelo MoE de la familia Inkling-2 de Thinking Machines. El artefacto ha sido compilado por Xylolabs Inc. con su compilador xylo-npu-compiler especificamente para tarjetas aceleradoras NPU sobre PCIe, y se distribuye en un unico fichero `inkling-2-mini-npu40.n40pack` de 17,15 GB.

El paquete no contiene pesos en formato estandar de PyTorch o GGUF, sino un formato propietario `n40pack` que solo puede cargarse con xylo-npu-runtime v0.16.0 o superior. La cuantizacion combina expertos en 4 y 6 bits, atencion en 8 bits y activaciones en 16 bits, lo que reduce de forma sustancial el espacio necesario frente a los pesos originales y permite ejecutar el modelo en hardware NPU dedicado en lugar de GPU.

Es relevante ahora porque muestra una via alternativa de despliegue de modelos MoE grandes: en vez de optimizar para CUDA, el autor compila los pesos para un backend NPU con runtime propio. Para desarrolladores e investigadores, la ficha sirve para evaluar si merece la pena adoptar este stack propietario frente a cuantizaciones estandar (GGUF, AWQ, GPTQ) del mismo modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (decodificador de texto del modelo base; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos en 4 y 6 bits, atencion en 8 bits, activaciones en 16 bits (formato n40pack) |
| Idiomas soportados | no disponible |
| Licencia | Xylolabs Proprietary License 1.0 para los ficheros compilados; el modelo original sin modificar esta bajo Apache 2.0 |
| Formato de pesos | n40pack (formato propietario de Xylolabs, 17,15 GB en un unico fichero) |

Datos adicionales del repositorio: 17,1 GB de tamano total, pipeline `text-generation`, revision base `5703cc202c340ac1bfcaa761345d5fd4cfc1d21c`, descargas registradas 0 y 1 like en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini`, identificado en las etiquetas como un modelo de tipo MoE (mixture of experts) para generacion de texto. El paquete de Xylolabs contiene unicamente el decodificador de texto de ese modelo base: no incluye, segun la model card, otros componentes que el modelo original pudiera tener. No hay informacion en la documentacion disponible sobre numero de capas, dimensiones ocultas, numero de expertos, funcion de enrutado, datos de entrenamiento, numero de tokens, composicion del dataset ni sobre si se aplico RLHF o DPO.

La innovacion tecnica destacable es el pipeline de compilacion para NPU: los pesos del modelo original se cuantizan de forma heterogenea (expertos en 4/6 bits, atencion en 8 bits, activaciones en 16 bits) y se compilan a un formato ejecutable `n40pack` mediante `xylo-npu-compiler`. El runtime `xylo-npu-runtime` (v0.16.0 o superior) se encarga de cargar y ejecutar el paquete en una tarjeta NPU conectada por PCIe. No se documentan en la informacion disponible tecnicas como decodificacion especulativa, atencion lineal o metodos de entrenamiento adicionales.

## Capacidades

- Generacion de texto autoregresiva, unica tarea declarada en el pipeline del repositorio.
- Ejecucion como modelo MoE cuantizado en hardware NPU dedicado via xylo-npu-runtime.
- Capacidades de razonamiento, codigo, matematicas, vision o audio: no documentadas en la informacion disponible.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas (idiomas no disponibles en los metadatos).
- Capacidades especiales (modo thinking, vision, audio): no documentadas. Cualquier comportamiento heredado del modelo base no se detalla en esta ficha.

## Casos de uso

- Despliegue en servidores con tarjeta NPU PCIe: cuando la infraestructura disponible no es GPU CUDA, este paquete permite ejecutar el decodificador de Inkling-2-Mini sin recompilar, cargandolo con xylo-npu-runtime v0.16.0 o superior.
- Evaluacion comparativa de backends: permite medir el rendimiento de una cuantizacion heterogenea (4/6 bits en expertos) frente a cuantizaciones GGUF o AWQ del mismo modelo base, siempre que se disponga de hardware NPU compatible.
- Generacion de texto en aplicaciones internas: al ocupar 17,15 GB en un unico fichero, el despliegue se reduce a montar el artefacto y arrancar el runtime, lo que simplifica entornos aislados o sin acceso a repositorios de modelos.
- Prototipado de pipelines NPU: el formato n40pack y los repositorios xylo-npu-compiler y xylo-npu-runtime sirven como referencia para equipos que quieran construir su propio flujo de cuantizacion y compilacion para NPU.
- Integracion en entornos con requisitos de licencia controlada: al estar el artefacto bajo Xylolabs Proprietary License 1.0, encaja en organizaciones que necesitan un canal de distribucion con licencia y soporte de un proveedor especifico.
- Pruebas de regresion de rendimiento: al fijar una revision concreta del modelo base (`5703cc20...`), el paquete permite reproducir resultados sobre el mismo punto de control en posteriores comparativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye cifras de MMLU, HumanEval, GSM8K ni de latencia o throughput, y tampoco se ofrecen comparativas con otras cuantizaciones del modelo base.

## Requisitos de hardware

- El artefacto esta compilado para tarjetas NPU sobre PCIe; no es ejecutable en GPU CUDA ni en CPUs mediante llama.cpp u otras herramientas equivalentes, al ser un formato n40pack propietario.
- Tamano en disco y en memoria del paquete: 17,15 GB. La VRAM o memoria de dispositivo necesaria exacta no esta documentada.
- Runtime requerido: xylo-npu-runtime v0.16.0 o superior.
- Compilador: xylo-npu-compiler, necesario si se quiere regenerar el paquete a partir de los pesos del modelo base.
- GPU recomendadas (A100, H100, RTX 4090): no aplicable, el formato no esta pensado para GPU; no disponible.
- Compatibilidad con GPU de consumo: no disponible; el autor solo menciona NPU PCIe.
- Opciones de despliegue estandar (vLLM, llama.cpp, Ollama, TGI): no disponibles para este paquete; unicamente xylo-npu-runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-NPU40 (este) | no disponible (MoE del base) | no disponible | n40pack cuantizado (4/6/8/16 bits) | Xylolabs Propietaria 1.0 (artefacto); Apache 2.0 (base) | Hugging Face (Xylolabs) |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | pesos originales (no detallado) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | segun autoria | no disponible |

La informacion disponible no permite comparar cifras de rendimiento, tamano efectivo de parametros ni ventana de contexto con otras alternativas; los unicos datos contrastables son el formato de distribucion (n40pack propietario frente a pesos originales del base) y la licencia.

## Limitaciones y advertencias

- Formato propietario: los ficheros n40pack solo los carga xylo-npu-runtime v0.16.0 o superior; no son interoperables con vLLM, llama.cpp, Ollama ni TGI.
- Dependencia de hardware: requiere una tarjeta NPU PCIe; sin ese hardware el artefacto no es utilizable.
- Licencia del artefacto: los ficheros compilados estan bajo la Xylolabs Proprietary License 1.0, con restricciones de uso comercial que deben revisarse en el fichero LICENSE antes de desplegar en produccion.
- Licencia del modelo base: Apache 2.0, pero la model card del modelo original enlaza una Model Acceptable Use Policy de Thinking Machines que el usuario final debe respetar.
- Solo contiene el decodificador de texto: si el modelo base original ofrecia otras capacidades (vision, modulos adicionales), este paquete no las incluye.
- Idiomas y contexto no documentados: no hay informacion publicada sobre cobertura linguistica ni longitud maxima de contexto, por lo que no es posible garantizar el comportamiento en contextos largos o idiomas distintos del dominante en el entrenamiento.
- Sin benchmarks: no existen cifras publicadas que permitan estimar la degradacion introducida por la cuantizacion de 4/6 bits en expertos frente al modelo original.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben evaluarse empíricamente antes de usarlo en produccion.
- Repositorio con traccion minima: 0 descargas y 1 like en la fecha de consulta; conviene validar el package frente a la revision base indicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Inkling-2-Mini-NPU40
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revision usada del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/5703cc202c340ac1bfcaa761345d5fd4cfc1d21c
- Compilador NPU de Xylolabs: https://github.com/XylolabsInc/xylo-npu-compiler
- Runtime NPU de Xylolabs: https://github.com/XylolabsInc/xylo-npu-runtime
- Repositorio de utilidades de cuantizacion (enlazado desde los assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Politica de uso aceptable del modelo base: https://thinkingmachines.ai/model-acceptable-use-policy/
