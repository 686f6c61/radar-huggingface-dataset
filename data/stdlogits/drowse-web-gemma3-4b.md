# stdlogits/drowse-web-gemma3-4b

## Resumen

drowse-web-gemma3-4b es una distribucion de Gemma 3 4B adaptada por el autor stdlogits para su uso dentro de drowse.ai, una aplicacion de chat que ejecuta el modelo en el navegador mediante WebGPU y que lee y dirige la generacion del modelo en tiempo real con fines de interpretabilidad. El modelo parte de `unsloth/gemma-3-4b-it` y se publica como artefacto de navegador, no como checkpoint compatible con Transformers.

El repositorio contiene los pesos cuantizados en 4 bits (`q4f32_1`, computo en float32), el tokenizador y el paquete de geometria base (estadisticas neutras y variedades conceptuales por defecto para cada contexto). Los instrumentos adicionales (lentes R y S, unidades y caracteristicas Gemma Scope) residen en un repositorio aparte. Su relevancia radica en que demuestra un flujo de despliegue on-device en WebGPU con capacidad de interpretabilidad y control de la generacion, algo poco habitual en modelos de 4B en navegador.

Ocupa 2.6 GB en disco y ofrece dos longitudes de contexto, 2048 y 4096 tokens, ejecutadas con el motor WebGPU melatonin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 3 4B (no disponible el detalle fino de capas en la informacion proporcionada) |
| Parametros totales | No disponible (modelo base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 y 4096 tokens |
| Tipos de cuantizacion | `q4f32_1`: pesos 4 bits, computo float32 |
| Idiomas soportados | No disponible |
| Licencia | `mixed-artifact-licenses` (licencias por componente, ver LICENSES.md) |
| Formato de pesos | Artefacto MLC LLM para motor WebGPU melatonin (no es checkpoint de Transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 4B instruct de Google, partiendo de la version publicada por Unsloth (`unsloth/gemma-3-4b-it`). Los pesos se cuantizan con el esquema `q4f32_1` de MLC LLM: 4 bits para los pesos y computo a precision float32, lo que permite su ejecucion en WebGPU manteniendo una precision razonable en inferencia local.

No se dispone de informacion sobre datos de entrenamiento adicionales, procesos de RLHF, DPO ni ajustes especificos aplicaros por stdlogits; el README solo documenta el proceso de cuantizacion y la generacion del paquete de geometria base mediante el script `webui/scripts/build-hosted-whitener.mjs` dentro de `stdlogits/drowse.ai`. La innovacion tecnica principal es el propio paquete de geometria: variedades conceptuales y estadisticas neutras que permiten a drowse interpretar y dirigir la generacion en el navegador.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas segun el modelo base (idiomas exactos no disponibles).
- Ejecucion local en navegador mediante WebGPU a traves del motor melatonin.
- Interpretabilidad y direccion de la generacion: lectura de estados internos y manipulacion de variedades conceptuales mediante los instrumentos del repositorio asociado.
- Ademas de los datos de la informacion proporcionada (tool calling, agentes, thinking) no se documentan capacidades especificas adicionales; estas dependen del modelo base Gemma 3 4B IT.
- No se documenta soporte de vision, audio ni function calling en esta distribucion.

## Casos de uso

- Chat on-device en el navegador: uso directo dentro de drowse.ai para conversaciones privadas sin enviar datos a un servidor; cabe en memoria de GPU integrada o discreta gracias a la cuantizacion 4 bits.
- Investigacion de interpretabilidad en vivo: lectura de lentes R y S y unidades para estudiar la representacion interna del modelo mientras genera, util en estudios de mecanistica.
- Direccion controlada de la generacion: ajuste de conceptos mediante las variedades por defecto para experimentos sobre sesgos, estilos o temas concretos.
- Prototipado de aplicaciones WebGPU: base para desarrolladores que quieran integrar un LLM en una aplicacion web sin infraestructura de servidor.
- Educacion y demos: mostrar el funcionamiento interno de un LLM en tiempo real a estudiantes, con visualizaciones de estados latentes.
- Analisis de cuantizacion: comparar la calidad de `q4f32_1` frente al modelo base completo en tareas conversacionales cortas (contexto de hasta 4096 tokens).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2.6 GB en disco; en ejecucion WebGPU el peso cuantizado de 4 bits cabe en torno a 2-3 GB de memoria de GPU, dependiendo del contexto (2048 o 4096 tokens).
- GPU recomendadas: cualquier GPU con soporte WebGPU decente (integrada moderna tipo Apple Silicon o Intel Arc, y discretas NVIDIA/AMD). No se especifican requisitos minimos en la model card.
- Cabe en GPU de consumo: si, en la practica cualquier GPU de portatil o sobremesa de los ultimos anos con WebGPU, y presumiblemente en GPUs integradas de gama media.
- Opciones de despliegue: exclusivamente el motor melatonin (WebGPU) a traves de drowse.ai; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| drowse-web-gemma3-4b | 4B (base) | 2048 / 4096 | mixed-artifact-licenses | Solo via drowse.ai / WebGPU |
| unsloth/gemma-3-4b-it (base) | 4B | No disponible | Segun Gemma | Hugging Face, Transformers |
| Otros 4B WebGPU (p. ej. variantes MLC) | ~4B | Variable | Variable | No disponible en la informacion |

No se dispone de datos de rendimiento comparativos. La principal diferencia frente al modelo base es el formato de artefacto (WebGPU en lugar de Transformers) y la licencia combinada por componentes.

## Limitaciones y advertencias

- Artefacto de navegador: no es un checkpoint de Transformers; no puede cargarse con `AutoModelForCausalLM` ni con las herramientas habituales.
- La cuantizacion 4 bits introduce perdidas de calidad respecto al modelo base, no cuantificadas en la documentacion.
- La licencia `mixed-artifact-licenses` aplica por componente y exige revisar `LICENSES.md`; los terminos de Gemma y de las herramientas de interpretabilidad pueden imponer restricciones adicionales.
- El contexto maximo es de 4096 tokens, inferior al de Gemma 3 4B en su version completa.
- Riesgo de alucinacion inherente a modelos de 4B; no se ha publicado evaluacion al respecto.
- Idiomas soportados no documentados; el modelo base soporta varios, pero no se garantiza su comportamiento tras cuantizacion y adaptacion.
- Dependencia del ecosistema drowse.ai y del motor melatonin; cualquier cambio en la aplicacion puede afectar la compatibilidad.
- Revision inmutable y verificacion SHA-256 solo disponibles a traves del catalogo de drowse.ai.

## Enlaces

- Hugging Face: https://huggingface.co/stdlogits/drowse-web-gemma3-4b
- Repositorio de instrumentos: https://huggingface.co/stdlogits/drowse-web-gemma3-4b-instruments
- Modelo base (Unsloth): https://huggingface.co/unsloth/gemma-3-4b-it
- Aplicacion drowse.ai: https://drowse.ai
- Repositorio drowse: https://github.com/stdlogits/drowse
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
- Motor WebGPU melatonin: https://github.com/stdlogits/melatonin
- Licencias: https://huggingface.co/stdlogits/drowse-web-gemma3-4b/blob/main/LICENSES.md
