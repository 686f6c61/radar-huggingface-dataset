# stdlogits/drowse-web-qwen3-4b

## Resumen

`stdlogits/drowse-web-qwen3-4b` es un artefacto de inferencia en navegador derivado de Qwen/Qwen3-4B, publicado por stdlogits para el proyecto drowse.ai. No es un checkpoint de Transformers al uso: contiene los pesos cuantizados, el tokenizador y un "core geometry pack" (estadísticas neutras y variedades conceptuales por defecto para cada contexto) que la aplicación usa para leer y dirigir el modelo durante la generación. El objetivo es ejecutar un modelo conversacional de 4B parámetros íntegramente en el dispositivo del usuario mediante WebGPU, sin servidor, con capacidad de interpretabilidad y control en tiempo real.

El modelo se distribuye en cuantización `q4f32_1` (pesos de 4 bits con cómputo en float32), con dos longitudes de contexto soportadas: 2048 y 4096 tokens. El motor de ejecución es melatonin, el motor WebGPU de drowse, y el repositorio ocupa 4,1 GB. La relevancia actual está en la combinación de privacidad (todo el cómputo ocurre en el cliente), interpretabilidad (lentes R y S, paquetes de unidades) y despliegue ligero sin infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 4B (modelo base Qwen/Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 y 4096 tokens (dos variantes de contexto) |
| Tipos de cuantizacion | `q4f32_1`: pesos de 4 bits, computo en float32 |
| Idiomas soportados | no disponible |
| Licencia | other / mixed-artifact-licenses (licencias por componente; ver LICENSES.md) |
| Formato de pesos | MLC LLM (no es un checkpoint de Transformers); libreria mlc-llm |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3-4B, un transformer de 4B parámetros. Este repositorio no contiene un entrenamiento propio: es una cuantización de 4 bits realizada con MLC LLM sobre el modelo base, empaquetada junto con el tokenizador y el core geometry pack. El pack de geometría incluye estadísticas neutras y variedades conceptuales ("concept manifolds") ajustadas por el script `webui/scripts/build-hosted-whitener.mjs` del repositorio `stdlogits/drowse.ai`, y se usa para leer y dirigir el modelo durante la generación.

No hay información en la model card sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO) específicas de este artefacto; esos detalles corresponden al modelo base Qwen3-4B. La innovación destacable es el propio pipeline de artefactos: pesos cuantizados verificables por SHA-256, revisiones inmutables fijadas en el catálogo de drowse.ai, y un conjunto de "instrumentos" (lentes R y S, paquetes de unidades) publicados aparte en `stdlogits/drowse-web-qwen3-4b-instruments` para interpretabilidad y control en tiempo de generación.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Ejecución en navegador mediante WebGPU con el motor melatonin, sin servidor.
- Interpretabilidad en tiempo de generación: lectura y dirección del modelo mediante lentes R y S y paquetes de unidades (en el repositorio de instrumentos).
- Control de la generación mediante variedades conceptuales ("concept manifolds") por contexto.
- Dos ventanas de contexto seleccionables: 2048 y 4096 tokens.
- Verificación de integridad de artefactos por SHA-256 y fijado a revisiones inmutables.
- Capacidades de tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional privado en navegador: el modelo se ejecuta en el dispositivo del usuario vía WebGPU, de modo que las conversaciones no salen del cliente; adecuado para aplicaciones donde la privacidad del texto es un requisito.
- Interpretabilidad interactiva de modelos: investigadores pueden inspeccionar y dirigir la generación con las lentes R y S y los paquetes de unidades, usando el core geometry pack para analizar representaciones internas sin infraestructura de servidor.
- Demos educativas de IA en el navegador: al no requerir GPU en la nube ni instalación de Python, sirve para mostrar generación de texto y control de conceptos en charlas y talleres.
- Prototipado de aplicaciones web sin backend: el catálogo de drowse.ai fija revisiones inmutables y verifica digests, lo que simplifica la distribución reproducible de un modelo de 4B dentro de una app web.
- Evaluación de cuantización 4-bit en cliente: permite medir calidad y latencia de `q4f32_1` en GPUs de consumidor integradas en el navegador frente a despliegues en servidor.
- Control de estilo y contenido en generación: las variedades conceptuales permiten dirigir la salida hacia ciertos conceptos durante la decodificación, útil en experimentos de steerability y moderación.
- Integración en flujos de análisis de texto local: para procesar documentos o conversaciones en el cliente con contexto de hasta 4096 tokens sin enviar datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 4,1 GB con pesos de 4 bits; el consumo real en WebGPU depende del navegador y del backend, pero el tamaño de artefacto sugiere un requisito del orden de 4-6 GB de memoria de GPU para cargar pesos y buffers de cómputo en float32.
- GPU recomendadas: no disponibles en la información proporcionada; el requisito es un navegador con soporte WebGPU (Chrome/Edge en escritorio, según el soporte del motor melatonin).
- GPU de consumidor: el tamaño de 4,1 GB es compatible con GPUs de consumidor con 8 GB o más de VRAM; no hay datos específicos de modelos concretos (RTX 4090, etc.) en la información proporcionada.
- Opciones de despliegue: motor melatonin (WebGPU) a través de drowse.ai; no es un checkpoint de Transformers, por lo que vLLM, llama.cpp, Ollama o TGI no son vías de despliegue documentadas para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| stdlogits/drowse-web-qwen3-4b | 4B | 2048 / 4096 | q4f32_1 (4 bits, cómputo f32) | other (mixed-artifact-licenses) | WebGPU en navegador (melatonin) |
| Qwen/Qwen3-4B | 4B | no disponible en esta ficha | BF16/FP16 (checkpoint original) | licencia de Qwen3 (no verificada aquí) | Transformers, vLLM, llama.cpp, etc. |
| Otros artefactos WebGPU de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base Qwen/Qwen3-4B: este repositorio añade cuantización 4-bit, empaquetado para WebGPU y el core geometry pack para interpretabilidad, a costa de quedar restringido al ecosistema drowse/melatonin. No se dispone de datos de benchmarks ni de otros artefactos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un checkpoint de Transformers: debe instalarse a través de drowse.ai; no se documenta su uso con vLLM, llama.cpp, Ollama o TGI.
- Licencia mixta por componente (`mixed-artifact-licenses`): es obligatorio revisar LICENSES.md antes de cualquier uso comercial o redistribución, ya que los términos pueden variar entre pesos, tokenizador y pack de geometría.
- Contexto limitado a 2048 o 4096 tokens, insuficiente para tareas de contexto largo.
- Idiomas soportados no documentados en esta ficha; la cobertura multilingüe depende del modelo base Qwen3-4B y no está verificada aquí.
- Riesgo de alucinación inherente a un modelo de 4B cuantizado a 4 bits; la cuantización puede degradar la calidad respecto al checkpoint original.
- Dependencia de WebGPU y del navegador: la disponibilidad y el rendimiento varían según el soporte WebGPU del cliente.
- Sesgos conocidos: no disponibles en la información proporcionada; hereda los del modelo base.
- El repositorio tiene muy poca tracción (4 descargas, 0 likes en el momento de la consulta), por lo que el soporte de la comunidad es limitado.
- Los instrumentos de interpretabilidad (lentes R y S, unidades) están en un repositorio separado y son necesarios para las funciones de lectura y dirección.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stdlogits/drowse-web-qwen3-4b
- Repositorio de instrumentos: https://huggingface.co/stdlogits/drowse-web-qwen3-4b-instruments
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- Aplicación: https://drowse.ai
- Repositorio drowse: https://github.com/stdlogits/drowse
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
- Motor melatonin: https://github.com/stdlogits/melatonin
- Licencias: https://huggingface.co/stdlogits/drowse-web-qwen3-4b/blob/main/LICENSES.md
