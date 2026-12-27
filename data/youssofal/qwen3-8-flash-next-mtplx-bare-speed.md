# Youssofal/Qwen3.8-Flash-Next-MTPLX-Bare-Speed

## Resumen

Qwen3.8-Flash-Next-MTPLX-Bare-Speed es un pack cuantizado en 4 bits del modelo Qwen3.8-Flash-Next de Alibaba Qwen, preparado por el autor Youssofal para ejecutarse localmente en Macs con Apple Silicon mediante el runtime MTPLX. El modelo original es un Mixture-of-Experts de 125.000 millones de parametros totales con 6.000 millones activos por token, ventana de contexto de 262.144 tokens y capacidad de vision, orientado a programacion, agentes y tareas multimodales imagen-texto.

El pack ocupa 106,34 GB en disco y es la variante mas compacta de la familia Flash-Next para Mac. El cuerpo del modelo (expertos, atencion, tabla de palabras y salida) esta cuantizado a 4 bits en grupos de 64, mientras que la torre de vision conserva los pesos BF16 originales. Incluye el cabezal de borrador del modelo para decodificacion especulativa nativa acelerada por Metal, con verificacion exacta mediante la regla de rechazo del modelo completo.

Su relevancia estriba en que permite ejecutar un MoE de 125.000 millones de parametros con vision y contexto de 262.144 tokens en hardware de consumo Apple (M3, M4 y M5) con 128 GB o mas, o con 96 GB como ajuste justo, sin necesidad de GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer) con tabla de n-gramas de 51.000 millones de parametros, atencion lineal y cabezal de borrador para multi-token prediction |
| Parametros totales | 125.000 millones (modelo base) |
| Parametros activos | 6.000 millones por token |
| Longitud de contexto | 262.144 tokens (maximo del modelo base); 251.536 tokens medidos en chat con MTPLX 3.2.0 |
| Tipos de cuantizacion | 4 bits en grupos de 64 para expertos, atencion, tabla de palabras y salida; 8 bits para routers e indice de atencion dispersa; 16 bits para normas, hiperconexiones y convoluciones de atencion lineal; BF16 para la torre de vision |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (libreria mtplx) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un Mixture-of-Experts de 125.000 millones de parametros con 6.000 millones activos por token. Segun la model card, esta construido "como Qwen 4" e incorpora una tabla de n-gramas de 51.000 millones de parametros para secuencias de palabras, un cabezal de borrador propio (draft head) y una ventana de contexto de 262.144 tokens. Usa atencion lineal en parte de la arquitectura, con convoluciones y hiperconexiones que en este pack se mantienen en 16 bits.

La cuantizacion del pack aplica 4 bits en grupos de 64 a todos los expertos, la atencion, la tabla de palabras y la capa de salida; los routers y el indice de la atencion dispersa quedan en 8 bits. La torre de vision (333 tensores) conserva los valores BF16 originales. El pack no emplea rotacion de Hadamard ni GPTQ, y la model card indica que no se ha medido aun la distancia respecto al modelo original (no hay cifra KL). La decodificacion especulativa borra hasta tres tokens por adelantado con el cabezal de borrador del propio modelo y verifica cada palabra con la regla de rechazo exacta del modelo completo, de modo que un borrador erroneo no compromete la salida.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multiturno con contexto de hasta 262.144 tokens.
- Razonamiento y resolucion de problemas complejos (etiquetas think heredadas del modelo base, segun los tags de la familia).
- Programacion y generacion de codigo, con integracion directa en herramientas de agente como Claude Code, Codex, OpenCode, Pi y Hermes.
- Vision: pipeline image-text-to-text con torre de vision en BF16.
- Soporte de tool calling y function calling.
- Soporte para agentes y razonamiento de varios pasos.
- Decodificacion especulativa nativa con multi-token prediction.
- Exposicion de APIs compatibles con OpenAI y Anthropic mediante `mtplx serve` en `127.0.0.1:8000`.
- Capacidades multilingues: no disponible (los idiomas no se detallan en la informacion proporcionada).

## Casos de uso

- Asistente de programacion local en Mac: mediante `mtplx start claude-code --model Youssofal/Qwen3.8-Flash-Next-MTPLX-Bare-Speed`, el modelo se integra directamente en Claude Code y ofrece generacion de codigo y tool calling sin salida a la nube, con 4.000 tokens de codigo de contexto procesados a 84,0 tokens/s en un M5 Max de 128 GB.
- Agentes autonomos en local: los runtimes compatibles (Codex, OpenCode, Pi, Hermes) usan el modelo como cerebro para planificar y ejecutar pasos con llamadas a herramientas, aprovechando su ventana de 262.144 tokens para mantener el historial completo de la tarea.
- Analisis de imagenes y documentos con texto: la torre de vision en BF16 permite tareas image-text-to-text (capturas, diagramas, documentos escaneados) con la misma calidad visual que el modelo original.
- Procesamiento de repositorios completos: con 251.536 tokens medidos en chat con MTPLX 3.2.0, el modelo puede analizar bases de codigo de gran tamano en una sola sesion, algo inviable en modelos de contexto corto.
- Asistencia en entornos con requisitos de privacidad: al ejecutarse completamente en local con APIs en `127.0.0.1`, es adecuado para equipos que no pueden enviar codigo o datos a servicios externos.
- SERVICIO interno de chat para desarrolladores: `mtplx serve` expone la API compatible con OpenAI y Anthropic, lo que permite apuntar herramientas existentes (IDEs, CLIs, scripts) a un endpoint local sin reescribir clientes.
- Prototipado rapido de aplicaciones con tool calling: un Mac con 128 GB actua como entorno de desarrollo completo para agentes y pipelines multimodales sin coste de GPU en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta cifras de rendimiento de inferencia:

| Test | MTPLX 3.1.0 | MTPLX 3.2.0 |
|---|---:|---:|
| Escritura en chats de 9.000 a 64.000 tokens (tokens/s, M5 Max 128 GB) | 33-35 | 42-50 |
| Primera palabra del siguiente turno (s, M5 Max 128 GB) | 1,3-1,6 | 0,8-0,9 |
| Chat mas largo que cabe (tokens) | 102.280 | 251.536 |

| Equipo | Tras 4.000 tokens de codigo (tokens/s) | Respuesta larga de codigo sin limite (tokens/s) |
|---|---:|---:|
| M5 Max, 128 GB | 84,0 | 79,6 |
| M5 Ultra, 80 nucleos GPU, 512 GB | 128,8 | 149,3 |

En 64 GB, con parte de los expertos en SSD, un M5 Max limitado a esa memoria escribio 30-70 tokens/s en chats ordinarios y 25-40 tokens/s tras 32.000 tokens, con conversaciones de unos 130.000 tokens (aproximadamente el 40% de la velocidad completa).

## Requisitos de hardware

- VRAM/memoria unificada: 78 GiB como maximo segun la tabla del pack; el autor recomienda 128 GB o mas en M3, M4 o M5. Con 96 GB se ejecuta como "ajuste justo". Con 64 GB funciona desde MTPLX 3.2 leyendo parte de los expertos desde el SSD.
- GPU recomendadas: Apple Silicon M3, M4 o M5. No hay pack para M1 ni M2. El modelo no esta pensado para GPUs NVIDIA, aunque existe el modelo base Qwen3.8-Flash-Next para otros entornos.
- Cabe en GPU de consumo: si, en Macs de gama alta (MacBook Pro con M5 Max, Mac Studio con M5 Ultra).
- Opciones de despliegue: aplicacion MTPLX, CLI (`brew install youssofal/mtplx/mtplx` y `mtplx start`), `pip install mtplx` o `mtplx serve` para exponer API OpenAI/Anthropic en `127.0.0.1:8000`. Requiere macOS 14 o posterior y MTPLX 3.0 o superior (3.2 para 64 GB).
- Latencia y throughput: 84,0 tokens/s tras 4.000 tokens de codigo en M5 Max de 128 GB; 128,8-149,3 tokens/s en M5 Ultra de 512 GB; primera palabra en 0,8-0,9 s con MTPLX 3.2 en chats largos.
- Almacenamiento: 106,34 GB de descarga. La tabla de n-gramas ocupa 32 GB y permanece en el SSD en Macs de hasta 128 GB de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-MTPLX-Bare-Speed (este pack) | 125B totales / 6B activos | 262.144 | 4 bits, grupos de 64 | qwen-community-1.0 | Hugging Face, 106,34 GB |
| Qwen3.8-Flash-Next-MTPLX-Optimized-Speed | 125B totales / 6B activos | 262.144 | 4 bits, grupos de 32, partes sensibles 8 bits | qwen-community-1.0 | Hugging Face, 115,06 GB, 87 GiB de memoria |
| Qwen3.8-Flash-Next-MTPLX-Optimized-Quality | 125B totales / 6B activos | 262.144 | 8 bits completos | qwen-community-1.0 | Hugging Face, 169,96 GB, 136 GiB de memoria |
| Qwen3.8-Flash-Next (modelo base) | 125B totales / 6B activos | 262.144 | BF16 original | qwen-community-1.0 | Hugging Face |

Las tres variantes MTPLX comparten arquitectura y licencia; la diferencia radica en el nivel de cuantizacion, el peso de descarga y la memoria requerida. No se dispone de datos de calidad comparativos entre packs (la model card indica que la distancia respecto al original no se ha medido).

## Limitaciones y advertencias

- No hay datos publicados de sesgos del modelo en la informacion disponible.
- Riesgo de alucinacion: presente como en cualquier LLM; no se ha medido la degradacion introducida por la cuantizacion de 4 bits (no hay cifra KL publicada).
- Idiomas soportados: no disponibles; no se confirma el rendimiento en castellano.
- Exclusivo para Apple Silicon M3, M4 y M5: no hay pack para M1 ni M2, y no se ejecuta en GPUs NVIDIA.
- Requiere macOS 14 o superior y MTPLX 3.0 (3.2 en Macs de 64 GB).
- En 64 GB, el rendimiento cae aproximadamente al 40% y los expertos se leen desde el SSD; el autor indica que no se ha medido ningun Mac real de 64 GB.
- En 96 GB es un "ajuste justo"; en 128 GB la variante Optimized-Speed tampoco encaja con holgura.
- Licencia qwen-community-1.0: es una licencia comunitaria con condiciones especificas; conviene revisar el archivo LICENSE antes de usar el modelo en produccion comercial.
- La decodificacion especulativa borra hasta tres tokens por adelantado; un borrador incorrecto consume computo de verificacion (la model card describe este coste, aunque el texto se corta en el extracto disponible).
- La cuantizacion no usa rotacion de Hadamard ni GPTQ, y no se ha evaluado la perdida de calidad frente al modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/Youssofal/Qwen3.8-Flash-Next-MTPLX-Bare-Speed
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante Optimized-Speed: https://huggingface.co/Youssofal/Qwen3.8-Flash-Next-MTPLX-Optimized-Speed
- Variante Optimized-Quality: https://huggingface.co/Youssofal/Qwen3.8-Flash-Next-MTPLX-Optimized-Quality
- MTPLX: https://mtplx.com
