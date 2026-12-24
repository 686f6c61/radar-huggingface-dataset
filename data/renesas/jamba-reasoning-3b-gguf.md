# Renesas/Jamba-Reasoning-3B-GGUF

## Resumen

Jamba-Reasoning-3B-GGUF es un repositorio de Renesas que acompana a un paquete de portabilidad (porting) del modelo AI21-Jamba-Reasoning-3B de ai21labs al NPU NPX6 integrado en el SoC automovilistico Renesas R-Car X5H. El repositorio no contiene pesos propios: referencia el archivo GGUF en FP16 publicado por ai21labs en `ai21labs/AI21-Jamba-Reasoning-3B-GGUF` en un commit concreto, con su hash SHA-256 verificado, junto al SDK propietario NPX_Toolkit (una variante de llama.cpp con backend de NPU que ofrece llama-cli, llama-server con API compatible con OpenAI y llama-bench).

El modelo subyacente es un modelo de razonamiento de aproximadamente 3.000 millones de parametros, resultado de un fine-tuning sobre el Jamba de AI21 Labs, una arquitectura hibrida que combina bloques Transformer y Mamba (SSM), lo que reduce el coste de memoria frente a un Transformer puro y permite ventanas de contexto largas. Su relevancia ahora es de caracter practico: demuestra la ejecucion en local de un LLM de razonamiento de 3B sobre un NPU de 12 nucleos a 1.066 MHz en un SoC de automocion, con 8,23 tok/s en decodificacion en FP16 y 11,6 tok/s en W8A8, y divergencia KL de 2,8e-05 y 0,0067 respectivamente frente a la ejecucion en CPU en F32.

Este repositorio esta pensado para desarrolladores que integran IA generativa en plataformas R-Car (cuadros de instrumentos, asistentes en vehiculo, copiloto de codigo, procesamiento de lenguaje en el edge) y necesitan numeros de referencia reproducibles sobre hardware concreto, no un artefacto de pesos de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Transformer + Mamba (SSM); el repositorio solo documenta el GGUF derivado de ai21labs/AI21-Jamba-Reasoning-3B |
| Parametros totales | 3B (segun el identificador del modelo, no disponible detalle del numero exacto en la informacion proporcionada) |
| Parametros activos | no disponible (no procede: no es MoE) |
| Longitud de contexto | 4096 tokens en los comandos de ejemplo del SDK; la model card no fija el maximo oficial del modelo base |
| Tipos de cuantizacion | FP16 (archivo GGUF) y W8A8 (cuantizacion realizada en carga por NPX_Toolkit con `NPX_W8A8=1`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (FP16); el W8A8 no se distribuye como archivo |

## Arquitectura y entrenamiento

El modelo base es ai21labs/AI21-Jamba-Reasoning-3B, que hereda la arquitectura hibrida de AI21 Labs: capas de atencion por bloques intercaladas con capas de Mamba (modelo de espacio de estados), lo que evita el crecimiento cuadratico de memoria en contextos largos y reduce el estado de inferencia frente a un Transformer convencional. El sufijo "Reasoning" indica un ajuste especifico para tareas de razonamiento paso a paso; la model card del port no describe los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se emplearon DPO o RLHF.

La parte tecnicamente distintiva corresponde al port. NPX_Toolkit es un fork de llama.cpp con backend para el NPU NPX6 del R-Car X5H (una instancia de 12 nucleos a 1.066 MHz) y soporta ejecucion FP16 y W8A8 con cuantizacion en el momento de la carga. Los tiempos reportados usan `llama-bench` con prefill sobre 512 tokens y decodificacion de 64 tokens en batch 1, medidos con `-fa on -t 4 -nkvo --no-mmap` y `NPX_MEMORY_MB=18432`. La precision se valida con `llama-perplexity --kl-divergence` sobre 6 ventanas de 256 tokens frente a CPU en F32.

## Capacidades

- Generacion de texto autoregresiva en un solo hilo de conversacion, con API compatible con OpenAI mediante `llama-server`.
- Razonamiento paso a paso y tareas de logica o matematicas, orientadas al ajuste de razonamiento del modelo base.
- Generacion y analisis de codigo (capacidad heredada del modelo base; no detallada en la model card).
- Ejecucion de inferencia local en NPU integrado y tambien en CPU, gracias al uso de GGUF y llama.cpp.
- Soporte de cuantizacion W8A8 en tiempo de carga para reducir memoria y aumentar el throughput a costa de una ligera perdida de precision (96,3% de coincidencia en el token top frente a 99,5% en FP16).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no documentado en la informacion proporcionada, aunque la API compatible con OpenAI de llama-server permitiria integrarlo si la plantilla del modelo lo admite.
- Modo "thinking": la model card solo se refiere a "reasoning" en el nombre; no describe uso de etiquetas think.

## Casos de uso

- Asistente de abordo en automocion: el modelo corre sobre el NPU NPX6 del R-Car X5H con 4.096 tokens de contexto y 8-11 tok/s, suficiente para tareas conversacionales de comandos de voz, ayuda contextual y pequenas explicaciones sin salir del SoC.
- Analisis de flujo de datos del vehiculo: con prefill de ~49 tok/s y un prompt de 512 tokens se pueden clasificar o resumir trazas o eventos de log en tiempo razonable, sin enviar informacion sensible a la nube.
- Asistente de escritura en el puesto del conductor o en la cabina: generacion y resumen de correos, ordenes de trabajo o notas con la ventaja de que todo ocurre en el hardware, algo importante cuando los datos personales no pueden salir del vehiculo.
- Prototipado de funciones de IA para plataformas Renesas: `llama-server` expone una API compatible con OpenAI que permite sustituir en desarrollo un backend en nube por el NPU local y medir latencia y precision con `llama-bench`.
- Copiloto de codigo integrado en el puesto de programacion de ingenieros de automocion: generacion de codigo C/C++ o scripts de configuracion en un entorno aislado (air-gapped), donde el codigo propietario no debe enviarse a la nube.
- Validacion de pipelines de cuantizacion: el SDK permite ejecutar la misma consulta en FP16 y W8A8 y comparar con la divergencia KL frente a CPU F32 (2,8e-05 y 0,0067), util para decidir que precision usar en produccion.
- Investigacion sobre inferencia hibrida Transformer+Mamba en NPU: permite reproducir mediciones controladas con commits y hashes fijados, algo poco comun en configuraciones de automocion.

## Benchmarks y rendimiento

Rendimiento en R-Car X5H, una instancia NPX6 (12 nucleos, 1.066 MHz), batch 1:

| SDK | Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | Cache 2048 tokens: prefill / decode (tok/s) | KL vs CPU F32 | Top token identico |
|---|---|---:|---:|---|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 8,23 | 48,7 | 49,1 / 8,02 | 2,8e-05 | 99,5% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 11,6 | 49,6 | 49,7 / 11,2 | 0,0067 | 96,3% |

Medido con `llama-bench pp512` y `tg64`; exactitud con `llama-perplexity --kl-divergence` sobre 6 ventanas de 256 tokens. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria: la configuracion recomendada por la model card asigna 18.432 MB (`NPX_MEMORY_MB=18432`) al NPX6 para FP16 con contexto 4.096 y `-fa on`; en W8A8 el consumo sera menor, aunque el valor exacto no esta documentado.
- Hardware objetivo: Renesas R-Car X5H con una instancia NPX6 (12 nucleos a 1.066 MHz), xOS v4.32, con driver de NPU cargado y SDK `npx-llm-b001-1.0-rc5.tgz` (SHA-256 `f098788c5e6cfa8076497356e06d0c4ed2c8cf7bcec59f427416ca1a096d7d3c`) desde el portal seguro de Renesas (requiere myRenesas).
- GPU de escritorio: no aplica; los comandos de ejecucion del port apuntan al NPU. El GGUF es utilizable con llama.cpp en CPU, pero NPX_Toolkit es el unico backend validado en la model card.
- Opciones de despliegue: `llama-cli`, `llama-server` (API compatible con OpenAI) y `llama-bench` dentro del SDK, con flags `-fa on -t 4 -nkvo --no-mmap -c 4096`; `--list-devices` debe mostrar NPX antes de ejecutar.
- Latencia y throughput: 8,23 tok/s en decodificacion FP16 y 11,6 tok/s en W8A8; prefill de ~49 tok/s. Con 2.048 tokens ya en cache, el prefill se mantiene (~49,1 y 49,7 tok/s) y la decodificacion queda en 8,02 y 11,2 tok/s.

## Comparativa con modelos similares

| Aspecto | Jamba-Reasoning-3B (Renesas GGUF) | Llama 3.2 3B Instruct | Qwen2.5 3B Instruct |
|---|---|---|---|
| Parametros | ~3B | 3,2B | 3,09B |
| Arquitectura | Hibrida Transformer+Mamba | Transformer denso | Transformer denso |
| Contexto | 4.096 en los ejemplos | 128k | 32k |
| Licencia | Apache 2.0 | Llama 3.2 Community | Apache 2.0 |
| Formato principal | GGUF FP16/CPU+NPU (NPX_Toolkit) | GGUF, safetensors | GGUF, safetensors |
| Rendimiento en benchmark: no disponible para este port | — | — | — |
| Disponibilidad en NPU R-Car X5H | si (validado con SDK) | no documentado | no documentado |

Nota: la comparativa se limita a metas y no a mediciones, porque la informacion proporcionada no incluye resultados comparativos del modelo base frente a otros.

## Limitaciones y advertencias

- El repositorio es un port, no un model card autonomo: el modelo real, los pesos y los datos de entrenamiento estan en `ai21labs/AI21-Jamba-Reasoning-3B`; la model card de Renesas no cubre idiomas, sesgos, composicion del dataset ni evaluaciones academicas.
- La licencia Apache 2.0 se hereda del modelo base y no impone restricciones adicionales, pero conviene revisar terminos de terceros del GGUF y del propio SDK (el SDK se distribuye por un portal seguro con login, sin licencia indicada en esta informacion).
- Riesgo de alucinacion: un modelo de razonamiento de 3B tiene un espacio de conocimiento reducido y puede producir pasos de razonamiento plausibles pero incorrectos; los casos de uso autonomo (control de sistemas, atencion al cliente sin revision humana) requieren supervision.
- La precision W8A8 degrada la salida respecto a FP16 (divergencia KL de 0,0067 frente a 2,8e-05; 96,3% de coincidencia en el token top). Para tareas sensibles conviene evaluar la precision en contexto.
- El contexto de trabajo en los ejemplos es 4.096 tokens; no esta confirmado el maximo real de la arquitectura hibrida, y su gestión en NPU limita el estado disponible.
- Dependencias del SDK: requiere R-Car X5H, xOS v4.32, driver de NPU y 18.432 MB asignados al NPU; no es portable a otros aceleradores sin adaptacion.
- No hay documentacion de soporte de function calling, multilingue ni de plantillas de chat en la informacion disponible; cualquier integracion con agentes debe validarse manualmente.
- El modelo base es de fecha temprana (2025) y el port es reciente (2026); no hay historial de mantenimiento publicado en la model card.

## Enlaces

- Repositorio del port: https://huggingface.co/Renesas/Jamba-Reasoning-3B-GGUF
- Modelo base: https://huggingface.co/ai21labs/AI21-Jamba-Reasoning-3B
- GGUF FP16 verificado: https://huggingface.co/ai21labs/AI21-Jamba-Reasoning-3B-GGUF/blob/462e08a43c3c32f6b8b85f79ff0796e484d7b65a/jamba-reasoning-3b-F16.gguf
- Repositorio GGUF de AI21: https://huggingface.co/ai21labs/AI21-Jamba-Reasoning-3B-GGUF
- Dashboard de IA de Renesas: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro de Renesas (Gen5 R-Car X5x SW AI): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Commit de los pesos: `462e08a43c3c32f6b8b85f79ff0796e484d7b65a`
