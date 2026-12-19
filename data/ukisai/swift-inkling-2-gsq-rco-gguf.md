# ukisai/Swift-Inkling-2-GSQ-RCO-GGUF

## Resumen

Swift-Inkling-2-GSQ-RCO-GGUF es la version cuantizada en formato GGUF del modelo Swift-Inkling-2-Mini, publicado por el usuario ukisai en Hugging Face. Se trata de una variante derivada de Inkling-2-Mini (de Thinking Machines) orientada a razonamiento eficiente en tokens: segun la model card, reduce el numero de tokens de "thinking" en un 58,6 % manteniendo una perdida de rendimiento inferior al 1 %, lo que se traduce en una aceleracion de hasta x2,4 en varias tareas.

El modelo cuenta con aproximadamente 26.070 millones de parametros segun los metadatos del Hub y se distribuye en cuantizaciones GGUF de precision mixta (GSQ-RCO), pensadas para su uso con llama.cpp y entornos compatibles con endpoints. La cuantizacion GSQ-RCO se construye a partir de las asignaciones por tensor y los tensores GSQ-RCO de la publicacion de ISTA-DASLab.

Su relevancia actual radica en la combinacion de un modelo de razonamiento de tamano medio-grande con una cuantizacion optimizada para despliegue local y en servidor, bajo licencia Apache 2.0, lo que facilita su adopcion en entornos de produccion que requieren trazas de razonamiento mas cortas y menor coste de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de Inkling-2-Mini; no se detalla en la informacion proporcionada) |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de precision mixta (GSQ-RCO, con asignaciones por tensor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, etc.). Lo que si se documenta es el enfoque de entrenamiento de Swift-Inkling-2-Mini: se identificaron los tokens vinculados a "overthinking" patologico y se penalizaron sin recompensar directamente una longitud de razonamiento mas corta. Con esa premisa se entreno un modelo que despues actuo como profesor en una destilacion on-policy contextual, logrando trazas de razonamiento comprimidas manteniendo la precision.

Como resultado, la model card reporta un 58,6 % menos de tokens de thinking, una perdida inferior al 1 % respecto al modelo base Inkling-2-Mini y una aceleracion de x2,4 en varias tareas, ademas de una reduccion de errores de sobrepensamiento (bucles de razonamiento sin salida). La version GSQ-RCO aqui presentada aplica cuantizacion de precision mixta sobre esas asignaciones por tensor, reutilizando los tensores GSQ-RCO de ISTA-DASLab.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Razonamiento con modo de "thinking" eficiente en tokens (etiquetas think), con trazas mas cortas que el modelo base.
- Razonamiento multi-paso y resolucion de problemas de codigo (la demo de la model card usa un prompt de LiveCodeBench v6).
- Reduccion de bucles de razonamiento sin salida (overthinking) segun las pruebas del autor.
- Compatible con endpoints y con llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento en produccion con coste reducido: al generar trazas de thinking un 58,6 % mas cortas, el modelo reduce el numero de tokens facturados por consulta en tareas de razonamiento, lo que lo hace adecuado para servicios con alto volumen de peticiones.
- Asistentes de programacion: la demo con LiveCodeBench v6 y el enfoque en razonamiento eficiente lo hacen util para generar y revisar codigo en entornos de desarrollo integrados, donde la latencia de la traza de razonamiento afecta a la experiencia.
- Despliegue local con llama.cpp: al distribuirse en GGUF de precision mixta, puede ejecutarse en estaciones de trabajo y servidores sin depender de infraestructura propietaria, integrandose en herramientas compatibles con GGUF.
- Pipelines de agentes con presupuesto de tokens limitado: la reduccion de tokens de razonamiento y de bucles sin salida disminuye el riesgo de agotar el presupuesto de contexto en tareas multi-paso.
- Evaluacion comparativa de metodos de razonamiento eficiente: investigadores pueden usar esta variante para reproducir los protocolos de evaluacion del autor (disponibles en el repositorio Benchmark_configs) y comparar contra el modelo base.
- Servicios compatibles con endpoints: la etiqueta endpoints_compatible indica que puede integrarse en plataformas de inferencia gestionada que aceptan modelos GGUF.

## Benchmarks y rendimiento

La model card menciona una tabla de benchmarks comparando Inkling 2 Mini base con Swift Inkling 2 Mini (medias de cinco semillas, resultados en BF16 y cuantizados), pero los valores numericos concretos no estan disponibles en la informacion proporcionada. Los unicos datos cuantitativos explicitos son:

| Metrica | Valor reportado |
|---|---|
| Reduccion de tokens de thinking | 58,6 % menos |
| Perdida de rendimiento | < 1 % |
| Aceleracion en varias tareas | x2,4 |

No se han publicado en la informacion disponible los valores por benchmark (MMLU, HumanEval, GSM8K, etc.) ni los resultados de la version cuantizada GSQ-RCO.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con ~26.070 millones de parametros, la huella depende de la cuantizacion elegida dentro del repositorio (106,5 GB en total, que incluye varias cuantizaciones).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; depende del nivel de cuantizacion seleccionado.
- Opciones de despliegue: llama.cpp (formato GGUF) y entornos compatibles con endpoints.
- Latencia y throughput: no disponibles; la model card solo reporta una aceleracion de x2,4 en varias tareas respecto al modelo base, atribuida a la reduccion de tokens de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Inkling-2-GSQ-RCO-GGUF | ~26,07 mil millones | no disponible | Apache 2.0 | GGUF (GSQ-RCO) | Variante cuantizada de Swift-Inkling-2-Mini |
| Swift-Inkling-2-Mini | no disponible | no disponible | Apache 2.0 | Safetensors / GGUF | Modelo base de esta cuantizacion; razonamiento eficiente en tokens |
| Inkling-2-Mini (Thinking Machines) | no disponible | no disponible | no disponible | no disponible | Modelo original del que deriva Swift-Inkling-2-Mini |

No se dispone de datos de rendimiento numericos de estos modelos en la informacion proporcionada para realizar una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo de razonamiento, requiere verificacion en produccion.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio y las condiciones del modelo base Inkling-2-Mini de Thinking Machines, cuya licencia no se detalla aqui.
- La cuantizacion GGUF de precision mixta puede introducir degradaciones adicionales respecto a los resultados BF16 reportados; la model card indica que los resultados cuantizados estan en una seccion separada no incluida en la informacion disponible.
- El repositorio ocupa 106,5 GB, por lo que la descarga completa es pesada; conviene seleccionar solo el archivo de cuantizacion necesario.
- Los datos de evaluacion del autor se basan en sus propios protocolos y medias de cinco semillas; no son directamente comparables con resultados de terceros sin replicar dichos protocolos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ukisai/Swift-Inkling-2-GSQ-RCO-GGUF
- Modelo base en safetensors: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- GGUF del modelo base: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-GGUF
- Publicacion GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Modelo original Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Web del autor: https://ukisai.com
- Pagina de producto Swift: https://ukisai.com/products/swift
- Protocolos de evaluacion: https://github.com/UkisAI/Benchmark_configs
- Licencia: https://huggingface.co/ukisai/Swift-Inkling-2-GSQ-RCO-GGUF/blob/main/LICENSE
- Articulos referenciados en tags: arXiv:2604.18556 y arXiv:2605.00649
