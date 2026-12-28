# NeuR0mancR/Neural-v1.1-24B-GGUF

## Resumen
Neural-v1.1-24B-GGUF es la version cuantizada del modelo NeuR0mancR/Neural-v1.1-24B, un modelo de 23,57 mil millones de parametros orientado a conversacion, roleplay y escritura creativa, con tag de Mistral en los metadatos que apunta a una base de arquitectura tipo transformer decoder-only. Lo publica el usuario NeuR0mancR y el repositorio proporciona exclusivamente pesos en formato GGUF, con seis niveles de cuantizacion (IQ3_XS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0), incluida la matriz de importancia (imatrix) empleada en las cuantizaciones de IQ3_XS a Q5_K_M.

La relevancia de esta publicacion es practica: facilita ejecutar un modelo de ~24B con llama.cpp en hardware de consumo, con metricas de fidelidad frente a los pesos bf16 en wikitext-2 (KLD, coincidencia de top token y perplejidad relativa). La model card del repositorio no documenta arquitectura, longitud de contexto, datos de entrenamiento ni resultados de benchmarks, por lo que esos campos se marcan como no disponibles.

El modelo declara soporte de ingles y frances, licencia Apache 2.0 y una plantilla de chat con tokens de tool calling, lo que indica capacidad de function calling mediada por la plantilla integrada en el GGUF.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (tag "mistral" en metadatos; se infiere transformer decoder-only) |
| Parametros totales | 23.572.403.200 (23,57B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea `-c 32768`) |
| Tipos de cuantizacion | IQ3_XS (atencion y salida en Q6_K), IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`; cuantizacion con imatrix en IQ3_XS–Q5_K_M) |

## Arquitectura y entrenamiento
La model card de este repositorio no describe la arquitectura interna ni el proceso de entrenamiento. Los unicos datos tecnicos son los metadatos de Hugging Face (tag "mistral", 23.572.403.200 parametros de pesos completos, modelo base NeuR0mancR/Neural-v1.1-24B) y las metricas de cuantizacion. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

El trabajo tecnico documentado se centra en la cuantizacion. Las versiones IQ3_XS a Q5_K_M se generaron con una matriz de importancia (imatrix), incluida en el repositorio para recalibrar otras cuantizaciones; Q6_K y Q8_0 son cuantizaciones estaticas. En IQ3_XS se mantienen todos los tensores de atencion y el tensor de salida en Q6_K: frente a un IQ3_XS estandar con la misma imatrix, el KLD baja de 0.151 a 0.114 a cambio de 1,7 GB adicionales (11 GB frente a 9,3 GB). Las metricas se midieron frente al GGUF bf16 sobre wikitext-2 (50 fragmentos de 512 tokens), un texto no empleado en la calibracion.

## Capacidades
- Generacion de texto conversacional y narrativo, con enfasis en roleplay y escritura creativa segun los tags del repositorio.
- Conversation multi-turno mediante la plantilla de chat incluida en el GGUF.
- Tool calling / function calling: la plantilla incluye tokens de llamada a herramientas reparados; se recomienda `--jinja` en llama.cpp.
- Multilingue limitado a ingles y frances.
- Segun los tags del Hub, compatible con endpoints (`endpoints_compatible`).
- No se documentan capacidades de vision, audio, modo thinking ni razonamiento matemático especifico.
- No se documenta soporte explicito de agentes multi-paso mas alla del tool calling de la plantilla.

## Casos de uso
- Roleplay y ficcion interactiva: el modelo esta etiquetado especificamente para roleplay y escritura creativa, y su plantilla de chat permite mantener personajes y turnos coherentes en conversaciones largas con llama-server.
- Asistentes conversacionales en frances e ingles: al declarar ambos idiomas, es adecuado para atencion al usuario bilingue sin capa de traduccion adicional.
- Generacion creativa en produccion ligera: con Q8_0 (24 GB) se conserva un 98,9 % de coincidencia de top token frente a bf16, suficiente para tareas de redaccion y guionizado con degradacion minima.
- Despliegue en estaciones de trabajo con GPU de consumo: las variantes Q4_K_M (14 GB) y Q5_K_M (16 GB) caben en tarjetas de 16–24 GB y mantienen PPL relativa de 1,027 y 1,004.
- Entornos con VRAM muy limitada: IQ3_XS (11 GB) permite ejecutar el modelo en GPUs de 12 GB con un KLD de 0,114, aceptable para generacion creativa no critica.
- Integracion en pipelines de herramientas: el GGUF incluye tokens de tool calling reparados y plantilla Jinja, por lo que puede conectarse a flujos de function calling con `llama-server --jinja`.
- Experimentacion e investigacion sobre cuantizacion: el repositorio incluye la imatrix y metricas KLD/PPL por nivel, util para estudiar el compromiso entre tamano y fidelidad en modelos de ~24B.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas disponibles son de fidelidad de cuantizacion frente al GGUF bf16, medidas en wikitext-2 (50 fragmentos de 512 tokens):

| Cuantizacion | Tamano | KLD medio | Coincidencia top token | PPL / bf16 |
|---|---:|---:|---:|---:|
| IQ3_XS (atencion y salida en Q6_K) | 11 GB | 0.114 | 87.0 % | 1.124 |
| IQ4_XS | 12 GB | 0.027 | 93.5 % | 1.030 |
| Q4_K_M | 14 GB | 0.022 | 94.2 % | 1.027 |
| Q5_K_M | 16 GB | 0.0071 | 96.6 % | 1.004 |
| Q6_K | 19 GB | 0.0031 | 97.6 % | 1.003 |
| Q8_0 | 24 GB | 0.0007 | 98.9 % | 1.000 |

## Requisitos de hardware
- VRAM estimada para los pesos: entre 11 GB (IQ3_XS) y 24 GB (Q8_0) segun el archivo elegido; hay que anadir el coste de la cache KV, que crece con la longitud de contexto (el ejemplo de la model card usa `-c 32768`).
- GPU recomendadas: A100 40/80 GB, H100 o L40S para Q8_0 y contextos largos; RTX 4090 / RTX 3090 (24 GB) para Q5_K_M, Q6_K y Q8_0 con contexto moderado.
- GPU de consumo: si cabe en tarjetas de 12 GB con IQ3_XS, de 16 GB con Q4_K_M o Q5_K_M (dejando margen para cache KV) y de 24 GB con Q6_K o Q8_0.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`) es el camino documentado; Ollama y otros frontends basados en GGUF son compatibles por formato. No se mencionan vLLM ni TGI para esta version cuantizada.
- Latencia y throughput: no disponibles. La model card solo recomienda `--temp 1 --min-p 0.02` como parametros de muestreo.
- Tamano total del repositorio: 99,0 GB, correspondiente a la suma de todos los archivos de cuantizacion.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La siguiente tabla recoge unicamente lo que si esta documentado en el repositorio:

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| Neural-v1.1-24B-GGUF | 23,57B | No disponible | Apache 2.0 | GGUF (6 cuantizaciones) | Solo KLD/PPL de cuantizacion |
| Otras alternativas de ~24B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- La model card remite a la pagina del modelo base para el aviso de contenido ("content warning"); el tipo de contenido sensible no se detalla en este repositorio.
- El idioma esta limitado a ingles y frances; no hay datos sobre calidad fuera de esos idiomas.
- No se documenta la longitud de contexto real del modelo, solo la usada en el ejemplo de ejecucion (32768 tokens), que puede exceder la ventana entrenada.
- La variante IQ3_XS pierde un 13 % de coincidencia de top token frente a bf16 y eleva la perplejidad un 12,4 %; no es recomendable para tareas que exijan fidelidad alta al modelo original.
- Al ser un modelo orientado a roleplay y escritura creativa, cabe esperar un riesgo apreciable de alucinacion en tareas factuales; no hay benchmarks que lo cuantifiquen.
- No se documentan sesgos conocidos, pero tampoco evaluaciones de seguridad, sesgo o toxicidad.
- La licencia declarada es Apache 2.0, aunque la model card remite a la pagina del modelo base para confirmar el linaje y las condiciones; hay que verificarla antes de uso comercial.
- El uso de tool calling depende de `--jinja` en llama.cpp; otros runtimes pueden no interpretar correctamente los tokens de llamada a herramientas.
- Riesgo de incoherencia si se usan parametros de muestreo distintos de los recomendados (`--temp 1 --min-p 0.02`).

## Enlaces
- Repositorio Hugging Face (GGUF): https://huggingface.co/NeuR0mancR/Neural-v1.1-24B-GGUF
- Modelo base: https://huggingface.co/NeuR0mancR/Neural-v1.1-24B
- Imagen de la model card: https://huggingface.co/NeuR0mancR/Neural-v1.1-24B-GGUF/blob/main/Neural.webp
