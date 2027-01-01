# stdlogits/drowse-web-olmicro-1.4b-base

## Resumen

drowse-web-olmicro-1.4b-base es un modelo base de generacion de texto derivado de allenai/olmicro-1.4b-base, publicado por stdlogits para su uso en drowse.ai, un entorno que ejecuta el modelo en el propio navegador mediante WebGPU y permite leer y dirigir su generacion mientras produce tokens. El repositorio contiene los pesos, el tokenizador y un "core geometry pack" con estadisticas neutras y variedades de conceptos por defecto para cada contexto.

El modelo se distribuye como artefacto para navegador, con pesos cuantizados en formato `q4f32_1` (4 bits con computo en float32) y soporte de ventanas de 2048 y 4096 tokens. No es un modelo de chat instruido, sino un modelo base de completado crudo, orientado a interpretabilidad y control de activaciones en lugar de a tareas conversacionales genericas.

Su relevancia actual es doble: por un lado, demuestra el despliegue de un modelo de 1,4B en WebGPU sin servidor; por otro, incluye lentes (R y S) y neuronas de atencion que exponen direcciones y activaciones del modelo, lo que facilita experimentos de interpretabilidad directamente en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada del modelo base allenai/olmicro-1.4b-base; el repositorio menciona DeltaNet y modulos de atencion (no se detalla la arquitectura completa) |
| Parametros totales | 1,4B (segun el identificador del modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 2048 y 4096 tokens |
| Tipos de cuantizacion | `q4f32_1`: pesos de 4 bits con computo en float32; GPTQ en grupos de 32 con escala float16; `a_proj` y `b_proj` de DeltaNet en float16 |
| Idiomas soportados | No disponible |
| Licencia | `mixed-artifact-licenses` (licencias por componente; ver LICENSES.md) |
| Formato de pesos | Artefactos propios para el motor WebGPU `melatonin`; tamano del repositorio 1,6 GB |

## Arquitectura y entrenamiento

El modelo parte de allenai/olmicro-1.4b-base, una revision fijada del modelo base de AI2. La model card no describe el corpus ni el proceso de entrenamiento original; solo documenta la conversion realizada por stdlogits: cuantizacion a 4 bits con GPTQ en grupos de 32 elementos con una escala float16 por grupo, manteniendo `a_proj` y `b_proj` de DeltaNet en float16. Esta referencia a DeltaNet indica que el modelo base incorpora componentes de atencion lineal o hibrida, aunque el detalle de la arquitectura no se especifica.

Junto a los pesos se distribuye el core geometry pack, con estadisticas neutras y variedades de conceptos por defecto para cada contexto, generado con el motor `melatonin` mediante `webui/scripts/build-hosted-whitener.mjs`. Ademas, el repositorio incluye packs de interpretabilidad: dos lentes (R y S) ajustadas sobre activaciones del modelo, y neuronas de atencion en 4 de las 20 capas, obtenidas mediante analisis de componentes independientes sobre las claves y consultas de cada cabeza a partir de 1.200 pasajes de 256 tokens. Las lentes se ajustaron sobre FineWeb-Edu (`sample-10BT`, revision `87f09149`); los packs contienen matrices y estadisticas ajustadas, no texto del corpus.

## Capacidades

- Generacion de texto mediante completado crudo (modelo base, sin ajuste instructivo declarado).
- Soporte de ventanas de contexto de 2048 y 4096 tokens.
- Ejecucion en dispositivo mediante WebGPU a traves del motor `melatonin`.
- Lectura y direccion de la generacion en tiempo real: la lente R indica a que disposicion del modelo conduce un vector y la lente S que tokens de entrada parece haber leido.
- Inspeccion de neuronas de atencion en 4 capas mediante direcciones ajustadas por ICA que reconstruyen exactamente lo que calcula cada cabeza; en las otras 16 capas se registran los tokens que activaron cada canal.
- Integracion con el catalogo de drowse.ai, que fija cada descarga a una revision inmutable y verifica el SHA-256 de cada fichero.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio o modo thinking: no disponible.

## Casos de uso

- Interpretabilidad en navegador: cargar los pesos y los packs de lentes en drowse.ai para inspeccionar que direcciones de activacion empujan al modelo hacia determinadas continuaciones, sin necesidad de infraestructura de servidor.
- Analisis de neuronas de atencion: usar las direcciones ICA de las 4 capas con neuronas y los registros de activacion de las 16 restantes para estudiar que patrones de tokens capta cada cabeza sobre pasajes de 256 tokens.
- Experimentos reproducibles de mecanistica: aprovechar que cada artefacto esta fijado a una revision inmutable con digest SHA-256 verificado para replicar resultados entre maquinas y navegadores.
- Prototipado de interfaces de completado local: integrar el modelo en una aplicacion web que genere texto sin enviar datos a un servidor, con contexto de 2048 o 4096 tokens.
- Educacion y demostraciones: mostrar en una pestana del navegador como un transformer de 1,4B procesa tokens y como se pueden leer sus activaciones, usando el motor WebGPU `melatonin`.
- Evaluacion de tecnicas de direccion de modelos: comparar el efecto de intervenir sobre vectores identificados por la lente R en tareas de continuacion de texto.
- Control de calidad de artefactos cuantizados: reproducir la conversion GPTQ a 4 bits con `convert_q4_artifacts.py` y comparar el comportamiento del modelo cuantizado frente al original en tareas de completado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,6 GB con pesos de 4 bits; la inferencia se plantea en el dispositivo via WebGPU, por lo que la memoria depende del navegador y de la GPU del cliente, no se proporcionan cifras concretas.
- GPU recomendadas: no disponible; el requisito es un navegador con soporte WebGPU y una GPU compatible.
- Cabe en GPU de consumo: si, siempre que el navegador exponga WebGPU en la GPU del equipo; no se detallan modelos concretos.
- Opciones de despliegue: motor `melatonin` (WebGPU, incluido en drowse.ai). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drowse-web-olmicro-1.4b-base | 1,4B | 2048 y 4096 tokens | `q4f32_1` (4 bits, computo float32) | `mixed-artifact-licenses` | Hugging Face y drowse.ai |
| allenai/olmicro-1.4b-base | 1,4B | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base de completado crudo: no esta ajustado para seguir instrucciones ni para conversar, por lo que puede producir continuaciones incoherentes o no deseadas ante prompts instructivos.
- Riesgo de alucinacion propio de un modelo base sin alineamiento declarado; no se documentan procesos de RLHF o DPO.
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento multilingue.
- Licencia `mixed-artifact-licenses`: las condiciones se aplican por componente y deben revisarse en LICENSES.md antes de cualquier uso comercial o redistribucion.
- Los packs de interpretabilidad contienen matrices y estadisticas ajustadas sobre FineWeb-Edu, no texto del corpus; su uso esta sujeto a la atribucion indicada en cada `ATTRIBUTION.md`.
- El modelo esta pensado para ejecutarse a traves de drowse.ai y su motor WebGPU; fuera de ese entorno los artefactos pueden no ser directamente utilizables.
- La lente R y la lente S son ajustes propios de drowse y su interpretacion es experimental; no hay evaluacion publicada de su fiabilidad.
- No se han publicado benchmarks que permitan estimar la perdida de calidad de la cuantizacion a 4 bits frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/stdlogits/drowse-web-olmicro-1.4b-base
- Modelo base: https://huggingface.co/allenai/olmicro-1.4b-base/tree/fa0993b51e6b1d0152332f4988edb7ddf9c66aeb
- drowse.ai: https://drowse.ai
- Motor WebGPU melatonin: https://github.com/stdlogits/melatonin
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-olmicro-1.4b-base/blob/main/LICENSES.md
- Corpus FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
