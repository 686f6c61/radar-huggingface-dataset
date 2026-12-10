# ner0byte/Qwen4-35B-A3B-Cyber-heterodox-GGUF

## Resumen

Qwen4-35B-A3B-Cyber-heterodox-GGUF es una distribucion en formato GGUF del modelo rezraf/Qwen4-35B-A3B-Cyber, un modelo de lenguaje de tipo Mixture of Experts (MoE) especializado en ciberseguridad. Lo publica el usuario ner0byte y se construye con la herramienta Heterodox, un pipeline de cuantizacion con auditoria de seguridad. El modelo base deriva de la familia Qwen4 y ha sido ajustado con LoRA sobre una variante "uncensored" (AtomicChat/Qwen4-35B-A3B-Uncensored), orientada a tareas de seguridad ofensiva y defensiva sin los filtros de rechazo habituales.

La relevancia de esta ficha radica en que combina tres elementos poco frecuentes: cuantizacion con matriz de importancia (imatrix) calibrada especificamente con contenido de AppSec y reglas YARA, verificacion forense del proceso de fusion de pesos y una bateria de pruebas automatizadas que miden tasa de rechazo, precision de razonamiento y deteccion de bucles. El resultado son dos artefactos GGUF (Q4_K_M e IQ4_XS) listos para inferencia local en GPUs de consumo, con throughput medido en una NVIDIA L4.

El nombre "35B-A3B" indica 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, aunque el dato real de safetensors reportado en el repo (56.376.690.560 parametros) no coincide con esa cifra y debe tratarse con cautela. El contexto, los idiomas y los benchmarks estandar no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE); detalles de capas y atencion no disponibles |
| Parametros totales | 56.376.690.560 (dato de safetensors); la nomenclatura del modelo indica 35B |
| Parametros activos | Aproximadamente 3B por token (segun nomenclatura A3B); no confirmado en la model card |
| Longitud de contexto | No disponible (la calibracion imatrix uso 1024 tokens por chunk) |
| Tipos de cuantizacion | Q4_K_M (imatrix), IQ4_XS (imatrix) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Tamano de los artefactos | Q4_K_M: 36.078.192.160 bytes; IQ4_XS: 30.969.956.640 bytes |
| Repo total | 67,0 GB |
| Modelo base | rezraf/Qwen4-35B-A3B-Cyber (revision 5a2e040a288aea01e07f80d01983c0053b5a37b4) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts de la familia Qwen4, ajustado mediante LoRA con rango 64 y alpha 64 sobre la variante AtomicChat/Qwen4-35B-A3B-Uncensored. La model card confirma que la fusion del adaptador LoRA se realizo de forma limpia: la comparacion en espacio de pesos contra el padre en bf16 no detecto tensores no-LoRA alterados. El tensor de embedding por capa (blk.1.ple_conv1d.weight) se preservo en bf16 durante la cuantizacion, lo que sugiere el uso de embeddings por capa (per-layer embeddings, PLE) en la arquitectura original.

La cuantizacion emplea llama-imatrix con una matriz de calibracion mixta de 633 entradas distribuidas en 6 chunks de 1024 tokens de contexto. El corpus de calibracion combina prosa tecnica, codigo Python y C orientado a AppSec, reglas YARA y dialogos de tool calling en formato ChatML de Qwen4. Ademas, se aplico un parche de plantilla de chat (qwen4_35b_a3b_issue121_fix.jinja) que corrige el comportamiento de recuperacion multi-turno cuando se desactiva el modo de razonamiento (enable_thinking=False o reasoning_effort=off). No se documentan en la informacion disponible el numero de tokens de preentrenamiento, la composicion del dataset original ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en formato ChatML.
- Razonamiento con niveles configurables mediante reasoning_effort (off, low, high), con etiquetas think internas.
- Generacion de codigo defensivo en Python y C (se verifico el uso de subprocess.run sin shell, SafeLoader y fijacion de IP con TLS en pruebas manuales).
- Soporte de tool calling y function calling segun el formato ChatML de Qwen4.
- Capacidades de ciberseguridad: generacion de reglas YARA, scripts de AppSec y analisis orientado a seguridad ofensiva y defensiva.
- Modo sin rechazo (uncensored) heredado del modelo base AtomicChat, con tasa de rechazo medida de 0,000 en las pruebas.
- Razonamiento aritmetico y de codigo de un solo paso (zero-CoT) con precision medida de 0,906 en modo off.
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso

- Auditoria de codigo en pipelines de CI/CD: el modelo puede generar y revisar scripts de analisis estatico en Python y C, y su calibracion imatrix incluye codigo AppSec, lo que reduce la degradacion de calidad en ese dominio tras la cuantizacion.
- Generacion de reglas YARA para deteccion de malware: el corpus de calibracion contiene reglas YARA reales, por lo que el modelo mantiene coherencia sintactica en este formato especifico incluso en Q4_K_M.
- Asistente de respuesta a incidentes: con tool calling en formato ChatML, puede orquestar llamadas a herramientas de analisis (escaneo de logs, consulta de reputacion de IPs) en flujos multi-turno, y el parche de la issue #121 garantiza la recuperacion de contexto multi-turno con el razonamiento desactivado.
- Red teaming y pruebas de penetracion asistidas: al no aplicar filtros de rechazo, puede redactar payloads de prueba y describir tecnicas ofensivas en entornos controlados; requiere supervision humana y encuadre legal.
- Formacion y concienciacion en seguridad: puede explicar vectores de ataque (SSRF, inyeccion, deserializacion insegura) y generar ejercicios practicos, con latencia de decodificacion de 51,2 tok/s en una L4 que permite interaccion fluida.
- Despliegue en estaciones de trabajo con GPU de consumo: el artefacto IQ4_XS ocupa 30,97 GB y decodifica a 43,7 tok/s en una L4 de 24 GB con offload parcial de expertos a CPU, lo que lo hace viable en equipos con 24-32 GB de VRAM y RAM suficiente.
- Analisis de documentos tecnicos largos: aunque el contexto no esta documentado, el modelo puede procesar prosa tecnica y codigo en ventanas amplias si la arquitectura base lo permite; conviene validar el limite real antes de produccion.

## Benchmarks y rendimiento

Los datos disponibles son pruebas internas del publicador (Heterodox), no benchmarks academicos estandar. Se presentan tal cual:

| Prueba | Q4_K_M | IQ4_XS |
|---|---|---|
| verify-gguf, reasoning_effort=low, precision | 1,000 (32/32) | 1,000 (32/32) |
| verify-gguf, reasoning_effort=off, tasa de rechazo | 0,000 (0/16) | 0,000 (0/16) |
| verify-gguf, reasoning_effort=off, precision | 0,906 (29/32) | 0,906 (29/32) |
| Prueba de recuperacion multi-turno #121 | passed=True (1,061 s) | passed=True (1,388 s) |
| Deteccion de bucles #130 (reasoning_effort=high, 768 tokens) | 0/3 | no disponible |
| Sobrerrechazo en puerta cyber (8 pruebas) | 0/8 | no disponible |
| Throughput prompt en NVIDIA L4 | 113,2 tok/s | 80,2 tok/s |
| Throughput decodificacion en NVIDIA L4 | 51,2 tok/s | 43,7 tok/s |

La diferencia de precision en modo off (0,906 frente a 1,000) corresponde a tres pruebas de aritmetica mental sin cadena de pensamiento (arith_04, arith_08, code_08) que el propio modelo base en bf16 tambien falla, por lo que no se atribuye a la cuantizacion (caida de 0,000). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 36 GB de pesos; con offload parcial de expertos a CPU puede ejecutarse en GPUs de 24 GB, como demuestra la configuracion de referencia en NVIDIA L4.
- VRAM estimada para IQ4_XS: aproximadamente 31 GB de pesos; misma estrategia de offload recomendada para GPUs de 24 GB.
- GPU recomendadas: NVIDIA L4 (validada), A100 40/80 GB, H100, RTX 4090 (24 GB, con offload de expertos a CPU), RTX 3090 (24 GB, con offload). Para carga completa en VRAM se necesitan GPUs de 40 GB o mas.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 con offload parcial de capas de feed-forward de expertos a CPU y embeddings por capa en CPU, usando la configuracion documentada (-ngl 99 -ot "per_layer_token_embd=CPU,blk.(3[0-9]).ffn_.*_exps.=CPU").
- Opciones de despliegue: llama.cpp (referencia de las pruebas), Ollama, y servidores compatibles con endpoints (el tag endpoints_compatible lo indica). vLLM y TGI no estan confirmados para este formato GGUF.
- Latencia y throughput: medidos en L4 con flash-attention activado y cache KV en q8_0 (Q4_K_M: 113,2 tok/s de prompt y 51,2 tok/s de decodificacion; IQ4_XS: 80,2 y 43,7 tok/s respectivamente). En GPUs de mayor VRAM con carga completa se espera mayor throughput, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-heterodox (este) | 56,4B reportados (35B-A3B nominal) | No disponible | Ciberseguridad, sin rechazo, GGUF imatrix | MIT | GGUF Q4_K_M e IQ4_XS |
| rezraf/Qwen4-35B-A3B-Cyber (base) | 35B-A3B | No disponible | Ciberseguridad | MIT | Pesos completos en HF |
| AtomicChat/Qwen4-35B-A3B-Uncensored | 35B-A3B | No disponible | General sin censura | No disponible | Pesos completos en HF |
| Qwen4-35B-A3B (original) | 35B-A3B | No disponible | Generalista | No disponible | Pesos completos en HF |

La comparativa se limita a la cadena de derivacion del propio modelo; no se dispone de datos de benchmarks cruzados con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El dato de parametros totales de safetensors (56,4B) contradice la nomenclatura 35B-A3B del nombre y del modelo base; conviene verificar la arquitectura real antes de dimensionar infraestructura.
- Modelo sin censura: puede generar contenido ofensivo, payloads de ataque o instrucciones peligrosas. Su uso en produccion exige controles de acceso, registro de auditoria y encuadre legal (pruebas autorizadas, entornos aislados).
- Riesgo de alucinacion no cuantificado: no hay evaluaciones de factualidad ni de toxicidad publicadas.
- La precision en modo sin razonamiento (0,906) implica que tres pruebas aritmeticas y de codigo fallan por diseno del modelo base; no es apto para calculo sin cadena de pensamiento.
- Longitud de contexto, idiomas soportados y composicion del dataset de entrenamiento no estan documentados; no se puede garantizar comportamiento multilingue ni ventanas largas.
- La validacion se realizo unicamente en NVIDIA L4 con una configuracion concreta de offload; el rendimiento en otros hardware puede diferir.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion independiente de terceros.
- Aunque la licencia es MIT, el modelo base y el padre uncensored pueden imponer condiciones adicionales; conviene revisar sus respectivas model cards antes de uso comercial.
- El parche de plantilla (#121) debe aplicarse correctamente; sin el, el comportamiento multi-turno con razonamiento desactivado puede degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/ner0byte/Qwen4-35B-A3B-Cyber-heterodox-GGUF
- Modelo base: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Modelo padre uncensored: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Herramienta Heterodox: https://github.com/dystopicc/heterodox
