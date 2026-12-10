# turintech/Spark-X2.6-4B-Artemis-GGUF

## Resumen

Spark-X2.6-4B-Artemis-GGUF es una cuantización de 4 bits del modelo de chat Spark-X2.6-4B de XHToken, producida por TurinTech mediante su pipeline de compresión Artemis. El modelo base es un transformer de 4.112.079.360 parámetros (aproximadamente 4,1 mil millones) orientado a generación de texto conversacional. Esta ficha cubre específicamente la versión GGUF cuantizada, pensada para inferencia local con llama.cpp y Ollama.

La relevancia de esta publicación no reside en el modelo base, sino en la técnica de cuantización: TurinTech presenta un fichero Q4_K_M de 2,62 GB que, según sus mediciones, mantiene una divergencia KL media de 0,0317 nats respecto al original en BF16, frente a los 0,0544 nats del Q4_K_M de bartowski al mismo tamaño. Eso supone un 42 % menos de divergencia sin aumentar el peso del fichero, y un 26 % menos de tamaño con un 27 % menos de divergencia que el Q4_K_M oficial de XHToken (3,54 GB, 0,0434 nats).

El modelo está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial. La información disponible no detalla la longitud de contexto nativa del modelo base ni la composición de su dataset de entrenamiento; los datos de rendimiento se han medido con contexto de 4.096 tokens y modo de razonamiento desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (detalles no disponibles) |
| Parametros totales | 4.112.079.360 (~4,1 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (las pruebas se hicieron con 4.096 tokens) |
| Tipos de cuantizacion | Q4_K_M (fichero principal); el repo incluye variantes adicionales en GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Spark-X2.6-4B de XHToken: la model card de esta cuantizacion no describe el tipo de transformer, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El recuento de parametros confirmado por safetensors es de 4.112.079.360.

La innovacion tecnica documentada pertenece al proceso de cuantizacion, no al entrenamiento. TurinTech aplica su pipeline Artemis, que segun la model card utiliza matrices de importancia (imatrix, presente en los tags del repo) para construir el fichero Q4_K_M. El resultado se evalua con llama-perplexity sobre texto fijo (divergencia KL respecto al BF16) y con llama-bench para velocidad. Las pruebas se realizaron con llama.cpp b12818, decodificacion greedy y el modo de razonamiento desactivado por peticion mediante el parametro de plantilla de chat correspondiente.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a chat.
- Razonamiento aritmetico y resolucion de problemas matematicos de varios pasos (evaluado en GSM8K).
- Razonamiento de sentido comun y cientifico (evaluado en ARC-Challenge).
- Seguimiento de instrucciones verificables (evaluado en IFEval).
- Modo de razonamiento ("thinking") integrado en la plantilla de chat, que puede desactivarse por peticion con `enable_thinking: false`.
- Compatibilidad con endpoints estilo OpenAI a traves de llama-server (`/v1/chat/completions`).
- Soporte de plantilla Jinja (`--jinja`) en llama.cpp.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Cobertura multilingue: no disponible.

## Casos de uso

- Chat local en dispositivo: el fichero Q4_K_M ocupa 2,62 GB y requiere 2,93 GiB de VRAM en llama-server con contexto de 4.096 tokens, o 3,25 GiB en CPU, lo que permite ejecutarlo en portatiles y equipos sin GPU dedicada de gama alta.
- Asistente conversacional embebido en aplicaciones de escritorio o moviles: al caber en memoria de equipos consumer, se puede distribuir como binario junto a la aplicacion y funcionar sin conexion.
- Razonamiento matematico asistido: con 1.187 respuestas correctas de 1.319 en GSM8K (89,99 %), es adecuado para tutoria o verificacion de calculos paso a paso en entornos educativos.
- Respuesta a preguntas de cultura general y ciencia: el 88,21 % de acierto en ARC-Challenge (1.033 de 1.171) lo hace util para bots de FAQ tecnicas o divulgacion.
- Cumplimiento de instrucciones con formato estricto: el 77,45 % en IFEval (419 de 541) permite usarlo en tareas de extraccion o transformacion de texto donde el formato de salida importa.
- Prototipado rapido con API compatible con OpenAI: mediante `llama-server` se expone un endpoint `/v1/chat/completions` que permite sustituir una API en la nube por inferencia local durante el desarrollo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local y bajo licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir de la infraestructura del cliente.

## Benchmarks y rendimiento

Resultados declarados por el autor (TurinTech). Las tareas se midieron con el modo de razonamiento desactivado y decodificacion greedy.

| Benchmark | Metrica | Resultado | Porcentaje |
|---|---|---|---|
| GSM8K (test) | Respuestas correctas | 1.187 de 1.319 | 89,99 % |
| ARC-Challenge (test) | Respuestas correctas | 1.033 de 1.171 | 88,21 % |
| IFEval (train) | Instrucciones seguidas | 419 de 541 | 77,45 % |
| UltraChat 200k (test_sft) | KL ratio | 0,583 | no aplica |

Comparativa de cuantizaciones segun la model card (divergencia KL media respecto al BF16 original, menor es mejor):

| Fichero | Tamano | KL (nats) |
|---|---|---|
| TurinTech Q4_K_M (este) | 2,62 GB | 0,0317 |
| bartowski Q4_K_M | 2,62 GB | 0,0544 |
| XHToken Q4_K_M | 3,54 GB | 0,0434 |
| bartowski Q5_K_M | 3,16 GB | 0,0156 |
| bartowski Q6_K | 3,61 GB | 0,0048 |
| XHToken Q8_0 | 4,38 GB | 0,0012 |
| Original BF16 | 8,23 GB | 0 (referencia) |

Segun el autor, agrupando los tres conjuntos de tareas (3.031 items), este fichero acierta un item mas que el Q4_K_M de bartowski, diferencia dentro del margen de la publicacion; es decir, no hay ganancia medible en tareas frente a esa cuantizacion, solo menor divergencia respecto al original.

## Requisitos de hardware

- VRAM estimada: 2,93 GiB en GPU con llama-server y contexto de 4.096 tokens (medido en DGX Spark); 3,25 GiB en CPU sola.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM efectiva para el fichero Q4_K_M; el autor reporta mediciones en DGX Spark. No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU consumer: si, cabe en practicamente cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, etc.) y en muchos iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (llama-server, probado con build b12818), Ollama (`ollama run hf.co/turintech/Spark-X2.6-4B-Artemis-GGUF:Q4_K_M`). vLLM y TGI no se mencionan; al ser formato GGUF, el soporte en vLLM es limitado.
- Latencia y throughput: no se publican cifras concretas de tokens por segundo en la informacion disponible; el autor indica que la velocidad se midio con llama-bench pero no incluye los valores en el extracto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Artemis (este) | 4,1 B | no disponible | Apache 2.0 | GGUF Q4_K_M 2,62 GB | KL 0,0317 respecto al BF16 |
| Spark-X2.6-4B Q4_K_M (bartowski) | 4,1 B | no disponible | Apache 2.0 | GGUF Q4_K_M 2,62 GB | KL 0,0544; mismo tamano, mayor divergencia |
| Spark-X2.6-4B Q4_K_M (XHToken) | 4,1 B | no disponible | Apache 2.0 | GGUF Q4_K_M 3,54 GB | KL 0,0434; 26 % mas grande |

No se dispone de datos de benchmarks comparativos frente a otros modelos de tamano similar (por ejemplo, familias de 3-4 B de otros desarrolladores) en la informacion proporcionada; la unica comparacion publicada es entre cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- Los benchmarks y la divergencia KL son datos declarados por el autor y marcados como no verificados (`verified: false`) en el model-index; conviene tratarlos como cifras de parte.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- No hay informacion sobre la longitud de contexto nativa; las pruebas se limitaron a 4.096 tokens, por lo que el rendimiento mas alla de esa ventana no esta validado.
- No se especifican los idiomas soportados; el uso en castellano no esta verificado por el autor.
- El modo de razonamiento debe desactivarse por peticion para reproducir los resultados publicados; con el activado, el comportamiento y las cifras pueden diferir.
- Al ser una cuantizacion de 4 bits, existe una perdida inevitable de fidelidad respecto al BF16 (KL de 0,0317 nats); para tareas que requieran maxima precision conviene usar Q6_K o Q8_0.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base XHToken/Spark-X2.6-4B; conviene revisar su LICENSE enlazada.
- El soporte en motores distintos de llama.cpp y Ollama no esta documentado; vLLM y TGI no se mencionan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turintech/Spark-X2.6-4B-Artemis-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Licencia del modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B/blob/main/LICENSE
- Web de TurinTech: https://www.turintech.ai
- Otros modelos de TurinTech: https://huggingface.co/turintech
- Discord de TurinTech: https://discord.gg/5mCDSyU9sT
- LinkedIn de TurinTech: https://www.linkedin.com/company/turintechai
