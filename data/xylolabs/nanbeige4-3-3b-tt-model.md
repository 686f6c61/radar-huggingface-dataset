# Xylolabs/Nanbeige4.3-3B-tt-model

## Resumen

Nanbeige4.3-3B-tt-model es un paquete de despliegue preparado por Xylolabs para ejecutar el modelo de generación de texto Nanbeige/Nanbeige4.3-3B sobre un chip Tenstorrent Blackhole P150, con el objetivo de ofrecer una alternativa de inferencia fuera de las GPU convencionales. El bundle incluye scripts de instalación, configuración y un servidor HTTP compatible con la API de OpenAI, cuyo ejecutable se expone directamente mediante la herramienta `tt-model` del ecosistema Tenstorrent.

El modelo de base es Nanbeige4.3-3B, un modelo de 3.000 millones de parámetros con licencia Apache-2.0, ajustado para ejecutarse en hardware Tensix/Blackhole con pesos empaquetados en formato `bfp8-packaged`. La relevancia actual reside en que demuestra que un modelo de esa escala puede servirse en una sola tarjeta Tenstorrent Blackhole P150 (32 GB de GDDR6) con un TTFT de 182,0 ms y una tasa de generación de 54,18 tokens/s para un prompt de 512 tokens y una salida de 128 tokens, sin depender de CUDA.

El paquete se publicó el 20 de diciembre de 2026 y se actualizó el 22 de diciembre del mismo año. No registra descargas ni interacciones en el momento de la ficha, lo que indica que es un artefacto reciente orientado a usuarios del ecosistema Tenstorrent más que a un despliegue masivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se detalla en la documentación del bundle) |
| Parametros totales | 3 000 millones (según el sufijo del nombre del modelo base Nanbeige4.3-3B) |
| Parametros activos | no aplica (no se indica que sea un modelo MoE) |
| Longitud de contexto | 4 224 tokens por defecto en el bundle de servicio |
| Tipos de cuantizacion | bfp8 (bfp8-packaged) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | bfp8-packaged (archivo de 5,41 GB desde Xylolabs/Nanbeige4.3-3B-Tenstorrent-Tensix) |

## Arquitectura y entrenamiento

El bundle no describe la arquitectura interna del modelo base: solo se documenta que ejecuta Nanbeige4.3-3B mediante los componenetes `tensix-runner` y `tensix-kernels` (con commits fijados en `install.sh`) sobre `ttnn==0.83.0`, y que los pesos se cargan desde el repositorio Xylolabs/Nanbeige4.3-3B-Tenstorrent-Tensix en un archivo `bfp8-packaged` de 5,41 GB. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de alineación como RLHF o DPO.

En cuanto a innovaciones, la documentación destaca la compilación específica de kernels TT-NN por longitud de prompt (almacenados en `.tt-cache`), el uso de cuantización blanda BFP8 (formato de punto flotante de bloques propio de la plataforma Tensix) y una integración directa con `tt-model-manager`. Los benchmarks publicados corresponden al entorno TT-QuietBox 2 con decodificación plana, sin decodificación especulativa (MTP): se indica explícitamente "plain decode without MTP".

## Capacidades

- Generación de texto en inglés (pipeline declarado `text-generation`; no se enumeran idiomas adicionales).
- Servicio de inferencia con servidor HTTP compatible con la API de OpenAI.
- Soporte de herramientas (tool calling) verificado mediante el comando `tt-model check --tools`.
- Verificación funcional mediante `tt-model check "Say hello in one sentence."`.
- Ejecución en un solo chip Tenstorrent Blackhole P150 con 32 GB de GDDR6.
- Escalado multichip (p300 y p300x2) con benchmarks publicados.
- No se documentan capacidades de visión, audio, razonamiento extendido, búsqueda web ni agentes multi-paso.

## Casos de uso

- Inferencia de producción sobre hardware no GPU: el bundle permite servir Nanbeige4.3-3B desde un chip Blackhole P150 usando `tt-model serve ... --port 20000`, útil en entornos donde no se quiere depender de GPU NVIDIA y se quiere aprovechar hardware Tenstorrent.
- Chat API compatible con OpenAI: los clientes que ya usan la API de OpenAI pueden apuntar al endpoint expuesto en el puerto 20000, lo que simplifica la integración con frameworks existentes (LlamaIndex, LangChain, clientes propios de HTTP).
- Integración con tool calling: el comando `tt-model check --tools` confirma soporte de herramientas, por lo que el modelo puede emplearse en pipelines que requieran invocar funciones externas (consultas a bases de datos, APIs REST).
- Prototipado en entornos de investigación con QuietBox 2: el bundle está medido sobre TT-QuietBox 2 (180 W TDP), lo que lo hace adecuado para laboratorios que trabajan con hardware Tenstorrent y quieren cargar modelos de 3B sin configuración manual.
- Despliegue con caché de kernels TT-NN: el mecanismo `.tt-cache` reutiliza kernels compilados por longitud de prompt, de modo que en cargas repetidas se reduzca el coste de compilación; útil en demos conmutadas donde ya se han ejecutado prompts equivalentes.
- Servicio monousuario (`max_num_seqs: 1`) para asistentes personales o de pruebas: con 4 224 tokens de contexto y 54,18 tokens/s de generación en una P150, el paquete es adecuado para asistentes individuales o pruebas internas de calidad.
- Benchmark y evaluación de plataforma: los perfiles p150, p300 y p300x2 con TTFT, pp, tg y J/token permiten comparar rendimiento entre configuraciones de chip, útil para planificación de capacidad en entornos Tenstorrent.

## Benchmarks y rendimiento

Los únicos resultados publicados son de rendimiento de servicio (no de calidad de tarea), medidos en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación plana sin MTP, ttnn 0.83.0, telemetría hwmon a 4 Hz), con ISL de 512 tokens y OSL de 128:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | W | J/token | d4096 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 | 512 | 128 | 1 | 182,0 | 2 812,6 | 54,18 | 76,9 | 1,380 | 47,47 |
| p300 | 512 | 128 | 1 | 108,6 | 4 716,5 | 85,16 | 140,4 | 1,588 | 73,12 |
| p300x2 | 512 | 128 | 1 | 114,4 | 4 476,8 | 87,76 | 233,0 | 2,344 | 77,07 |

"pp" es el procesamiento de prompt (tokens/s), "tg" la generación (tokens/s), "W" la potencia consumida y "d4096" el resultado en una prueba con dimensión 4096 (no se detalla la métrica exacta). No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Chip único Tenstorrent Blackhole P150 con 32 GB de GDDR6; el bundle indica explícitamente que se necesita un chip Blackhole.
- Requiere Linux x86_64 y TT-KMD versión 2.11 o superior.
- El instalador provisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario.
- Pesos en `bfp8-packaged` de 5,41 GB, lo que reduce las necesidades de memoria frente a versiones en punto flotante de 16 bits.
- Perfiles soportados según la documentación: p150 (1 chip), p300 (2 chips) y p300x2 (4 chips); los tres con benchmark publicado.
- Despliegue: `tt-model pull`, `tt-model serve` y `tt-model check` sobre `tt-model-manager` de Tenstorrent; no se mencionan vLLM, llama.cpp ni Ollama como opciones de ejecución de este bundle.
- Latencia y throughput de referencia: TTFT 182,0 ms y 54,18 tokens/s en P150; TTFT 108,6 ms y 85,16 tokens/s en P300; TTFT 114,4 ms y 87,76 tokens/s en p300x2.
- El bundle no funciona sobre GPU convencionales NVIDIA/AMD; está atado al stack `ttnn` y a los kernels Tensix.

## Comparativa con modelos similares

No hay información sobre otros bundles Tenstorrent para modelos de 3B incluidos en la documentación disponible. Se compara con el modelo base y se indica la ausencia de alternativas equivalentes en la información:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Nanbeige4.3-3B-tt-model (Xylolabs) | 3B | 4 224 tokens | bfp8-packaged | apache-2.0 | Bundle Tenstorrent Blackhole |
| Nanbeige/Nanbeige4.3-3B (base) | 3B | no disponible | no disponible | apache-2.0 | Hugging Face |
| Xylolabs/Nanbeige4.3-3B-Tenstorrent-Tensix | 3B | no disponible | bfp8-packed (5,41 GB) | apache-2.0 (hereda base) | Hugging Face |
| Otros modelos de 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de benchmarks de calidad que permitan comparar con alternativas del mismo tamaño (Llama-3.2-3B, Qwen2.5-3B, Gemma-2-2B, etc.).

## Limitaciones y advertencias

- Servicio monousuario: la documentación indica `max_num_seqs: 1`; no es apto para concurrencia alta.
- Contexto por defecto de 4 224 tokens, lo que limita conversaciones muy largas o documentos extensos.
- La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`; hasta que esa caché esté poblada, la latencia inicial puede ser mayor.
- Requiere exactamente un chip Tenstorrent Blackhole (32 GB GDDR6) y Linux x86_64; no es ejecutable en GPU NVIDIA/AMD ni en macOS.
- Dependencia de TT-KMD >= 2.11 y de `ttnn==0.83.0`, con commits de `tensix-runner` y `tensix-kernels` fijados en `install.sh`; cualquier actualización del stack puede romper la compatibilidad.
- Los benchmarks están medidos con decodificación plana sin MTP, por lo que el rendimiento real con otras configuraciones puede variar.
- Licencia Apache-2.0 en scripts, servidor y pesos (los pesos heredan la licencia del modelo base); se permite uso comercial, pero conviene revisar la licencia del modelo Nanbeige4.3-3B original por si incluye cláusulas adicionales no recogidas aquí.
- No se han publicado datos de sesgos, tasas de alucinación ni evaluaciones de seguridad.
- No se documentan idiomas soportados; no se garantiza un buen rendimiento en castellano.
- Proyecto comunitario no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.

## Enlaces

- Hugging Face (bundle): https://huggingface.co/Xylolabs/Nanbeige4.3-3B-tt-model
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Pesos empaquetados: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tenstorrent tt-model-manager: https://github.com/tenstorrent/tt-model-manager
