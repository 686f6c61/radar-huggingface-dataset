# stdlogits/drowse-web-gemma3-270m

## Resumen

drowse-web-gemma3-270m es un ajuste fino conversacional de Gemma 3 270M instruct (en concreto, de la versión publicada por unsloth) desarrollado por stdlogits para drowse.ai, una aplicación que ejecuta el modelo en el propio navegador mediante WebGPU y que lee e interviene sobre sus activaciones durante la generación. El repositorio contiene los pesos en float16, el tokenizador y un paquete de geometría base (estadísticas neutras y variedades de conceptos por defecto para cada contexto); los instrumentos de interpretabilidad (lentes R, lentes S, paquetes de unidades y características Gemma Scope) se distribuyen en un repositorio hermano.

El modelo resuelve un caso de uso muy concreto: inferencia local en navegador con capacidad de inspección y control del proceso de generación, algo poco habitual en modelos de este tamaño. Con 268 millones de parámetros y ventanas de contexto de 2048 y 4096 tokens, está pensado para ejecutarse en hardware de consumo a través de un motor WebGPU propio llamado melatonin, no para competición en benchmarks generales.

Su relevancia actual es de nicho pero clara: demuestra que un transformer pequeño de la familia Gemma 3 puede servir como base para herramientas de interpretabilidad interactivas en el cliente, sin servidor, con verificación de integridad por SHA-256 y revisiones inmutables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 y 4096 tokens (dos configuraciones) |
| Tipos de cuantizacion | no disponible en el repo; pesos publicados en float16 con computo en float32 |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | `other` / `mixed-artifact-licenses` (licencias por componente, ver LICENSES.md) |
| Formato de pesos | safetensors (checkpoint Transformers en float16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 3 270M en su variante de texto (`gemma3_text`), un transformer decoder-only de 268 millones de parámetros. El modelo parte de `unsloth/gemma-3-270m-it` en una revisión concreta y fijada, y stdlogits lo convierte a pesos float16 mediante el script `browser-runtime/convert_f16_artifacts.py` del repositorio `stdlogits/drowse.ai`. El cómputo se realiza en float32.

No se detallan en la información disponible los datos de entrenamiento del ajuste fino (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es el componente diferencial: un paquete de geometría base con estadísticas neutras y variedades de conceptos por defecto para cada contexto, ajustadas sobre el motor melatonin mediante `webui/scripts/build-hosted-whitener.mjs`. Este paquete permite leer y dirigir la generación en tiempo de inferencia, y se complementa con lentes R, lentes S, paquetes de unidades y características Gemma Scope alojados en `stdlogits/drowse-web-gemma3-270m-instruments`.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del ajuste instruct de Gemma 3 270M.
- Ejecución en navegador mediante WebGPU a través del motor melatonin.
- Lectura e intervención de activaciones durante la generación (interpretabilidad en línea).
- Soporte de dos ventanas de contexto: 2048 y 4096 tokens.
- Integración con el catálogo de drowse.ai, con descarga fijada a una revisión inmutable y verificación SHA-256 de cada fichero.
- Compatibilidad con `text-generation-inference` y endpoints compatibles según los tags del Hub.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Interpretabilidad interactiva en el navegador: el modelo se ejecuta en el cliente y expone sus activaciones, de modo que un investigador puede inspeccionar qué unidades se activan durante una respuesta concreta sin enviar datos a un servidor. Es adecuado porque el paquete de geometría base y los instrumentos están diseñados exactamente para ese flujo.
- Edición y dirección de la generación en tiempo real: las lentes R y S permiten leer y dirigir la salida mientras se genera, útil para experimentos de control de conceptos en un entorno reproducible y local.
- Aplicaciones de chat privadas en el navegador: con 268 millones de parámetros y pesos float16, el modelo cabe en memoria de GPU de consumo y evita el envío de conversaciones a infraestructura externa.
- Docencia y demostraciones de mecánica interna de transformers: el tamaño reducido y la disponibilidad de características Gemma Scope lo hacen manejable para explicar cómo se comporta un modelo capa a capa en un portátil.
- Prototipado de pipelines de evaluación de sesgos o conceptos: las variedades de conceptos por defecto permiten medir la presencia de un concepto en la salida y comparar entre contextos de 2048 y 4096 tokens.
- Verificación de integridad en despliegues: el catálogo de drowse.ai fija cada descarga a una revisión inmutable y comprueba el SHA-256 de cada fichero, lo que sirve como referencia para auditorías de cadena de suministro de modelos.
- Integración en flujos de generación de texto con TGI: los tags de endpoints compatibles permiten servirlo con infraestructura estándar cuando no se necesita el modo navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 268 millones de parámetros en float16, los pesos ocupan aproximadamente 0,54 GB; el cómputo en float32 y las cachés KV para 2048 o 4096 tokens añaden una cantidad moderada, por lo que el modelo cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte WebGPU para el modo navegador; en servidor, GPUs de gama media o superior son suficientes dado el tamaño.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs discretas modernas e incluso en iGPUs con WebGPU.
- Opciones de despliegue: motor melatonin (WebGPU, en navegador), Transformers, text-generation-inference y endpoints compatibles. No se documentan recetas para llama.cpp, Ollama ni GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drowse-web-gemma3-270m | 268 M | 2048 / 4096 | Chat en navegador con interpretabilidad | mixed-artifact-licenses | Hugging Face y catálogo drowse.ai |
| unsloth/gemma-3-270m-it (base) | 270 M | no disponible en la información | Instruct generalista | Gemma | Hugging Face |
| Gemma 3 270M (original) | 270 M | no disponible en la información | Instruct generalista | Gemma | Hugging Face |

La comparación se limita a la familia de origen porque no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada. La diferencia principal frente a la base es el empaquetado para WebGPU y el paquete de geometría para interpretabilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al heredar de Gemma 3 270M, es razonable esperar los sesgos del modelo base, pero no hay datos publicados aquí.
- Riesgo de alucinación: no se han publicado evaluaciones; con 268 millones de parámetros y sin benchmarks, la fiabilidad factual es limitada.
- Limitaciones de contexto e idioma: el contexto máximo es de 4096 tokens y los idiomas soportados no están declarados en la model card.
- Restricciones de licencia: la licencia es `other` con `mixed-artifact-licenses` y se aplica por componente; es obligatorio revisar LICENSES.md antes de cualquier uso comercial, ya que los pesos derivan de Gemma 3 y los artefactos de geometría tienen su propia licencia.
- Caveat de producción: el modelo está diseñado para el motor melatonin y el catálogo de drowse.ai; fuera de ese entorno, el paquete de geometría y los instrumentos pueden no ser utilizables.
- Los instrumentos de interpretabilidad (lentes R, lentes S, unidades y Gemma Scope) no están en este repositorio, sino en `stdlogits/drowse-web-gemma3-270m-instruments`; sin ellos, las capacidades de lectura y dirección no están disponibles.
- Repositorio con 64 descargas y 0 likes en el momento de la consulta: ecosistema muy reducido y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/drowse-web-gemma3-270m
- Repositorio de instrumentos: https://huggingface.co/stdlogits/drowse-web-gemma3-270m-instruments
- Modelo base: https://huggingface.co/unsloth/gemma-3-270m-it
- Licencias: https://huggingface.co/stdlogits/drowse-web-gemma3-270m/blob/main/LICENSES.md
- Motor melatonin: https://github.com/stdlogits/melatonin
- Aplicación drowse.ai: https://github.com/stdlogits/drowse.ai
- Proyecto drowse: https://github.com/stdlogits/drowse
- Sitio drowse.ai: https://drowse.ai
