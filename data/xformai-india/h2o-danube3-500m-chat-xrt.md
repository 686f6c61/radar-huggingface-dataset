# XformAI-india/h2o-danube3-500m-chat-xrt

## Resumen

XformAI-india/h2o-danube3-500m-chat-xrt es una conversion del modelo h2oai/h2o-danube3-500m-chat al formato propietario `.xrt`, disenado para el runtime de inferencia on-device de XformAI. El modelo subyacente es un transformer de 500 millones de parametros orientado a generacion de texto y conversacion, publicado por H2O.ai bajo licencia Apache 2.0. Esta version no reentrena los pesos: solo los cuantiza y empaqueta en ficheros unicos que incluyen tokenizador y plantilla de chat.

La relevancia de esta ficha radica en su enfoque en despliegue en dispositivos moviles y entornos con recursos limitados. Se ofrecen seis variantes de cuantizacion (de 16 a 3 bits por peso) con tamanos que van de 1028 MB a 270 MB, lo que permite ejecutar el modelo en telefonos como el MediaTek Dimensity 1200 con velocidades declaradas de entre 16 y 37 tokens por segundo. El repositorio ocupa 3,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base h2o-danube3-500m-chat) |
| Parametros totales | 500 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q16, q8, q6, q5, q4, q3 (bits por peso; q3 con calibracion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xrt` (fichero unico con pesos, tokenizador y plantilla de chat) |

## Arquitectura y entrenamiento

El modelo base es h2o-danube3-500m-chat, un transformer de 500 millones de parametros afinado para conversacion. Esta version concreta no ha sido reentrenada: los pesos se convierten directamente desde el checkpoint publicado y solo cambia el numero de bits retenidos por peso en cada fichero `.xrt`. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion es el empaquetado en un unico fichero `.xrt` para el runtime XRT de XformAI, que integra pesos, tokenizador y plantilla de chat. El autor declara una verificacion de fidelidad frente a `transformers`: el pack de 16 bits selecciona el mismo token en 80 de 80 posiciones y el tokenizador produce los mismos tokens en 40 de 40 textos de prueba. La variante de 3 bits se redondea con calibracion.

## Capacidades

- Generacion de texto y conversacion multi-turno (modelo chat).
- Inferencia on-device en telefonos moviles y portatiles.
- Ejecucion en CPU y en GPU movil (Mali-G77 con `--gpu`), con lectura de prompts ligeramente mas rapida en GPU y misma velocidad de escritura.
- Seis niveles de cuantizacion para ajustar tamano y fidelidad.
- Fichero unico autocontenido con tokenizador y plantilla de chat incluidos.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistentes conversacionales offline en movil: el pack q4 (322 MB) o q3 (270 MB) permite ejecutar el modelo en un telefono Dimensity 1200 a 37 tokens/s sin conexion, adecuado para respuestas cortas y tareas de chat basicas.
- Clasificacion y etiquetado de texto en el dispositivo: con q8 (516 MB) y 27 tokens/s se pueden procesar lotes de textos localmente sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Autocompletado y generacion de texto en aplicaciones de escritorio: el pack q16 (1028 MB) ofrece la maxima fidelidad respecto a `transformers` y cabe en portatiles sin GPU dedicada.
- Prototipado rapido de aplicaciones de IA generativa: el fichero unico `.xrt` simplifica el despliegue al incluir tokenizador y plantilla de chat, reduciendo la configuracion necesaria.
- Educacion y demos interactivas: la variante q6 (451 MB) mantiene texto coherente en tareas simples como preguntas factuales ("The capital of France is Paris") en CPU y GPU movil.
- Filtrado y moderacion de contenido en el borde: un modelo de 500M cuantizado a 4-5 bits puede ejecutarse en paralelo a otras tareas en dispositivos con poca memoria para prefiltrar texto antes de enviarlo a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor si reporta metricas de velocidad y fidelidad cualitativa:

| Variante | Bits/peso | Tamano | Velocidad en Dimensity 1200 (4 hilos, CPU) |
|---|---|---|---|
| q16 | 16 | 1028 MB | 16 tokens/s |
| q8 | 8 | 516 MB | 27 tokens/s |
| q6 | 6 | 451 MB | 27 tokens/s |
| q5 | 5 | 386 MB | 27 tokens/s |
| q4 | 4 | 322 MB | 37 tokens/s |
| q3 | 3 | 270 MB | 37 tokens/s |

Fidelidad declarada: 80/80 tokens coincidentes con `transformers` en el pack q16 y 40/40 textos con el mismo tokenizador. En una prueba cualitativa sobre el rio Ganga, las variantes de 16 a 6 bits producen el mismo texto; 5 y 4 bits mantienen coherencia con algunas cifras inventadas; 3 bits confunde el Ganga con el Yamuna.

## Requisitos de hardware

- VRAM/RAM estimada: entre 270 MB (q3) y 1028 MB (q16) para los pesos; hay que sumar la memoria del runtime XRT y del contexto.
- GPU recomendadas: no se especifican GPU de servidor; el autor valida en GPU movil Mali-G77 (Dimensity 1200) con `--gpu`.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1-2 GB de memoria libre, aunque el runtime XRT esta orientado a dispositivos moviles y portatiles.
- Opciones de despliegue: runtime XRT de XformAI (unico runtime documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 16 tokens/s (q16) a 37 tokens/s (q4 y q3) en CPU de Dimensity 1200 con cuatro hilos; en GPU movil la lectura de prompts es algo mas rapida y la escritura igual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| h2o-danube3-500m-chat-xrt (este) | 500M | no disponible | `.xrt` | Apache 2.0 | Hugging Face (0 descargas) |
| h2oai/h2o-danube3-500m-chat | 500M | no disponible | safetensors (formato original) | Apache 2.0 | Hugging Face (modelo base) |
| Qwen2.5-0.5B-Instruct | 500M | 32K (segun documentacion publica del modelo) | safetensors, GGUF | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a un alternativo de tamano similar; no hay datos de benchmarks para establecer diferencias de rendimiento entre ellos en la informacion disponible.

## Limitaciones y advertencias

- El runtime `.xrt` es propietario de XformAI; no hay soporte documentado en ecosistemas estandar como llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- La cuantizacion a 5, 4 y 3 bits introduce errores factuales: el autor reporta cifras inventadas en 5 y 4 bits y confusion de entidades (Ganga/Yamuna) en 3 bits.
- El modelo base es de 500M parametros, por lo que su capacidad de razonamiento y conocimiento factual es limitada en comparacion con modelos mayores.
- No se documentan idiomas soportados; el modelo base esta orientado principalmente a ingles.
- Riesgo de alucinacion inherente a modelos de este tamano, agravado por cuantizaciones agresivas.
- El repositorio tiene 0 descargas y 0 likes, sin validacion comunitaria independiente.
- La licencia Apache 2.0 permite uso comercial, pero el runtime XRT puede tener sus propias condiciones no detalladas en la model card.
- No se especifica la longitud de contexto soportada.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/h2o-danube3-500m-chat-xrt
- Modelo base: https://huggingface.co/h2oai/h2o-danube3-500m-chat
