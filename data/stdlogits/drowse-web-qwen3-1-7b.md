# stdlogits/drowse-web-qwen3-1.7b

## Resumen

`stdlogits/drowse-web-qwen3-1.7b` es un artefacto de navegador derivado de Qwen3-1.7B, publicado por stdlogits para la aplicacion drowse.ai. No es un checkpoint convencional de Transformers, sino un paquete pensado para ejecutarse en el dispositivo mediante WebGPU con el motor melatonin, que ademas permite leer y dirigir las activaciones del modelo durante la generacion. El repositorio incluye pesos en cuantizacion `q4f32_1` (pesos de 4 bits con computo en float32, producidos por la cuantizacion de MLC LLM), el tokenizador y un paquete de geometria con estadisticas neutras y variedades de conceptos para contextos de 2048 y 4096 tokens.

Su relevancia es acotada pero especifica: no compite en rendimiento bruto, sino que aporta un caso practico de interpretabilidad en el navegador. El autor publica lentes propios (R lens y S lens) ajustados sobre activaciones, unidades para neuronas y cabezas de atencion, y neuronas de atencion obtenidas por analisis de componentes independientes sobre claves, consultas y salidas de cada cabeza, entrenadas con 1200 pasajes de 256 tokens y con atribucion de datos incluida.

El modelo base es Qwen3-1.7B de Alibaba, con 1.700 millones de parametros y una ventana de contexto que en este paquete se limita a 2048 o 4096 tokens segun la configuracion escogida. El repo ocupa 4,4 GB, lleva 6 descargas y 0 likes en el momento de redactar la ficha, y se publico el 6 de septiembre de 2026 con ultima actualizacion el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-1.7B); no disponible el detalle de capas y cabezas en la informacion proporcionada |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 y 4096 tokens, segun configuracion del paquete |
| Tipos de cuantizacion | `q4f32_1`: pesos de 4 bits con computo en float32 (cuantizacion de MLC LLM) |
| Idiomas soportados | no disponible |
| Licencia | mixed-artifact-licenses (licencia `other`, por componentes; ver LICENSES.md) |
| Formato de pesos | safetensors para el motor melatonin/WebGPU (libreria mlc-llm); no es un checkpoint de Transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa de Qwen3-1.7B, con el entrenamiento y los datos originales de Alibaba; el autor no publica en esta ficha ningun detalle nuevo sobre el preentrenamiento, los tokens vistos ni si hubo RLHF o DPO. Lo que si documenta es la transformacion posterior: pesos cuantizados a 4 bits con computo float32 mediante las herramientas de MLC LLM, empaquetados para que el motor melatonin los lea tal como se publican.

La innovacion principal no esta en el modelo sino en el paquete de interpretabilidad que lo acompana. Bajo `packs/` se distribuyen: la R lens, que lee a que disposicion a decir empuja un vector; la S lens, que estima que tokens de entrada parece haber leido el modelo; unidades de neuronas y cabezas de atencion con lecturas y contrastes por capa; y neuronas de atencion ajustadas por analisis de componentes independientes con 1200 pasajes de 256 tokens, que reconstruyen exactamente lo que calcula cada cabeza. Las lentes se ajustaron sobre FineWeb-Edu (`sample-10BT`, revision `87f09149`) y los manifiestos registran el corpus y su hash; los paquetes contienen matrices y estadisticas, no texto del corpus. El paquete de geometria se construye con `webui/scripts/build-hosted-whitener.mjs` del repositorio de drowse.ai.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada de Qwen3-1.7B.
- Razonamiento y resolucion de problemas de complejidad moderada propios de un modelo de 1.7B.
- Generacion y explicacion de codigo en tareas acotadas.
- Matematicas basicas y de nivel medio; no hay datos especificos para este paquete.
- Lectura y direccion de activaciones en tiempo de generacion mediante las lentes R y S, las unidades de neuronas y cabezas y las neuronas de atencion.
- Inspeccion por capa de que tokens de entrada influyen en la salida, gracias a la S lens.
- Ejecucion en el navegador con WebGPU sin servidor intermedio.
- Capacidades multilingues: no disponible.
- Tool calling, agentes y modo think: no documentados especificamente para este paquete.

## Casos de uso

- Demos de interpretabilidad en el navegador: gracias a la R lens y la S lens se puede mostrar, durante la generacion, que direccion empuja la respuesta del modelo y que tokens parece haber leido, sin instalar nada fuera del navegador.
- Investigacion educativa sobre redes neuronales: las unidades de neuronas y cabezas permiten explorar contrastes por capa sobre un modelo de 1.7B en una interfaz web, util en cursos y talleres de interpretabilidad.
- Analisis de neuronas de atencion: las neuronas de atencion del paquete reconstruyen exactamente el calculo de cada cabeza, lo que permite aislar componentes concretos en estudios de mecanica de interpretabilidad sobre texto en espanol o ingles.
- Asistentes conversacionales locales en aplicaciones web: con contexto de 2048 o 4096 tokens, el modelo puede gestionar conversaciones de varios turnos en el browser, adecuado cuando la privacidad exige no enviar datos a un servidor.
- Prototipado rapido de chatbots embebidos: un equipo puede integrar el paquete en una aplicacion web mediante el catalogo de drowse.ai, que fija cada descarga a una revision inmutable y verifica el SHA-256 de cada fichero.
- Generacion asistida de codigo en entornos sin backend: el modelo puede completar fragmentos y explicar codigo en una interfaz web del navegador, util para entornos con restricciones de red.
- Ensayos de direccion de comportamiento: con la R lens se pueden estudiar intervenciones sobre la respuesta y comparar la salida con y sin direccion aplicada, como experimento de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 4,4 GB con pesos `q4f32_1`. Una estimacion razonable con pesos de 4 bits es de unos 1 a 2 GB de memoria solo para el modelo, mas el coste del computo en float32.
- GPU recomendadas: no disponibles para el motor melatonin; no se listan modelos de GPU en la informacion.
- Cabe en GPU de consumo: previsiblemente si en GPUs con soporte WebGPU y varios GB de memoria (RTX 3060, RTX 4060, RTX 4090), aunque el autor no publica esa lista; verificar en cada caso.
- Opciones de despliegue: el motor melatonin (drowse.ai) sobre WebGPU; el paquete se instala a traves de drowse.ai y no esta pensado para vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stdlogits/drowse-web-qwen3-1.7b | 1.700 M | 2048 o 4096 tokens | Paquete WebGPU con lentes y unidades de interpretabilidad | mixed-artifact-licenses | Hugging Face y catalogo de drowse.ai |
| Qwen/Qwen3-1.7B | 1.700 M | no disponible aqui; habitual 32768 tokens | Modelo base de Transformers | no disponible aqui; consultar la ficha oficial | Hugging Face |
| MLC LLM Qwen3-1.7B cuantizado | 1.700 M | no disponible | Cuantizacion 4 bits para motores de inferencia | licencia del proyecto MLC | Hugging Face |

La comparacion con otros paquetes de interpretabilidad equivalentes no es posible con la informacion disponible; no se conocen alternativas equiparables para WebGPU con lentes publicadas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles explicitamente; hereda los del modelo base Qwen3-1.7B.
- Riesgo de alucinacion: no se documenta en la ficha; con 1.7B y cuantizacion a 4 bits, cabe esperar mayor tasa de errores que en modelos mayores.
- Idioma: no se declaran idiomas soportados; verificar el comportamiento en castellano antes de usar en produccion.
- Licencia: mixed-artifact-licenses; las condiciones se aplican por componente y deben revisarse en LICENSES.md antes de cualquier uso comercial.
- No es un checkpoint de Transformers: no puede cargarse con AutoModelForCausalLM; requiere el motor melatonin y el flujo de instalacion de drowse.ai.
- Contexto limitado a 2048 o 4096 tokens, por debajo de la ventana habitual del modelo base.
- El paquete de lentes y unidades se descarga despues de los pesos; hasta completar la descarga la interpretabilidad no esta disponible.
- Los ficheros se verifican por SHA-256 y cada descarga esta fijada a una revision inmutable del repositorio; no conviene sustituirlos por copias no verificadas.
- Almacenamiento: el repo completo ocupa 4,4 GB.

## Enlaces

- Hugging Face: https://huggingface.co/stdlogits/drowse-web-qwen3-1.7b
- Licencias del paquete: https://huggingface.co/stdlogits/drowse-web-qwen3-1.7b/blob/main/LICENSES.md
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Motor melatonin: https://github.com/stdlogits/melatonin
- Aplicacion drowse.ai: https://drowse.ai
- Repositorio de drowse.ai: https://github.com/stdlogits/drowse.ai
- Corpus FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
