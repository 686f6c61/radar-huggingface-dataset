# qwegnai/Qwen3.8-27B-DFlash2-hq4g32

## Resumen

`qwegnai/Qwen3.8-27B-DFlash2-hq4g32` es un paquete de pesos cuantizados publicado por el usuario qwegnai para el motor de inferencia Qwegn, un runtime en Swift y Metal 4 orientado a Apple Silicon. No es un modelo generativo independiente: es un *drafter* (borrador) de decodificación especulativa de 1,92 B de parámetros diseñado para acelerar la decodificación del modelo objetivo `Qwen3.8-27B` de incoai, del que deriva como versión cuantizada del checkpoint `incoai/Qwen3.8-27B-DFlash2`.

El interés práctico del paquete reside en su formato de cuantización propietario `HQ4_G32_M5`, que combina una rotación ortogonal de Walsh-Hadamard por grupos de 32 pesos con códigos de 4 bits y escala/bias en FP16, logrando 6,11 bits por parámetro y un tamaño de 1,37 GiB. Según la model card, esto permite pasar de 31,2 a 109,9 tok/s en decodificación greedy por CLI en un Apple M5 Max, con 154,2 tok/s en streaming de servidor.

Es relevante ahora porque demuestra una vía práctica de inferencia acelerada en hardware de consumo Apple: el cuello de botella de la decodificación en un solo flujo es el ancho de banda de memoria, y reducir los bytes de pesos activos por token eleva el techo de velocidad de forma casi proporcional. La contrapartida es que el paquete solo carga en Qwegn, no en llama.cpp, vLLM ni MLX.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash 2, drafter de difusión por bloques de 5 capas con kernels convolucionales de atención/MLP y selector de candidatos |
| Parametros totales | 1,92 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | borra para un objetivo de 262K tokens; sin LSA propio |
| Tipos de cuantizacion | `HQ4_G32_M5` (4 bits con rotación Walsh-Hadamard por grupos de 32, escala y bias FP16) + BF16; 6,11 bits/parámetro |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | contenedor propietario `QWP1` de Qwegn (no es safetensors, GGUF ni MLX) |

## Arquitectura y entrenamiento

El paquete implementa un borrador DFlash 2 de tipo *block-diffusion*: en lugar de predecir token a token, propone bloques cortos de tokens cercanos a la posición actual que el modelo objetivo verifica después. Consta de 5 capas con kernels convolucionales para atención y MLP, más un selector de candidatos cuyos *codebooks* y proyecciones de kernel se mantienen en BF16 (10,1 % de los parámetros) porque la tasa de aceptación del borrador depende de su precisión. El resto de proyecciones del drafter (89,9 %) se almacena en `HQ4_G32_M5`.

La innovación técnica central es la cuantización con rotación: cada grupo de 32 pesos se rota mediante una transformada rápida de Walsh-Hadamard ortogonal antes de almacenarse como códigos de 4 bits, lo que dispersa los valores atípicos y evita que un peso grande dicte la escala de los otros 31 sin necesidad de datos de calibración. La transformada se fusiona dentro de los kernels GEMV/GEMM en lugar de materializar un búfer desempaquetado. La model card no proporciona datos sobre el conjunto de entrenamiento del drafter ni sobre si hubo etapas de ajuste con RLHF o DPO; tampoco reporta evaluación de calidad emparejada BF16 frente a HQ4.

## Capacidades

- Decodificación especulativa por bloques para el modelo objetivo `Qwen3.8-27B`, con ventana configurable (`--dflash-window`).
- Verificación en el objetivo con Split-KV/NAX attention y cabeza de verificación en Metal 4.
- Selección de candidatos mediante *codebooks* en BF16.
- Integración con el servidor de Qwegn en modo streaming y con `llmprobe`.
- Soporte de caché de prompt caliente (TTFT de 7 a 29,3 ms en la medición reportada).
- No es un modelo de chat: no genera respuestas por sí mismo ni tiene capacidades de tool calling, visión o razonamiento propias.

## Casos de uso

- Aceleración de inferencia local en Mac: al cargarse junto al objetivo `qwegnai/Qwen3.8-27B-QWP_4` con `--dflash-draft-pack`, eleva la decodificación serial de 31,2 a 109,9 tok/s en greedy por CLI, lo que hace viable la generación interactiva en un equipo de sobremesa Apple.
- Servicio de streaming de baja latencia: la model card reporta 154,2 tok/s en modo servidor, adecuado para exponer una API local de generación de texto con TTFT de 94 ms en frío y caché de prompt caliente.
- Asistente de código en el editor: con el borrador activo, la generación de completaciones cortas se beneficia de la ventana de borrado reducida y de la verificación rápida en el objetivo, sin salir del ecosistema Qwegn.
- Evaluación y benchmarking de motores de inferencia: el paquete sirve como referencia reproducible para medir el impacto de la cuantización `HQ4_G32_M5` frente a BF16 en el barrido de pesos activos (1,47 GB frente a 3,85 GB).
- Despliegue en memoria unificada de 128 GB: el tamaño de 1,37 GiB del drafter deja margen para cargar el objetivo de 27B en el mismo equipo Apple Silicon.
- Pruebas de conformidad de API: la model card cita 291/291 en conformidad de API y 100 % en fidelidad de capacidades con `llmprobe`, útil como caso de prueba en integración continua del propio motor.

## Benchmarks y rendimiento

Mediciones reportadas en Apple M5 Max (`Mac17,6`, 128 GB de memoria unificada, GPU de 40 núcleos, 585 GB/s), macOS 26+, con `llmprobe v0.6.16–v0.6.17` y `--kv-mode q4 --temperature 0`:

| Metrica | Resultado |
|---|---|
| Prefill con drafter cargado | 832 tok/s (pico 869; objetivo solo 1.043 tok/s a 4K) |
| TTFT en frío | 94 ms |
| TTFT con caché de prompt caliente | 7–29,3 ms (2,23M–2,33M tok/s a 65,5K) |
| Decodificación serial del objetivo | 31,2 tok/s |
| Decodificación especulativa (DFlash 2) | 154,2 tok/s en servidor; 109,9 tok/s CLI greedy (τ=6,37); 96,2 tok/s GPU con T=1,0 |
| `DFlash2 w=8` | 70,1 / 874,1 tok/s (spec 118,8 / 49,3; 6,19 tok/step) |
| Conformidad de API y QA | 291/291 (100 %) en conformidad; 100 % en capacidad y fidelidad; 9/9 en Law 28 QA |

Barrido nominal de pesos del drafter (estimación analítica, no tasa de decodificación):

| Metrica | HQ4_G32_M5 | BF16 |
|---|---|---|
| Barrido de pesos activos | 1,47 GB | 3,85 GB |
| Barridos completos por segundo (solo ancho de banda) | 398 | 152 |

La model card advierte de que estas cifras son techos analíticos de ancho de banda y no aceleraciones BF16 medidas, y que no se ha realizado una evaluación emparejada de calidad y velocidad entre ambos formatos. Los resultados de contexto corto provienen de cargas de trabajo distintas y no forman una comparación controlada con el mismo prompt.

## Requisitos de hardware

- VRAM o memoria unificada: 1,37 GiB para el drafter; hay que sumar el objetivo `Qwen3.8-27B` (no se indica su tamaño en la información disponible).
- GPU: exclusivamente Apple Silicon con Metal 4 y macOS 26 o superior; la medición se hizo en un Apple M5 Max con 128 GB de memoria unificada.
- No cabe en GPU de consumo NVIDIA ni AMD: el contenedor `QWP1` solo lo carga Qwegn.
- Despliegue: motor Qwegn `v0.23.0+` (`v0.52.1+` recomendado), con `qwg pull`, `qwg serve` y las opciones `--kv-mode q4 --lsa-mode auto --dflash-draft-pack ... --dflash-window 4`.
- No compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: TTFT en frío de 94 ms, TTFT caliente de 7 a 29,3 ms, 109,9 tok/s en greedy CLI y 154,2 tok/s en servidor, según las mediciones citadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwegnai/Qwen3.8-27B-DFlash2-hq4g32` | 1,92 B (drafter) | borra para objetivo de 262K | `QWP1` (solo Qwegn) | Apache 2.0 | Hugging Face, 135 descargas |
| `incoai/Qwen3.8-27B-DFlash2` | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `qwegnai/Qwen3.8-27B-DFlash2-QWP_4` | no disponible | no disponible | `QWP1` | no disponible | Hugging Face |
| `qwegnai/Qwen3.8-27B-QWP_4` (objetivo) | no disponible | no disponible | `QWP1` | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento con borradores de decodificación especulativa de otros ecosistemas (por ejemplo, borradores para llama.cpp o vLLM), ya que la información proporcionada solo cubre el ecosistema Qwegn.

## Limitaciones y advertencias

- El paquete solo carga en Qwegn; no es un checkpoint safetensors, GGUF ni MLX, por lo que no puede usarse con las herramientas estándar del ecosistema.
- No es un modelo autónomo: sin el objetivo `Qwen3.8-27B` cargado, el drafter no produce texto.
- La aceptación variacional puede alterar la salida respecto a la decodificación greedy exacta, según advierte la propia model card.
- No se ha publicado evaluación emparejada de calidad y velocidad frente a BF16; las cifras de barrido de pesos son techos analíticos, no mediciones de extremo a extremo.
- El drafter no tiene LSA propio; el soporte de contexto largo depende del objetivo, y no se reclama ningún resultado independiente de drafter a 1M de tokens.
- Los resultados de contexto corto provienen de cargas de trabajo distintas y no son una comparación controlada.
- Los resultados varían con la carga de trabajo y la temperatura del equipo.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el uso en producción queda condicionado a la disponibilidad del motor Qwegn y de los pesos del objetivo.

## Enlaces

- [qwegnai/Qwen3.8-27B-DFlash2-hq4g32 en Hugging Face](https://huggingface.co/qwegnai/Qwen3.8-27B-DFlash2-hq4g32)
- [Modelo base: incoai/Qwen3.8-27B-DFlash2](https://huggingface.co/incoai/Qwen3.8-27B-DFlash2)
- [Motor Qwegn en GitHub](https://github.com/qwegnai/qwegn)
