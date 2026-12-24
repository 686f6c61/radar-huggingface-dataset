# roundhouse-is/Ternary-Bonsai-2.5-27B-loom

## Resumen

`roundhouse-is/Ternary-Bonsai-2.5-27B-loom` es un paquete de despliegue en formato Loom (`.loom` más un `model.json`) construido sobre el checkpoint GGUF sin modificar `prism-ml/Ternary-Bonsai-2.5-27B-GGUF`, en su variante `Ternary-Bonsai-2.5-27B-Q2_0-mtp.gguf`. Lo publica el usuario `roundhouse-is` con el flujo de trabajo `loom-skills`, y su objetivo es ofrecer una ruta de ejecución optimizada en GPU AMD, específicamente el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB).

El modelo subyacente es un modelo ternario de 27.000 millones de parámetros con cuantización Q2_0, capacidades de visión (pipeline `image-text-to-text`) y decodificación especulativa mediante MTP (multi-token prediction). El paquete incluye la configuración de servidor `loom-serve`, los ajustes de memoria y los valores medidos frente a llama.cpp ROCm.

Su relevancia actual es práctica: la ficha del autor documenta un rendimiento medido de 49,3 tok/s en decodificación con prompt corto (+45 % frente al mejor llama.cpp) y 484,1 tok/s en prefilling de 32k (+81 %), lo que lo convierte en una alternativa concreta para desplegar modelos grandes cuantizados en hardware AMD de consumo y estación de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer de pesos ternarios con cuantizacion Q2_0, cabecera multimodal (vision) y prediccion multi-token (MTP). No se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 27B (segun el nombre del modelo; no se publica desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en el paquete; el benchmark evalua hasta 32k tokens y la configuracion de llama.cpp usa `-c 35024` |
| Tipos de cuantizacion | Q2_0 (ternaria). Unica variante en el repositorio Loom |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (base `Ternary-Bonsai-2.5-27B-Q2_0-mtp.gguf`) empaquetado en formato Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La informacion disponible no documenta el entrenamiento del modelo base: no se especifica el numero de tokens, la composicion del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento. Lo unico observable es que se trata de un modelo de 27B con cuantizacion ternaria Q2_0, capacidad multimodal de vision y soporte de decodificacion especulativa mediante MTP.

El paquete Loom anade innovaciones de sistema, no de modelo: decodificacion especulativa con profundidad de borrador 3 y compuerta de drafting automatica, espera activa de finalizacion de GPU (`completion_spin_ns=4294967295`), compromiso fijo del pool de memoria (`--pool_backing=fixed`) y una configuracion preajustada por GPU objetivo. En las mediciones del autor, la decodificacion especulativa alcanzo un 69 % de tokens aceptados en las peticiones de la compuerta `spec`.

## Capacidades

- Generacion de texto en modo chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento multimodal de imagen y texto (`image-text-to-text`, etiqueta `vision`).
- Modo de razonamiento opcional, desactivable con `chat_template_kwargs: {"enable_thinking": false}` (etiquetas think).
- Decodificacion especulativa con MTP, con profundidad de borrador configurable (valor usado: 3).
- Servicio concurrente: el benchmark reporta 4 flujos en paralelo.
- Capacidades multilingues: no disponibles.
- Soporte de tool calling y agentes: no documentado en la informacion disponible.

## Casos de uso

- Inferencia local en Strix Halo: un equipo Ryzen AI Max+ 395 con GPU integrada puede servir el modelo Q2_0 a ~46 tok/s en contexto de 2k y ~31,5 tok/s en 32k, lo que permite usar un modelo de 27B sin GPU discreta.
- Despliegue en estacion de trabajo Radeon AI PRO R9700: con 32 GB de VRAM y la configuracion `loom-serve` documentada, el paquete se instala con `lemonade pull` y queda operativo con un solo comando.
- Procesamiento de documentos largos con vision: los 484 tok/s de prefilling a 32k y la entrada de imagen permiten ingerir informes, PDFs escaneados o capturas y hacer preguntas sobre ellos en una sola pasada de contexto.
- Sustitucion directa de llama.cpp ROCm: la comparativa del autor muestra ventajas de +45 % en decodificacion corta y hasta +81 % en prefilling a 32k manteniendo el mismo GGUF y la misma maquina, por lo que sirve como sustituto sin recuantizar.
- Servicio multi-cliente ligero: con 4 flujos concurrentes y 82,6 tok/s agregados, es adecuado para equipos pequenos que necesiten un endpoint interno de chat con razonamiento opcional desactivado para reducir latencia.
- Integracion con front-end compatible con OpenAI: cualquier cliente que apunte a `http://127.0.0.1:8080/v1/chat/completions` funciona sin adaptador, incluido el toggle de modo pensamiento por peticion.
- Experimentacion con modelos ternarios: util para investigar el comportamiento practico de cuantizaciones ternarias de 27B en hardware AMD, dado que el paquete expone presets y metricas de roofline reproducibles.

## Benchmarks y rendimiento

Rendimiento medido en AMD RYZEN AI MAX+ 395 con Radeon 8060S (gfx1151), Fedora Linux 45, limite de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1392` con el mismo GGUF, la misma maquina y los mismos prompts. Se muestra la mediana del autor; los margenes dentro de ±3 % se consideran empate.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 49,3 | +45 % | 73 % |
| Decode tok/s, contexto 2k | 46,2 | no informado | 68 % |
| Decode tok/s, contexto 32k | 31,5 | no informado | 63 % |
| Prefill tok/s, documento 1k | 557,2 | +70 % | 63 % |
| Prefill tok/s, documento 2k | 553,3 | +69 % | 63 % |
| Prefill tok/s, documento 8k | 554,5 | +69 % | 65 % |
| Prefill tok/s, documento 16k | 530,5 | +76 % | 64 % |
| Prefill tok/s, documento 32k | 484,1 | +81 % | 62 % |
| 4 flujos, decode agregado tok/s | 82,6 | +49 % | 80 % |
| Tokens de borrador aceptados | 69 % | n/a | n/a |

Techo roofline usado: 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W. Medido el 2026-12-21 con `hrx-loom` 0.3.0. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo documentadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- VRAM: no se publica una cifra exacta de huella; el paquete preajusta el pool de memoria con `--pool_backing=fixed` y la configuracion de referencia de llama.cpp usa contexto de 35.024 tokens con `-ngl 99`.
- GPU consumer: el modelo en Q2_0 esta disenado para ejecutarse en GPUs integradas de Strix Halo; no hay datos para GeForce de consumo.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), carga con `loom-fetch huggingface:roundhouse-is/Ternary-Bonsai-2.5-27B-loom:chat` y opcion alternativa mediante Lemonade (`lemonade pull`).
- Latencia y throughput: medidos en Strix Halo a 85 W con espera activa (`completion_spin_ns=4294967295`); 49,3 tok/s en decodificacion corta y 484,1 tok/s de prefilling a 32k. No hay mediciones publicadas para R9700.
- Nota: la espera activa consume CPU mientras hay trabajo en GPU; usar `--pool_backing=fixed` reserva la memoria de golpe en lugar de crecer de forma elastica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-loom (este paquete) | 27B (ternario Q2_0) | No publicado; evaluado hasta 32k | 49,3 tok/s decode corto y 484,1 tok/s prefill 32k en Strix Halo | MIT | Paquete Loom en Hugging Face |
| Ternary-Bonsai-2.5-27B-GGUF (`prism-ml`) | 27B (ternario Q2_0) | no disponible | Es el mismo checkpoint; bajo llama.cpp ROCm rinde hasta 45-81 % menos segun la fila | no disponible | Repositorio GGUF en Hugging Face |
| llama.cpp ROCm (`llamacpp-rocm/b1392`) sobre el mismo GGUF | 27B (ternario Q2_0) | Configurado a 35.024 tokens | Base de comparacion en las mismas pruebas | MIT (llama.cpp) | Open source |

No hay datos suficientes para comparar con otros modelos de 27B o con modelos de vision de tamanos similares; la informacion disponible solo permite la comparacion entre este paquete Loom, el GGUF base y el motor llama.cpp.

## Limitaciones y advertencias

- La cuantizacion ternaria Q2_0 introduce perdida de precision frente a pesos de mayor bit-width; no se publican evaluaciones de calidad que cuantifiquen ese coste.
- La model card no documenta idiomas soportados, sesgos ni tasas de alucinacion.
- Las mediciones son de una sola sesion y de una sola maquina (Strix Halo a 85 W); los propios autores especifican que el ruido de la misma ejecucion es de ±3 % y que varias filas tienen una o tres muestras.
- No hay mediciones para la Radeon AI PRO R9700, por lo que el rendimiento en esa GPU es una incognita.
- El margen frente a llama.cpp solo se compara con llama.cpp ROCm y llama.cpp Vulkan sin barrido de ajustes en ninguno de los dos motores.
- La espera activa (`completion_spin_ns=4294967295`) incrementa el uso de CPU durante la inferencia; en entornos con CPU compartida puede penalizar a otros procesos.
- El paquete requiere `hrx-loom` 0.3.0, un ecosistema joven y no compatible con los formatos de despliegue habituales (vLLM, TGI, Ollama); la portabilidad fuera de Loom depende del GGUF base.
- No se documenta soporte de tool calling, agentes ni function calling, por lo que no debe asumirse en produccion sin validarlo.
- La fecha de creacion del repositorio (1 de diciembre de 2026) y el numero de descargas y likes (0) indican un paquete reciente y con poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roundhouse-is/Ternary-Bonsai-2.5-27B-loom
- Modelo base (GGUF): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de generacion loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server: https://lemonade-server.ai/docs/guide/install/
- Metricas sin procesar citadas en la model card: archivo `info.json` del repositorio
