# stdlogits/drowse-web-qwen3-1.7b

## Resumen

`stdlogits/drowse-web-qwen3-1.7b` es un artefacto de navegador derivado de Qwen3-1.7B, cuantizado a 4 bits por MLC LLM y empaquetado para ejecutarse en el dispositivo mediante WebGPU con el motor propio de drowse, llamado melatonin. No es un checkpoint de Transformers al uso: el repositorio contiene los pesos, el tokenizador y un "core geometry pack" con estadisticas neutras y variedades de conceptos por defecto para cada contexto, pensado para lectura e intervencion del modelo durante la generacion.

El proyecto pertenece a la linea de interpretabilidad de drowse (escrito por a9lim, con edicion web en drowse.ai), una herramienta que permite inspeccionar y dirigir el modelo mientras genera. El modelo base es Qwen3-1.7B, un transformer denso de 1.700 millones de parametros con modo de razonamiento mediante etiquetas think. La relevancia de este repositorio es acotada: sirve como componente de una aplicacion concreta, no como sustituto general de Qwen3-1.7B.

La instalacion no se realiza con `transformers` ni `pip`: los artefactos se instalan a traves del catalogo de drowse.ai, que fija cada descarga a una revision inmutable y verifica el SHA-256 de cada fichero. El repositorio ocupa 2,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), derivado de Qwen/Qwen3-1.7B |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 y 4096 tokens (dos variantes de contexto) |
| Tipos de cuantizacion | `q4f32_1`: pesos de 4 bits, computo en float32 |
| Idiomas soportados | no disponible |
| Licencia | `other` / `mixed-artifact-licenses` (por componente, ver LICENSES.md) |
| Formato de pesos | Artefactos MLC LLM para el motor melatonin (WebGPU); no es un checkpoint de Transformers |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Qwen3-1.7B realizada con MLC LLM en el formato `q4f32_1`, es decir, pesos de 4 bits con computo en float32, que melatonin lee tal cual se publica. Sobre esa base, el repositorio anade un "core geometry pack" con estadisticas neutras y variedades de conceptos por defecto para cada contexto (2048 y 4096 tokens), ajustadas en melatonin mediante el script `webui/scripts/build-hosted-whitener.mjs` del repositorio `stdlogits/drowse.ai`. El fichero `hosted-pack-artifacts.json` lista esos ficheros con sus digests.

No se proporcionan datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion disponible. La innovacion tecnica del artefacto no esta en el entrenamiento, sino en el empaquetado para inferencia en navegador con WebGPU y en la exposicion de instrumentos de interpretabilidad (lentes R y S y paquetes de unidades, alojados en el repositorio hermano `stdlogits/drowse-web-qwen3-1.7b-instruments`) que permiten leer y dirigir el modelo durante la generacion.

## Capacidades

- Generacion de texto conversacional en modo chat, heredada de Qwen3-1.7B.
- Razonamiento en modo think mediante etiquetas think, propio de la familia Qwen3.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Lectura e intervencion en tiempo de generacion: el core geometry pack y los instrumentos asociados permiten inspeccionar y dirigir la generacion.
- Ejecucion en el dispositivo del usuario mediante WebGPU, sin servidor de inferencia.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Chat en navegador sin backend: el modelo se ejecuta integramente en el cliente via WebGPU con melatonin, de modo que la conversacion no sale del dispositivo del usuario; adecuado para aplicaciones de privacidad estricta con contexto de hasta 2048 o 4096 tokens.
- Experimentacion en interpretabilidad: el core geometry pack y los instrumentos del repositorio hermano permiten leer y dirigir el modelo durante la generacion, util para investigacion sobre representaciones internas y control de comportamiento.
- Demos educativas de IA en el navegador: al no requerir GPU de servidor ni instalacion de Python, sirve para mostrar generacion de texto y mecanismos de intervencion en talleres y cursos.
- Prototipado de interfaces conversacionales: permite validar UX de chat con un modelo de 1.7B antes de migrar a un despliegue mayor, usando el catalogo de drowse.ai para fijar versiones.
- Asistente local de bajo coste: en equipos con GPU integrada compatible con WebGPU, puede cubrir tareas ligeras de redaccion y resumen dentro de la ventana de 2048-4096 tokens.
- Verificacion de integridad de artefactos: el catalogo fija cada descarga a una revision inmutable y comprueba el SHA-256 de cada fichero, lo que facilita auditorias de cadena de suministro en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,2 GB; con pesos de 4 bits y computo float32, el consumo en memoria del dispositivo debe rondar esa cifra mas el overhead del runtime WebGPU (estimacion no confirmada por el autor).
- GPU recomendadas: no disponible; el requisito real es un navegador con soporte WebGPU y una GPU compatible.
- GPU de consumo: el modelo esta disenado para ejecutarse en el dispositivo del usuario via WebGPU, por lo que cabe en GPU integradas y dedicadas de consumo con soporte WebGPU; no se especifican modelos concretos.
- Despliegue: exclusivamente a traves de drowse.ai y su catalogo, con el motor melatonin; no es un checkpoint de Transformers y no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| stdlogits/drowse-web-qwen3-1.7b | 1.7B | 2048 y 4096 | Artefactos MLC LLM para WebGPU (melatonin) | mixed-artifact-licenses | Incluye core geometry pack para interpretabilidad |
| Qwen/Qwen3-1.7B | 1.7B | no disponible en esta ficha | Checkpoint de Transformers | segun modelo base | Modelo original; no incluye instrumentos ni empaquetado web |
| stdlogits/drowse-web-qwen3-1.7b-instruments | no disponible | no disponible | Paquetes de instrumentos (lentes R y S, unidades) | segun LICENSES.md | Repositorio hermano con instrumentos, no pesos |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un checkpoint de Transformers: no puede cargarse con `AutoModelForCausalLM` ni con las herramientas habituales; solo se instala a traves del catalogo de drowse.ai.
- Licencia mixta por componente (`mixed-artifact-licenses`): deben revisarse las condiciones de LICENSES.md antes de cualquier uso comercial o redistribucion.
- Contexto limitado a 2048 o 4096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Al estar cuantizado a 4 bits, cabe esperar perdida de calidad frente al Qwen3-1.7B original; no se publican evaluaciones que la cuantifiquen.
- Riesgo de alucinacion propio de un modelo de 1.7B, agravado por la cuantizacion.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue fiable.
- Dependencia de WebGPU y del navegador: el rendimiento y la compatibilidad varian segun el dispositivo y el navegador.
- El repositorio tiene un uso muy reducido (6 descargas, 0 likes) y no se documentan pruebas de produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stdlogits/drowse-web-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de instrumentos: https://huggingface.co/stdlogits/drowse-web-qwen3-1.7b-instruments
- Licencias: https://huggingface.co/stdlogits/drowse-web-qwen3-1.7b/blob/main/LICENSES.md
- Aplicacion web: https://drowse.ai
- Motor WebGPU melatonin: https://github.com/stdlogits/melatonin
- Proyecto drowse: https://github.com/stdlogits/drowse
- Edicion web de drowse: https://github.com/stdlogits/drowse.ai
