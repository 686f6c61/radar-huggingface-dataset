# netprojects/Qwen3.8-27B-super-adapter-GGUF

## Resumen
Qwen3.8-27B-super-adapter GGUF es una cuantización en formato GGUF, lista para llama.cpp, del adaptador «super-adapter» publicado por harness-hub sobre el modelo base Qwen/Qwen3.8-27B. El adaptador fusiona en un único LoRA los especialistas de refuerzo de tres arneses de programación agéntica (pi, Hermes Agent y OpenCode), de modo que un solo juego de pesos puede ejecutarse con cualquiera de ellos sin cargar adaptadores adicionales.

La distribución la mantiene el usuario netprojects y resuelve un problema práctico: hasta ahora era necesario combinar un adaptador LoRA con el modelo base y aplicar `--lora` al servidor; ahora existen ficheros GGUF ya fusionados y cuantizados, incluido el proyector multimodal mmproj para entrada de imágenes. Todas las variantes conservan la capa de multi-token prediction (MTP) de Qwen, que llama-server puede usar para acelerar la decodificación.

El modelo es relevante porque sus resultados publicados muestran mejoras sustanciales en tareas agénticas de código frente al base con el mismo esfuerzo de razonamiento: de 55,5% a 63,5% de media pass@1 en SWE-bench Pro (hard 51) y Terminal-Bench 2.1 con modo de razonamiento activado, y de 39,5% a 49,0% con el modo desactivado, además de entre un 19% y un 73% menos de llamadas a herramientas por tarea. El identificador indica 27B de parámetros, aunque el recuento de parámetros del repositorio está sin verificar.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen/Qwen3.8-27B con capa MTP y proyector multimodal (mmproj); detalles de la arquitectura base no disponibles |
| Parametros totales | 27B segun el identificador del modelo; recuento no verificado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2_K_XL, Q3_K_XL, Q3_K_M, IQ4_XS, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q8_0; calibradas con imatrix |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector mmproj en F16; versiones MLX en 2,5, 3, 4, 6 y 8 bits |

Tamaños de los principales ficheros: Q2_K_XL 9,9 GB; Q3_K_XL 13,1 GB; Q4_K_XL 17,7 GB; Q6_K 22,4 GB (recomendado); Q8_0 29,0 GB; mmproj F16 0,9 GB. El repositorio completo ocupa 191,0 GB.

## Arquitectura y entrenamiento
El punto de partida es Qwen/Qwen3.8-27B (revisión 3756181), al que se ha fusionado el adaptador harness-hub/Qwen3.8-27B-super-adapter (revisión adb00e9, base adb00e9). Ese super-adapter combina los pesos de tres especialistas entrenados con refuerzo —pi y Hermes Agent en el paso 160, OpenCode en el paso 150— con un peso de ½ cada uno, sin entrenamiento adicional posterior a la fusión. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del conjunto de datos ni el proceso de alineación del modelo base.

La cuantización se ha realizado con calibración imatrix y mezclas por tensor en las variantes «XL», y el autor publica métricas de divergencia KL frente a BF16 y Q8_0 que permiten estimar la pérdida de calidad: Q8_0 tiene KL 0,0003 (99,7%) frente a BF16 en prompts cortos; Q6_K, 0,0032 (98,9%); Q5_K_M, 0,0049 (97,3%) frente a Q8_0 en 12 ventanas de texto; Q4_K_XL, 0,0075 (96,8%) en 16 ventanas; Q4_K_M, 0,0800 (94,6%) en prompts cortos; IQ4_XS, 0,0197 (94,2%) en 12 ventanas; Q3_K_XL, 0,0396 (91,5%) en 16 ventanas; y Q3_K_M, 0,0628 (90,6%) en 12 ventanas.

## Capacidades
- Generación de texto y razonamiento en modo «thinking» (etiquetas think) activable o desactivable.
- Programación agéntica: uso de herramientas y ejecución de tareas de varios pasos orientadas a editores de código y terminales.
- Integración nativa con los arneses pi, Hermes Agent y OpenCode, los tres concentrados en un solo conjunto de pesos.
- Entrada de imágenes (pipeline image-text-to-text) mediante el fichero mmproj F16 de 0,9 GB.
- Decodificación acelerada por multi-token prediction (MTP) en llama-server.
- Reducción de llamadas a herramientas por tarea: 19-48% con razonamiento activado y 53-73% con razonamiento desactivado, según los resultados publicados por harness-hub.
- Conversacional y compatible con endpoints; soporte concreto de function calling no detallado en la información disponible.

## Casos de uso
- Agente de programación en local con Heremes Agent u OpenCode: el modelo se carga como GGUF fusionado en llama-server y sustituye al par base+LoRA, con resultados en SWE-bench Pro de 66,7% (OpenCode) y 60,8% (Hermes) frente a 47,1% y 45,1% del base.
- Automatización de tareas de terminal: Terminal-Bench 2.1 se beneficia del menor número de llamadas a herramientas por tarea, lo que reduce coste y latencia en bucles agénticos de varios pasos.
- Estación de trabajo con 16 GB de memoria: la variante Q2_K_XL (9,9 GB) permite ejecutar el agente en portátiles modestos o Macs con memoria unificada, siempre que se limiten los prompts a unos miles de tokens.
- Servidores con GPU de 24-48 GB: Q3_K_XL (13,1 GB) o Q4_K_XL (17,7 GB) para análisis de repositorios; Q6_K (22,4 GB) como opción recomendada en equipos de 48 GB con margen para contexto largo.
- Revisión de código asistida con capturas de pantalla: la combinación del GGUF y el mmproj F16 permite pasar imágenes de errores o interfaces junto con el código para diagnósticos multimodales.
- Despliegue en macOS con MLX: las versiones MLX de 2,5 a 8 bits ofrecen otra vía de ejecución para equipos Apple sin recurrir a llama.cpp.
- Inferencia de mayor fidelidad en servidores de 64 GB o más: Q8_0 (29,0 GB) es la opción más cercana al modelo original (KL 0,0003 frente a BF16).

## Benchmarks y rendimiento
Resultados publicados por harness-hub para el super-adapter, medidos por arnés en SWE-bench Pro (hard 51) y Terminal-Bench 2.1:

| Modo | Métrica | Base Qwen3.8-27B | Super-adapter |
|---|---|---|---|
| Razonamiento activado | Pass@1 medio (6 pares arnés-benchmark) | 55,5% | 63,5% |
| Razonamiento activado | SWE-bench Pro con OpenCode | 47,1% | 66,7% |
| Razonamiento activado | SWE-bench Pro con Hermes Agent | 45,1% | 60,8% |
| Razonamiento activado | Llamadas a herramientas por tarea | — | 19-48% menos |
| Razonamiento desactivado | Pass@1 medio (6 pares) | 39,5% | 49,0% |
| Razonamiento desactivado | Llamadas a herramientas por tarea | — | 53-73% menos |

Con razonamiento activado, el super-adapter supera al base en cinco de los seis pares arnés-benchmark y empata en el sexto. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales en la información disponible.

## Requisitos de hardware
- VRAM/memoria estimada según el fichero: 9,9 GB (Q2_K_XL), 13,1 GB (Q3_K_XL), 17,7 GB (Q4_K_XL), 22,4 GB (Q6_K), 29,0 GB (Q8_0); añadir 0,9 GB si se usa entrada de imágenes con mmproj F16.
- Recomendaciones por memoria del sistema: 16 GB → Q2_K_XL; 24 GB → Q3_K_XL; 32 GB → Q4_K_XL; 48 GB → Q6_K; 64 GB o más → Q8_0. El autor deja margen para el sistema operativo y un prompt largo.
- En 16 GB aconseja cerrar otras aplicaciones, limitar los prompts a unos miles de tokens y, en Mac, ampliar la memoria dedicada a la GPU con `sudo sysctl iogpu.wired_limit_mb=12800` (efecto hasta reiniciar).
- Cabe en GPU de consumo: RTX 4090 de 24 GB con Q3_K_XL o Q4_K_XL, siempre que se ajuste el contexto.
- Opciones de despliegue: llama.cpp (llama-server, con soporte de MTP para decodificación más rápida), LM Studio y Ollama; también builds MLX para Apple Silicon.
- Latencia y throughput: no disponible (no se publican cifras).

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento agéntico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-super-adapter (GGUF) | 27B (no verificado) | No disponible | Pass@1 medio 63,5% con thinking | Apache 2.0 | GGUF, MLX, llama.cpp/LM Studio/Ollama |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | Pass@1 medio 55,5% con thinking | No disponible en la fuente | Hugging Face |
| netprojects/Qwen3.8-27B-pi-adapted-GGUF | 27B | No disponible | Especialista en pi; sin cifras propias en la fuente | Apache 2.0 | GGUF |
| netprojects/Qwen3.8-27B-hermes-adapted-GGUF | 27B | No disponible | Especialista en Hermes Agent; sin cifras propias en la fuente | Apache 2.0 | GGUF |
| netprojects/Qwen3.8-27B-opencode-adapted-GGUF | 27B | No disponible | Especialista en OpenCode; sin cifras propias en la fuente | Apache 2.0 | GGUF |

El super-adapter es la opción recomendada con razonamiento activado y para usar varios arneses; con razonamiento desactivado y un solo arnés, harness-hub recomienda el especialista correspondiente.

## Limitaciones y advertencias
- El recuento de parámetros del repositorio está sin verificar; no debe inferirse el tamaño exacto de pesos ni la VRAM a partir del identificador del modelo.
- El super-adapter es una fusión de pesos sin entrenamiento posterior; el rendimiento depende del arnés y del modo de razonamiento empleados, y no hay garantías fuera de los tres arneses evaluados.
- No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni datos de sesgos o tasas de alucinación.
- No se especifican los idiomas soportados en la información disponible.
- La longitud de contexto no está confirmada; en configuraciones de 16 GB con Q2_K_XL el autor recomienda mantener los prompts en unos pocos miles de tokens.
- Las cuantizaciones bajas implican pérdida de calidad medible: Q3_K_XL tiene KL 0,0396 (91,5% de fidelidad) y Q3_K_M, 0,0628 (90,6%), frente a 99,7% de Q8_0.
- La entrada de imágenes requiere descargar y cargar aparte el fichero mmproj F16 (0,9 GB).
- Licencia Apache 2.0, permisiva para uso comercial, pero debe verificarse también la licencia del modelo base Qwen/Qwen3.8-27B y de los especialistas fusionados antes de producción.
- El repositorio completo ocupa 191,0 GB; descargar solo el fichero cuantizado necesario.
- El uso de MTP para acelerar la decodificación requiere un llama-server compatible con esa capa.

## Enlaces
- Hugging Face (cuantizaciones GGUF): https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-GGUF
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.8-27B
- Arnes pi: https://github.com/earendil-works/pi
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- OpenCode: https://opencode.ai
- GGUF adaptado a pi: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- GGUF adaptado a Hermes Agent: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-GGUF
- GGUF adaptado a OpenCode: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-GGUF
- MLX 2,5 bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-2.5bit
- MLX 3 bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-3bit
- MLX 4 bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-4bit
- MLX 6 bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-6bit
- MLX 8 bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-8bit
