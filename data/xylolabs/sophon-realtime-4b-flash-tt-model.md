# Xylolabs/Sophon-Realtime-4B-Flash-tt-model

## Resumen

Sophon-Realtime-4B-Flash-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de generacion de texto adventists-ai/Sophon-Realtime-4B-Flash sobre aceleradores Tenstorrent Blackhole, en concreto una unica chip P150, mediante los proyectos tensix-runner y tensix-kernels sobre ttnn 0.83.0. No es un modelo nuevo: es un bundle de scripts, manifiesto y pesos cuantizados en bfp8 (8,06 GB) que expone el modelo base a traves de un servidor HTTP compatible con la API de OpenAI.

El modelo base tiene 4B de parametros segun indica su nombre, esta orientado a generacion de texto con soporte de tool calling y dispone de un modo de razonamiento opcional, desactivado por defecto, que se activa mediante la clave enable_thinking en chat_template_kwargs de la peticion. La relevancia de esta publicacion radica en que ofrece una via reproducible para servir el modelo en hardware no-GPU (Blackhole P150, P300 y configuraciones de hasta cuatro chips) con metricas de rendimiento publicadas.

La ficha se publica bajo licencia Apache-2.0, tanto el bundle como los pesos heredados del modelo base, y esta pensada para equipos con Linux x86_64, TT-KMD 2.11 o superior y tt-model. El servidor es de una sola peticion simultanea (max_num_seqs = 1, max_model_len = 4224), lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de generacion de texto; la model card no detalla la arquitectura) |
| Parametros totales | 4B (segun el nombre del modelo; no se da cifra exacta en la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (max_model_len del servidor) |
| Tipos de cuantizacion | bfp8 (Block Floating Point 8 bits, pesos de 8,06 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos bfp8 cargados desde Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix; bundle con scripts y manifiesto |
| Modelo base | adventists-ai/Sophon-Realtime-4B-Flash |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip), P300 (2 chips), P300x2 (4 chips) |
| Runtime | ttnn 0.83.0, tensix-runner, tensix-kernels, tt-model-manager |
| Interfaz | Servidor HTTP compatible con OpenAI |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura del modelo base ni su proceso de entrenamiento: no se indican tipo de transformer, numero de capas, dimension de atencion, volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Toda esa informacion corresponderia al repositorio adventists-ai/Sophon-Realtime-4B-Flash, que no se ha proporcionado.

Lo que si se detalla es la capa de ejecucion: los pesos se cuantizan a bfp8 (Block Floating Point de 8 bits, 8,06 GB) y se ejecutan sobre el stack de Tenstorrent mediante tensix-runner y tensix-kernels con commits fijados en install.sh, sobre ttnn 0.83.0. El paquete incluye un servidor HTTP compatible con OpenAI y soporta un modo de razonamiento opcional controlado por el parametro enable_thinking, apagado por defecto. La primera ejecucion compila kernels TT-NN por longitud de prompt en el directorio .tt-cache, lo que anade latencia de arranque inicial.

## Capacidades

- Generacion de texto en un servidor HTTP compatible con la API de OpenAI (endpoint de chat completions).
- Soporte de tool calling, verificable con el comando tt-model check --tools del bundle.
- Modo de razonamiento opcional ("thinking"), activable con chat_template_kwargs: {"enable_thinking": true}; desactivado por defecto.
- Etiquetas de tool calling conservadas en las respuestas tras la actualizacion del 27 de diciembre de 2026.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles; el pipeline declarado es text-generation.
- Gestion de errores mejorada para peticiones invalidas en la ultima revision del bundle.

## Casos de uso

- Asistente conversacional de baja latencia en hardware Tenstorrent: con TTFT de 69,6 a 104,2 ms y 85 a 132 tokens/s segun configuracion, el modelo sirve para prototipos de atencion al cliente o asistentes internos en entornos donde no se quiere depender de GPU.
- Automatizacion con tool calling: el bundle incluye una comprobacion especifica (tt-model check --tools), por lo que encaja en flujos donde el modelo invoca funciones externas, como consultas a bases de datos o APIs internas.
- Evaluacion y prototipado de modelos de 4B en silicio no-GPU: util para equipos que quieren medir el rendimiento real de un modelo pequeno en Blackhole antes de comprometerse con una arquitectura de despliegue.
- Generacion de texto con razonamiento controlado: activar enable_thinking solo en las peticiones que lo requieran permite alternar entre respuestas rapidas y respuestas con cadena de razonamiento en el mismo servidor.
- Despliegue en borde o en entornos con restricciones de consumo: las configuraciones p150 y p300 operan con TDP de 180 W por QuietBox 2, adecuadas para laboratorios o sedes con limite de potencia.
- Integracion en pipelines de CI para validacion de prompts: el servidor OpenAI-compatible permite lanzar tests automatizados contra el modelo sin cambiar el codigo de cliente respecto a otros backends.

## Benchmarks y rendimiento

La model card publica metricas de rendimiento del servidor (no de calidad del modelo) medidas en QuietBox 2 con 4x Blackhole p300c, TDP de 180 W y ttnn 0.83.0, con ISL de 512 y OSL de 128:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 104,2 | 4.914,5 | 84,97 | 72,5 | 0,822 | 1 chip bfp8 (d4096: 71,73) |
| p300 | 512 | 128 | 1 | 78,3 | 6.537,0 | 122,58 | 136,8 | 1,018 | 2 chips bfp8 (d4096: 102,70) |
| p300x2 | 512 | 128 | 1 | 69,6 | 7.355,5 | 131,92 | 223,7 | 1,554 | 4 chips bfp8 (d4096: 114,32) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. La model card remite al repositorio Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix para datos de divergencia KL y precision de comprobacion de respuestas, que no se incluyen aqui.

## Requisitos de hardware

- Acelerador: Tenstorrent Blackhole P150 (1 chip), P300 (2 chips) o P300x2 (4 chips). No es compatible con GPU NVIDIA, AMD ni Apple.
- Memoria de pesos: 8,06 GB en bfp8, frente a los 4B de parametros en precision completa del modelo base.
- Consumo: las mediciones se hicieron en QuietBox 2 con 4x Blackhole p300c y TDP de 180 W; el perfil p150 reporta 72,5 W, p300 136,8 W y p300x2 223,7 W.
- Software: Linux x86_64, TT-KMD >= 2.11, tt-model-manager y ttnn 0.83.0; install.sh instala SFPI 7.96.0 en el venv del bundle si es necesario.
- Despliegue: tt-model pull / tt-model serve / tt-model check / tt-model stop. La model card menciona el tag vllm, pero el procedimiento documentado usa tensix-runner y tensix-kernels.
- Latencia y throughput: TTFT de 69,6 a 104,2 ms y generacion de 84,97 a 131,92 tokens/s con un usuario, segun el perfil.
- Almacenamiento en disco adicional: cache de kernels TT-NN compilados por longitud de prompt en .tt-cache, generado en el primer arranque.
- No cabe en GPU de consumo ni en CPUs convencionales segun la documentacion disponible.

## Comparativa con modelos similares

No hay datos suficientes para comparar calidad con alternativas del mismo tamano, porque la model card no publica resultados de benchmarks. A nivel de despliegue, la comparacion relevante es entre perfiles del propio bundle:

| Aspecto | p150 | p300 | p300x2 |
|---|---|---|---|
| Chips Blackhole | 1 | 2 | 4 |
| TTFT (ms, ISL 512 / OSL 128) | 104,2 | 78,3 | 69,6 |
| Throughput generacion (tok/s) | 84,97 | 122,58 | 131,92 |
| Consumo (W) | 72,5 | 136,8 | 223,7 |
| Energia por token (J/tok) | 0,822 | 1,018 | 1,554 |

Frente a backends de GPU para el mismo modelo base (por ejemplo, despliegues con vLLM sobre CUDA o ROCm), no se dispone de datos comparativos en la informacion proporcionada. El tag vllm aparece en el repositorio, lo que sugiere compatibilidad con la API, pero no se documenta el rendimiento en GPU.

## Limitaciones y advertencias

- Servidor de una sola peticion simultanea: max_num_seqs = 1, por lo que no soporta concurrencia real; cualquier carga con multiples usuarios obliga a encolar o a desplegar varias instancias.
- Ventana de contexto limitada a 4224 tokens (max_model_len), muy por debajo de modelos de 4B actuales con 32K o mas.
- Primer arranque lento: compila kernels TT-NN por cada longitud de prompt en .tt-cache.
- Dependencia fuerte de una version concreta de ttnn (0.83.0) y de commits fijados de tensix-runner y tensix-kernels; actualizar el stack puede romper el bundle.
- Restriccion de plataforma: solo Linux x86_64 con Blackhole y TT-KMD >= 2.11.
- Sesgos, riesgo de alucinacion, idiomas soportados y calidad en tareas concretas: no hay informacion publicada en esta model card.
- Requiere activar enable_thinking de forma explicita para obtener razonamiento; por defecto el modelo responde sin cadena de pensamiento.
- Licencia Apache-2.0 para scripts y pesos, pero los pesos derivan de adventists-ai/Sophon-Realtime-4B-Flash; hay que revisar tambien las condiciones de ese repositorio.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent.

## Enlaces

- Repositorio del bundle: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-tt-model
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Pesos Tenstorrent Tensix (bfp8, 8,06 GB): https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Proyecto tensix-bfp-gptq (recursos graficos y background): https://github.com/XylolabsInc/tensix-bfp-gptq
