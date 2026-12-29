# saddam213/FLUX.2-klein-4B-NPU2

## Resumen

FLUX.2-klein-4B-NPU2 es una conversion del modelo de generacion de imagenes FLUX.2 Klein 4B de Black Forest Labs, repackado por el usuario saddam213 para ejecutarse en las NPU AMD XDNA2 integradas en los procesadores Ryzen AI 300 y posteriores, mediante el paquete .NET TensorStack.FastFlowLM. No es un modelo nuevo ni reentrenado: se trata de los mismos pesos, reorganizados en los formatos de bloque que leen los kernels de la NPU, junto con los pesos del codificador de texto y del decodificador que corren a su lado.

El modelo resuelve la generacion de imagen a partir de texto (text to image) en equipos con NPU AMD, un escenario donde hasta ahora el soporte de modelos de difusion era escaso. Su relevancia radica en que permite ejecutar un modelo de difusion de 4B parametros sin depender de una GPU dedicada, aprovechando la aceleracion NPU de los portatiles Ryzen AI.

El repositorio ocupa 9,1 GB (8,5 GB en 9 archivos: configuracion, pesos y tokenizador) y se distribuye bajo licencia Apache 2.0 heredada del modelo original. La model card impone una restriccion territorial: el modelo no debe descargarse, accederse ni usarse desde California (EE. UU.) ni desde el Reino Unido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de imagen (derivado de FLUX.2-klein-4B), pesos repackados para kernels NPU AMD XDNA2 |
| Parametros totales | 4B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formatos de bloque propietarios del runtime TensorStack) |
| Idiomas soportados | no disponibles (prompts de texto; idiomas no especificados) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formatos de bloque especificos de TensorStack.FastFlowLM (no safetensors/GGUF estandar) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base; solo indica que se trata de una conversion del modelo de difusion FLUX.2 Klein 4B de Black Forest Labs, con los pesos reorganizados en formatos de bloque que leen los kernels de la NPU AMD XDNA2. El paquete incluye tambien los pesos del codificador de texto y del decodificador que se ejecutan junto al modelo principal.

El entrenamiento corresponde integramente al modelo original de Black Forest Labs: no hay reentrenamiento, ajuste fino ni datos de entrenamiento adicionales en esta conversion. La model card no proporciona informacion sobre tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO). Tampoco se documenta ninguna innovacion tecnica adicional mas alla del propio proceso de conversion de pesos.

## Capacidades

- Generacion de imagenes a partir de texto (text to image), unica capacidad declarada en la model card.
- Ejecucion en NPU AMD XDNA2 (Ryzen AI 300 series y posteriores) mediante el runtime TensorStack.FastFlowLM en .NET.
- Incluye codificador de texto y decodificador integrados en el repositorio.
- Repositorio autocontenido: se descarga a una carpeta y se configura como `FastFlowLMOptions.ModelPath`.
- No se documentan capacidades de edicion de imagen, control por imagen de referencia, tool calling ni agentes.

## Casos de uso

- Generacion de ilustraciones en portatiles con Ryzen AI: el modelo aprovecha la NPU integrada para producir imagenes a partir de prompts sin necesidad de GPU dedicada, adecuado para flujos de trabajo locales en equipos ligeros.
- Prototipado de assets graficos en aplicaciones .NET: al integrarse via el paquete TensorStack.FastFlowLM, permite generar imagenes desde codigo C#/F# dentro de herramientas internas o editores.
- Generacion de imagenes offline con privacidad por diseno: al ejecutarse localmente sobre la NPU, los prompts no salen del equipo, lo que encaja en entornos con requisitos de confidencialidad.
- Creacion de contenido para maquetas y presentaciones: util como generador rapido de visuales de baja a media resolucion en tareas de diseno preliminar.
- Experimentacion e investigacion sobre inferencia de difusion en NPU: sirve como banco de pruebas para medir latencia, consumo y viabilidad de pipelines de difusion en hardware no GPU.
- Demos educativas de IA generativa: la instalacion sencilla (carpeta de modelos + `FastFlowLMOptions.ModelPath`) facilita talleres y demostraciones de generacion de imagen en hardware AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU AMD XDNA2 obligatoria: Ryzen AI 300 series y posteriores. El modelo no funciona en otras arquitecturas ni en otros runtimes.
- No es compatible con GPU NVIDIA, GPU AMD dedicadas ni ejecucion en CPU (la model card indica explicitamente que no corre en otros runtimes).
- Tamano en disco: 9,1 GB totales del repositorio (8,5 GB en 9 archivos), necesarios completos en la carpeta de modelos.
- Opciones de despliegue: exclusivamente TensorStack.FastFlowLM (.NET) sobre la NPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- VRAM: no aplica (ejecucion en NPU con memoria compartida del sistema); no disponible el consumo de memoria concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Soporte de ejecucion |
|---|---|---|---|---|
| FLUX.2-klein-4B-NPU2 (esta conversion) | 4B | no disponible | Apache 2.0 | Solo NPU AMD XDNA2 via TensorStack.FastFlowLM |
| black-forest-labs/FLUX.2-klein-4B | 4B | no disponible | Apache 2.0 | Runtimes estandar (GPU) |
| Otras conversiones a hardware especializado | no disponible | no disponible | segun modelo base | dependientes del runtime objetivo |

La comparativa con otras conversiones o modelos de misma categoria queda limitada a la informacion disponible; no se proporcionan datos de rendimiento ni de modelos alternativos equivalentes para NPU.

## Limitaciones y advertencias

- Restriccion territorial explicita: el modelo no debe descargarse, accederse ni usarse desde California (EE. UU.) ni desde el Reino Unido, segun la model card, por la AB 853 y la SB 1000 de California.
- Dependencia de hardware y runtime muy especifica: solo NPU AMD XDNA2 (Ryzen AI 300 y posteriores) con TensorStack.FastFlowLM. No es portable a otros entornos.
- No es un modelo nuevo: los pesos son una conversion del original; cualquier limitacion del modelo base (sesgos, calidad de generacion, alucinacion visual) se hereda.
- Sin informacion sobre benchmarks, cuantizacion, idiomas ni latencia; no se pueden estimar metricas de calidad ni de rendimiento con los datos disponibles.
- Licencia Apache 2.0 heredada; en caso de uso comercial deben revisarse tambien las condiciones del modelo base y de la legislacion aplicable en la jurisdiccion del usuario.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de produccion ni validacion independiente.
- Riesgo de sesgo y alucinacion inherente a los modelos de difusion no documentado en la model card; el codificador de texto puede reflejar sesgos del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saddam213/FLUX.2-klein-4B-NPU2
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
