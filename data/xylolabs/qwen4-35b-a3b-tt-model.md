# Xylolabs/Qwen4-35B-A3B-tt-model

## Resumen

Qwen4-35B-A3B-tt-model es un paquete de despliegue, publicado por Xylolabs, que permite ejecutar el modelo Qwen/Qwen4-35B-A3B sobre hardware Tenstorrent Blackhole P300 mediante el stack tensix-runner, tensix-kernels y ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI. No es un modelo entrenado desde cero, sino un bundle de scripts, configuración y pesos cuantizados en formato bfp4-packed (59,80 GiB) que habilitan la inferencia en aceleradores Tenstorrent en lugar de GPU convencionales.

El modelo base es un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, según la nomenclatura A3B del identificador. La cuantización bfp4-packed permite cargar los pesos en dos chips Blackhole P300 (64 GB de GDDR6 en total), algo imposible en un único chip de 32 GB.

Su relevancia radica en que demuestra una ruta de despliegue alternativa a CUDA para modelos MoE de gran tamaño, con soporte de tool calling y métricas de rendimiento publicadas (TTFT de 951,4 ms y 61,23 tokens/s de generación en configuración de 2 chips). La licencia es Apache-2.0 tanto para el bundle como para los pesos upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B (segun nomenclatura del identificador) |
| Parametros activos | 3B aproximados (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp4-packed |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | bfp4-packed (directorio `bfp4-packed/`, 59,80 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamaño. La model card del bundle no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden a la documentación del modelo base Qwen/Qwen4-35B-A3B y no están disponibles en la información proporcionada.

La innovación principal de este paquete es la cuantización bfp4-packed, un formato de coma flotante de bloque de 4 bits orientado a los núcleos Tensix de Tenstorrent, que comprime los pesos hasta 59,80 GiB y permite distribuirlos en dos chips Blackhole P300 con paralelismo tensorial (TP2) o en cuatro chips (TP4). El bundle también menciona un head de decodificación especulativa MTP (multi-token prediction), aunque la model card indica que no está activo en esta configuración; las métricas publicadas corresponden a decodificación trazada simple sin MTP.

## Capacidades

- Generación de texto en modo chat mediante servidor HTTP compatible con la API de OpenAI.
- Soporte de tool calling / function calling, verificable con el comando `tt-model check --tools`.
- Razonamiento multi-turno y uso como backend de agentes, sujeto a la limitación de un único usuario concurrente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión: el codificador visual del modelo base no está activo en este bundle; solo se admiten prompts de texto.
- Decodificación especulativa MTP: mencionada en el modelo base pero no activa en esta configuración.

## Casos de uso

- Servicio de inferencia local en hardware Tenstorrent: el bundle expone un servidor compatible con OpenAI en el puerto 20000, lo que permite sustituir un endpoint de GPU por uno sobre Blackhole P300 sin cambiar el código cliente.
- Automatización de agentes con tool calling: el soporte verificado de function calling permite integrar el modelo en flujos de agentes que invocan APIs externas, con la salvedad de que las peticiones concurrentes se encolan.
- Evaluación de modelos MoE de 35B en entornos sin CUDA: útil para equipos que disponen de TT-QuietBox 2 y quieren medir el rendimiento de un MoE grande en su infraestructura antes de comprometerse con un despliegue mayor.
- Prototipado de asistentes de texto de un solo usuario: con `max_num_seqs: 1`, el modelo es adecuado para estaciones de trabajo individuales donde la latencia importa más que el throughput agregado.
- Benchmarking de cuantización bfp4: permite comparar la calidad y velocidad de bfp4-packed frente a otras cuantizaciones del mismo modelo base en configuraciones TP2 y TP4.
- Investigación en paralelismo tensorial: las métricas publicadas para TP2 (2 chips) y TP4 (4 chips) sirven como referencia para estudiar el escalado de MoE en interconexión Tenstorrent.

## Benchmarks y rendimiento

La model card publica métricas de inferencia (no de calidad) medidas en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación trazada sin MTP, ttnn 0.83.0):

| Profile | ISL | OSL | Users | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300 | 512 | 128 | 1 | 951,4 | 538,2 | 61,23 | 99,5 | 1,279 | 2 chips TP2 bfp4-packed (tg sostenido: 77,81) |
| p300x2 | 512 | 128 | 1 | 284,2 | 1.801,8 | 70,86 | 188,2 | 2,403 | 4 chips TP4 bfp4-packed (tg sostenido: 78,29) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/GDDR6: los pesos bfp4-packed ocupan 59,80 GiB, por lo que se requieren dos chips Blackhole P300 (64 GB de GDDR6 en total); un único chip de 32 GB no es suficiente.
- GPU recomendadas: no aplica; el bundle está diseñado exclusivamente para Tenstorrent Blackhole P300 (2 chips en TP2 o 4 chips en TP4).
- Compatibilidad con GPU de consumo: no; no se soporta CUDA ni ROCm en esta configuración.
- Requisitos de sistema: Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0 (instalado por `install.sh` en el venv del bundle) y tt-model-manager.
- Opciones de despliegue: tt-model (pull, serve, check, stop) con servidor HTTP compatible con OpenAI en el puerto 20000; el stack subyacente es tensix-runner y tensix-kernels con commits fijados en `install.sh`.
- Latencia y throughput: TTFT de 951,4 ms y 61,23 tok/s de generación en TP2; TTFT de 284,2 ms y 70,86 tok/s en TP4, con consumo de 99,5 W y 188,2 W respectivamente.
- Nota operativa: el primer arranque empaqueta las cachés locales de MoE/PLE y compila kernels TT-NN por longitud de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-tt-model | 35B totales / ~3B activos | no disponible | Apache-2.0 | Tenstorrent Blackhole P300 (2-4 chips) | Hugging Face (31 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache-2.0 | GPU convencionales | Hugging Face |
| Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix | 35B totales / ~3B activos | no disponible | Apache-2.0 | Tenstorrent Blackhole | Hugging Face (pesos fuente del bundle) |

No se dispone de datos de benchmarks de calidad para establecer comparaciones de rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Requiere obligatoriamente dos chips Blackhole P300 (64 GB de GDDR6); no funciona en un solo chip ni en GPU convencionales.
- Solo admite prompts de texto: el codificador visual y el head especulativo MTP del modelo base no están activos en este bundle.
- Modo de un solo usuario (`max_num_seqs: 1`): las peticiones concurrentes se encolan, lo que limita su uso en producción con múltiples clientes.
- El primer arranque es lento porque empaqueta cachés locales de MoE/PLE y compila kernels TT-NN por cada longitud de prompt.
- Requiere Linux x86_64, TT-KMD >= 2.11 y ttnn 0.83.0; no hay soporte documentado para otros sistemas operativos.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; deben evaluarse según el modelo base Qwen/Qwen4-35B-A3B.
- Licencia Apache-2.0 permisiva para uso comercial tanto en scripts como en pesos, con atribución a Jiyong Youn (hletrd) y Xylolabs Inc.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El bundle fija commits concretos de tensix-runner y tensix-kernels en `install.sh`, lo que puede dificultar la actualización a versiones posteriores del stack.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos fuente: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Recursos gráficos del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
