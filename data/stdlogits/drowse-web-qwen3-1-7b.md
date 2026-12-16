# stdlogits/drowse-web-qwen3-1.7b

## Resumen

drowse-web-qwen3-1.7b es un artefacto derivado de Qwen/Qwen3-1.7B preparado por stdlogits para su uso en drowse.ai, una aplicacion web que ejecuta el modelo en el navegador mediante WebGPU y permite leer y dirigir (steer) sus activaciones durante la generacion. No es un checkpoint de Transformers al uso, sino un paquete de artefactos de navegador: pesos cuantizados, tokenizador y un "core geometry pack" con estadisticas neutras y variedades de conceptos (manifolds) para cada contexto.

El modelo base es Qwen3-1.7B, un transformer de 1.700 millones de parametros con soporte de modo de razonamiento (etiquetas think) y contexto nativo amplio, aqui recortado a ventanas de 2048 y 4096 tokens para viabilidad en WebGPU. Los pesos se publican en cuantizacion `q4f32_1` (4 bits con computo en float32), generada por MLC LLM y leida por el motor propio de drowse, llamado melatonin.

Su relevancia es acotada pero especifica: sirve a investigadores y desarrolladores interesados en interpretabilidad en el navegador y en inferencia local sin servidor, con instrumentos de lectura y control de activaciones (lentes R, S y paquetes de unidades) publicados en un repositorio separado. El repositorio tiene 6 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto muy incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3-1.7B) |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 y 4096 tokens |
| Tipos de cuantizacion | `q4f32_1` (pesos de 4 bits, computo en float32) |
| Idiomas soportados | no disponible |
| Licencia | other / mixed-artifact-licenses (por componente, ver LICENSES.md) |
| Formato de pesos | artefactos MLC LLM para motor WebGPU melatonin (no es checkpoint de Transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B, un transformer denso de 1.7B parametros. No se ha realizado entrenamiento adicional segun la informacion disponible: el repositorio contiene los pesos del modelo base cuantizados con la herramienta de MLC LLM en el formato `q4f32_1`, el tokenizador y un paquete de geometria ("core geometry pack") con estadisticas neutras y las variedades de conceptos por defecto para cada contexto (2048 y 4096 tokens).

La innovacion tecnica no esta en el modelo sino en el entorno de ejecucion: el motor melatonin, escrito para WebGPU, lee los pesos tal como los publica MLC LLM y expone capacidades de interpretabilidad (lentes R, lentes S y paquetes de unidades, distribuidos en el repositorio stdlogits/drowse-web-qwen3-1.7b-instruments). Los manifolds del paquete de geometria se ajustan con el script `webui/scripts/build-hosted-whitener.mjs` del repositorio stdlogits/drowse.ai, y el fichero `hosted-pack-artifacts.json` lista los ficheros con sus digests. No hay informacion sobre datos de entrenamiento, RLHF, DPO ni innovaciones de decodificacion adicionales.

## Capacidades

- Generacion de texto conversacional, heredada de Qwen3-1.7B.
- Modo de razonamiento con etiquetas think, propio de la familia Qwen3.
- Lectura y direccion (steering) de activaciones durante la generacion, mediante las lentes R, S y los paquetes de unidades del repositorio de instrumentos.
- Ejecucion en el navegador mediante WebGPU, sin servidor backend.
- Verificacion de integridad: la aplicacion drowse.ai fija cada descarga a una revision inmutable del repositorio y comprueba el SHA-256 de cada fichero.
- Soporte de tool calling, agentes, vision, audio y capacidades multilingues: no disponible en la informacion proporcionada para este artefacto.

## Casos de uso

- Interpretabilidad en el navegador: un investigador puede cargar el modelo en drowse.ai y observar las activaciones internas con las lentes R y S mientras el modelo genera, sin instalar CUDA ni montar un servidor de inferencia.
- Experimentos de steering de conceptos: usando los manifolds del core geometry pack y los paquetes de unidades, se pueden dirigir representaciones internas para estudiar como cambia la salida al intervenir sobre conceptos concretos.
- Demos educativas de mecanistica interpretativa: al ejecutarse integramente en WebGPU, el modelo permite mostrar en una charla o clase como se leen y manipulan activaciones en tiempo real desde el navegador.
- Prototipado de chat local sin backend: para aplicaciones que requieren privacidad total, el modelo corre en el dispositivo del usuario con ventanas de 2048 o 4096 tokens.
- Evaluacion de cuantizacion 4-bit en WebGPU: el formato `q4f32_1` permite medir calidad y latencia de un modelo de 1.7B en hardware de consumidor dentro del navegador.
- Reproducibilidad de artefactos: el pinning por revision inmutable y la verificacion SHA-256 facilitan entornos de experimentacion reproducibles para comparar resultados entre maquinas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 2.2 GB, y los pesos en `q4f32_1` (4 bits con computo float32) deberian situarse en torno a 1 GB o algo mas en memoria, aunque el dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible. El requisito funcional es soporte de WebGPU en el navegador.
- GPU de consumidor: el modelo esta disenado para ejecutarse en el dispositivo del usuario via WebGPU, por lo que cabe en GPUs de consumidor compatibles con WebGPU; no se especifican modelos concretos.
- Opciones de despliegue: motor melatonin (WebGPU, dentro de drowse.ai). No es un checkpoint de Transformers, por lo que vLLM, llama.cpp, Ollama o TGI no son aplicables segun la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drowse-web-qwen3-1.7b | 1.7B | 2048 / 4096 | artefactos MLC LLM para WebGPU | mixed-artifact-licenses | Hugging Face + drowse.ai |
| Qwen/Qwen3-1.7B | 1.7B | no disponible en esta ficha | safetensors (checkpoint Transformers) | licencia de Qwen3 | Hugging Face |
| stdlogits/drowse-web-qwen3-1.7b-instruments | no aplica (instrumentos) | no aplica | paquetes de lentes y unidades | no disponible | Hugging Face |

La comparativa relevante es con el propio Qwen3-1.7B: este artefacto no anade capacidades de modelo, sino un formato de ejecucion en navegador y un conjunto de instrumentos de interpretabilidad. Frente a otros modelos de 1.7B ejecutables en local, la diferencia es el entorno WebGPU y el steering de activaciones, no el rendimiento bruto, del que no hay datos.

## Limitaciones y advertencias

- No es un checkpoint de Transformers: debe instalarse a traves de drowse.ai; no se puede cargar directamente con bibliotecas estandar.
- Contexto limitado a 2048 o 4096 tokens, muy por debajo del contexto nativo de Qwen3-1.7B.
- Licencia mixta por componente (`mixed-artifact-licenses`): es obligatorio revisar LICENSES.md antes de cualquier uso, incluido el comercial; las condiciones de cada componente (pesos, tokenizador, paquete de geometria) pueden diferir.
- Idiomas soportados no documentados en esta ficha; no asumir cobertura multilingue sin verificar el modelo base.
- Riesgo de aluhinacion y sesgos heredados de Qwen3-1.7B, agravados potencialmente por la cuantizacion a 4 bits.
- Proyecto incipiente (6 descargas, 0 likes): sin comunidad ni soporte contrastado; la API y el formato de artefactos pueden cambiar.
- El steering de activaciones es una tecnica experimental; no hay garantias de comportamiento estable en produccion.
- No hay datos publicados de benchmarks, latencia ni throughput para este artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stdlogits/drowse-web-qwen3-1.7b
- Repositorio de instrumentos: https://huggingface.co/stdlogits/drowse-web-qwen3-1.7b-instruments
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Revision del modelo base citada: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Aplicacion drowse.ai: https://drowse.ai
- Motor melatonin: https://github.com/stdlogits/melatonin
- Repositorio drowse: https://github.com/stdlogits/drowse
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
- Licencias: https://huggingface.co/stdlogits/drowse-web-qwen3-1.7b/blob/main/LICENSES.md
