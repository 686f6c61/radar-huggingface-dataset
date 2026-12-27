# Xylolabs/Arete-27B-tt-model

## Resumen

Arete-27B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de lenguaje NousResearch/Arete-27B (27 000 millones de parametros) sobre hardware de aceleracion Tenstorrent Blackhole, concretamente en una tarjeta P150. No se trata de un modelo nuevo: es un "bundle" de scripts, manifiesto y kernels que adapta los pesos del modelo base al formato bfp4 empaquetado y al runtime TT-NN (ttnn 0.83.0), exponiendolo mediante un servidor HTTP compatible con la API de OpenAI.

El problema que resuelve es la portabilidad: el modelo solo puede cargarse si se dispone de los pesos ya convertidos (publicados en Xylolabs/Arete-27B-Tenstorrent-Tensix, 18,57 GB en bfp4-packed) y de la pila de software adecuada (TT-KMD >= 2.11, tt-model-manager, SFPI 7.96.0). El paquete automatiza ese proceso con un instalador y comandos de ciclo de vida (`pull`, `serve`, `check`, `stop`).

Es relevante porque populariza la inferencia de un modelo de 27B en silicio no-GPU, con cifras medidas de 502,5 ms de TTFT y 21,09 tokens/s en un chip P150, y hasta 49,41 tokens/s en cuatro chips p300c (QuietBox 2). El modelo base sigue la licencia Apache 2.0 y el bundle tambien.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de NousResearch/Arete-27B; no se detalla en la model card del bundle) |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor de inferencia) |
| Tipos de cuantizacion | bfp4 empaquetado (`bfp4-packed/`, 18,57 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (script y manifiesto del bundle, Copyright 2026 Jiyong Youn y Xylolabs Inc.; pesos bajo la licencia de NousResearch/Arete-27B, Apache 2.0) |
| Formato de pesos | bfp4-packed con carga via TT-NN desde el repositorio Xylolabs/Arete-27B-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

La ficha corresponde a un paquete de despliegue, no a un entrenamiento nuevo: el modelo es NousResearch/Arete-27B, y la model card del bundle no detalla composicion del dataset, numero de tokens, tecnicas de alineacion (RLHF, DPO) ni innovaciones de atencion. Lo que si se describe es la pila de ejecucion: motor `tensix-runner`, kernels `tensix-kernels` (commits fijados en `install.sh`), runtime `ttnn==0.83.0` y cuantizacion bfp4 empaquetada. La instalacion provisional SFPI 7.96.0 en el entorno virtual del bundle si es necesario.

La primera ejecucion compila kernels TT-NN por longitud de prompt en el directorio `.tt-cache`, por lo que el arranque inicial adicional es previsible. El bundle se apoya en `tt-model-manager` (`tt-model`) para gestionar descarga, servicio y comprobacion, y ofrece un servidor HTTP compatible con OpenAI. El modelo base esta asociado a dos agentes de codigo (el prompt de inicio rapido para agentes) y soporta modo "thinking" opcional: por defecto desactivado, se activa con `"chat_template_kwargs": {"enable_thinking": true}`.

## Capacidades

- Generacion de texto en ingles y en otros idiomas no especificados (no hay lista de idiomas en la fuente).
- Razonamiento en modo extendido mediante "thinking mode" desactivable, que activa y desactiva etiquetas think en la respuesta.
- Soporte de tool calling y function calling (`tt-model check --tools`).
- Integracion con agentes de codigo mediante el prompt de inicio rapido.
- Conversacion multicanal con historial de prompt limitado a 4224 tokens.
- Mecanismo de cuantizacion bfp4 orientado a aceleradores Tenstorrent, con validacion de fidelidad mediante KL divergence y answer-check accuracy (publicados en el repositorio de pesos, no en esta model card).

## Casos de uso

- Evaluacion de hardware Tenstorrent en laboratorio: cargar un modelo de 27B con una P150 o un QuietBox 2 y medir TTFT, prefijo y generacion frente a una raspberry o GPU comercial; util para justificar o descartar compras de aceleradores.
- Prototipado de asistentes de codigo locales: el servidor es compatible con OpenAI, por lo que basta cambiar el `base_url` a `http://<host>:20000` para conectar clientes como IDEs o CLIs; la API de tools permite ejecutar operaciones de edicion.
- Investigacion en lenguajes de cuantizacion: publicar benchmarks con bfp4 empaquetado y compararlos con bf16 en el mismo modelo base; la model card ofreceria la referencia de KL divergence.
- Despliegue en entornos con restricciones de energia o espacio: el perfil p150 consume 84,9 W, lo que encaja en cajas con limite termico y sin ranura PCIe de gran formato.
- Agentes multi-paso sobre tareas acotadas: max_num_seqs = 1 y 4224 tokens de contexto hacen que el sistema sirva mejor a un unico usuario interactivo que a una flota; valido para copilotos personales.
- Reproduccion de conversaciones con un backend OpenAI-compatible en un servidor de desarrollo interno, sin depender de APIs en la nube, cuando la privacidad de los datos impide salir del centro de datos.
- Docencia y demostraciones: el arranque con cuatro comandos (`pull`, `serve`, `check`, `stop`) permite mostrar un LLM de 27B en silicio especializado a un grupo de estudiantes en una sesion.

## Benchmarks y rendimiento

La model card publica solo medidas de rendimiento de inferencia (no benchmarks academicos como MMLU, HumanEval o GSM8K). Las cifras corresponden a QuietBox 2 con 4x Blackhole p300c, TDP 180 W, ttnn 0.83.0, ISL 512, OSL 128, un solo usuario.

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 502,5 | 1019,0 | 21,09 | 84,9 | 3,877 | 1 chip bfp4-packed (d4096: 20,58) |
| p300 | 512 | 128 | 1 | 319,8 | 1601,1 | 31,90 | 143,4 | 4,267 | 2 chips bfp4-packed (d4096: 31,38) |
| p300x2 | 512 | 128 | 1 | 235,3 | 2176,3 | 49,41 | 262,2 | 4,971 | 4 chips bfp4-packed (d4096: 48,67) |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole P150 (1 chip) como minimo; perfiles escalables a p300 (2 chips) y p300x2 (4 chips).
- Memoria del servidor: pesos bfp4-packed de 18,57 GB, aparte del cache de kernels TT-NN y del entorno de ejecucion.
- Consumo medido: 84,9 W en p150; 143,4 W en p300; 262,2 W en p300x2 (limite del QuietBox 2: 180 W por chip p300c).
- CPU: Linux x86_64 con TT-KMD >= 2.11 y SFPI 7.96.0.
- GPU consumer (RTX 4090, etc.): no disponible; el bundle apunta a aceleradores Tenstorrent y no se describen rutas alternativas.
- Opciones de despliegue: `tt-model` (`pull`, `serve`, `check`, `stop`) con servidor HTTP compatible con OpenAI; vLLM aparece en las etiquetas pero la model card no detalla su configuracion; llama.cpp, Ollama y TGI no estan soportados segun la documentacion disponible.
- Latencia y throughput: TTFT de 235,3-502,5 ms y 21,09-49,41 tokens/s segun perfil (ver tabla anterior).
- Restriccion de concurrencia: `max_num_seqs = 1`, `max_model_len = 4224`; el rendimiento por encima de un usuario no esta medido.
- La primera ejecucion compila kernels TT-NN por longitud de prompt, con latencia adicional desconocida hasta completar `.tt-cache`.

## Comparativa con modelos similares

No disponible: la model card es un paquete de despliegue, no un modelo con benchmark ni alternativas de la misma categoria documentadas. La unica comparacion explicita es con el modelo base NousResearch/Arete-27B, sin metricas de calidad lado a lado en esta fuente.

## Limitaciones y advertencias

- Servidor HTTP de una sola peticion simultanea (`max_num_seqs = 1`), no apto para cargas concurrentes ni produccion multiusuario.
- Ventana de contexto efectiva de 4224 tokens, mucho mas corta que la del modelo base (longitud nativa no disponible en esta ficha).
- La cuantizacion bfp4 introduce degradacion de calidad: la model card remite a KL divergence y answer-check accuracy en el repositorio de pesos, sin numeros en este documento.
- Thinking mode desactivado por defecto; no activarlo cambia significativamente el perfil de respuestas, por lo que conviene fijarlo explicitamente.
- Primera ejecucion con latencia elevada por compilacion de kernels (cache `.tt-cache`).
- Software fragil: los commits de `tensix-runner` y `tensix-kernels` estan fijados en `install.sh`; no se documenta compatibilidad con versiones anteriores ni futuras.
- Dependencia de un kernel para Blackhole; no se documenta soporte para Wormhole ni para GPU.
- Proyecto comunitario: la model card declara que no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc., y que Blackhole, Tensix y Wormhole son marcas registradas.
- La licencia Apache 2.0 cubre scripts y manifiesto del bundle; los pesos siguen la de NousResearch/Arete-27B (tambien Apache 2.0). El aviso de derechos de autor menciona a Jiyong Youn y Xylolabs Inc.
- Idiomas soportados, sesgos y tasa de alucinacion no estan documentados en esta fuente; no se puede acreditar comportamiento multilingue ni de seguridad.
- La version del bundle es 2026-12-27; el changelog indica correcciones en el formateo de resultados de tools y en los errores de peticiones mal formadas. Actualizaciones futuras no garantizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-tt-model
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Pesos convertidos: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix
- Motor tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor tt-model-manager: https://github.com/tenstorrent/tt-model-manager
