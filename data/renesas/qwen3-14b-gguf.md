# Renesas/Qwen3-14B-GGUF

## Resumen

Renesas/Qwen3-14B-GGUF es una distribucion cuantizada y empaquetada de Qwen/Qwen3-14B preparada por Renesas para ejecutarse en la NPU NPX6 del sistema en chip R-Car X5H, orientado a automocion. El repositorio no contiene un modelo nuevo: reproduce el Qwen3-14B original (14.768.307.200 parametros) convertido a formato GGUF y cuantizado en W8A8 (enteros de 8 bits con una escala por fila, manteniendo `ffn_down` en FP16) mediante NPX_Toolkit, que es llama.cpp con backend de NPU.

Su relevancia actual es de tipo hardware-firmware: demuestra inferencia de un modelo de 14.000 millones de parametros sobre un NPU de automocion con 12 nucleos a 1066 MHz y batch 1, con 3,66 tokens/s en decodificacion y 142 tokens/s en prefill para un prompt de 512 tokens. Sirve como referencia reproducible para desarrolladores que quieran llevar un LLM conversacional a plataformas empotradas R-Car Gen5 con una divergencia de KL de 0,015 frente a CPU en FP32 y un 95,0 % de coincidencia en el token mas probable.

El contexto, la arquitectura interna o los datos de entrenamiento no aparecen detallados en la informacion proporcionada; la model card de Renesas documenta principalmente el empaquetado, los ficheros, las comprobaciones SHA-256 y las instrucciones de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de la familia Qwen3; detalles de capas, atencion y tipo de normalizacion no se indican en la informacion disponible) |
| Parametros totales | 14.768.307.200 (14B, segun metadatos del Hub) |
| Parametros activos | no aplica (no se indica que sea MoE; no disponible) |
| Longitud de contexto | no disponible como maximo del modelo; en las pruebas de la model card se usan `-c 4096` y una cache de 2048 tokens |
| Tipos de cuantizacion | W8A8: enteros de 8 bits con una escala por fila (Q8_0 row-scale), con `ffn_down` en FP16; tambien existe el FP16 GGUF de referencia externo (`Qwen3-14B-f16.gguf`, publicado por ggml-org) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo base en la informacion disponible. Lo unico documentado es que Renesas/Qwen3-14B-GGUF deriva de Qwen/Qwen3-14B, un modelo de 14.768.307.200 parametros, y que se ofrecen dos artefactos: el GGUF en FP16 publicado por ggml-org (commit `af3732e`) y un fichero W8A8 generado por Renesas con el comando `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`, es decir, pesos cuantizados a enteros de 8 bits con una escala por fila y la capa `ffn_down` preservada en FP16.

El enfasis tecnico de la model card esta en el flujo de conversion y despliegue sobre NPU, no en el entrenamiento. El modelo se ejecuta con NPX_Toolkit (llama.cpp con backend NPU), y las mediciones de calidad se hacen con `llama-perplexity --kl-divergence` frente a la ejecucion en CPU en FP32, sobre 6 secuencias de 256 tokens: diverge 0,015 en KL y coincide en el token mas probable en el 95,0 % de los casos. No se mencionan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato GGUF compatible con `llama-cli`, `llama-server` (API compatible con OpenAI) y `llama-bench`.
- Ejecucion en NPU: backend nativo para NPX6 dentro de NPX_Toolkit 1.0-rc5, con soporte de memoria configurable (`NPX_MEMORY_MB`) y modo W8A8 (`NPX_W8A8=1`).
- Inferencia con batch 1 y prompts largos, con prefill medido a 512 tokens y cache hasta 2048 tokens en las pruebas publicadas.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas) y con el ecosistema llama.cpp.
- Capacidades heredadas de Qwen3-14B (razonamiento, codigo, matematicas, tool calling, agentes, multilingue): no disponibles en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: no se indica en la informacion disponible.
- Vision o audio: no disponible.

## Casos de uso

- Inferencia empotrada en el R-Car X5H: el caso principal documentado, ya que el modelo se empaqueta junto con NPX_Toolkit para ejecutarse en la NPU NPX6 (12 nucleos, 1066 MHz), evitando depender de la CPU o de un acelerador externo para un LLM de 14B.
- Asistente conversacional dentro del propio vehiculo: la model card indica compatibilidad con `llama-server` y API compatible con OpenAI, lo que permite exponer un endpoint HTTP local para dialogos multi-turno en el que el modelo responda a peticiones del HMI sin salir de la plataforma.
- Evaluacion de prestaciones en hardware: el flujo de `llama-bench` con `-p 512 -n 64` y `-p 512 -n 16 -d 2048` permite comparar rapidamente variantes de cuantizacion o de SDK sobre la misma placa antes de decidir una configuracion.
- Validacion de precision de cuantizacion: el uso de `llama-perplexity --kl-divergence` frente a CPU en FP32 con 6 secuencias de 256 tokens da una metrica objetiva (KL 0,015, 95,0 % de mismo token top) para aprobar W8A8 como sustituto de FP16 en este NPU.
- Integracion en pipelines de pruebas de software embebido: al ser un GGUF estandar, el mismo fichero puede probarse en un PC con llama.cpp antes de copiarlo a la placa, reduciendo el ciclo de iteraciones.
- Reproduccion de ficheros en cadena de compilacion: la model card detalla como reconstruir el W8A8 a partir del FP16 con `llama-quantize` y verificarlo contra su SHA-256, lo que resulta util en entornos con requisitos de trazabilidad de artefactos.
- Prototipado de asistentes offline con requisitos de residencia de datos: al ejecutarse integramente en placa con pesos locales, el modelo permite escenarios donde no se desea enviar texto a servicios en la nube (el rendimiento en este uso concreto no esta medido en la informacion disponible).

## Benchmarks y rendimiento

Rendimiento en R-Car X5H, una instancia NPX6 (12 nucleos, 1066 MHz), batch 1:

| SDK | Precision | Decode (tok/s) | Prefill, prompt de 512 tokens (tok/s) | KL frente a CPU F32 | Mismo token top |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | W8A8 | 3,66 | 142 | 0,015 | 95,0 % |

Mediciones adicionales de la model card:

| Escenario | Precision | Prefill (tok/s) | Decode (tok/s) |
|---|---|---:|---:|
| Cache con 2048 tokens ya presentes | W8A8 | 119 | 2,85 |
| FP16 en NPU | FP16 | no ofrecido: los pesos FP16 no caben en memoria NPX | no ofrecido |

Notas de las mediciones:

- `llama-bench` con `pp512` (prefill) y `tg64` (decode).
- La metrica de precision es `llama-perplexity --kl-divergence` frente a CPU en F32, sobre 6 x 256 tokens.
- No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Plataforma objetivo documentada: Renesas R-Car X5H con un NPU NPX6 (12 nucleos, 1066 MHz) y xOS v4.32, con el driver de NPU cargado.
- Memoria NPX: en las instrucciones se configura `NPX_MEMORY_MB=18432` (18 GB); los pesos FP16 no caben en la memoria del NPX para este modelo, por lo que solo se ofrece W8A8 en NPU.
- Tamano del repositorio en el Hub: 19,0 GB.
- GPU de consumo (RTX 4090, etc.): el GGUF es estandar y puede ejecutarse con llama.cpp en CPU o GPU, pero no hay requisitos de VRAM ni prestaciones medidas para esas configuraciones en la informacion disponible.
- Opciones de despliegue documentadas: NPX_Toolkit (`start-llama-cli.sh`, `start-llama-server.sh` con API compatible con OpenAI, `start-llama-bench.sh`) con los parametros `-at f16 -fa on -t 4 -c 4096` recomendados para el caso medido; vLLM, Ollama o TGI no aparecen en la informacion disponible.
- Latencia y throughput medidos: 3,66 tok/s en decode y 142 tok/s en prefill (512 tokens) con W8A8 en una instancia NPX6; con 2048 tokens en cache baja a 119 tok/s de prefill y 2,85 tok/s de decode.
- El SDK NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`, SHA-256 `f098788c5e6cfa8076497356e06d0c4ed2c8cf7bcec59f427416ca1a096d7d3c`) se distribuye por el portal seguro de Renesas con login myRenesas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en NPX6 (W8A8) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Renesas/Qwen3-14B-GGUF | 14.768.307.200 | no disponible | 3,66 tok/s decode, 142 tok/s prefill (512 tokens) | Apache 2.0 | Hub de Hugging Face y portal seguro de Renesas para el SDK |
| Qwen/Qwen3-14B (original) | 14.768.307.200 | no disponible | no medido en NPX6 en la informacion disponible | Apache 2.0 | Hugging Face |
| ggml-org/Qwen3-14B-GGUF | 14.768.307.200 | no disponible | FP16 no cabe en NPX; sin mediciones W8A8 en la informacion disponible | Apache 2.0 | Hugging Face |
| Otros modelos en el Renesas AI Dashboard | no disponible | no disponible | no disponible | no disponible | Hugging Face Spaces |

La comparacion directa de calidad con otros modelos de la misma categoria no esta disponible en la informacion proporcionada; la model card solo remite al Renesas AI Dashboard para comparar con otros modelos medidos en la misma plataforma.

## Limitaciones y advertencias

- La model card no documenta sesgos ni limitaciones de contenido del modelo base; hay que consultar la ficha de Qwen/Qwen3-14B para obtener esa informacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo es un LLM de proposito general y no se han publicado evaluaciones de fidelidad.
- Rendimiento muy limicado en decodificacion para uso interactivo: 3,66 tok/s con cache vacia y 2,85 tok/s con 2048 tokens en contexto, siempre con batch 1.
- FP16 no es viable en el NPU de este modelo por falta de memoria NPX; solo hay W8A8.
- La version W8A8 introduce una divergencia medida de 0,015 en KL y reduce al 95,0 % la coincidencia en el token top frente a CPU en F32; en tareas sensibles a precision esto puede ser insuficiente.
- Idiomas soportados: no disponible en la informacion proporcionada, a pesar de que el modelo base esta etiquetado como conversacional.
- Requiere login myRenesas y licencia de acceso al paquete SDK; no es un fichero abierto sin registro, aunque los pesos si tienen licencia Apache 2.0.
- Compatibilidad de version: el SDK publicado (`1.0-rc5`) se ha construido y probado sobre xOS v4.32; versiones distintas de firmware o del SDK no estan validadas en la informacion disponible.
- Verificar siempre los SHA-256 al descargar: el fichero W8A8 medido corresponde a la revision `349ece59f0fa6422d5d91b48f4596773251a82a7` (`e362d7bc567043b68252e4d569bcdee26cdb2c4f56168c90e97c151ac04bd47a`) y el FP16 `038bee2eb16bd0a9c4fe40be49f77092981e9cf0dca366434c62b7177d92dab5`.
- Las cifras de rendimiento son de un entorno muy concreto (una instancia NPX6, batch 1, `-at f16 -fa on -t 4`); extrapolarlas a otras configuraciones o a otros modelos del mismo repositorio no esta justificado.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones habituales de atribucion y aviso de cambios; conviene revisar el archivo `LICENSE` del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Renesas/Qwen3-14B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- FP16 GGUF de referencia (ggml-org, commit `af3732e`): https://huggingface.co/ggml-org/Qwen3-14B-GGUF/blob/af3732ec4e23a1dfff21a0479cd3545ace763e38/Qwen3-14B-f16.gguf
- NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Documentacion de inicio de NPX_Toolkit: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI: https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
