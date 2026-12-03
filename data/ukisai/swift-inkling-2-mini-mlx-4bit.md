# ukisai/Swift-Inkling-2-Mini-MLX-4bit

## Resumen

Swift Inkling 2 Mini es un modelo multimodal de tipo image-text-to-text desarrollado por UkisAI como derivado de Inkling 2 Mini (de Thinking Machines). Su propuesta central es la eficiencia en razonamiento: reduce el consumo de tokens de pensamiento en un 58,6 % manteniendo una perdida de rendimiento inferior al 1 %, lo que se traduce en aceleraciones de hasta x2,4 en varias tareas. La version aqui descrita es una cuantizacion de 4 bits en formato nativo MLX (afin, group size 64) sobre los pesos no-expertos, orientada a ejecucion en hardware Apple.

El modelo cuenta con 26.388.559.360 parametros totales (segun safetensors) y un repositorio de 17,3 GB, lo que lo situa en la categoria de modelos de ~26B. La arquitectura interna se etiqueta como `inkling2_loop`, lo que sugiere una variante con capas recurrentes o de bucle, aunque la model card no detalla su composicion. Esta pensado para cargas de razonamiento y generacion multimodal donde el coste por token de salida es critico.

La relevancia actual radica en la tendencia a optimizar el "thinking budget": en lugar de aumentar parametros, Swift Inkling 2 Mini ataca el exceso de tokens de razonamiento patologico (bucles sin salida) mediante destilacion on-policy contextual, un enfoque que reduce latencia y coste sin degradar la precision de forma apreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con variante `inkling2_loop` (detalle no disponible) |
| Parametros totales | 26.388.559.360 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (group size 64) en pesos no-expertos; MLX; existe tambien version GGUF y GSQ-RCO GGUF del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), GGUF (variantes del modelo base) |

## Arquitectura y entrenamiento

La arquitectura se declara como `inkling2_loop`, una variante derivada de Inkling 2 Mini de Thinking Machines. No se especifica en la informacion disponible el numero de capas, la dimension oculta, el mecanismo de atencion ni si incorpora componentes de estado recurrente (SSM) o hibridos. El pipeline declarado es image-text-to-text, por lo que integra un codificador visual junto al decodificador de lenguaje, aunque sus detalles no se documentan.

El entrenamiento de Swift Inkling 2 Mini se basa en identificar los tokens asociados a "sobrepensamiento patologico" y penalizarlos sin recompensar directamente una longitud de razonamiento mas corta. Con esa premisa se entreno un modelo profesor que luego se uso para destilacion on-policy contextual, produciendo trazas de razonamiento comprimidas. El resultado declarado es un 58,6 % menos de tokens de pensamiento con menos del 1 % de perdida de rendimiento y menos errores de bucle de razonamiento. No se indica el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso con trazas de pensamiento comprimidas.
- Procesamiento de imagen y texto (image-text-to-text), permitiendo entrada multimodal.
- Razonamiento eficiente: reduce tokens de salida manteniendo precision, lo que abarata inferencia.
- Menor incidencia de bucles de razonamiento sin salida respecto al modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Modo thinking: si, con trazas de razonamiento optimizadas.

## Casos de uso

- Razonamiento en produccion con coste controlado: al generar un 58,6 % menos tokens de pensamiento, reduce el coste por consulta en APIs de razonamiento donde el presupuesto de salida domina el gasto.
- Analisis de documentos con imagenes: su pipeline image-text-to-text permite procesar capturas, diagramas o formularios junto a texto en un mismo flujo.
- Asistentes tecnicos de larga conversacion: la reduccion de bucles de razonamiento disminuye el riesgo de respuestas degeneradas en dialogos multi-turno.
- Inferencia local en Mac: la cuantizacion MLX 4-bit (17,3 GB de repo) permite ejecutarlo en equipos Apple Silicon con memoria unificada amplia, sin GPU dedicada.
- Evaluacion de modelos de razonamiento: util como referencia para comparar el efecto de la compresion de tokens de pensamiento frente a Inkling 2 Mini.
- Prototipado de agentes con vision: integrable en pipelines que requieran interpretar imagenes y razonar sobre ellas con latencia reducida.
- Generacion asistida en entornos con restricciones de latencia: la aceleracion de hasta x2,4 en varias tareas lo hace apto para tareas interactivas.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa entre Inkling 2 Mini (base) y Swift Inkling 2 Mini con scores, tokens medios y medianos por benchmark, promediados sobre cinco semillas (0-4). Sin embargo, los valores numericos concretos no estan presentes en la informacion extraida (la tabla aparece truncada). Los datos cualitativos declarados son:

| Metrica | Valor declarado |
|---|---|
| Reduccion de tokens de pensamiento | 58,6 % |
| Perdida de rendimiento | < 1 % |
| Aceleracion en varias tareas | hasta x2,4 |
| Errores de bucle de razonamiento | reducidos respecto al base |

No se han publicado en la informacion disponible los valores numericos por benchmark (MMLU, HumanEval, GSM8K, etc.) ni los resultados de la version cuantizada 4-bit MLX.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 17,3 GB en 4-bit, por lo que se requiere al menos ~18-20 GB de memoria disponible para cargar los pesos, mas overhead de contexto y KV cache.
- GPU Apple Silicon: disenado para MLX, por lo que el objetivo natural son chips M-series (M2 Pro/Max/Ultra, M3/M4 Max/Ultra) con memoria unificada de 24 GB o superior.
- GPU NVIDIA: al ser formato MLX, no es directamente compatible con CUDA; para NVIDIA habria que usar la version GGUF del modelo base con llama.cpp o vLLM.
- Cabe en GPU consumer: en el ecosistema Apple, si (equipos con 24 GB+ unificados); en NVIDIA consumer, solo mediante la variante GGUF cuantizada.
- Despliegue: MLX (libreria nativa), y para el modelo base variantes GGUF/GSQ-RCO GGUF con llama.cpp u Ollama.
- Latencia y throughput: no disponibles de forma numerica; la model card reporta aceleraciones de hasta x2,4 frente al base en varias tareas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift Inkling 2 Mini (MLX 4-bit) | 26,4B | no disponible | Apache 2.0 | safetensors MLX | Razonamiento comprimido, multimodal |
| Inkling 2 Mini (base) | no disponible | no disponible | no disponible | safetensors, GGUF | Modelo original; mas tokens de pensamiento |
| Alternativas de ~26B multimodal | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

No se dispone de informacion suficiente para comparar con modelos de terceros de la misma categoria; los unicos datos comparables son los del propio modelo base.

## Limitaciones y advertencias

- La cuantizacion 4-bit puede introducir degradacion adicional respecto a BF16; la model card remite los resultados cuantizados a una seccion no incluida en la informacion disponible.
- Formato MLX: no es portable a CUDA sin conversion o uso de variantes GGUF.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de razonamiento; no cuantificado en la informacion.
- Idiomas soportados: no especificados, lo que impide garantizar calidad multilingue.
- Contexto maximo: no disponible, lo que limita la planificacion de cargas con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar el archivo LICENSE enlazado y las condiciones del modelo base de Thinking Machines.
- El modelo base es un derivado de terceros; posibles obligaciones adicionales del modelo original no detalladas.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/ukisai/Swift-Inkling-2-Mini-MLX-4bit
- Modelo base: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Version GGUF: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-GGUF
- Version GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-Inkling-2-GSQ-RCO-GGUF
- Modelo original (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuraciones de evaluacion: https://github.com/UkisAI/Benchmark_configs
- Web del autor: https://ukisai.com
- Pagina de producto: https://ukisai.com/products/swift
- Licencia: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-MLX-4bit/blob/main/LICENSE
