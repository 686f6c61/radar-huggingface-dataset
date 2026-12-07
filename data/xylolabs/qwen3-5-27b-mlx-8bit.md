# Xylolabs/Qwen3.5-27B-MLX-8bit

## Resumen

Qwen3.5-27B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen3.5-27B, publicada por Xylolabs. El modelo base pertenece a la familia Qwen3.5 de Alibaba Qwen y esta disenado para generacion de texto y conversacion. Esta version concreta no es un modelo nuevo, sino una conversion optimizada para ejecutarse sobre Apple Silicon mediante la libreria MLX, con pesos cuantizados de forma afin y escalas en BF16.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de aproximadamente 26.900 millones de parametros en equipos Mac con memoria unificada desde 48 GB, manteniendo una fidelidad muy alta respecto a la referencia BF16. Segun los datos del autor, la cuantizacion de 8 bits alcanza una divergencia KL media de 0,003420 en WikiText-2 y un 98,40% de coincidencia top-1, lo que la situa como una opcion practicamente indistinguible del modelo original en tareas de generacion.

El repositorio ocupa 28,6 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. El autor publica en paralelo una variante de 4 bits (OBS) de 15,49 GB para equipos con menos memoria, lo que configura una pareja de opciones segun el hardware disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 26.895.993.856 (aproximadamente 26,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K segun la tabla de hardware del autor; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | 8 bits afin con grupo de tamano 64 (g=64), normas, escalas y sesgos en BF16; existe variante de 4 bits (OBS) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

Esta publicacion es una cuantizacion, no un entrenamiento. El modelo base Qwen3.5-27B fue desarrollado por Alibaba Qwen; la informacion proporcionada no detalla su arquitectura interna (numero de capas, atencion, posibles componentes MoE o hibridos) ni los datos de entrenamiento, el numero de tokens o las fases de alineacion (RLHF/DPO). Todo ello debe consultarse en la model card del modelo base.

La innovacion tecnica de esta version es el proceso de cuantizacion. El autor aplica cuantizacion afin de 8 bits con grupo de tamano 64, manteniendo normas, escalas y sesgos en BF16. La variante de 4 bits emplea calibracion OBS (Optimal Brain Surgeon) basada en informacion de Hessiano. La evaluacion de fidelidad se realiza comparando la divergencia KL y la coincidencia top-1 frente a la referencia BF16 sobre WikiText-2 y un conjunto de prosa reservada, lo que aporta una medida cuantitativa de la degradacion introducida por la cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.5-27B; no se detallan en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Ejecucion nativa en Apple Silicon mediante MLX, con soporte de contexto de hasta 32K segun la tabla de hardware del autor.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto en equipos con 48 GB o mas de memoria unificada, sin necesidad de conexion a servicios en la nube.
- Prototipado y desarrollo en portatiles Apple: un MacBook Pro con 48 GB puede ejecutar el modelo de 8 bits para pruebas de prompts, evaluacion de respuestas y desarrollo de aplicaciones de texto antes de desplegar en infraestructura mayor.
- Generacion de texto en flujos de trabajo privados: al ejecutarse localmente, permite procesar documentos sensibles sin enviar datos a terceros, con una fidelidad respecto a BF16 del 98,40% top-1 en WikiText-2.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de KL y top-1 frente a BF16 y una variante de 4 bits, lo que lo hace util para estudiar el impacto de la cuantizacion en la calidad de generacion.
- Investigacion en eficiencia de inferencia: sirve como caso de estudio de cuantizacion afin con grupo de 64 y escalas BF16 sobre modelos de aproximadamente 27.000 millones de parametros.
- Despliegue en estaciones de trabajo Mac Studio: con 64, 128 o 256 GB de memoria unificada se puede mantener el modelo cargado con contexto de 32K para tareas de generacion sostenida y experimentacion.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Modelo | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 28,58 GB | 0,003420 | 98,40% | 0,000993 | 98,67% |
| Xylolabs MLX 4-bit (OBS) | 15,49 GB | 0,021178 | 94,28% | 0,022542 | 94,14% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 48 GB para ejecutar la version de 8 bits con contexto de 32K, segun la tabla del autor.
- Equipos compatibles segun el autor: MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra con 48, 64, 128 o 256 GB de memoria unificada.
- Tamano en disco del repositorio: 28,6 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables de forma nativa, ya que el formato MLX esta pensado para Apple Silicon; no se proporcionan datos de despliegue en CUDA.
- Opciones de despliegue: libreria MLX, con el comando `mlx_lm.generate --model Xylolabs/Qwen3.5-27B-MLX-8bit --prompt "Hello"`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Alternativa para menos memoria: la variante de 4 bits ocupa 15,49 GB y podria encajar en equipos con menos memoria unificada, aunque el autor no detalla los requisitos minimos para esa version.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Fidelidad frente a BF16 |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen3.5-27B-MLX-8bit | 26,9 mil millones | 32K | MLX safetensors | Apache 2.0 | KL 0,003420; top-1 98,40% (WikiText-2) |
| Xylolabs/Qwen3.5-27B-MLX-4bit | 26,9 mil millones (cuantizado a 4 bits) | no disponible | MLX safetensors | Apache 2.0 | KL 0,021178; top-1 94,28% (WikiText-2) |
| Qwen/Qwen3.5-27B (BF16) | 26,9 mil millones | no disponible | safetensors | Apache 2.0 | referencia |

No se dispone de datos de benchmarks de tareas ni de comparaciones con cuantizaciones de otros autores (GGUF, AWQ, GPTQ) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 8 bits introduce una degradacion pequena pero no nula: la coincidencia top-1 frente a BF16 es del 98,40% en WikiText-2 y del 98,67% en prosa reservada, por lo que existe una fraccion de tokens generados de forma distinta al modelo original.
- Las metricas de fidelidad publicadas se limitan a WikiText-2 y prosa reservada; no cubren tareas de razonamiento, codigo o matematicas, donde la degradacion podria ser distinta.
- El formato MLX esta orientado a Apple Silicon; no es directamente desplegable en GPU CUDA sin conversion previa.
- No se detallan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion proporcionada; deben consultarse en la model card de Qwen/Qwen3.5-27B.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- El autor no documenta el contexto nativo del modelo base; el valor de 32K aparece asociado a la tabla de hardware, no a una especificacion oficial del modelo.
- El repositorio tiene un numero bajo de descargas (56) y ninguna valoracion, lo que limita la evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Variante de 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks del autor: BENCHMARKS.md (enlazado desde la model card, sin URL absoluta en la informacion disponible)
