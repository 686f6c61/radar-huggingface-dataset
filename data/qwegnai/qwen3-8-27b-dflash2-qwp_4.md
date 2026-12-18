# qwegnai/Qwen3.8-27B-DFlash2-QWP_4

## Resumen

Qwen3.8-27B-DFlash2-QWP_4 es un paquete de pesos nativo del motor de inferencia Qwegn, desarrollado por el usuario qwegnai, que contiene un modelo borrador (drafter) de decodificacion especulativa de 1,92 mil millones de parametros disenado para acelerar la generacion del modelo objetivo Qwen3.8-27B. No es un modelo generativo autonomo: su funcion es proponer bloques de tokens que el modelo objetivo verifica, multiplicando la velocidad de decodificacion en Apple Silicon.

El paquete emplea una arquitectura DFlash 2 de 5 capas basada en difusion de bloques, con kernels convolucionales de atencion y MLP y un selector de candidatos. Los pesos se almacenan en el contenedor propio QWP1 con cuantizacion HQ4_G32_M5 (4 bits por peso con rotacion Walsh-Hadamard y escalas FP16), lo que reduce el tamano del paquete a 1,37 GiB. Segun el autor, cargado junto al objetivo Qwen3.8-27B-QWP_4 en un Apple M5 Max, eleva la decodificacion de 31,2 a 109,9 tok/s en modo CLI greedy y hasta 154,2 tok/s en streaming de servidor.

Es relevante porque ilustra una via practica de aceleracion de LLM en hardware de consumo Apple mediante decodificacion especulativa con un borrador pequeno y cuantizado, aunque su utilidad queda restringida al ecosistema Qwegn: el formato QWP1 no es compatible con safetensors, GGUF ni MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash 2 block-diffusion drafter de 5 capas con kernels convolucionales de atencion/MLP y selector de candidatos |
| Parametros totales | 1,92 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Borrador para un objetivo de 262K tokens; sin sidecar LSA propio |
| Tipos de cuantizacion | HQ4_G32_M5 (4 bits, grupos de 32 con rotacion Walsh-Hadamard, escala y sesgo FP16) + BF16; 6,11 bits/parametro de media |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 (contenedor nativo de Qwegn; no compatible con safetensors, GGUF ni MLX) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa de tipo block-diffusion: en lugar de generar token a token, propone bloques cortos de tokens cercanos a la posicion actual que el modelo objetivo Qwen3.8-27B verifica en paralelo. Consta de 5 capas con kernels convolucionales de atencion y MLP, mas un selector de candidatos que elige entre las propuestas generadas. El paquete deriva del modelo incoai/Qwen3.8-27B-DFlash2 (revision 015e795645c74b1a0eeef3b570031fb62e769bc5).

La cuantizacion HQ4_G32_M5 aplica una transformada rapida de Walsh-Hadamard a cada grupo de 32 pesos para repartir valores atipicos antes de codificarlos en 4 bits, con escala y sesgo en FP16 (20 bytes por 32 pesos, 5 bits por peso). La rotacion se fusiona en los kernels GEMV/GEMM del motor, evitando buffers desempaquetados. El 89,9% de los parametros usa HQ4_G32_M5 y el 10,1% restante (codebooks del selector y proyecciones de los kernels convolucionales) permanece en BF16 por su impacto en la aceptacion del borrador. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa sobre el objetivo Qwen3.8-27B.
- Propuesta de bloques de tokens verificables en paralelo por el modelo objetivo (block diffusion).
- Seleccion de candidatos mediante codebooks dedicados en BF16.
- Integracion con atencion Split-KV/NAX, cabeza de verificacion Metal 4 y modo de temperatura pura en GPU dentro de Qwegn.
- No es un modelo de chat ni de instrucciones: no genera respuestas finales por si mismo.
- Soporte multilingue: no disponible (heredado del objetivo, no documentado en esta ficha).
- Tool calling, agentes y vision: no disponibles en el borrador.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: cargar el borrador junto a Qwen3.8-27B-QWP_4 con `--dflash-draft-pack` y `--dflash-window 4` para pasar de 31,2 a 109,9 tok/s en decodificacion greedy CLI, reduciendo la latencia percibida en asistentes interactivos.
- Servidores de streaming de baja latencia: el autor reporta 154,2 tok/s en modo servidor, adecuado para APIs locales que atienden peticiones concurrentes en un Mac con memoria unificada.
- Prototipado de pipelines de decodificacion especulativa: sirve como caso de estudio reproducible de cuantizacion de borradores a 4 bits con rotacion Hadamard y verificacion en el objetivo.
- Evaluacion de formatos de cuantizacion: permite comparar el impacto de HQ4_G32_M5 frente a BF16 en el consumo de ancho de banda de memoria (1,47 GB frente a 3,85 GB de barrido nominal de pesos).
- Despliegue de codigo asistido en estaciones de trabajo Mac: con el objetivo y el borrador cargados, se pueden ejecutar tareas de generacion de codigo (el autor cita evaluaciones con 50 tareas HumanEval y 50 MBPP con razonamiento desactivado) sin GPU dedicada.
- Investigacion sobre aceptacion especulativa: las metricas de aceptacion (tau=6,37 en greedy CLI, 6,19 tok/step con ventana 8) permiten estudiar el equilibrio entre tamano del borrador, ventana de propuesta y velocidad efectiva.

## Benchmarks y rendimiento

Datos publicados por el autor en Apple M5 Max (Mac17,6, 128 GB de memoria unificada, GPU de 40 nucleos, 585 GB/s), macOS 26+, `llmprobe v0.6.16-v0.6.17`, `--kv-mode q4 --temperature 0`:

| Metrica | Resultado |
|---|---|
| Objetivo | qwegnai/Qwen3.8-27B-QWP_4 |
| Prefill con borrador cargado | 832 tok/s (pico 869; 1.043 tok/s objetivo a 4K) |
| TTFT en frio | 94 ms |
| TTFT con cache caliente | 7-29,3 ms (2,23M-2,33M tok/s a 65,5K) |
| Decodificacion serial del objetivo | 31,2 tok/s |
| Decodificacion especulativa (DFlash 2) | 154,2 tok/s servidor; 109,9 tok/s CLI greedy (tau=6,37); 96,2 tok/s GPU T=1,0 |
| Conformidad API v0.28.0 | 291/291 (100%) |
| DFlash2 w=8 | 70,1 / 874,1 tok/s (spec 118,8 / 49,3; 6,19 tok/step; cache 173,1x, 1.904 a 11 ms; 9/9 QA Law 28) |

No se han publicado resultados de benchmarks de calidad estandar (MMLU, HumanEval, GSM8K) para el borrador en la informacion disponible; las cifras de HumanEval/MBPP citadas corresponden al objetivo y no se detallan puntuaciones.

## Requisitos de hardware

- VRAM/memoria: el paquete ocupa 1,37 GiB en disco; el barrido nominal de pesos del borrador es de 1,47 GB en HQ4_G32_M5 frente a 3,85 GB en BF16 (estimacion analitica, no medida).
- GPU recomendadas: exclusivamente Apple Silicon con Metal 4 (el autor reporta pruebas en M5 Max con 128 GB de memoria unificada y GPU de 40 nucleos); no hay soporte para NVIDIA A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en Macs con chip de la serie M y memoria unificada suficiente para el objetivo de 27B mas el borrador.
- Opciones de despliegue: solo el motor Qwegn (v0.23.0+, recomendado v0.52.1+), mediante `qwg pull`, `qwg serve` y `--dflash-draft-pack`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: TTFT en frio de 94 ms; decodificacion especulativa de 109,9 tok/s en CLI greedy y 154,2 tok/s en servidor; prefill de 832 tok/s con el borrador cargado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-DFlash2-QWP_4 (este) | 1,92 B (borrador) | Borrador para objetivo de 262K | 109,9 tok/s CLI greedy, 154,2 tok/s servidor en M5 Max | Apache 2.0 | Solo Qwegn (formato QWP1) |
| incoai/Qwen3.8-27B-DFlash2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Borradores EAGLE/Medusa para Llama o Qwen | no disponible | no disponible | no disponible | no disponible | Formatos estandar (safetensors/GGUF) |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas equivalentes; la diferencia principal verificable es la exclusividad del formato QWP1 y del motor Qwegn.

## Limitaciones y advertencias

- El formato QWP1 solo carga en Qwegn; no se puede usar en safetensors, GGUF ni MLX, lo que limita su portabilidad.
- No es un modelo autonomo: requiere el objetivo Qwen3.8-27B-QWP_4 y no produce respuestas por si mismo.
- La aceptacion variacional puede alterar la salida respecto a la decodificacion greedy exacta, segun advierte el autor.
- El borrador no tiene sidecar LSA; la atencion dispersa latente solo opera en las capas de atencion completa del objetivo, y no se reclama ningun resultado independiente del borrador a 1M de tokens.
- Las cifras de velocidad son analiticas en parte (techos de ancho de banda) y no equivalen a tasas de salida medidas de extremo a extremo; los resultados varian con la carga y la temperatura.
- No se reporta evaluacion emparejada de calidad/velocidad frente a BF16.
- Sesgos, riesgo de alucinacion e idiomas soportados no estan documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las dependencias del motor deben verificarse por separado.
- El proyecto tiene 135 descargas y 0 likes; el ecosistema es pequeno y de un solo autor, con riesgo de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Qwen3.8-27B-DFlash2-QWP_4
- Modelo base: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Motor Qwegn: https://github.com/qwegnai/qwegn
- Objetivo relacionado: https://huggingface.co/qwegnai/Qwen3.8-27B-QWP_4
