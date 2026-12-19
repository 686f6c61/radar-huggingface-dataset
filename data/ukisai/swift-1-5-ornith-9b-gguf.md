# ukisai/Swift-1.5-Ornith-9B-GGUF

## Resumen

Swift 1.5 Ornith-9B-GGUF es la distribucion en formato GGUF del modelo Swift 1.5 Ornith 9B, desarrollado por UkisAI como un derivado de razonamiento eficiente del modelo base Ornith-1.5-9B. Se trata de un ajuste post-entrenamiento que reduce el consumo de tokens de razonamiento sin degradar la precision: segun la model card, emplea un 33,1 % menos de tokens de pensamiento (mediana) y obtiene 1,52 puntos porcentuales mas que el modelo base en GPQA-Diamond.

El modelo tiene 9.197.093.888 parametros y se publica bajo licencia Apache 2.0, con un pipeline declarado de image-text-to-text, lo que indica soporte multimodal de imagen y texto. La version GGUF esta cuantizada con llama.cpp y se distribuye para ejecutarse en runtimes compatibles como `llama-server`, lo que facilita su despliegue en entornos locales y en hardware de consumo.

Su relevancia actual radica en la eficiencia de tokens: en tareas de razonamiento de contexto largo, el coste computacional y economico depende directamente del numero de tokens generados, por lo que un modelo que mantiene o mejora la precision reduciendo las trazas de razonamiento es especialmente atractivo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Ornith-1.5-9B; detalles internos no disponibles) |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (multiples niveles; el repo ocupa 49,1 GB en total, niveles concretos no detallados en la informacion disponible) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); existe version en safetensors en ukisai/Swift-1.5-Ornith-9B |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de aproximadamente 9,2 mil millones de parametros, heredada de Ornith-1.5-9B. La informacion disponible no detalla el numero de capas, dimensiones de atencion, mecanismo de atencion ni la longitud de contexto nativa, por lo que estos datos deben considerarse no disponibles.

El entrenamiento de Swift 1.5 se basa en un ajuste post-entrenamiento orientado a la eficiencia de tokens. Segun la model card, el equipo identifico tokens asociados a "sobrepensamiento patologico" y los penalizo sin atacar directamente la longitud del razonamiento, lo que produce trazas de razonamiento mas comprimidas y, segun sus pruebas, menos errores de sobrepensamiento. El dataset de entrenamiento es `ukisai/Qwen3.8-27B-multi-turn-agent-sft`, que no se usa tal cual, sino remuestreado y convertido en entornos de RL. No se especifica el numero total de tokens de entrenamiento ni si se emplearon tecnicas como RLHF o DPO de forma explicita, aunque la mencion a entornos de RL sugiere un componente de aprendizaje por refuerzo.

## Capacidades

- Generacion de texto y razonamiento multi-paso con trazas de pensamiento comprimidas (etiquetas think, segun la model card).
- Razonamiento cientifico y de dominio experto: el modelo reporta 84,51 % en GPQA-Diamond.
- Seguimiento de instrucciones complejas: evaluado en IFBench con 40,47 %.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Conversacion multi-turno, segun la etiqueta `conversational` y el dataset de SFT multi-turno de agentes.
- Compatibilidad con endpoints y runtimes de llama.cpp (`endpoints_compatible`, `llama.cpp`).
- Eficiencia de tokens en modo razonamiento, con reducciones de entre el 25,2 % y el 33,1 % en tokens medios y medianos segun benchmark.
- Soporte de tool calling y agentes: no confirmado explicitamente en la informacion disponible, aunque el dataset de entrenamiento es de agentes multi-turno.

## Casos de uso

- Razonamiento cientifico asistido: el modelo puede resolver preguntas de nivel experto (GPQA-Diamond) con trazas de razonamiento mas cortas, lo que reduce el coste por consulta en aplicaciones de analisis tecnico o educativo.
- Agentes conversacionales multi-turno: su entrenamiento sobre un dataset de SFT de agentes multi-turno lo hace adecuado para asistentes que mantienen estado a lo largo de varias interacciones, siempre que se valide la longitud de contexto real en el runtime.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con GPU de consumo, lo que permite prototipar asistentes privados sin depender de la nube.
- Evaluacion de eficiencia de razonamiento: investigadores que estudian sobrepensamiento pueden usar Swift 1.5 como referencia de un modelo ajustado para reducir tokens de pensamiento manteniendo precision.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o formularios combinados con instrucciones textuales.
- Generacion de codigo y tareas de instrucciones complejas: aunque no hay benchmarks de codigo en la informacion disponible, el modelo puede usarse en pipelines de asistencia a programadores, con la cautela de validar su rendimiento en HumanEval o similares antes de produccion.
- Backend de bajo coste en produccion: la reduccion de tokens de razonamiento disminuye la latencia y el gasto en APIs de inferencia cuando el modelo se sirve con vLLM o llama-server.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan Swift 1.5 con el modelo base Ornith-1.5-9B bajo los mismos protocolos de evaluacion:

| Benchmark | Base | Swift 1.5 | Tokens medios base | Tokens medios Swift 1.5 | Reduccion media | Reduccion mediana |
|---|---|---|---|---|---|---|
| GPQA-Diamond | 83,00 % | 84,51 % | 15.760 | 11.782 | -25,2 % | -33,1 % |
| IFBench | 42,60 % | 40,47 % | 13.409 | 10.790 | No disponible en el extracto | No disponible en el extracto |

El extracto de la model card se interrumpe tras la fila de IFBench, por lo que no se dispone de mas resultados. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks multimodales.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9,2 B de parametros, una cuantizacion Q4_K_M ronda los 5,5-6 GB de pesos; Q8_0 alrededor de 9,5-10 GB; y FP16 en torno a 18,4 GB. Estas cifras son estimaciones basadas en el tamano del modelo, no datos publicados por el autor.
- GPU recomendadas: para cuantizaciones de 4 bits, una RTX 3060 de 12 GB o superior es suficiente; para Q8_0 se recomienda una RTX 4090 (24 GB) o una A10/A100; para FP16, A100 40 GB o H100.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB para cuantizaciones bajas y 24 GB para cuantizaciones altas.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, LM Studio y otros runtimes compatibles con GGUF; para la version safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift 1.5 Ornith 9B (GGUF) | 9,2 B | No disponible | GPQA-Diamond 84,51 %; IFBench 40,47 % | Apache 2.0 | Hugging Face (GGUF y safetensors) |
| Ornith-1.5-9B (base) | 9 B (aproximado) | No disponible | GPQA-Diamond 83,00 %; IFBench 42,60 % | No disponible | Hugging Face |
| Alternativas de 9 B de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa mas directa es con su propio modelo base: Swift 1.5 mejora GPQA-Diamond en 1,52 pp y reduce tokens de razonamiento, pero retrocede 2,13 pp en IFBench. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un derivado de un modelo base, hereda los sesgos de este, que no se documentan.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; en tareas de razonamiento cientifico y agentes, debe validarse con evaluaciones propias.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide garantizar su uso en escenarios multilingues o de contexto muy largo sin pruebas previas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; debe conservarse el aviso de licencia.
- Caveats para produccion: el modelo se etiqueta como `experimental`; el repo GGUF ocupa 49,1 GB, por lo que conviene descargar solo el nivel de cuantizacion necesario; la model card no detalla los niveles de cuantizacion incluidos ni sus nombres exactos.
- Regresion en seguimiento de instrucciones: IFBench baja de 42,60 % a 40,47 % respecto al base, por lo que en tareas de instrucciones complejas puede requerir ajuste de prompts.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ukisai/Swift-1.5-Ornith-9B-GGUF
- Modelo base en safetensors: https://huggingface.co/ukisai/Swift-1.5-Ornith-9B
- Modelo fundacional: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/ukisai/Qwen3.8-27B-multi-turn-agent-sft
- Web del autor: https://ukisai.com
- Pagina de producto: https://ukisai.com/products/swift
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Ornith-9B-GGUF/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
