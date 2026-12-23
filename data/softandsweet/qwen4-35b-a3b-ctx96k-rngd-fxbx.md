# softandsweet/qwen4-35b-a3b-ctx96k-rngd-fxbx

## Resumen

`softandsweet/qwen4-35b-a3b-ctx96k-rngd-fxbx` es un paquete de inferencia empaquetado en formato `.fxbx` que permite ejecutar el modelo de generacion de texto Qwen4-35B-A3B sobre una unica tarjeta Furiosa RNGD (NPU). El modelo original es de Qwen y se distribuye bajo licencia Apache 2.0; este repositorio no contiene los pesos, sino los kernels compilados, el tokenizador y el codigo necesario para descargar y convertir el checkpoint original en el primer arranque.

La arquitectura subyacente es un transformer MoE (Mixture of Experts) de 40 capas con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El paquete limita la ventana de contexto a 98.304 tokens (entrada mas salida), inferior al limite del modelo original, y no incluye vision ni MTP (multi-token prediction). Su relevancia radica en que demuestra la portabilidad de un modelo MoE de gran tamano a aceleradores NPU especificos, con cuantizacion int8 en pesos y KV en FP8, algo poco habitual en el ecosistema open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 8 expertos activos por token) |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura A3B) |
| Parametros activos | 3.000 millones (aproximado) |
| Longitud de contexto | 98.304 tokens (entrada + salida combinadas) |
| Tipos de cuantizacion | Pesos int8, activaciones bf16, KV de atencion completa en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (paquete y modelo original) |
| Formato de pesos | `.fxbx` (35 MB de codigo y kernels; pesos descargados y convertidos en el primer arranque, ~34 GB en cache) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas MoE: de un conjunto de expertos por capa se seleccionan 8 por token, lo que reduce el coste computacional a unos 3.000 millones de parametros activos. El paquete `.fxbx` cuantiza los pesos de los expertos, las proyecciones de atencion y `lm_head` a int8, mantiene las activaciones en bf16 y almacena la KV cache de la atencion completa en FP8. No se incluyen modulos de vision ni MTP.

El entrenamiento del modelo original no se detalla en la informacion disponible. Si se menciona que el modelo original genera razonamiento antes de la respuesta (etiquetas think) y que el paquete expone parametros como `reasoning_effort`. La innovacion tecnica del paquete es la compilacion de kernels para Furiosa RNGD y la reutilizacion de prefijos en cache (un prefijo de 2.143 tokens reduce el tiempo de 39 s a 0,24 s). La version `ctx96k-0.3` mueve el calculo de seleccion de bloques QSA a CPU y calcula PLE en bf16, con lo que reduce la latencia de generacion de 18 ms a 14,5 ms por token en conversaciones cortas.

## Capacidades

- Generacion de texto con modo de razonamiento previo a la respuesta (etiquetas think).
- Soporte de tool calling / function calling con fxbx 0.10.22 o superior.
- Parametros de muestreo: `temperature`, `top_p`, `top_k`, `seed` y `reasoning_effort`; por defecto decodificacion voraz.
- Streaming de respuestas y campo `usage`.
- Reutilizacion de prefijos en cache para conversaciones con historial comun.
- Capacidades multilingues: no disponibles en la documentacion; el autor indica que no ha evaluado calidad en coreano ni en codigo.
- No soporta: vision, audio, embeddings, JSON mode, penalizaciones, logprobs, `n>1` ni seleccion forzada de herramientas.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 98.304 tokens de contexto combinado, suficiente para historiales largos o documentacion de producto adjunta, con reutilizacion de prefijos que acelera las peticiones sucesivas sobre el mismo hilo.
- Generacion de codigo con razonamiento: el modelo produce un bloque de razonamiento antes de la respuesta y expone `reasoning_effort` para controlar la profundidad; se puede integrar en pipelines de revision de codigo donde el contexto de varios ficheros quepa en la ventana.
- Asistente de analisis documental: con 98.000 tokens de entrada es posible cargar informes extensos y hacer preguntas sobre ellos; el autor verifico aciertos de recuperacion tipo needle en contextos de 5.000 a 14.000 tokens y en uno de 37.000 tokens.
- Servicio interno de chat sobre NPU: el paquete expone un servidor compatible con la API OpenAI (`fxbx serve`), lo que permite sustituir un backend GPU por una RNGD sin reescribir el cliente.
- Agentes con tool calling: el soporte de function calling y de razonamiento multi-paso permite construir agentes que consulten APIs externas, aunque el autor no ha verificado la precision de las llamadas a herramientas.
- Prototipado en entornos con aceleradores Furiosa: util para equipos que ya disponen de RNGD y quieren evaluar un MoE de 35.000 millones sin montar infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aporta mediciones internas de fidelidad frente al modelo original y de velocidad:

| Metrica | Valor |
|---|---|
| Coincidencia de siguiente token (1.a posicion) frente al original bf16 | 97,2 % en 393 posiciones |
| KL media frente al original bf16 | 0,0197 |
| NLL (original / paquete) | 0,881 / 0,866 |
| Preprocesado de prompt (512 / 1.600 / 4.096 / 34.000 tokens) | 2,6 / 7,4 / 21,6 / 175,8 s |
| Generacion por token (ctx96k-0.3, conversacion corta) | ~14,5 ms |
| Generacion por token (ctx96k-0.3, contexto de 3.500 tokens) | ~20 ms |
| Prefijo de 2.143 tokens con cache | 39 s -> 0,24 s |
| Recuperacion needle (5k-14k tokens) | 6/6 |
| Recuperacion needle (37k tokens) | correcta |

Todas las comparaciones son frente a versiones previas del propio paquete o al modelo original en CPU, no frente a terceros.

## Requisitos de hardware

- NPU Furiosa RNGD, una unica tarjeta; no se ha verificado ningun otro tipo de acelerador.
- SDK requerido: 2026.4.0; runtime fxbx 0.10.22 o superior (se recomienda 0.10.24).
- Descarga inicial de ~114 GB desde el repositorio original y ~34 GB de cache convertida; el primer arranque tardo unos 20 minutos con los ficheros n-gram ya descargados.
- No cabe en GPU de consumo: el modelo es de 35.000 millones de parametros y el paquete esta compilado exclusivamente para RNGD.
- Despliegue mediante `fxbx serve` con API compatible con OpenAI; procesa una peticion a la vez.
- Latencia de generacion de ~14,5 a 20 ms por token segun longitud de contexto; el primer prompt largo tarda de forma proporcional a su longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen4-35b-a3b-ctx96k-rngd-fxbx | 35B totales / ~3B activos | 98.304 tokens | Apache 2.0 | Hugging Face, solo NPU Furiosa RNGD |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / ~3B activos | superior a 98.304 tokens segun el autor | Apache 2.0 | Hugging Face, GPU/CPU |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de terceros no esta disponible en la informacion proporcionada. El autor solo compara el paquete con el modelo original y con versiones anteriores del propio paquete.

## Limitaciones y advertencias

- El paquete no ha sido verificado como inferencia NPU en el propio repositorio ("Not NPU inference verification"); hay que revisar todas las licencias incluidas.
- No se ha evaluado la calidad en coreano ni en generacion de codigo, ni la precision en razonamiento y tool calling de la version `ctx96k-0.3`.
- El tokenizador proviene de `tokenizer-compat/` del repositorio original; segun el autor, secuencias como las etiquetas think dentro de mensajes de usuario pueden tokenizarse de forma distinta al tokenizador dedicado.
- La seleccion de bloques QSA en CPU hace que algunos bloques frontera cambien, lo que puede desviar la generacion libre hacia frases distintas.
- Una sola peticion concurrente; sin soporte de `n>1`, penalizaciones, logprobs, JSON mode, vision, audio, embeddings ni seleccion forzada de herramientas.
- Si `max_tokens` se agota durante el razonamiento, el campo `content` queda vacio; en fxbx 0.10.22 el limite por defecto es 4.096 tokens y en versiones anteriores 32.
- En versiones de fxbx inferiores a 0.10.11, una peticion que excede el limite de contexto deja el servidor sin modelo.
- Riesgo de alucinacion no cuantificado; el autor no ha publicado evaluaciones de sesgo ni de robustez.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los componentes incluidos deben revisarse individualmente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/softandsweet/qwen4-35b-a3b-ctx96k-rngd-fxbx
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B (revision 849378c8db0d4537b7c6731738147378729d8920)
- Codigo de portabilidad y notas: https://github.com/smallstep-zzz/FuryLab/tree/main/qwen4-35b-a3b
- Runtime fxbx: https://github.com/smallstep-zzz/fxbX
