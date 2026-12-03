# Scarick2003buffalo/echogo_4b

## Resumen

echogo_4b es un ajuste fino de Qwen/Qwen3-4B especializado en la generacion de explicaciones en chino sobre partidas de Go (weiqi/baduk). Lo desarrolla el usuario Scarick2003buffalo y forma parte del proyecto EchoGo (弈秋), una aplicacion de escritorio que analiza partidas con KataGo y presenta comentarios en lenguaje natural. El modelo recibe como entrada el tablero previo a una jugada, hechos estructurados extraidos del analisis de KataGo (diferencia de puntos, variantes recomendadas, capturas de grupos) y contexto adicional, y devuelve una explicacion en chino con referencias a esos hechos.

El modelo resuelve un problema muy concreto: traducir la salida numerica de un motor de Go a prosa comprensible para jugadores. No es un modelo generalista, sino un componente de un pipeline mayor en el que la calidad del analisis subyacente condiciona la calidad de la explicacion. Con 4.022 millones de parametros y una ventana de contexto de 4.096 tokens declarada en su receta de despliegue, esta pensado para ejecutarse localmente en hardware de consumo.

Su relevancia actual radica en dos factores. Primero, demuestra que un modelo de 4B puede especializarse en una tarea de dominio estrecho con un coste de inferencia bajo: segun las mediciones del autor, el GGUF Q5_K_M (2,89 GB) corre en un Apple M4 con 16 GiB de memoria unificada a 6,7 tokens/s y un pico de 4,33 GiB de RSS. Segundo, usa una licencia Apache 2.0 heredada de Qwen3-4B, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (configuracion de despliegue documentada); el modelo base Qwen3-4B soporta hasta 32.768 tokens nativos, pero la model card no confirma el contexto efectivo tras el ajuste |
| Tipos de cuantizacion | GGUF Q5_K_M (unico publicado en el repo); pesos BF16 en safetensors |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y embeddings rotatorios. Qwen3-4B incorpora un modo de razonamiento explicito mediante etiquetas think que puede activarse o desactivarse por peticion; en echogo_4b la receta de despliegue desactiva ese modo (`enable_thinking=false`) y usa decodificacion greedy, lo que indica que el ajuste se oriento hacia respuestas directas y deterministas en lugar de cadenas de razonamiento largas.

La model card no detalla el volumen ni la composicion del dataset de ajuste, ni si se emplearon tecnicas de RLHF o DPO. Lo que si describe es el formato de entrada: un tablero codificado con X/O para las piedras, @ para la jugada real y A/B para puntos de referencia, acompanado de hechos estructurados extraidos de KataGo. El modelo fue entrenado para citar esos hechos en su explicacion, de modo que el texto generado sea verificable contra la entrada. No se documentan innovaciones de inferencia como decodificacion especulativa; el rendimiento medido corresponde a llama.cpp con backend Metal.

## Capacidades

- Generacion de explicaciones en chino sobre jugadas de Go, integrando tablero y hechos de analisis de KataGo.
- Citacion de hechos estructurados (diferencia de puntos, variantes, capturas de grupos) dentro del texto generado.
- Conversacion multi-turno mediante plantilla de chat compatible con `apply_chat_template` y con la API de llama.cpp (`--jinja`).
- Comprension de una representacion textual especifica del tablero (X/O/@/A/B) definida por el autor.
- Inferencia local offline una vez descargado el GGUF.
- No se documentan capacidades de codigo, matematicas generales, vision, audio, tool calling ni agentes multi-paso; el ajuste esta acotado al dominio del Go.

## Casos de uso

- Comentario de partidas en la aplicacion EchoGo: el modelo recibe el tablero y el analisis de KataGo y produce la explicacion que el usuario lee en la interfaz; es su caso de uso principal y el que la model card documenta con un ejemplo completo.
- Revision de partidas propias por jugadores aficionados: al integrarse en un visor local, permite estudiar por que una jugada pierde puntos sin depender de servicios en la nube, gracias a que el GGUF de 2,89 GB corre en un portatil con 16 GiB.
- Ensenanza de Go en chino: el modelo puede generar explicaciones didacticas de movimientos y areas, utiles para materiales de formacion o para tutores que preparan apuntes.
- Analisis por lotes de partidas: el script de ejemplo permite procesar posiciones de forma secuencial con decodificacion greedy; con 18,5 s por explicacion en M4, sirve para generar comentarios de un repertorio sin intervencion manual.
- Prototipado de asistentes de dominio: el patron (hechos estructurados del motor + LLM que los verbaliza) es reutilizable para otros juegos o dominios con motores de analisis, tomando echogo_4b como referencia de diseno.
- Despliegue en entornos sin GPU dedicada: al funcionar con llama.cpp y Metal en Apple Silicon, encaja en estaciones de trabajo de oficina o portatiles donde no hay A100 ni H100 disponibles.
- Integracion via API compatible con OpenAI: el servidor de llama.cpp expone `/v1/chat/completions`, lo que permite conectarlo a clientes existentes sin adaptadores adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). El autor unicamente reporta mediciones de inferencia en hardware concreto:

| Metrica | Valor | Condiciones |
|---|---|---|
| Hardware | Apple M4, 16 GiB memoria unificada | llama.cpp b7370, backend Metal |
| Cuantizacion | Q5_K_M (2,89 GB) | 12 partidas, 12 posiciones |
| Tokens de entrada (mediana) | ~1.003 | por peticion |
| Tiempo hasta primer texto (mediana) | 9,6 s | tras carga del modelo |
| Tiempo total por explicacion | 18,5 s | mediana |
| Velocidad de decodificacion | 6,7 tokens/s | greedy, thinking desactivado |
| Memoria pico (RSS) | 4,33 GiB | con transferencias en segundo plano y swapping |

## Requisitos de hardware

- VRAM/RAM para BF16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica requiere una GPU con 12-16 GB o descarga en CPU.
- VRAM/RAM para GGUF Q5_K_M: 2,89 GB de pesos; el autor midio 4,33 GiB de RSS en un M4 de 16 GiB con carga concurrente.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas para el GGUF (RTX 3060/4060 en adelante); para BF16, RTX 4090, A100 o H100. En Apple Silicon funciona con memoria unificada desde 16 GiB.
- Cabe en GPU consumer: si, con la cuantizacion Q5_K_M; el BF16 completo es ajustado en tarjetas de 8 GB.
- Opciones de despliegue: llama.cpp (documentado, con backend Metal), Transformers con `device_map="auto"` (documentado), y por compatibilidad de formato GGUF y API OpenAI, tambien Ollama o servidores derivados de llama.cpp; vLLM y TGI no estan documentados por el autor.
- Latencia y throughput: 6,7 tokens/s y 18,5 s por explicacion de ~400 tokens en M4; en GPU dedicada se espera mayor throughput, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos directamente comparables (ajustes de LLM para comentario de Go). La comparacion mas util es con el modelo base del que deriva:

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| echogo_4b | 4.022 M | 4.096 (despliegue documentado) | Apache 2.0 | Comentario de Go en chino | Hugging Face, safetensors + GGUF |
| Qwen/Qwen3-4B | ~4.000 M | 32.768 nativo (segun model card de Qwen) | Apache 2.0 | Proposito general, multilingue | Hugging Face |
| Alternativas especializadas en Go | no disponible | no disponible | no disponible | no disponible | no disponible |

Frente a Qwen3-4B, echogo_4b pierde generalidad y multilingueismo a cambio de adherencia al formato de entrada de EchoGo y de un tono de comentarista en chino. No hay datos publicos que permitan comparar su calidad de explicacion con la del modelo base sin ajuste.

## Limitaciones y advertencias

- El autor advierte que el modelo confunde ocasionalmente el color de las piedras, el orden de las jugadas, las tecnicas o la valoracion de areas; las marcas de cita sirven para contrastar el texto con la entrada, no para garantizar su correccion.
- Depende criticamente de la calidad del analisis de KataGo: si los hechos de entrada son erroneos o incompletos, la explicacion hereda esos errores.
- Solo esta entrenado y evaluado en chino; no hay evidencia de comportamiento correcto en castellano u otros idiomas.
- La ventana de contexto documentada para despliegue es de 4.096 tokens, inferior al contexto nativo de Qwen3-4B; entradas con muchas variantes o historial largo pueden truncarse.
- El ajuste esta acotado al dominio del Go; no debe usarse como modelo generalista de texto, codigo o razonamiento.
- No se documentan sesgos especificos, pero al derivar de Qwen3-4B puede arrastrar los del modelo base en materia de estilo y sesgos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad del ajuste; conviene validar las explicaciones en produccion.
- El repositorio tiene 868 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scarick2003buffalo/echogo_4b
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Aplicacion EchoGo (弈秋): https://yiqiu-go.github.io
- Codigo fuente de EchoGo: https://github.com/yiqiu-go/yiqiu-go.github.io
