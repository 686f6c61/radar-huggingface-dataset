# RagingGirlAI/hexadragon-qwen4-35b-a3b-chiseled

## Resumen

hexadragon-qwen4-35b-a3b-chiseled es una distribucion GGUF cuantizada del modelo WarCollarIndustries/Qwen4-35B-A3B-Chiseled, publicada por RagingGirlAI dentro de la serie HexaDragon. Se trata de una build derivada orientada a inferencia local en plataformas Snapdragon (ARM64) con memoria limitada, probada sobre un Lenovo IdeaCentre Mini 01Q8X10 con 32 GB de RAM. El modelo es un Mixture-of-Experts de 35B parametros totales y aproximadamente 3B activos (segun el sufijo A3B), con capacidad de vision (pipeline image-text-to-text) y prediccion multi-token (MTP).

La particularidad de este paquete es su diseno en componentes externos: no es un GGUF monolitico, sino que requiere cargar el modelo principal junto con un n-gram externo en IQ4_NL, un sidecar MTP y un proyector de vision Q8_0. El autor reporta 758 tok/s de prefill y 37,0 tok/s de generacion a 1.024 tokens de prompt en ARM64 bajo Omarchy Linux, con un pico de 24,1 GiB de RAM y soporte de la ventana completa de 131.072 tokens en una maquina de 32 GB.

Su relevancia actual radica en demostrar que un MoE de 35B puede ejecutarse de forma interactiva en hardware de consumo ARM64 sin GPU dedicada, a costa de depender de un motor propietario (HexaDragon Lite) que no esta publicamente distribuido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer con prediccion multi-token (MTP/NextN) y proyector de vision |
| Parametros totales | 20.480.458.752 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | Aproximadamente 3B (segun el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q4_K (expertos enrutados), Q8_0 (matrices restantes y proyector de vision), IQ4_NL (n-gram externo) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF/GGML, dividido en multiples ficheros con componentes externos |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de la familia Qwen4, con ruteo de expertos y una cabeza de prediccion multi-token (MTP/NextN) que permite decodificacion especulativa. La build HexaDragon mantiene los pesos de embedding y de salida (`token_embd.weight` y `output.weight`) dentro del GGUF principal, pero externaliza tres componentes: un n-gram en IQ4_NL de 11,5 GB que se lee bajo demanda desde SSD, un sidecar MTP (1,07 GB en Q4_K o 2,01 GB en Q8_0, nunca ambos) y un proyector de vision Q8_0 de 614 MB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card tampoco detalla innovaciones de atencion ni variantes de arquitectura mas alla del MTP y el uso de n-gram externo para acelerar la decodificacion.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector de vision Q8_0 separado.
- Prediccion multi-token (MTP/NextN) para decodificacion especulativa, con sidecar externo.
- Aceleracion mediante n-gram externo IQ4_NL leido bajo demanda desde SSD.
- Inferencia local en ARM64 sobre Snapdragon (probado en Snapdragon X1-26-100 con NPU Hexagon v73 y GPU Adreno X1-45).
- Soporte de contexto largo de hasta 131.072 tokens.
- Compatibilidad con API estilo OpenAI (`/v1/chat/completions`) a traves del servidor HexaDragon Lite.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente de programacion local: la model card documenta una sesion real con el agente Pi que genero 59.345 tokens de salida en 23 respuestas a 27,16 tok/s efectivos, con contexto final de 80.747 tokens. Es adecuado por su ventana de 131.072 tokens y su rendimiento sostenido en ARM64.
- Generacion de codigo en equipos sin GPU dedicada: con 37 tok/s de generacion y 24 GiB de RAM pico, puede ejecutarse en un mini PC Snapdragon para tareas de autocompletado y refactorizacion.
- Analisis de imagenes en local: el proyector de vision Q8_0 permite describir capturas, diagramas o renders sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Procesamiento de documentos largos en ingles o chino: la ventana completa de 131.072 tokens funciona en 32 GB de RAM, lo que permite resumir o consultar contratos, informes o bases de codigo extensas.
- Prototipado de agentes con contexto persistente: la sesion documentada de 80.747 tokens muestra viabilidad para flujos multi-turno largos, aunque el soporte de tool calling no esta confirmado.
- Inferencia on-device en entornos ARM64: adecuado para despliegues en dispositivos Snapdragon donde no se quiere depender de servicios externos, con la salvedad de requerir el motor HexaDragon Lite.
- Evaluacion comparativa de cuantizaciones MoE: el paquete separa expertos en Q4_K, matrices en Q8_0 y n-gram en IQ4_NL, lo que sirve como referencia para estudiar el impacto de esquemas de cuantizacion mixtos.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Omarchy Linux (ARM64) sobre Lenovo IdeaCentre Mini 01Q8X10 (Snapdragon X1-26-100, 8 nucleos Oryon, 32 GB RAM):

| Prompt (tokens) | Prefill (tok/s) | TTFT (s) | Generacion (tok/s) | Siguiente mensaje 128 tok (s) | Siguiente mensaje 2.048 tok (s) | RAM pico (GiB) |
|---:|---:|---:|---:|---:|---:|---:|
| 512 | 670 | 0,8 | 37,5 | 0,32 | 3,0 | 24,2 |
| 1.024 | 758 | 1,4 | 37,0 | 0,32 | 2,8 | 24,1 |
| 2.048 | 799 | 2,6 | 34,8 | 0,35 | 2,9 | 24,2 |
| 4.096 | 754 | 5,4 | 35,0 | 0,36 | 3,2 | 24,2 |
| 8.192 | 676 | 12,1 | 34,9 | 0,39 | 3,6 | 25,4 |
| 16.384 | 604 | 27,1 | 33,6 | 0,57 | 6,6 | 25,5 |
| 32.768 | 411 | 80 | 33,6 | 0,6 | no disponible | no disponible |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 24,1 GiB de pico con prompt de 1.024 tokens; 25,5 GiB con 16.384 tokens. El repositorio completo ocupa 36,6 GB.
- Componentes en disco: modelo principal 21,2 GB, n-gram IQ4_NL 11,5 GB, MTP Q4_K 1,07 GB (o Q8_0 2,01 GB), proyector de vision 614 MB.
- GPU recomendadas: no se documentan; el caso medido usa CPU ARM64 con NPU Hexagon v73 y GPU Adreno X1-45 sin aceleracion dedicada reportada.
- Cabe en consumer hardware: si, en un mini PC Snapdragon con 32 GB de RAM; no hay datos para GPUs de consumo x86.
- Opciones de despliegue: exclusivamente HexaDragon Lite (motor propietario, no distribuido publicamente). No se declara compatibilidad con llama.cpp estandar, Ollama, vLLM ni TGI.
- Latencia y throughput: 37,0 tok/s de generacion y 758 tok/s de prefill a 1.024 tokens; TTFT de 1,4 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hexadragon-qwen4-35b-a3b-chiseled | 20,48B en metadatos (nombre 35B-A3B) | 131.072 | Apache 2.0 | Pesos publicos; motor no publico | Build ARM64 con componentes externos |
| WarCollarIndustries/Qwen4-35B-A3B-Chiseled | No disponible | No disponible | No disponible | Modelo base en el Hub | Base sin cuantizar de este paquete |
| Alternativas MoE de ~30B con ~3B activos | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion |

No se dispone de informacion suficiente para una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Dependencia critica de HexaDragon Lite, un motor no distribuido publicamente: sin el, el paquete no es cargable en llama.cpp estandar ni en otros runners GGUF.
- Los cuatro componentes (modelo principal, n-gram, un unico MTP y proyector de vision) deben cargarse juntos; no se deben cargar ambos ficheros MTP.
- El n-gram de 11,5 GB se lee bajo demanda desde SSD, por lo que el rendimiento depende de la velocidad del almacenamiento.
- Solo se soportan ingles y chino; no hay datos de rendimiento en castellano.
- No se han publicado benchmarks academicos, por lo que la calidad del modelo no esta verificada de forma independiente.
- Riesgo de alucinacion no cuantificado; no hay informacion sobre sesgos.
- La licencia Apache 2.0 permite uso comercial de los pesos, pero la dependencia de un motor propietario puede condicionar el despliegue en produccion.
- El modelo base es una variante derivada de Qwen4; no se detalla el proceso de entrenamiento ni posibles modificaciones respecto al original.
- Los datos de rendimiento son preliminares (19 de diciembre de 2026) y provienen unicamente del autor.

## Enlaces

- Hugging Face: https://huggingface.co/RagingGirlAI/hexadragon-qwen4-35b-a3b-chiseled
- Modelo base: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled
- Motor HexaDragon Lite: no disponible publicamente (sin repositorio ni descarga)
- Paper, blog o demo adicionales: no disponible
