# roundhouse-is/Ternary-Bonsai-2.5-27B-loom

## Resumen

Ternary-Bonsai-2.5-27B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `prism-ml/Ternary-Bonsai-2.5-27B-GGUF`, concretamente la variante `Ternary-Bonsai-2.5-27B-Q2_0-mtp.gguf`. Lo publica el usuario roundhouse-is y su proposito no es aportar pesos nuevos, sino empaquetar el modelo base para que se ejecute de forma optimizada sobre las GPU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB) mediante el runtime Loom, generado con el flujo de trabajo loom-skills.

El modelo subyacente es un transformer de 27.000 millones de parametros cuantizado en ternario (Q2_0) y con soporte de decodificacion especulativa mediante Multi-Token Prediction (MTP). Es multimodal: la pipeline declarada es image-text-to-text, por lo que acepta entradas de imagen y texto. La relevancia de este paquete es que ofrece una via de inferencia especifica para hardware AMD con mediciones publicadas frente a llama.cpp ROCm, con mejoras de hasta el 135 % en decodificacion con contexto de 2k tokens.

La licencia es MIT, tanto para el empaquetado como para el modelo base, lo que facilita su uso comercial. El paquete tiene 0 descargas y 0 likes en el momento de la ficha, y los idiomas soportados no estan declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); pesos cuantizados en ternario Q2_0 |
| Parametros totales | 27.000 millones (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 35.024 tokens (valor `-c 35024` usado en la configuracion de llama.cpp de referencia); contexto de evaluacion hasta 32k |
| Tipos de cuantizacion | Q2_0 (ternaria); el paquete sirve el GGUF Q2_0 con MTP |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre la arquitectura interna ni el proceso de entrenamiento del modelo base. Por los metadatos se deduce un transformer de 27.000 millones de parametros con capacidades multimodales (entrada de imagen y texto) y un cabezal de Multi-Token Prediction (MTP) que habilita decodificacion especulativa. La cuantizacion ternaria Q2_0 reduce drasticamente el peso en memoria de los pesos, lo que permite ejecutar un modelo de este tamano en GPU de 32 GB como la Radeon AI PRO R9700 y en el sistema integrado Strix Halo.

La innovacion tecnica principal de este paquete no esta en el modelo sino en el runtime: Loom sirve el GGUF con un preset propio, pool de memoria fijo (`--pool_backing=fixed`), precarga de parametros (`--parameter_mode=preload`) y espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`). Ademas integra decodificacion especulativa con profundidad de borrador 3, equivalente a `--spec-draft-n-max 3` en llama.cpp. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con `/v1/chat/completions`.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite tareas de comprension visual.
- Modo de razonamiento opcional controlable mediante `chat_template_kwargs` (`enable_thinking`), desactivado por defecto en el ejemplo de la model card.
- Decodificacion especulativa con MTP para acelerar la generacion.
- Servicio concurrente: soporta multiples streams (medido con 4 peticiones en paralelo).
- Contexto largo de hasta 35.024 tokens.
- No hay informacion disponible sobre soporte de tool calling, function calling, uso como agente multi-paso ni capacidades multilingues especificas.

## Casos de uso

- Inferencia local en hardware AMD Strix Halo: el paquete esta optimizado para el Ryzen AI Max+ 395, de modo que un equipo integrado puede servir un modelo de 27B con decodificacion de 48,9 tok/s en prompt corto, sin GPU dedicada.
- Despliegue en Radeon AI PRO R9700 de 32 GB: la cuantizacion ternaria permite cargar el modelo completo en una unica GPU de 32 GB, util para estaciones de trabajo con presupuesto de memoria ajustado.
- Procesamiento de documentos largos: con 35k tokens de contexto y prefill de 551 tok/s en documentos de 1k a 8k tokens, es adecuado para resumir, extraer y responder preguntas sobre documentos extensos.
- Analisis de imagenes con texto: al ser image-text-to-text, sirve para descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados combinados con preguntas en lenguaje natural.
- Servicio concurrente de baja latencia: con 83,7 tok/s agregados en 4 streams, encaja en entornos de atencion al cliente o asistentes internos con varios usuarios simultaneos.
- Sustitucion de llama.cpp en pipelines existentes: al exponer una API compatible con OpenAI, se puede integrar como backend alternativo en aplicaciones ya construidas sobre ese contrato, obteniendo mejoras de throughput de entre el 24 % y el 135 % segun el escenario.
- Experimentacion con cuantizacion ternaria: util para investigadores que quieran evaluar la calidad de un modelo de 27B en Q2_0 frente a versiones de mayor precision en el mismo hardware.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), Fedora Linux 45, frente a llama.cpp ROCm b1392 con el mismo GGUF y las mismas prompts:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 33,9 | 48,9 | +44 % | 69,8 | 70 % |
| Decode tok/s, contexto 2k | 18,4 | 43,2 | +135 % | 66,4 | 65 % |
| Decode tok/s, contexto 32k | 26,8 | 33,2 | +24 % | 54,1 | 61 % |
| Prefill tok/s, documento 1k | 328,7 | 551,4 | +68 % | 880,4 | 63 % |
| Prefill tok/s, documento 2k | 327,5 | 551,1 | +68 % | 876,9 | 63 % |
| Prefill tok/s, documento 8k | 327,2 | 555,5 | +70 % | 856,7 | 65 % |
| Prefill tok/s, documento 16k | 301,2 | 530,5 | +76 % | 831,1 | 64 % |
| Prefill tok/s, documento 32k | 267,5 | 484,1 | +81 % | 784,3 | 62 % |
| 4 streams, decode agregado tok/s | 55,5 | 83,7 | +51 % | 119,9 | 70 % |
| Decodificacion especulativa, tokens aceptados | — | 10 % | — | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM).
- La cuantizacion Q2_0 de un modelo de 27B esta disenada para caber en 32 GB de memoria de GPU; no se dispone de la cifra exacta de VRAM ocupada.
- No hay informacion sobre ejecucion en GPU consumer NVIDIA (RTX 4090, etc.) ni en Apple Silicon; el paquete esta orientado a AMD via Loom.
- Despliegue: runtime Loom (`pipx install "hrx-loom[hf]==0.2.0"`), con `loom-fetch` para descargar el paquete y `loom-serve` para servir. Tambien es posible servir el GGUF base con llama.cpp ROCm.
- Latencia y throughput medidos: 48,9 tok/s de decodificacion en prompt corto, 551 tok/s de prefill en documentos de 1k a 8k tokens, 83,7 tok/s agregados con 4 streams (ver tabla de benchmarks).
- Configuracion de servicio de referencia: `--pool_backing=fixed`, `--parameter_mode=preload`, `completion_spin_ns=4294967295`; en llama.cpp, `-ngl 99 -cram 0 --spec-type draft-mtp --spec-draft-n-max 3 -fa on -ctk f16 -ctv f16 --top-k 0 -c 35024 -kvu -np 4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-loom | 27B | 35.024 | Q2_0 ternaria | MIT | AMD Strix Halo / R9700 via Loom |
| Ternary-Bonsai-2.5-27B-GGUF (base) | 27B | no disponible | Q2_0 | MIT | Generico (llama.cpp y otros) |
| llama.cpp ROCm (runtime de referencia) | n/a | 35.024 | Q2_0 | MIT | AMD ROCm |

La comparativa se limita al propio modelo base y al runtime de referencia, ya que no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta restringido a hardware AMD especifico (Strix Halo gfx1151 y Radeon AI PRO R9700 gfx1201); no es portable a otras GPU sin adaptacion.
- La cuantizacion ternaria Q2_0 implica una perdida de precision considerable frente a pesos en FP16 o BF16; no se han publicado evaluaciones de calidad que cuantifiquen esa degradacion.
- El porcentaje de tokens aceptados en decodificacion especulativa es solo del 10 %, lo que limita la ganancia real de MTP.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue del modelo base.
- Los idiomas soportados no estan declarados.
- El paquete tiene 0 descargas y 0 likes; es un artefacto reciente (creado el 2026-12-01) sin validacion de la comunidad.
- El rendimiento medido corresponde a una unica maquina nombrada y a una sesion de medicion; los margenes pueden variar en otros equipos.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base original antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roundhouse-is/Ternary-Bonsai-2.5-27B-loom
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
