# Xylolabs/clairic-flash-tt-model

## Resumen

clairic-flash-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de lenguaje Cloudflare/clairic-flash sobre aceleradores Tenstorrent Blackhole, en concreto en una unica tarjeta P150 o en configuraciones multi-chip p300 y p300x2 de QuietBox 2. No se trata de un modelo entrenado desde cero, sino de un adaptador de inferencia que incluye manifiesto, scripts y pesos cuantizados en formato bfp8-packed (11,44 GB) cargados desde Xylolabs/clairic-flash-Tenstorrent-Tensix.

El paquete se apoya en los proyectos tensix-runner y tensix-kernels de Xylolabs sobre ttnn 0.83.0, y expone un servidor HTTP compatible con la API de OpenAI gestionado mediante tt-model-manager. La propuesta resulta relevante porque traslada un modelo base con licencia Apache 2.0 a hardware alternativo a GPU, con cifras de rendimiento medidas en QuietBox 2: hasta 101,97 tokens por segundo en generacion y 98,9 ms de tiempo hasta el primer token en la configuracion de cuatro chips.

El modelo base Cloudflare/clairic-flash no publica en esta ficha datos de parametros, contexto nativo ni corpus de entrenamiento; la informacion disponible se centra en el empaquetado para Tenstorrent, la cuantizacion bfp8 y el rendimiento en Blackhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Cloudflare/clairic-flash; inferencia sobre Tenstorrent Blackhole/Tensix con ttnn 0.83.0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens como maximo configurado en el servidor (max_model_len = 4224) |
| Tipos de cuantizacion | bfp8-packed (formato bfp8 de Tenstorrent); pesos empaquetados de 11,44 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (scripts, manifiesto y pesos heredados de Cloudflare/clairic-flash) |
| Formato de pesos | bfp8-packed, cargados desde Xylolabs/clairic-flash-Tenstorrent-Tensix (revision 97da6934864f) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base Cloudflare/clairic-flash ni su proceso de entrenamiento, numero de tokens, composicion del dataset o uso de RLHF/DPO. Lo que si se documenta es la capa de despliegue: los pesos se cuantizan a bfp8-packed y se ejecutan mediante tensix-runner y tensix-kernels (commits fijados en install.sh) sobre ttnn 0.83.0, con un servidor HTTP compatible con OpenAI.

El paquete incorpora un instalador que aprovisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario, y requiere Linux x86_64, una tarjeta Blackhole P150 y TT-KMD 2.11 o superior. La primera ejecucion compila los kernels TT-NN por longitud de prompt en el directorio .tt-cache, lo que introduce una latencia inicial que despues no se repite.

## Capacidades

- Generacion de texto en modo autoregresivo mediante un endpoint HTTP compatible con OpenAI.
- Soporte de tool calling: el bundle incluye una comprobacion especifica (tt-model check --tools) para verificar el funcionamiento de llamadas a herramientas.
- Ejecucion local en aceleradores Tenstorrent Blackhole (P150, p300 y p300x2), sin GPU tradicional.
- Servicio gestionado con tt-model-manager: descarga, arranque, comprobacion y parada del modelo con comandos dedicados (pull, serve, check, stop).
- Contexto de hasta 4.224 tokens por peticion, con un unico flujo simultaneo.
- Capacidades multilingues, vision, audio, razonamiento extendido o modo think: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado en hardware Tenstorrent: un equipo que disponga de una P150 o una QuietBox 2 puede levantar un endpoint compatible con OpenAI en minutos con tt-model serve y validar prompts y tool calling antes de invertir en GPU.
- Sustitucion de GPU en inferencia de baja concurrencia: con max_num_seqs = 1 y una ventana de 4.224 tokens, el modelo encaja en tareas internas de un solo usuario, como asistentes de documentacion o generacion de borradores.
- Evaluacion comparativa de cuantizacion: al cargar pesos bfp8-packed y publicar metricas de divergencia KL y precision de respuesta en el repositorio de pesos, sirve para medir la perdida de calidad frente al modelo base.
- Demostraciones y entornos de investigacion: el servidor HTTP compatible con OpenAI permite conectar clientes existentes sin escribir adaptadores, util en laboratorios que ya usan la API de OpenAI.
- Automatizacion de tareas con herramientas: la comprobacion de tool calling habilita flujos de tipo agente simple en los que el modelo decide llamar a una funcion y devolver el resultado.
- Benchmarking de TT-NN: las metricas de TTFT, pp, tg y J/tok por perfil (p150, p300, p300x2) permiten comparar configuraciones de chips y ajustar el escalado de forma empirica.
- Servicio de generacion en entornos con requisitos termicos o de consumo: las mediciones se realizan con un TDP de 180 W por Blackhole p300c, lo que interesa en despliegues con restricciones energeticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si se publican metricas de rendimiento del servidor sobre QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0) para un prompt de entrada de 512 tokens y 128 tokens de salida con un usuario:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 183,8 | 2.786,3 | 45,31 | 74,6 | 1,637 | 1 chip bfp8-packed (d4096: 44,41) |
| p300 | 512 | 128 | 1 | 128,5 | 3.985,2 | 68,81 | 138,8 | 1,907 | 2 chips bfp8-packed (d4096: 66,67) |
| p300x2 | 512 | 128 | 1 | 98,9 | 5.178,3 | 101,97 | 247,9 | 2,273 | 4 chips bfp8-packed (d4096: 100,40) |

Las metricas de divergencia KL y de precision de respuesta (answer-check accuracy) se remiten al repositorio Xylolabs/clairic-flash-Tenstorrent-Tensix.

## Requisitos de hardware

- Acelerador: tarjeta Tenstorrent Blackhole P150 como minimo; configuraciones documentadas con p300 (2 chips) y p300x2 (4 chips) en QuietBox 2, con 180 W TDP por p300c.
- Memoria: los pesos bfp8-packed ocupan 11,44 GB; no se publica la VRAM ni la memoria HBM recomendada mas alla de ese dato.
- Entorno: Linux x86_64, TT-KMD 2.11 o superior, ttnn 0.83.0 y tt-model-manager (tt-model).
- Compilacion de kernels: la primera ejecucion compila kernels TT-NN por longitud de prompt en .tt-cache.
- Despliegue: servidor HTTP compatible con OpenAI empaquetado en el bundle, gestionado con tt-model pull/serve/check/stop; no se mencionan otras opciones como vLLM en GPU, llama.cpp, Ollama o TGI.
- Rendimiento estimado: entre 45,31 y 101,97 tokens por segundo de generacion segun el numero de chips, con TTFT de 183,8 ms (p150), 128,5 ms (p300) y 98,9 ms (p300x2) para ISL 512/OSL 128 y un unico usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clairic-flash-tt-model (Xylolabs) | no disponible | 4.224 tokens (limite del servidor) | 45,31 a 101,97 tok/s en Blackhole P150/p300/p300x2 | Apache 2.0 | Hugging Face y bundle tt-model |
| Cloudflare/clairic-flash | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Xylolabs/clairic-flash-Tenstorrent-Tensix | no disponible | no disponible | metricas KL y answer-check en su model card | Apache 2.0 | Hugging Face |

No disponible la comparacion con modelos de terceros de la misma categoria, porque la informacion proporcionada no incluye alternativas comparables en cuanto a parametros o tarea.

## Limitaciones y advertencias

- El servidor soporta una sola peticion simultanea (max_num_seqs = 1), por lo que no es adecuado para cargas con concurrencia.
- La longitud maxima por peticion esta fijada en 4.224 tokens.
- La primera ejecucion es lenta porque compila kernels TT-NN por longitud de prompt en .tt-cache.
- La dependencia de hardware es estricta: Linux x86_64, Blackhole P150 y TT-KMD 2.11 o superior.
- No se publican datos sobre sesgos, riesgo de alucinacion, idiomas soportados ni evaluaciones de calidad del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero es obligatorio conservar los avisos de licencia (LICENSE, NOTICE) de los scripts y del manifiesto.
- Es un proyecto comunitario independiente, no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El modelo no registra descargas ni valoraciones al publicarse (0 descargas, 0 likes), lo que indica un nivel de validacion externa muy bajo.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-tt-model
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Pesos: https://huggingface.co/Xylolabs/clairic-flash-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
