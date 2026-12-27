# Renesas/RWKV6-World-v3-7B-GGUF

## Resumen

RWKV6-World-v3-7B-GGUF es una distribucion cuantizada en formato GGUF del modelo RWKV/v6-Finch-7B-World3-HF, publicada por Renesas para ejecutar inferencia sobre la NPU NPX6 del SoC Renesas R-Car X5H mediante su SDK NPX_Toolkit (un fork de llama.cpp con backend de NPU). No es un modelo nuevo: es un empaquetado y una cuantizacion W8A8 optimizada para hardware automovilistico y de borde de Renesas, acompanada de las cifras de rendimiento medidas en placa.

La relevancia practica esta en que permite ejecutar un modelo de 7.635.746.816 parametros en un NPU embebido con 12 nucleos a 1066 MHz y batch 1, con licencia Apache 2.0 y compatibilidad con la interfaz OpenAI de `llama-server`. Las cifras medidas son 3,36 tok/s en decodificacion con FP16 y 5,03 tok/s con W8A8, con una divergencia KL frente a CPU en F32 de 0,0015 y 0,028 respectivamente.

El repositorio aloja unicamente el fichero W8A8; el GGUF FP16 de referencia vive en el repositorio de `mradermacher` en un commit concreto. El modelo base es RWKV v6 "Finch" 7B, de la familia RWKV, orientada a inferencia con estado recurrente en lugar de atencion cuadratica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV v6 (Finch), red neuronal recurrente lineal con mezcla de canales (base: v6-Finch-7B-World3-HF) |
| Parametros totales | 7.635.746.816 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en los comandos de referencia del SDK (`-c 4096`); el modelo base soporta ventanas mayores segun se indica en el ejemplo de benchmark con 2048 tokens ya en cache, pero no se especifica el maximo |
| Tipos de cuantizacion | FP16 y W8A8 (enteros de 8 bits con una escala por fila, `ffn_down` en FP16); no se publican otros niveles |
| Idiomas soportados | no disponible (el modelo base se denomina "World3", sin listado explicito de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (f16 y Q8_0 con row-scale) |

## Arquitectura y entrenamiento

La arquitectura subyacente es RWKV v6 "Finch", un modelo recurrente lineal que combina atencion lineal en el tiempo (RWKV-TS, time mixing) con mezcla de canales, lo que evita el coste cuadratico de la atencion estandar y permite decodificacion con estado constante. El checkpoint proviene de la serie World3 de RWKV, lo que en la convencion de la familia indica un entrenamiento multilingue mas amplio que las variantes solo en ingles.

No se han publicado datos de entrenamiento en la informacion disponible: numero de tokens, composicion del dataset, si hubo RLHF, DPO o ajuste por instrucciones, ni detalles del proceso de alineado. Tampoco se documenta el proceso de cuantizacion mas alla de lo indicado: el fichero W8A8 se genera desde el GGUF FP16 con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16` del propio SDK, y el FP16 proviene de `mradermacher/v6-Finch-7B-World3-HF-GGUF` en el commit `75d46fd`. La innovacion destacable del paquete es la ejecucion sobre backend NPU con memoria NPX asignada (`NPX_MEMORY_MB=18432`) y la variante W8A8 que reduce memoria y acelera la decodificacion a cambio de precision.

## Capacidades

- Generacion de texto autoregresiva en modo conversacional (etiqueta `conversational` en metadatos; formato de chat integrado en llama.cpp `User:` / `Assistant:`).
- Inferencia con estado recurrente, sin necesidad de reproducir todo el contexto en cada paso en arquitecturas RWKV.
- Integracion con API compatible con OpenAI mediante `llama-server` del NPX_Toolkit.
- Raices multilingues por la variante "World3", aunque no se lista el conjunto exacto de idiomas.
- Ejecucion en NPU con dos precisiones: FP16 y W8A8.
- Soporte de interoperabilidad con la pila llama.cpp (`llama-cli`, `llama-server`, `llama-bench`, `llama-perplexity`).
- No se documentan capacidades de vision, audio, tool calling, uso de agentes, modo de razonamiento ni matematica avanzada en la informacion disponible.

## Casos de uso

- Inferencia en vehiculo sobre R-Car X5H: el modelo corre en la NPU NPX6 del SoC con 18 GB de memoria reservada, apto para funciones de asistente embebido a bordo sin depender de la nube; las cifras de 3,36-5,03 tok/s fijan el regimen real de respuesta.
- Sistemas de cabina con API OpenAI: el `llama-server` del SDK expone un endpoint compatible con OpenAI, de modo que una aplicacion existente puede apuntar a la NPU cambiando la URL y el modelo.
- Prototipado y comparacion de cuantizaciones: disponer simultaneamente del FP16 y del W8A8 con SHA-256 verificables permite reproducir la tabla de rendimiento y validar la divergencia KL de 0,028 antes de elegir precision.
- Validacion en pipeline de integracion: los comandos `llama-bench` con `pp512`, `tg64` y `-d 2048` permiten incluirlo en un check de regresion de rendimiento y memorias durante el ciclo de actualizacion del SDK.
- Documentacion tecnica y autocompletado en flujos de trabajo con contexto de 4K: para entradas moderadas, el prefill medido de 31,5-34,5 tok/s en 512 tokens hace viables consultas documentales de una o dos paginas.
- Investigacion en modelos recurrentes lineales: el repositorio permite medir en placa la discrepancia numerica entre F32 en CPU, FP16 y W8A8 en un modelo real de 7,6B, util para estudiar estabilidad de cuantizacion en arquitecturas no transformadoras.

## Benchmarks y rendimiento

Se han publicado mediciones de rendimiento en placa, no de evaluación de calidad del modelo:

| SDK | Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | KL vs CPU F32 | Mismo top token |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 3,36 | 31,5 | 0,0015 | 99,1% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 5,03 | 34,5 | 0,028 | 90,6% |

Con 2048 tokens ya en cache: FP16 prefill 31,4 tok/s y decode 3,31 tok/s; W8A8 prefill 34,7 tok/s y decode 5,03 tok/s. Las pruebas se hicieron con una instancia de NPU NPX6 (12 nucleos, 1066 MHz) y batch 1; la divergencia KL se midio con `llama-perplexity --kl-divergence` frente a CPU en F32 sobre 6 x 256 tokens.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, perplexity absoluta) ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Renesas R-Car X5H con una instancia de NPU NPX6 (12 nucleos a 1066 MHz); se recomienda reservar 18432 MB de memoria NPU (`NPX_MEMORY_MB=18432`).
- VRAM/RAM estimada: no documentada. El repositorio completo ocupa 8,5 GB, coherente con un GGUF FP16 de unos 15 GB de pesos si se calcula a partir de 7,63B parametros a 2 bytes; el comando de referencia asigna 18 GB.
- Consumo en GPU consumer: no documentado; el SDK aplaza la ejecucion a la NPU del R-Car X5H, no a GPU discreta.
- Opciones de despliegue: `llama-cli`, `llama-server` (API compatible OpenAI), `llama-bench` y `llama-perplexity` del NPX_Toolkit 1.0-rc5; compatible con ficheros GGUF de llama.cpp, con `--no-jinja` obligatorio para el formato de chat.
- Latencia y throughput: 3,36 tok/s (FP16) y 5,03 tok/s (W8A8) en decode; 31,5 y 34,5 tok/s en prefill de 512 tokens.
- Requisitos de software: driver NPU cargado, xOS v4.32 en la placa y el paquete `npx-llm-b001-1.0-rc5.tgz` descargado del portal seguro de Renesas con cuenta myRenesas.
- Flags relevantes: `-fa on`, `-t 4`, `-nkvo`, `--no-mmap` (FP16), `--no-jinja`, `-c 4096`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en NPU NPX6 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/RWKV6-World-v3-7B-GGUF (este) | 7,64B | 4096 (configurado) | 3,36-5,03 tok/s decode | Apache 2.0 | Hugging Face, requiere SDK de portal seguro |
| RWKV/v6-Finch-7B-World3-HF (base) | no disponible | no disponible | no medido | Apache 2.0 | Hugging Face |
| mradermacher/v6-Finch-7B-World3-HF-GGUF | no disponible | no disponible | no medido | Apache 2.0 (heredada) | Hugging Face |
| Otras renovaciones Renesas del AI Dashboard | no disponible | no disponible | comparables en el panel | no disponible | Hugging Face Spaces |

No se han publicado comparativas con otros modelos de 7B (Llama, Qwen, Mistral, etc.) en la informacion disponible; el panel de Renesas (AI Dashboard) se cita como fuente de comparacion, sin cifras en este material.

## Limitaciones y advertencias

- El GGUF almacena una plantilla de chat que, segun la propia model card, no se corresponde con este modelo; es obligatorio usar `--no-jinja` y el formato nativo `User:` / `Assistant:` de llama.cpp para RWKV World.
- El W8A8 implico una perdida de calidad medible: 90,6% de coincidencia en el top token frente a FP32 (99,1% en FP16) y una KL de 0,028, aproximadamente 19 veces mayor que la del FP16. Aceptable para generacion general, arriesgado en tareas sensibles a la exactitud numerica.
- Solo se midio con batch 1 y prompts de 512 tokens; no se documenta rendimiento en concurrencia ni con ventanas largas cercanas al limite de contexto.
- No se publican datos de sesgo, alucinacion ni evaluación de seguridad del modelo; la procedencia es un checkpoint comunitario ("World3") sin model card detallada en este repositorio.
- No se lista el conjunto de idiomas soportados, lo que impide garantizar calidad en castellano.
- La dependencia del SDK NPX_Toolkit y del portal seguro de Renesas limita la escalabilidad y la portabilidad; el paquete esta en estado RC (1.0-rc5) y probado sobre xOS v4.32 y un SoC concreto.
- La licencia Apache 2.0 permite uso comercial, pero el SDK y el hardware tienen sus propias condiciones (login en myRenesas, licencias de Renesas).
- Los ficheros se distribuyen con SHA-256 publicados; conviene verificarlos antes de producir, pues la model card condiciona las cifras a un commit concreto.
- El repositorio solo incluye el W8A8; el FP16 debe descargarse de un tercero (`mradermacher`), lo que anade un eslabon de confianza externo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/RWKV6-World-v3-7B-GGUF
- Modelo base: https://huggingface.co/RWKV/v6-Finch-7B-World3-HF
- GGUF FP16 de referencia: https://huggingface.co/mradermacher/v6-Finch-7B-World3-HF-GGUF/blob/75d46fd1b67a91657592aac4f34460d323a24c7d/v6-Finch-7B-World3-HF.f16.gguf
- NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Documentacion getting-started del SDK: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Portal de descarga del SDK: https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
