# stdlogits/drowse-web-gemma3-1b-pt

## Resumen

drowse-web-gemma3-1b-pt es un artefacto derivado de google/gemma-3-1b-pt preparado por stdlogits para su uso en drowse.ai, una aplicacion web que ejecuta el modelo en el navegador del usuario mediante WebGPU y permite leer y dirigir el estado interno del modelo durante la generacion. No es un checkpoint de Transformers, sino un paquete de pesos cuantizados, tokenizador y un "core geometry pack" con estadisticas neutras y variedades (manifolds) de conceptos por contexto, orientado a interpretabilidad en el cliente.

El modelo base, Gemma 3 1B PT, es un transformer decoder-only de 1.000 millones de parametros en version preentrenada (PT, sin ajuste por instrucciones), por lo que su modo de uso es completado de texto sin formato conversacional. La relevancia de este repositorio radica en su enfoque de despliegue: inferencia local en el navegador con pesos de 4 bits, contexto de 2048 tokens y un motor WebGPU propio (melatonin), lo que lo convierte en una pieza poco habitual dentro del ecosistema de modelos abiertos orientada a interpretabilidad interactiva y no a produccion en servidor.

El repositorio ocupa 0,8 GB, tiene 8 descargas y 0 likes en el momento de la consulta, y se distribuye bajo una licencia mixta por componentes (mixed-artifact-licenses).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-3-1b-pt) |
| Parametros totales | 1.000 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | q4f32_1: pesos de 4 bits con computo en float32 (cuantizacion de MLC LLM) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Mixta por componentes (mixed-artifact-licenses); enlace a LICENSES.md en el repositorio |
| Formato de pesos | Artefactos para el motor WebGPU melatonin (libreria mlc-llm); no es un checkpoint de Transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a google/gemma-3-1b-pt, un transformer decoder-only de 1.000 millones de parametros en variante preentrenada. Este repositorio no reentrena el modelo: redistribuye los pesos cuantizados a 4 bits generados por MLC LLM (denominados q4f32_1, con computo en float32) junto con el tokenizador y un core geometry pack. Ese paquete de geometria contiene estadisticas neutras y las variedades de conceptos por defecto para cada contexto, ajustadas en el motor melatonin mediante el script webui/scripts/build-hosted-whitener.mjs del repositorio stdlogits/drowse.ai, y listadas con sus digests en hosted-pack-artifacts.json.

El detalle de datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no esta disponible en la informacion proporcionada y corresponde al modelo base. La innovacion tecnica destacable de este artefacto no esta en el entrenamiento sino en el runtime: ejecucion en el navegador via WebGPU con el motor melatonin, verificacion de integridad por SHA-256 de cada fichero y capacidad de leer y dirigir el modelo durante la generacion. Los instrumentos adicionales (R lens, S lens y units packs) se publican por separado en stdlogits/drowse-web-gemma3-1b-pt-instruments.

## Capacidades

- Generacion de texto en modo completado crudo (base model), sin formato de chat ni ajuste por instrucciones.
- Lectura y direccion del estado interno durante la generacion, orientada a interpretabilidad (lentes R y S y units packs en el repositorio de instrumentos).
- Ejecucion local en el navegador mediante WebGPU, sin servidor de inferencia.
- Contexto de 2048 tokens para completados y tareas de continuacion de texto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible; el modelo base preentrenado no esta ajustado para ello.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Interpretabilidad interactiva en el navegador: un investigador puede cargar el modelo en drowse.ai y observar como evolucionan las activaciones internas mientras genera, usando las lentes y variedades de conceptos incluidas en el core geometry pack. Es adecuado porque el artefacto esta disenado precisamente para ese flujo y verifica la integridad de cada fichero por SHA-256.
- Demostraciones educativas de mecanica de transformers: al ejecutarse en WebGPU sin infraestructura de servidor, permite mostrar generacion de texto y direccion de estados internos en una charla o taller con solo un navegador moderno.
- Experimentos de steering de conceptos: las variedades de conceptos por contexto y los instrumentos separados permiten probar intervenciones sobre la representacion interna y medir su efecto en la salida, algo poco accesible con checkpoints convencionales.
- Prototipado de completado de texto sin conexion: con 0,8 GB de artefactos y contexto de 2048 tokens, sirve para continuaciones cortas en entornos donde no se quiere depender de una API externa.
- Evaluacion de cuantizacion 4 bits en cliente: el formato q4f32_1 permite comparar la calidad de los completados frente al modelo base en float16 o bfloat16 en un entorno de navegador.
- Integracion en aplicaciones web de terceros: el catalogo de drowse.ai fija cada descarga a una revision inmutable del repositorio, lo que facilita reproducibilidad en demos y articulos tecnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,8 GB, coherente con pesos de 4 bits de un modelo de 1.000 millones de parametros mas tokenizador y core geometry pack.
- GPU recomendadas: no disponibles; el requisito funcional es un navegador con soporte de WebGPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada; al ejecutarse en WebGPU, depende de la implementacion del navegador y del adaptador grafico del equipo.
- Opciones de despliegue: motor melatonin (WebGPU) a traves de drowse.ai; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el autor senala explicitamente que estos artefactos no son un checkpoint de Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drowse-web-gemma3-1b-pt | 1.000 millones | 2048 tokens | Artefactos WebGPU para melatonin (q4f32_1) | Mixta por componentes | Hugging Face y drowse.ai |
| google/gemma-3-1b-pt | 1.000 millones | No disponible en la informacion proporcionada | Checkpoint de Transformers | Terminos de Gemma | Hugging Face |
| stdlogits/drowse-web-gemma3-1b-pt-instruments | No aplica (instrumentos) | No aplica | Paquetes de lentes R, S y units | No disponible en la informacion proporcionada | Hugging Face |

La diferencia principal frente al modelo base es el empaquetado y el runtime: el artefacto de stdlogits esta cuantizado a 4 bits y pensado para WebGPU, mientras que google/gemma-3-1b-pt se distribuye como checkpoint estandar. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Es un modelo base preentrenado (PT): no sigue instrucciones ni mantiene formato conversacional, por lo que no es adecuado como asistente sin ajuste adicional.
- El contexto esta limitado a 2048 tokens, inferior al de muchas alternativas actuales.
- Los artefactos no son un checkpoint de Transformers y solo estan pensados para el motor melatonin; no se indica soporte en vLLM, llama.cpp, Ollama ni TGI.
- La licencia es mixta por componentes y remite a LICENSES.md; antes de cualquier uso comercial es necesario revisar las condiciones de cada componente, incluidos los terminos heredados del modelo base Gemma.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion en la documentacion disponible.
- El numero de descargas (8) y likes (0) indica un artefacto muy poco adoptado, sin validacion externa conocida.
- La cuantizacion a 4 bits puede degradar la calidad de los completados respecto al modelo base en precision completa; no se publican mediciones al respecto.
- El uso en produccion en servidor no es el objetivo declarado del repositorio; esta orientado a ejecucion en navegador e interpretabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stdlogits/drowse-web-gemma3-1b-pt
- Repositorio de instrumentos: https://huggingface.co/stdlogits/drowse-web-gemma3-1b-pt-instruments
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Revision concreta del modelo base citada en la model card: https://huggingface.co/google/gemma-3-1b-pt/tree/fcf18a2a879aab110ca39f8bffbccd5d49d8eb29
- Aplicacion drowse.ai: https://drowse.ai
- Motor WebGPU melatonin: https://github.com/stdlogits/melatonin
- Repositorio drowse: https://github.com/stdlogits/drowse
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-gemma3-1b-pt/blob/main/LICENSES.md
