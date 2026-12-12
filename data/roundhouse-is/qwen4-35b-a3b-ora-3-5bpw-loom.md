# roundhouse-is/Qwen4-35B-A3B-Ora-3.5bpw-loom

## Resumen

Qwen4-35B-A3B-Ora-3.5bpw-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `oracomputing/Qwen4-35B-A3B-Ora-GGUF`, un modelo de la familia Qwen4 con arquitectura Mixture-of-Experts de 35.000 millones de parametros totales y 3.000 millones activos por token, segun indica el nombre del checkpoint. El paquete lo publica el usuario `roundhouse-is` y esta optimizado especificamente para la GPU AMD Radeon AI PRO R9700 (arquitectura gfx1201, 32 GB de VRAM), generado con el flujo de trabajo `loom-skills` del ecosistema Loom.

El modelo base es multimodal (`image-text-to-text`), con licencia MIT y cuantizacion de 3,5 bits por peso. La relevancia de este paquete no reside en el modelo en si, sino en el motor de inferencia: Loom es un runtime de ROCm que compite con llama.cpp en hardware AMD, y el autor publica mediciones comparativas detalladas que muestran mejoras de hasta el 117 % en decodificacion greedy y del 186 % en prefill frente a llama.cpp ROCm, ademas de decodificacion especulativa con MTP y una tasa de aceptacion del 70 %.

El contexto nativo del modelo es de 1.048.576 tokens, aunque el preset de este paquete limita el servicio a 262.144 tokens por peticion en la R9700 por restricciones del pool de memoria. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,0 GB, lo que sugiere que los pesos se referencian desde el checkpoint base y no se duplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; el checkpoint base se distribuye en GGUF |
| Parametros totales | 35.000 millones (segun nomenclatura 35B-A3B) |
| Parametros activos | 3.000 millones (segun nomenclatura 35B-A3B) |
| Longitud de contexto | 1.048.576 tokens nativos; 262.144 tokens por peticion en el preset para R9700 |
| Tipos de cuantizacion | 3,5 bits por peso (checkpoint `Qwen4-35B-A3B-Ora-3.5bpw`); el paquete incluye un `mmproj-Qwen4-35B-A3B-BF16.gguf` para vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts: 35.000 millones de parametros totales de los que se activan 3.000 millones por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion propia de un modelo mucho mayor. El checkpoint es multimodal (`image-text-to-text`), con un proyector de vision separado en BF16 (`mmproj-Qwen4-35B-A3B-BF16.gguf`), y soporta decodificacion especulativa mediante Multi-Token Prediction (MTP), segun las etiquetas `mtp` y `speculative-decoding` del paquete.

El paquete Loom en si no modifica los pesos: es un artefacto de despliegue que incluye programas `.loom` y una tarjeta `model.json` con presets de memoria, configuracion de pooling (`--pool_backing=fixed`) y una puerta de drafting que decide dinamicamente cuando activar la decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline `image-text-to-text` indica soporte de entrada de imagen y texto.
- Razonamiento con modo thinking opcional: la API acepta `chat_template_kwargs: {"enable_thinking": false}` para desactivarlo, lo que implica que existe un modo de razonamiento extendido con etiquetas think.
- Decodificacion especulativa con MTP: el paquete activa un drafter interno con profundidad 3 y una tasa de aceptacion medida del 70 % en un solo stream y del 62 % en cuatro streams.
- Servicio multi-stream: soporta al menos 4 peticiones paralelas con un rendimiento agregado de 400,4 tok/s en la R9700.
- Servidor compatible con la API OpenAI (`/v1/chat/completions`) a traves de `loom-serve`.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia local en GPU AMD: el paquete esta disenado para la Radeon AI PRO R9700 y se instala con `lemonade pull` o `loom-fetch`, lo que permite montar un endpoint compatible con OpenAI en hardware AMD de consumo profesional sin depender de CUDA.
- Procesamiento de documentos largos: con 262.144 tokens de contexto por peticion en la R9700 y un prefill de aproximadamente 5.000 tok/s en documentos de 1k a 32k tokens, es adecuado para resumir o extraer informacion de contratos, informes o bases de codigo extensas.
- Analisis de imagenes con texto: el pipeline `image-text-to-text` permite enviar imagenes junto a preguntas, util para inspeccion de capturas, extraccion de datos de formularios escaneados o descripcion de diagramas tecnicos.
- Asistentes conversacionales multi-turno: la ventana de contexto de hasta 262k tokens permite mantener historiales largos sin truncar, y el servidor multi-stream atiende varias conversaciones concurrentes con 400 tok/s agregados.
- Generacion de codigo asistida: con 3.000 millones de parametros activos y decodificacion de aproximadamente 190-226 tok/s, es viable para autocompletado y generacion de funciones en un IDE o en un pipeline de CI/CD, siempre que se valide la correccion del codigo generado.
- Prototipado e investigacion en hardware AMD: el paquete incluye mediciones reproducibles (comandos de llama.cpp, argumentos del servidor, semillas fijas) que permiten comparar el rendimiento de Loom frente a llama.cpp ROCm en la misma maquina.
- Servicio de razonamiento por lotes: con prefill superior a 5.000 tok/s en documentos de 2k tokens, es adecuado para tareas de clasificacion o extraccion sobre lotes de documentos donde el coste dominante es el procesamiento del prompt.

## Benchmarks y rendimiento

Mediciones del autor en AMD Radeon AI PRO R9700 (gfx1201, 32 GB, 2,35 GHz, 613 GB/s, 214 TFLOP/s) con AMD EPYC 7452, Fedora Linux 45, `hrx-loom` 0.3.0, comparadas contra llama.cpp ROCm `llamacpp-rocm/b1405` con el mismo GGUF y las mismas peticiones:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto, muestreo recomendado | 192,8 | — | 49 % |
| Decode tok/s, prompt corto, greedy | 200,2 | +117 % | 50 % |
| Decode tok/s, contexto 2k, muestreo recomendado | 211,5 | — | 45 % |
| Decode tok/s, contexto 2k, greedy | 226,6 | — | 46 % |
| Decode tok/s, contexto 32k | 187,6 | — | 52 % |
| Prefill tok/s, documento 1k | 4.892,6 | +186 % | 13 % |
| Prefill tok/s, documento 2k | 5.534,3 | +175 % | 15 % |
| Prefill tok/s, documento 8k | 4.898,5 | +97 % | 15 % |
| Prefill tok/s, documento 16k | 5.061,1 | +112 % | 17 % |
| Prefill tok/s, documento 32k | 5.019,1 | +134 % | 20 % |
| 4 streams, decode agregado | 400,4 | +102 % | 28 % |
| Tokens redactados aceptados (especulativa) | 70 % | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores son exclusivamente de rendimiento de inferencia.

## Requisitos de hardware

- VRAM estimada: el checkpoint de 35.000 millones de parametros a 3,5 bits por peso ocupa aproximadamente 15-16 GB, mas el proyector de vision en BF16; el preset del paquete reserva un pool de memoria fijo (`--pool_backing=fixed`) dimensionado para servir hasta 262.144 tokens por peticion en una GPU de 32 GB.
- GPU recomendada: AMD Radeon AI PRO R9700 (32 GB, gfx1201), unica GPU validada en las mediciones del autor. No se dispone de datos para otras GPU.
- GPU de consumo: la R9700 es una GPU profesional de escritorio; no hay informacion sobre funcionamiento en GPUs de consumo mas economicas ni en GPUs NVIDIA.
- Opciones de despliegue: `loom-serve` (runtime propio del ecosistema Loom, instalable con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull roundhouse-is/Qwen4-35B-A3B-Ora-3.5bpw-loom`). El checkpoint GGUF base tambien puede ejecutarse con llama.cpp ROCm, segun la comparativa del autor.
- Latencia y throughput: decode de 187,6-226,6 tok/s en un stream y 400,4 tok/s agregados con 4 streams; prefill de 4.892-5.534 tok/s. El ajuste `completion_spin_ns=4294967295` (espera activa de CPU) es el usado en las mediciones y consume CPU mientras hay trabajo en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ora (este paquete, Loom) | 35B totales / 3B activos | 1.048.576 nativo; 262.144 por peticion en R9700 | 192,8-226,6 tok/s decode; 4.892-5.534 tok/s prefill en R9700 | MIT | Paquete Loom en Hugging Face |
| Qwen4-35B-A3B-Ora (llama.cpp ROCm) | 35B totales / 3B activos | Configurado a 35.024 en la comparativa (`-c 35024`) | Inferior en todas las filas medidas (margen de Loom de +97 % a +186 %) | MIT | GGUF en Hugging Face |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos alternativos comparables en la documentacion proporcionada mas alla del propio checkpoint base ejecutado con llama.cpp.

## Limitaciones y advertencias

- El paquete esta validado unicamente en AMD Radeon AI PRO R9700; no hay datos de rendimiento ni de compatibilidad en otras GPU, y el autor indica que los ficheros del paquete son los mismos en todas las GPU pero el preset de memoria esta dimensionado para 32 GB.
- El contexto por peticion queda limitado a 262.144 tokens en la R9700 aunque el modelo nativo soporte 1.048.576; en otras GPU el limite dependera del preset.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; en maquinas con pocos nucleos o cargas concurrentes puede degradar el rendimiento del sistema.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia (2026-12-11), sin historial de uso ni validacion independiente.
- Las mediciones comparativas las publica el propio autor del paquete; no se han verificado de forma independiente y la metodologia declara medianas de 1-2 sesiones con una sola muestra en varias filas.
- No hay informacion sobre sesgos, riesgo de alucinacion, calidad multilingue ni comportamiento en tool calling; al ser un modelo de 3.000 millones de parametros activos, cabe esperar menor robustez en tareas de razonamiento complejo que modelos densos de mayor tamano activo.
- La licencia MIT del paquete no exime de verificar la licencia del checkpoint base `oracomputing/Qwen4-35B-A3B-Ora-GGUF` antes de un uso comercial.
- El ecosistema Loom (`hrx-loom`, `loom-skills`, `loom-serve`) es reciente y poco extendido; la version fijada es 0.3.0 y la API puede cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roundhouse-is/Qwen4-35B-A3B-Ora-3.5bpw-loom
- Checkpoint base: https://huggingface.co/oracomputing/Qwen4-35B-A3B-Ora-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
