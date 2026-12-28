# stdlogits/drowse-web-gemma3-1b

## Resumen

`drowse-web-gemma3-1b` es un derivado de Gemma 3 1B IT preparado por stdlogits para [drowse.ai](https://drowse.ai), una aplicación que ejecuta el modelo en el navegador mediante WebGPU y permite leer y dirigir (steer) sus activaciones mientras genera texto. El repositorio no contiene un checkpoint de Transformers, sino artefactos pensados para el motor propio `melatonin`: los pesos cuantizados, el tokenizador y el denominado "core geometry pack" (estadísticas neutras y variedades de concepto por defecto para cada contexto).

El modelo parte de `unsloth/gemma-3-1b-it` y se publica con cuantización `q4f32_1` (pesos de 4 bits con cómputo en float32), en dos variantes de contexto: 2048 y 4096 tokens. La propuesta es relevante para desarrolladores interesados en interpretabilidad en el cliente (inferencia 100% local en el navegador, sin servidor) y en técnicas de control de la generación mediante lentes y features, con volúmenes de descarga manejables (repositorio de 1,3 GB).

El proyecto incluye además un repositorio auxiliar de instrumentos (`stdlogits/drowse-web-gemma3-1b-instruments`) con las lentes R y S, los paquetes de unidades y las features de Gemma Scope. La licencia es compuesta (`mixed-artifact-licenses`), aplicada componente a componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3) |
| Parametros totales | 1B (modelo base: unsloth/gemma-3-1b-it) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 y 4096 tokens (dos variantes) |
| Tipos de cuantizacion | `q4f32_1` (pesos 4 bits, computo float32), producida por MLC LLM |
| Idiomas soportados | no disponibles (heredados del modelo base Gemma 3 1B IT) |
| Licencia | mixed-artifact-licenses (licencia por componente, ver LICENSES.md) |
| Formato de pesos | Artefactos MLC LLM para el motor WebGPU `melatonin` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 3 1B en su variante instruction-tuned (`gemma-3-1b-it`, en la revisión publicada por unsloth). Sobre ese modelo original, stdlogits aplica una cuantización `q4f32_1` mediante MLC LLM para que el modelo pueda ejecutarse con WebGPU en el navegador. El repositorio no redistribuye el modelo en formato Transformers, sino artefactos de inferencia (pesos, tokenizador y geometría de control).

El "core geometry pack" contiene estadísticas neutras y las variedades de concepto (manifolds) por defecto para cada contexto soportado; se genera con el script `webui/scripts/build-hosted-whitener.mjs` del repositorio `stdlogits/drowse.ai`, y el manifiesto `hosted-pack-artifacts.json` lista los ficheros y sus digests. Los datos de entrenamiento del modelo base (número exacto de tokens, composición del dataset, uso de RLHF/DPO) no están detallados en la información disponible. El valor diferencial del artefacto no está en un reentrenamiento, sino en habilitar control interpretable de activaciones en cliente.

## Capacidades

- Generación de texto conversacional en instrucciones (heredada de Gemma 3 1B IT).
- Ejecución local en navegador vía WebGPU (sin backend remoto).
- Lectura y steering de activaciones: lentes R y S, paquetes de unidades y features de Gemma Scope (distribuidos en el repositorio de instrumentos).
- Selección de contexto entre 2048 y 4096 tokens (dos compilaciones).
- Pipeline declarado: `text-generation` (conversacional).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: no detalladas para esta ficha (dependen del modelo base).
- Visión, audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional en navegador: integrar el modelo en una webapp que atienda diálogos cortos con contexto de 2048–4096 tokens sin exponer datos a un servidor, aprovechando la ejecución sobre WebGPU.
- Investigación en interpretabilidad de cara al usuario: inspeccionar las lentes R y S mientras el modelo genera para estudiar representaciones de conceptos en tiempo real, con las features de Gemma Scope del repositorio de instrumentos.
- Control fino de la generación (steering): aplicar manipulación de manifiestos de concepto para evitar tema, forzar estilo o estudiar sesgos directamente desde el navegador.
- Demos educativas sobre modelos de lenguaje: mostrar en una interfaz cómo cambia la distribución de tokens al mover un concepto en la geometría interna del modelo.
- Prototipado de filtros de seguridad en cliente: usar las estadísticas neutras y la lectura interna para detectar patrones antes de que el texto salga al usuario, sin dependencia de una API.
- Aplicaciones de privacidad alta (notas, resúmenes, triaje de mensajes): ejecución local con descarga fijada por SHA-256, sin envío de prompts a terceros.
- Experimentación en pipelines de interpretabilidad offline: usar `melatonin` y el script `build-hosted-whitener.mjs` para reproducir la generación de la geometría y comparar manifiestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Cuantización `q4f32_1` de 1B: el repositorio ocupa 1,3 GB (pesos + tokenizador + core geometry pack; las lentes y features están en el repo de instrumentos).
- VRAM orientativa (no publicada por el autor): con pesos de 4 bits y cómputo float32, un presupuesto de aproximadamente 1–2 GB de memoria GPU es el orden esperable para la variante 2048; el doble para la variante 4096.
- Motor obligatorio: `melatonin` (WebGPU) a través de drowse.ai; no es compatible directamente con llama.cpp, Ollama, vLLM o TGI sin recompilación o conversión.
- GPU: cualquier GPU del cliente con soporte WebGPU (navegadores compatibles); el rendimiento concreto depende del navegador y del adaptador gráfico.
- Consumer GPU: sí, está pensado para ello, al ser una ventana en navegador; no se publican cifras de latencia ni throughput.
- Instalación: mediante el catálogo de drowse.ai, que fija cada descarga a una revisión inmutable y verifica los SHA-256 de los ficheros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ejecucion | Licencia | Enfoque |
|---|---|---|---|---|---|
| `stdlogits/drowse-web-gemma3-1b` | ~1B | 2048 / 4096 | WebGPU (melatonin), navegador | mixed-artifact-licenses | Inferencia local + interpretabilidad con lentes |
| `unsloth/gemma-3-1b-it` | ~1B | el del base | Transformers/MLC (no navegador por si solo) | Gemma Terms of Use (según base) | Modelo base de partida |
| Gemma 3 1B IT (Google) | ~1B | no disponible en esta ficha | Servidor u on-device con frameworks propios | Gemma Terms of Use | Modelo generalista oficial |
| Modelos 1B para navegador (p. ej. cuantizados a q4 en otros motores) | ~1B | variable | WebGPU o WASM | variable | Inferencia en cliente sin steering |

Las cifras exactas del modelo base y de alternativas no están en la información disponible; la tabla recoge solo lo confirmado o razonablemente deducible del repositorio.

## Limitaciones y advertencias

- Licencia compuesta: cada componente (pesos, tokenizador, geometría, lentes) tiene su propio régimen dentro de `LICENSES.md`; el uso comercial exige revisar ese fichero.
- Es un artefacto de navegador, no un checkpoint de Transformers: no funciona directamente en vLLM, TGI, Ollama o llama.cpp sin conversión.
- Solo se ofrecen dos longitudes de contexto (2048 y 4096); tareas con ventanas mayores no son compatibles.
- Al ser una cuantización de 4 bits sobre un modelo de 1B, es esperable degradación frente al modelo original en tareas complejas; no se publican mediciones de la pérdida.
- Riesgo de alucinación heredado de Gemma 3 1B IT; el steering puede amplificarlo si se aplica sin calibración.
- El propósito declarado es interpretabilidad; el nivel de madurez (4 descargas, 0 likes, creado en septiembre de 2026) indica un artefacto experimental.
- Sesgos y comportamientos concretos del modelo base no están documentados en este repositorio.
- La ejecución en cliente depende de WebGPU; en dispositivos sin ese soporte no funcionará.

## Enlaces

- Repositorio principal: https://huggingface.co/stdlogits/drowse-web-gemma3-1b
- Instrumentos (lentes R/S, unidades, Gemma Scope): https://huggingface.co/stdlogits/drowse-web-gemma3-1b-instruments
- Modelo base: https://huggingface.co/unsloth/gemma-3-1b-it/tree/5b11413a10db4e486ef16a20101fd028f8f2499c
- Licencias: https://huggingface.co/stdlogits/drowse-web-gemma3-1b/blob/main/LICENSES.md
- Motor melatonin: https://github.com/stdlogits/melatonin
- Aplicación drowse.ai: https://drowse.ai
- Código de drowse.ai (incluye `webui/scripts/build-hosted-whitener.mjs`): https://github.com/stdlogits/drowse.ai
