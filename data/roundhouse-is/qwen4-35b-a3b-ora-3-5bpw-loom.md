# roundhouse-is/Qwen4-35B-A3B-Ora-3.5bpw-loom

## Resumen

Qwen4-35B-A3B-Ora-3.5bpw-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario roundhouse-is a partir del checkpoint GGUF cuantizado a 3,5 bits por peso `oracomputing/Qwen4-35B-A3B-Ora-GGUF`. No es un modelo entrenado desde cero, sino un artefacto de empaquetado y optimizacion para servir el modelo base Qwen4-35B-A3B (variante Ora) en GPUs AMD Radeon mediante el runtime `loom-serve` del ecosistema Loom/HRX.

El modelo subyacente es un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (de ahi la nomenclatura A3B), con capacidad de vision y una ventana de contexto nativa de 1.048.576 tokens. El paquete incluye decodificacion especulativa basada en MTP (multi-token prediction) y esta orientado a inferencia local de alto rendimiento en hardware AMD.

Su relevancia actual radica en que demuestra una alternativa funcional a llama.cpp sobre ROCm en GPUs Radeon consumer/prosumer (R9700), con mejoras medidas de entre el 97 % y el 186 % en prefill y hasta el 117 % en decodificacion greedy frente al mejor backend de llama.cpp en la misma maquina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con vision y MTP para decodificacion especulativa |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones, segun nomenclatura A3B) |
| Longitud de contexto | 1.048.576 tokens nativos; 262.144 tokens por peticion en el preset para Radeon AI PRO R9700 |
| Tipos de cuantizacion | GGUF a 3,5 bits por peso (3.5bpw); proyector multimodal BF16 (`mmproj-Qwen4-35B-A3B-BF16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como paquete Loom (`.loom` + `model.json`) |
| Modelo base | oracomputing/Qwen4-35B-A3B-Ora-GGUF |
| Pipeline | image-text-to-text |
| Runtime | loom-serve (hrx-loom 0.3.0) |
| Hardware objetivo | AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |

## Arquitectura y entrenamiento

El modelo subyacente Qwen4-35B-A3B-Ora es un transformer de arquitectura Mixture-of-Experts con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token a un orden de magnitud similar al de un modelo denso de 3B. Incorpora un codificador de vision para tareas image-text-to-text y un modulo MTP (multi-token prediction) que actua como drafter en decodificacion especulativa. La ventana de contexto nativa es de 1.048.576 tokens.

El paquete Loom no modifica los pesos: el checkpoint GGUF es el original de `oracomputing/Qwen4-35B-A3B-Ora-GGUF` (`Qwen4-35B-A3B-Ora-3.5bpw-00001-of-00002.gguf`). Lo que aporta el paquete es un preset de ejecucion para `loom-serve` con memoria fija (`--pool_backing=fixed`), espera activa de completions (`completion_spin_ns=4294967295`) y una compuerta de drafting que decide dinamicamente si aplicar decodificacion especulativa segun la carga. En el benchmark del autor, la aceptacion de tokens redactados fue del 70 % en un flujo y del 62 % en cuatro flujos concurrentes.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion de datos ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto muy largo (hasta 262.144 tokens por peticion en el preset R9700).
- Capacidad multimodal image-text-to-text: acepta imagenes junto con texto mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`.
- Modo de razonamiento opcional controlable mediante `enable_thinking` en `chat_template_kwargs` (etiquetas think).
- Decodificacion especulativa con MTP para acelerar la generacion en un solo flujo y en cargas concurrentes.
- Servicio compatible con API estilo OpenAI (`/v1/chat/completions`) a traves de `loom-serve`.
- Soporte de sampling recomendado por el modelo: `temperature 1.0, top_p 0.95, top_k 20`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados en la ficha).

## Casos de uso

- Inferencia local en GPUs AMD Radeon: el paquete esta disenado especificamente para servir el modelo en una Radeon AI PRO R9700 con `loom-serve`, ofreciendo 192,8-226,6 tok/s de decodificacion y 4.892-5.534 tok/s de prefill, lo que lo hace adecuado para estaciones de trabajo con hardware AMD donde llama.cpp ROCm rinde peor.
- Procesamiento de documentos largos: con 262.144 tokens por peticion en el preset R9700, el modelo puede ingerir libros tecnicos completos, expedientes o bases de codigo extensas en una sola llamada, con prefill de aproximadamente 5.000 tok/s para documentos de hasta 32k tokens.
- Analisis de imagenes con texto asociado: el pipeline image-text-to-text permite describir capturas, extraer informacion de diagramas o responder preguntas sobre imagenes combinadas con instrucciones textuales.
- Servicio multi-cliente de chat: el benchmark con 4 flujos concurrentes alcanza 400,4 tok/s agregados con un 62 % de aceptacion de drafting, lo que lo hace viable para equipos pequenos que comparten una unica GPU.
- Asistente con modo de razonamiento conmutable: la opcion `enable_thinking` permite activar razonamiento extendido para tareas complejas y desactivarlo para respuestas rapidas de baja latencia, sin cambiar de modelo.
- Integracion en Lemonade: el comando `lemonade pull roundhouse-is/Qwen4-35B-A3B-Ora-3.5bpw-loom` permite desplegar el paquete como servidor local de chat compatible con clientes OpenAI sin configurar el runtime manualmente.
- Evaluacion comparativa de runtimes: el paquete incluye metodologia y datos de `info.json` para reproducir la comparacion Loom frente a llama.cpp ROCm en la misma maquina, util para equipos que evaluan motores de inferencia en AMD.

## Benchmarks y rendimiento

Rendimiento medido en AMD EPYC 7452 32-Core, AMD Radeon AI PRO R9700, Fedora Linux 45, con `hrx-loom 0.3.0`, frente a llama.cpp ROCm `llamacpp-rocm/b1405` usando el mismo GGUF, misma maquina y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto, sampling recomendado | 192,8 | — | 49 % |
| Decode tok/s, prompt corto, greedy | 200,2 | +117 % | 50 % |
| Decode tok/s, contexto 2k, sampling recomendado | 211,5 | — | 45 % |
| Decode tok/s, contexto 2k, greedy | 226,6 | — | 46 % |
| Decode tok/s, contexto 32k | 187,6 | — | 52 % |
| Prefill tok/s, documento 1k | 4.892,6 | +186 % | 13 % |
| Prefill tok/s, documento 2k | 5.534,3 | +175 % | 15 % |
| Prefill tok/s, documento 8k | 4.898,5 | +97 % | 15 % |
| Prefill tok/s, documento 16k | 5.061,1 | +112 % | 17 % |
| Prefill tok/s, documento 32k | 5.019,1 | +134 % | 20 % |
| 4 flujos, decode agregado tok/s | 400,4 | +102 % | 28 % |
| Tokens redactados aceptados (speculative decoding) | 70 % | n/a | n/a |

Notas de metodologia: valores medianos de 1-2 sesiones (mediana de 4 muestras en `decode_2k` y `decode_2k_sampled`, una muestra en el resto, 3 en 4 flujos); sin barrido de ajuste en ninguno de los dos motores; drafting con MTP y profundidad 3 en ambos; roofline calculado para gfx1201, 32 GB, 2,35 GHz, 613 GB/s y 214 TFLOP/s. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint cuantizado a 3,5 bpw sobre 35B parametros ocupa aproximadamente 15-16 GB para los pesos, mas el proyector multimodal BF16 y las estructuras del pool de memoria; el preset esta dimensionado para una GPU de 32 GB (Radeon AI PRO R9700).
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201, 32 GB) es el objetivo declarado del paquete. No se han validado otras GPUs, aunque la ficha indica que los archivos del paquete son los mismos en cualquier GPU.
- GPU consumer: con 15-16 GB de pesos en 3,5 bpw, el modelo puede caber teoricamente en GPUs consumer de 24 GB o 32 GB, pero no hay mediciones publicadas fuera de la R9700.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0, instalable con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull roundhouse-is/Qwen4-35B-A3B-Ora-3.5bpw-loom`) y llama.cpp ROCm como alternativa (usando el GGUF base directamente con `-ngl 99 -cram 0 --mmproj mmproj-Qwen4-35B-A3B-BF16.gguf --spec-type draft-mtp --spec-draft-n-max 3 -c 35024 -kvu -np 4`).
- Latencia y throughput: 187,6-226,6 tok/s de decode en un flujo y 400,4 tok/s agregados en 4 flujos; prefill de 4.892-5.534 tok/s en documentos de 1k-32k tokens, segun las mediciones del autor en R9700.
- Flags relevantes de `loom-serve`: `completion_spin_ns=4294967295` para espera activa y `--pool_backing=fixed` para reservar el pool de memoria de antemano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ora-3.5bpw-loom (este) | 35B totales / 3B activos | 1.048.576 nativos; 262.144 por peticion en preset R9700 | 192,8-226,6 tok/s decode; 4.892-5.534 tok/s prefill en R9700 | MIT | Hugging Face, paquete Loom para AMD |
| oracomputing/Qwen4-35B-A3B-Ora-GGUF | 35B totales / 3B activos | 1.048.576 | Mismo GGUF base; rendimiento via llama.cpp ROCm inferior segun el benchmark del autor | MIT (heredada) | Hugging Face |
| llama.cpp ROCm `llamacpp-rocm/b1405` ejecutando el mismo GGUF | 35B totales / 3B activos | Limitado por `-c 35024` en la configuracion comparada | Base de comparacion: +97 % a +186 % por debajo de Loom en prefill y +117 % en decode greedy | MIT | Repositorio llama.cpp |

No se dispone de datos de calidad (benchmarks academicos) ni de comparativas con otros modelos de 35B MoE en la informacion proporcionada.

## Limitaciones y advertencias

- La comparacion de rendimiento la publica el propio autor del paquete; no hay evaluacion independiente y los margenes frente a llama.cpp se midieron en una unica maquina y sesion.
- El paquete esta orientado y validado en una Radeon AI PRO R9700; el rendimiento en otras GPUs AMD o NVIDIA no esta documentado.
- La ventana de contexto por peticion en el preset R9700 es de 262.144 tokens, cuatro veces menor que el contexto nativo de 1.048.576; superar ese limite requiere otro preset o ajuste de memoria.
- La cuantizacion a 3,5 bpw puede degradar la calidad respecto a pesos de mayor precision; no hay benchmarks de calidad publicados para cuantificar la perdida.
- No se declaran los idiomas soportados; el comportamiento en castellano u otros idiomas distintos del ingles no esta verificado.
- Riesgo de alucinacion: no disponible en la informacion proporcionada, aunque es inherente a los modelos de lenguaje generativos.
- Sesgos conocidos: no disponible.
- Licencia MIT en el paquete; el uso comercial esta permitido por la licencia, pero conviene verificar las condiciones del modelo base `oracomputing/Qwen4-35B-A3B-Ora-GGUF` y de Qwen4.
- El paquete depende de `hrx-loom 0.3.0` y del ecosistema Loom; la compatibilidad con versiones futuras no esta garantizada.
- El repo tiene 107 descargas y 0 likes en el momento de la consulta: es un artefacto poco validado por la comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/roundhouse-is/Qwen4-35B-A3B-Ora-3.5bpw-loom
- Modelo base GGUF: https://huggingface.co/oracomputing/Qwen4-35B-A3B-Ora-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de generacion loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Datos de rendimiento y roofline: `info.json` dentro del repositorio del paquete
