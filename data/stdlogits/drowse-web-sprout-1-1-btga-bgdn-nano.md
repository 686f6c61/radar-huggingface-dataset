# stdlogits/drowse-web-sprout-1.1-btga-bgdn-nano

## Resumen
drowse-web-sprout-1.1-btga-bgdn-nano es un paquete cuantizado a 4 bits del modelo base stdlogits/sprout-1.1 (variante nano-DBC-s1), preparado por stdlogits como artefacto ejecutable en navegador mediante WebGPU. Lo utiliza drowse.ai, que lo ejecuta en el dispositivo del usuario y lee y dirige el proceso de generación mediante lentes de interpretabilidad y neuronas de atención. Se trata de un modelo de autocompletado puro (raw-completion base model), sin ajuste posterior para seguir instrucciones ni diálogo.

El repositorio contiene los pesos, el tokenizador y el paquete de geometría base (estadísticas neutrales y variedades de conceptos por defecto para cada contexto). Los pesos están cuantizados con GPTQ en grupos de 32 elementos con una escala float16 por grupo, manteniendo ciertas proyecciones de DeltaNet en float16. El tamaño del repo es de unos 0,7 GB, lo que concuerda con un modelo pequeño y ligero pensado para inferencia local en navegador.

Su relevancia reside en la combinación de un motor WebGPU propio (melatonin), artefactos de interpretabilidad publicados (lentes R y S, neuronas de atención por canal de query y key) y un flujo de distribución reproducible con verificación de hashes SHA-256 y revisiones inmutables. No se dispone de datos públicos de parámetros totales, contexto exacto de entrenamiento ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer con capas DeltaNet (proyecciones `a_proj`, `b_proj` y mapas bilineales en float16); no disponible el detalle completo de capas |
| Parametros totales | no disponible (tamano del repo: 0,7 GB) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 2048 y 4096 tokens (dos configuraciones) |
| Tipos de cuantizacion | `q4f32_1`: pesos 4 bits con compute float32; GPTQ en grupos de 32 con escala float16 por grupo; DeltaNet `a_proj`/`b_proj` y mapas bilineales en float16 |
| Idiomas soportados | no disponible |
| Licencia | `mixed-artifact-licenses` (licencias por componente, ver LICENSES.md) |
| Formato de pesos | artefactos de navegador propios del paquete drowse (no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento
El modelo deriva de stdlogits/sprout-1.1 (etiqueta de variante `nano-DBC-s1`) y se distribuye como modelo base de autocompletado. La arquitectura combina bloques de atención estándar con capas DeltaNet: las proyecciones `a_proj` y `b_proj`, junto con los mapas bilineales de DeltaNet, se conservan en float16 durante la cuantización, mientras que el resto de pesos se cuantiza a 4 bits con GPTQ en grupos de 32 y escala float16 por grupo. La inferencia se ejecuta con compute en float32 (`q4f32_1`).

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Los artefactos de interpretabilidad se ajustaron sobre FineWeb-Edu (`sample-10BT`, revisión `87f09149`): el paquete de atención cubre canales de query y key del modelo y se derivó de 1200 pasajes de 256 tokens; los manifiestos registran el corpus exacto y su hash. El motor de ejecución es melatonin, el motor WebGPU de drowse.

## Capacidades
- Generación de texto en modo de autocompletado puro (raw completion), sin formato de chat ni seguimiento de instrucciones documentado.
- Contexto de 2048 y 4096 tokens, en dos configuraciones.
- Interpretabilidad nativa: lentes R y S ajustadas por drowse sobre las activaciones del modelo (R lee a qué predispone un vector; S, qué tokens de entrada parece haber leído).
- Neuronas de atención: cada canal de query y key se expone como una neurona con los tokens sobre los que disparó con más fuerza y los que estaban en el otro extremo.
- Dirección y lectura del modelo en tiempo de generación desde el navegador mediante WebGPU.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso
- Ejecución local en navegador sin servidor: integrar el paquete con el motor melatonin para autocompletar texto dentro de una aplicación web, aprovechando que la inferencia ocurre en WebGPU y los pesos se descargan verificados por SHA-256 contra una revisión inmutable.
- Investigación de interpretabilidad de mecanismos: usar las neuronas de atención y las lentes R y S para analizar qué tokens activan cada canal de query y key y qué predisposición tiene un vector de activación, sin infraestructura de servidor.
- Educacion y demostraciones de mecanística en el aula: al ser un modelo nano de ~0,7 GB y con artefactos de interpretabilidad publicados, permite inspeccionar el comportamiento interno en un portátil con GPU compatible.
- Prototipado de herramientas de lectura y edición de activaciones: construir interfaces que lean y dirijan la generación en tiempo real, sirviéndose de las estadísticas neutras y de las variedades de conceptos por defecto incluidas en el paquete de geometría.
- Evaluación de cuantización GPTQ en entornos de cómputo de bajo presupuesto: comparar la calidad de `q4f32_1` frente al modelo fuente sprout-1.1 en tareas de autocompletado con contexto de 2048/4096 tokens.
- Reproducción de artefactos: verificar hashes y comparar con el script de conversión `browser-runtime/convert_q4_artifacts.py` y el manifiesto de `hosted-pack-artifacts.json` para auditar cadenas de suministro de modelos en el navegador.
- Complemento de búsqueda o completado de plantillas de texto con privacidad local: al no requerir backend, encaja en escenarios donde el texto no debe salir del dispositivo, aceptando las limitaciones de un modelo base pequeño.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 0,7 GB de artefactos y pesos de 4 bits, cabe en GPUs de gama media y en la mayoría de portátiles con WebGPU.
- GPU recomendadas: no disponible en la información proporcionada. El requisito real es un navegador con soporte WebGPU y el motor melatonin.
- Cabe en consumer GPU: sí, por tamaño de artefactos; no se especifican modelos concretos.
- Opciones de despliegue: motor melatonin (WebGPU, en navegador) mediante drowse.ai; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stdlogits/drowse-web-sprout-1.1-btga-bgdn-nano | no disponible (repo 0,7 GB) | 2048 / 4096 | sin benchmarks publicados | mixed-artifact-licenses | Hugging Face y catálogo de drowse.ai |
| stdlogits/sprout-1.1 | no disponible | no disponible | sin benchmarks publicados | no disponible | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Es un modelo base de autocompletado: no está alineado para seguir instrucciones ni para conversar, por lo que puede producir continuaciones irrelevantes o incoherentes en tareas de chat.
- Sesgos conocidos: no disponibles; al ser un modelo pequeño cuantizado a 4 bits, es esperable degradación frente al modelo original en precisión y cobertura, aunque no se han publicado mediciones.
- Riesgo de alucinación y de continuaciones factualmente falsas: no se ha documentado el entrenamiento ni evaluaciones de seguridad.
- Limitación de contexto: el contexto es reducido (2048 o 4096 tokens), y no se especifica comportamiento más allá de esas ventanas.
- Idiomas: no disponible; no se puede asumir soporte multilingüe.
- Licencia: `mixed-artifact-licenses` por componente; es obligatorio revisar LICENSES.md antes de cualquier uso comercial, ya que las condiciones pueden variar entre pesos, tokenizador y paquetes de geometría.
- Los artefactos son específicos del motor melatonin y del catálogo de drowse.ai; no son directamente portables a otros motores de inferencia sin conversión.
- La distribución está pensada para descargarse desde el catálogo de drowse.ai con verificación SHA-256 contra revisiones inmutables; otros canales pueden no ofrecer las mismas garantías.
- Los paquetes de lentes y neuronas se ajustaron sobre FineWeb-Edu (muestra de 10B tokens) y pueden no reflejar el dominio de uso del lector.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-nano
- Modelo base stdlogits/sprout-1.1: https://huggingface.co/stdlogits/sprout-1.1
- Revisión fijada del modelo base: https://huggingface.co/stdlogits/sprout-1.1/tree/2624abaa9bf644efb3285d2a12ea1a7ce08be4bf
- Aplicación drowse.ai: https://drowse.ai
- Motor melatonin (WebGPU): https://github.com/stdlogits/melatonin
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
- Licencias del paquete: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-nano/blob/main/LICENSES.md
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
