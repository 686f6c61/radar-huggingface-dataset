# VisualInference/Matilda-Quokka-1-40B-MLX-6bit

## Resumen

Matilda-Quokka-1-40B-MLX-6bit es una conversion cuantizada en 6 bits del modelo de texto Maincode/Matilda-Quokka-1-40B, publicada por VisualInference para su ejecucion en Apple Silicon mediante MLX. El modelo original combina 72 bloques Gated DeltaNet con 24 bloques de atencion completa, una arquitectura hibrida que reduce el coste del estado recurrente frente a un transformer puramente atencional, y soporta tool calling estructurado.

Esta build cuantiza los pesos con grupos afines de 64 en MLX, dejando sin cuantizar el Relay FP32, las proyecciones a/b de DeltaNet, las convoluciones y los parametros de normalizacion. El payload de tensores ocupa 29,71 GiB (6,53 bits por parametro incluyendo metadatos), por lo que esta pensada para equipos Apple con memoria unificada amplia y no para GPUs consumer de VRAM limitada.

La relevancia practica de esta ficha radica en que documenta una variante de cuantizacion concreta con metricas de divergencia KL frente a BF16 y con mediciones de rendimiento en un M5 Max de 36 GiB, lo que permite decidir entre las distintas builds (3-bit Mixed, Agent Mixed, 4-bit, 5-bit, 6-bit y 8-bit) segun el presupuesto de memoria y la sensibilidad de la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 72 bloques Gated DeltaNet y 24 bloques de atencion completa (modelo base) |
| Parametros totales | No disponible (el recuento del repo no esta verificado y no debe inferirse) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens en el modelo upstream; no es una recomendacion de memoria |
| Tipos de cuantizacion | 6-bit MLX affine, grupos de 64; Relay, proyecciones a/b de DeltaNet, convoluciones y normalizacion sin cuantizar |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx, mlx-lm) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida en la que la mayor parte de las capas son bloques Gated DeltaNet, un mecanismo de estado recurrente con compuertas, y solo 24 de los 96 bloques totales son de atencion completa. Esta combinacion busca reducir el coste de la cache KV en contextos largos manteniendo la capacidad de recuperacion de la atencion completa. La conversion MLX aplica el Relay FP32 original despues de la capa 43 (indexada desde cero), y el cargador incluido (quokka.py) es obligatorio para que el port funcione correctamente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La conversion realizada por VisualInference transpone los filtros de convolucion depthwise y pliega los offsets unitarios en las escalas de RMSNorm en FP32, manteniendo tokenizer, plantilla de chat, licencia y avisos originales. Las metricas de cuantizacion se obtuvieron reconstruyendo cada peso empaquetado en BF16 y evaluando con el codigo de Transformers de Maincode, de modo que todas las variantes usaron el mismo runtime de inferencia.

## Capacidades

- Generacion de texto conversacional con plantilla de chat y modo de razonamiento configurable (thinking desactivado, o activado con nivel de esfuerzo bajo).
- Tool calling estructurado con argumentos en forma de diccionario y retorno de resultados mediante el rol `tool`; la model card indica que ambos stop IDs de generacion estan habilitados.
- Razonamiento multi-paso y uso como agente: en las pruebas del autor resolvio una tarea de intervalos solapados, hizo tres llamadas a herramientas con resultados simulados y siguio una ruta renombrada.
- Capacidades basicas de codigo y matematicas verificadas en smoke tests (funcion para fusionar intervalos, problema aritmetico corto).
- Traduccion de saludos a espanol y chino en las pruebas de humo.
- Seguimiento de instrucciones sobre ficheros y seleccion de tests por nombre dentro de un fichero.
- No se declaran capacidades de vision, audio ni otros modalidades.

## Casos de uso

- Agentes de codigo sobre repositorios: el modelo puede mantener sesiones largas con tool calling estructurado y contexto de decenas de miles de tokens; en la simulacion del autor alcanzo 16.522 tokens de sesion con 14 llamadas a herramientas y recordo un identificador de release al final.
- Asistente local en macOS para desarrolladores: al ejecutarse con MLX en Apple Silicon, permite inferencia privada sin salida a la nube, con un consumo de 29,71 GiB de pesos mas cache, adecuado para equipos de 36 GiB o mas.
- Automatizacion de tareas de refactorizacion: la capacidad de seguir rutas renombradas y reintentar objetivos fallidos lo hace util en pipelines que manipulan ficheros y ejecutan tests.
- Generacion y validacion de JSON y llamadas a API: el diagnostico de herramientas del autor muestra una divergencia KL de 0,000108 nats por posicion frente a BF16, lo que indica que la cuantizacion de 6 bits preserva bien la distribucion de salida en tool calling.
- Traduccion y atencion multilingue ligera: aunque no hay lista oficial de idiomas, las pruebas muestran traduccion a espanol y chino, suficiente para tareas de soporte con pocos idiomas.
- Evaluacion comparativa de cuantizaciones: esta build sirve como referencia casi sin perdida (0,000912 de KL corta) para medir el impacto de builds mas agresivas como 3-bit Mixed o Agent Mixed en tareas de agente.
- Razonamiento con presupuesto controlado: la plantilla permite desactivar thinking o fijar `reasoning_effort` bajo, util para entornos donde la latencia importa mas que la profundidad de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo proporciona metricas de fidelidad de cuantizacion frente a BF16 y mediciones de rendimiento en hardware concreto.

| Build MLX | Pesos (GiB) | Bits por peso | KL corta (nats) | KL de herramientas | Acuerdo top-1 en herramientas |
|---|---:|---:|---:|---:|---:|
| 3-bit Mixed | 17,11 | 3,76 | 0,054597 | 0,007247 | 99,5% |
| Agent Mixed | 19,00 | 4,17 | 0,026180 | 0,001857 | 100,0% |
| 4-bit | 20,62 | 4,53 | 0,015411 | 0,001755 | 100,0% |
| 5-bit | 25,17 | 5,53 | 0,003243 | 0,000770 | 99,7% |
| 6-bit | 29,71 | 6,53 | 0,000912 | 0,000108 | 100,0% |
| 8-bit | 38,80 | 8,52 | 0,000300 | 0,000017 | 100,0% |

La KL se mide como divergencia media de vocabulario completo frente a BF16 en nats por posicion muestreada; el acuerdo top-1 indica la frecuencia con la que el token mas probable coincide con BF16 y no es una tasa de exito de tarea. El diagnostico corto usa 136 posiciones de respuestas de codigo, matematicas, Git y JSON; el de herramientas muestrea 384 posiciones de asistente en una sesion de repositorio de 16.522 tokens.

| Cache KV | Contexto final | Asignacion pico MLX | Tokens/s en decodificacion |
|---|---:|---:|---:|
| BF16 | 19.343 | 22,11 GiB | 15,8 |
| 8-bit | 19.343 | 21,31 GiB | 13,7 |

Estas cifras corresponden a la build Agent Mixed en un M5 Max de 36 GiB, con una simulacion codiciosa de seis turnos y thinking desactivado; las tasas excluyen el procesamiento del prompt.

## Requisitos de hardware

- VRAM o memoria unificada para inferencia: el payload de tensores de esta build ocupa 29,71 GiB, a los que hay que sumar el sistema operativo, aplicaciones, cache y buffers temporales.
- Cache de atencion en BF16 a batch 1: 96 KiB por token, es decir, 1,5 GiB a 16.384 tokens y 3 GiB a 32.768 tokens.
- Estado recurrente de DeltaNet: aproximadamente 216 MiB mas buffers de convolucion.
- GPU recomendadas: Apple Silicon con memoria unificada de al menos 36 GiB para esta build de 6 bits; el autor midio en un M5 Max de 36 GiB. Para builds mas ligeras (3-bit Mixed con 17,11 GiB o Agent Mixed con 19 GiB) cabe en equipos de 24-32 GiB.
- No cabe en GPUs consumer de NVIDIA con VRAM estandar (por ejemplo RTX 4090 de 24 GiB) en esta build de 6 bits; requeriria builds mas agresivas o hardware de mayor memoria.
- Opciones de despliegue: MLX-LM en Apple Silicon con `mlx-lm==0.32.2`, `mlx==0.32.5` y `transformers==5.27.1`, usando `trust_remote_code=True` porque el cargador quokka.py es obligatorio. Otros frontends pueden requerir soporte nativo de Quokka. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: en Agent Mixed sobre M5 Max con cache BF16 y 19.343 tokens de contexto se midieron 15,8 tokens/s en decodificacion; con cache de 8 bits, 13,7 tokens/s. No hay cifras publicadas para esta build de 6 bits.
- Los tests de humo de la build se ejecutaron con MLX en NVIDIA H200, pero el uso previsto es Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Matilda-Quokka-1-40B-MLX-6bit | No disponible (base 40B) | 262.144 tokens (upstream) | KL corta 0,000912; 15,8 tok/s en M5 Max (Agent Mixed) | Apache-2.0 | Hugging Face, MLX |
| Matilda-Quokka-1-40B-MLX-4bit | No disponible (base 40B) | 262.144 tokens (upstream) | KL corta 0,015411; 20,62 GiB | Apache-2.0 | Hugging Face, MLX |
| Matilda-Quokka-1-40B-MLX-Agent-Mixed | No disponible (base 40B) | 262.144 tokens (upstream) | KL de herramientas 0,001857; 19,00 GiB | Apache-2.0 | Hugging Face, MLX |
| Maincode/Matilda-Quokka-1-40B (BF16) | No disponible | 262.144 tokens | Referencia BF16 de las metricas KL | Apache-2.0 | Hugging Face, Transformers |

No se dispone de datos de benchmarks de modelos de terceros comparables en la informacion proporcionada, por lo que la comparativa se limita a las variantes de cuantizacion del mismo modelo base.

## Limitaciones y advertencias

- Las pruebas publicadas son smoke tests: no establecen paridad con benchmarks ni fiabilidad sostenida como agente.
- El contexto upstream de 262.144 tokens no es una recomendacion de memoria; en un portatil compartido el autor recomienda empezar con 8K-16K de contexto total y vigilar la presion de memoria.
- El cargador personalizado (quokka.py) es obligatorio por el Relay FP32 tras la capa 43; debe revisarse antes de habilitar codigo remoto, y otros frontends pueden no soportar Quokka de forma nativa.
- La cuantizacion de 6 bits introduce una divergencia pequena pero no nula frente a BF16 (KL corta de 0,000912 nats por posicion); tareas muy sensibles pueden requerir 8-bit.
- El modelo base no declara lista de idiomas; el soporte multilingue solo esta verificado anecdoticamente en espanol y chino.
- No hay informacion sobre sesgos, datos de entrenamiento ni riesgos de alucinacion especificos del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el cargador personalizado deben revisarse para cumplir sus avisos.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parametros no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- El rendimiento medido en M5 Max incluia swap activo del sistema operativo, lo que puede afectar a las tasas de decodificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-6bit
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Revision concreta del modelo base citada en la model card: https://huggingface.co/Maincode/Matilda-Quokka-1-40B/tree/86b1d4e3462822e60f077c1454d501cd24adfb15
- Cargador MLX (quokka.py): https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-6bit/blob/main/quokka.py
- Build 3-bit Mixed: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-3bit-Mixed
- Build Agent Mixed: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-Agent-Mixed
- Build 4-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-4bit
- Build 5-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-5bit
- Build 8-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-8bit
