# Xylolabs/Qwen3-0.6B-tt-model

## Resumen

Qwen3-0.6B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo base Qwen/Qwen3-0.6B sobre hardware Tenstorrent Blackhole (una sola chip en el perfil P150) mediante un servidor HTTP compatible con la API de OpenAI. No se trata de un modelo entrenado desde cero, sino de un bundle de scripts, kernels y pesos cuantizados en bfp4-packed (0,88 GB) extraidos de Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix, gestionado con tt-model-manager y ejecutado con tensix-runner y tensix-kernels sobre ttnn 0.83.0.

Su relevancia radica en que demuestra inferencia de un LLM de 0,6 B de parametros en aceleradores Tenstorrent, con soporte de tool calling y decodificacion de hasta 285,47 tokens/s en una sola chip (1 usuario, ISL 512, OSL 128) y 297,98 tokens/s en dos chips. El paquete incluye flujos reproducibles de instalacion, arranque y comprobacion, y expone metricas de TTFT, throughput, potencia y energia por token, lo que resulta util para evaluar despliegues de baja potencia en edge o en laboratorio.

El modelo base Qwen3-0.6B pertenece a la familia Qwen3 de Alibaba y, segun la informacion disponible para esta ficha, no se detallan en la model card el numero exacto de tokens de entrenamiento ni la composicion del dataset. El bundle soporta modo de razonamiento desactivable mediante el parametro enable_thinking en los kwargs de la plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3-0.6B) |
| Parametros totales | 0,6 B (modelo base Qwen3-0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.224 tokens por defecto en el servidor de este bundle |
| Tipos de cuantizacion | bfp4-packed (formato Tenstorrent; pesos en 0,88 GB) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (scripts y servidor: Copyright 2026 Jiyong Youn, Xylolabs Inc.; pesos mantienen licencia upstream Apache-2.0) |
| Formato de pesos | bfp4-packed (directorio bfp4-packed/); no se indica safetensors ni GGUF para este bundle |
| Hardware objetivo | Tenstorrent Blackhole (P150, 1 chip; P300 2 chips; P300x2 4 chips), 32 GB GDDR6 por chip |
| Software requerido | Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0, tt-model-manager, SFPI 7.96.0 (provisionado por install.sh si es necesario) |
| Servidor | HTTP compatible con OpenAI, puerto configurable (ejemplo 20000) |
| Modo de razonamiento | Desactivado por defecto; se activa con chat_template_kwargs.enable_thinking = true |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-0.6B, un transformer denso de aproximadamente 0,6 B de parametros. Este paquete no modifica la arquitectura del modelo: lo que aporta es una ruta de ejecucion especifica para la arquitectura Tensix de Tenstorrent Blackhole, con kernels propios (tensix-kernels) y un runner (tensix-runner) que compilan los kernels TT-NN por longitud de prompt en el directorio .tt-cache durante el primer arranque.

En cuanto al entrenamiento, la model card de este bundle no documenta datos de entrenamiento del modelo base (tokens, composicion, tecnicas de alineamiento como RLHF o DPO). Lo que si detalla es la cuantizacion: los pesos se cargan desde Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix en formato bfp4-packed (0,88 GB), una representacion empaquetada de bloque flotante de 4 bits pensada para las unidades de computo de Blackhole. Los rendimientos reportados se midieron con batch 1, decodificacion plana sin MTP, ttnn 0.83.0 y telemetria hwmon a 4 Hz sobre TT-QuietBox 2 (p300c, 180 W TDP).

## Capacidades

- Generacion de texto autoregresiva en castellano u otros idiomas segun las capacidades del modelo base Qwen3-0.6B (los idiomas concretos no estan listados en la model card).
- Modo de razonamiento (thinking) opcional: desactivado por defecto, activable por peticion con chat_template_kwargs.enable_thinking = true.
- Tool calling / function calling: el bundle incluye una comprobacion especifica (tt-model check --tools) y en el changelog del 2026-12-30 se indica que las llamadas a herramientas conservan los tipos de los argumentos.
- Streaming de respuestas: los streams conservan listas y ocultan las cadenas de parada segun el changelog.
- Servidor HTTP compatible con la API de OpenAI, lo que permite integrarse con clientes y SDKs que hablan el protocolo OpenAI.
- Gestion del ciclo de vida del modelo mediante tt-model-manager (pull, serve, check, stop) y carga de pesos con --with-weights.
- Telemetria y perfilado: el bundle reporta TTFT, tokens/s de prefill (pp), tokens/s de generacion (tg), potencia (W) y energia por token (J/tok) bajo perfiles p150, p300 y p300x2.

## Casos de uso

- Servicio de generacion de texto en local para laboratorio o edge: arrancar el modelo con tt-model serve en el puerto 20000 y consumirlo con cualquier cliente compatible con OpenAI; con 4.224 tokens de contexto y hasta ~285-298 tokens/s de generacion es adecuado para prototipos interactivos sin depender de GPU.
- Asistente con llamadas a herramientas: las respuestas mantienen tipos de argumentos (corregido en el changelog del 2026-12-30) y estan validadas con tt-model check --tools, lo que permite construir flujos de function calling en automatizacion de tareas.
- Evaluacion comparativa de hardware Tenstorrent: los perfiles p150, p300 y p300x2 reportan TTFT (37,4-40,6 ms), tokens/s de prefill (12.600-13.696), tokens/s de generacion (285,47-297,98), potencia (48,6-157,2 W) y energia por token (0,154-0,479 J/tok), utiles para dimensionar despliegues energéticamente eficientes.
- Agente de codigo automatizado: el README propone dar un prompt a un agente de programacion para que siga el procedimiento de "Slowstart for humans", lo que permite integraciones de autodespliegue y pruebas automatizadas.
- Clasificacion y generacion de respuestas cortas por lotes pequenos: con max_num_seqs = 1 y 4.224 tokens de contexto, el diseno apunta a cargas de un usuario; puede emplearse para generacion de etiquetas, resumenes breves o extraccion estructurada en entornos con baja concurrencia.
- Razonamiento controlable: activando enable_thinking por peticion se obtienen cadenas de razonamiento para tareas de aritmetica o logica sencilla, y se desactiva cuando se prioriza latencia o coste energetico.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion proporcionada. Si aporta metricas de rendimiento del servidor:

| Perfil | ISL | OSL | Usuarios | TTFT | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 37,4 | 13.696,2 | 285,47 | 48,6 | 0,154 | 1 chip bfp4-packed (d4096: 194,30) |
| p300 | 512 | 128 | 1 | 40,6 | 12.600,2 | 297,98 | 82,4 | 0,255 | 2 chips bfp4-packed (d4096: 228,08) |
| p300x2 | 512 | 128 | 1 | 40,0 | 12.788,9 | 297,73 | 157,2 | 0,479 | 4 chips bfp4-packed (d4096: 223,53) |

Mediciones sobre Blackhole p300c (TT-QuietBox 2, 180 W TDP), batch 1, decodificacion plana sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz.

## Requisitos de hardware

- Acelerador: al menos un chip Tenstorrent Blackhole (P150); perfiles adicionales para P300 (2 chips) y P300x2 (4 chips). Cada chip Blackhole dispone de 32 GB GDDR6.
- VRAM estimada: los pesos en bfp4-packed ocupan 0,88 GB, por lo que caben holgadamente en los 32 GB de un chip, con o sin cache de kernels .tt-cache, que se genera en el primer arranque.
- No cabe en GPU convencionales (NVIDIA/AMD) con esta ruta: el bundle depende de ttnn 0.83.0 y de kernels Tensix; no se documentan opciones CUDA/ROCm ni llama.cpp/Ollama en la informacion disponible.
- Requisitos de sistema: Linux x86_64, TT-KMD >= 2.11, tt-model-manager, y SFPI 7.96.0 (install.sh lo provisiona en el entorno si falta).
- Despliegue: servidor HTTP compatible con OpenAI en el puerto configurado (ejemplo 20000) con max_num_seqs = 1; ciclo de vida con tt-model pull/serve/check/stop.
- Latencia y throughput estimados: TTFT de 37,4-40,6 ms para ISL 512; prefill entre 12.600 y 13.696 tok/s; generacion entre 285,47 y 297,98 tok/s a batch 1. El primer arranque compila kernels TT-NN por longitud de prompt, lo que anade latencia inicial.
- Consumo y eficiencia: 48,6 W y 0,154 J/tok con un chip Blackhole; 82,4 W y 0,255 J/tok con dos chips; 157,2 W y 0,479 J/tok con cuatro chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el bundle | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-tt-model (este) | 0,6 B | 4.224 tokens (default en el servidor) | 285,47-297,98 tok/s tg; 0,154-0,479 J/tok; TTFT 37,4-40,6 ms | Apache-2.0 | Hugging Face (bundle) + modelzoo.xylolabs.com |
| Qwen/Qwen3-0.6B (modelo base) | 0,6 B | no documentado en esta ficha | no disponible para ejecucion en GPU en esta ficha | Apache-2.0 | Hugging Face |
| Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix (pesos) | 0,6 B | no disponible | pesos bfp4-packed 0,88 GB, sin metricas propias | Apache-2.0 (upstream) | Hugging Face |

No se dispone de datos de benchmarks academicos ni de comparaciones con alternativas de otros fabricantes (GPU o NPU) en la informacion proporcionada.

## Limitaciones y advertencias

- Concurrencia limitada: el servidor esta configurado para un unico usuario (max_num_seqs = 1); para cargas concurrentes no se documentan resultados.
- Contexto reducido: 4.224 tokens por defecto, insuficiente para tareas que requieran ventanas muy grandes.
- Dependencia de hardware propietario: requiere especificamente chips Tenstorrent Blackhole, Linux x86_64 y TT-KMD >= 2.11; no es portable a GPU sin reescritura del backend.
- Latencia de arranque en frio: la primera ejecucion compila kernels TT-NN por longitud de prompt en .tt-cache, lo que puede alargar el primer request.
- Restricciones de licencia: el bundle y el servidor son Apache-2.0 (Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.); los pesos mantienen la licencia upstream Apache-2.0 de Qwen. Es necesario conservar avisos de copyright y modificaciones.
- No afiliacion: proyecto comunitario independiente, no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent.
- No se documentan sesgos, idiomas concretos ni tasas de alucinacion del modelo base en la model card proporcionada.
- El changelog indica correcciones recientes (2026-12-30) sobre tipos de argumentos en tool calls y manejo de streams; conviene volver a descargar el bundle (tt-model pull) para aplicar los cambios.
- No se especifican versiones exactas de commit de tensix-runner y tensix-kernels fuera de install.sh; los resultados de rendimiento dependen de esas fijaciones y de ttnn 0.83.0.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Qwen3-0.6B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Pesos cuantizados: https://huggingface.co/Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix
- Model Zoo (guia de ejecucion): https://modelzoo.xylolabs.com/m/qwen3-0.6b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de assets y GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
