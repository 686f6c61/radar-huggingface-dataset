# Xylolabs/Nanbeige4.3-3B-tt-model

## Resumen

Nanbeige4.3-3B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de lenguaje Nanbeige4.3-3B (desarrollado por Nanbeige) sobre aceleradores Tenstorrent Blackhole, en concreto sobre un chip P150. No es un modelo nuevo: es un bundle que combina scripts, un servidor HTTP compatible con la API de OpenAI y pesos ya empaquetados en formato bfp8 (5,41 GB) procedentes de Xylolabs/Nanbeige4.3-3B-Tenstorrent-Tensix, ejecutados mediante las herramientas tensix-runner y tensix-kernels sobre ttnn 0.83.0.

El interés del proyecto es que traslada un transformer de 3.000 millones de parámetros a hardware especializado no-GPU de Tenstorrent, con un flujo de trabajo gestionado por tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`) y una licencia Apache-2.0 tanto para el bundle como para los pesos. Es relevante para desarrolladores que evalúan alternativas de inferencia fuera de CUDA, ya que ofrece un servidor con soporte de tool calling, modo thinking opcional y métricas de rendimiento públicas por perfil de chip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Nanbeige4.3-3B; no se detalla arquitectura interna en la informacion disponible) |
| Parametros totales | 3B (segun nombre del modelo base Nanbeige4.3-3B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4.224 tokens por defecto |
| Tipos de cuantizacion | bfp8 (bfp8-packed) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | bfp8-packed (5,41 GB, revision 46dca4d0989b) |
| Modelo base | Nanbeige/Nanbeige4.3-3B |
| Hardware destino | 1 Tenstorrent Blackhole P150 (32 GB GDDR6), TT-KMD >= 2.11 |
| Runtime | ttnn 0.83.0, tensix-runner, tensix-kernels, servidor HTTP compatible OpenAI |
| Sistema operativo | Linux x86_64 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El proyecto no entrena el modelo: parte de Nanbeige/Nanbeige4.3-3B como modelo base y lo adapta a hardware Tenstorrent. El artefacto publicado es un bundle de despliegue que incluye install.sh, scripts del servidor y referencias a los pesos bfp8 empaquetados; todo ello se ejecuta sobre ttnn 0.83.0 con los commits fijados de tensix-runner y tensix-kernels. El modelo hereda la arquitectura del base (transformer decoder-only de 3B) y el proceso de entrenamiento original de Nanbeige, cuyos detalles (tokens de entrenamiento, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

En cuanto a innovaciones técnicas del bundle, destacan el uso de bfp8 (block floating point de 8 bits) empaquetado para reducir el tamaño de pesos a 5,41 GB, la compilación de kernels TT-NN por longitud de prompt en el directorio `.tt-cache` en el primer arranque, un modo thinking desactivable por petición mediante `chat_template_kwargs.enable_thinking` y soporte de tool calling con formato de resultados de herramienta propio del modelo. La decodificación es plain decode sin MTP (multi-token prediction).

## Capacidades

- Generación de texto y razonamiento (modelo base Nanbeige4.3-3B, según la información disponible del modelo base).
- Modo thinking opcional: desactivado por defecto; se activa con `"chat_template_kwargs": {"enable_thinking": true}`.
- Tool calling / function calling: soportado; `tt-model check --tools` verifica el funcionamiento. En la última versión (2026-12-27) los resultados de herramientas se devuelven en el formato propio del modelo y se conservan las etiquetas de herramienta en las respuestas.
- Servidor HTTP compatible con API OpenAI en el puerto indicado (`tt-model serve ... --port 20000`).
- Inferencia multi-chip escalable: perfiles p150 (1 chip), p300 (2 chips) y p300x2 (4 chips).
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un chatbot OpenAI-compatible sobre hardware no-CUDA: el bundle expone un servidor HTTP compatible con la API de OpenAI que permite conectar clientes existentes (`tt-model serve --port 20000`) sin modificar el código de aplicación, útil en entornos donde se quiere evitar GPU NVIDIA.
- Evaluación de aceleradores Tenstorrent en laboratorio: con perfiles p150, p300 y p300x2 y métricas publicadas (TTFT, pp, tg, J/tok), el bundle sirve para comparar consumo energético y rendimiento por chip frente a GPUs.
- Prototipado de asistentes con tool calling: el modelo soporta function calling y se valida con `tt-model check --tools`; sirve para agentes simples que consulten herramientas externas.
- Aplicaciones con razonamiento explícito acotado: el modo thinking se activa por petición, lo que permite alternar entre respuestas rápidas y respuestas con cadena de razonamiento según la consulta.
- Integración en flujos de CI o entornos edge con Linux x86_64 y un Blackhole P150: un solo chip de 32 GB GDDR6 es suficiente para cargar los 5,41 GB de pesos bfp8 y atender un usuario único.
- Demostración técnica de cuantización bfp8: el bundle empaqueta pesos bfp8-packed y resultados medidos (por ejemplo, 54,18 tok/s de tg en p150 con ISL 512 y OSL 128), adecuado para estudiar el impacto de bfp8 en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de rendimiento de inferencia:

| Profile | ISL | OSL | Users | TTFT | pp | tg | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 182,0 | 2.812,6 | 54,18 | 76,9 | 1,380 | 1 chip bfp8-packed (d4096: 47,47) |
| p300 | 512 | 128 | 1 | 108,6 | 4.716,5 | 85,16 | 140,4 | 1,588 | 2 chips bfp8-packed (d4096: 73,12) |
| p300x2 | 512 | 128 | 1 | 114,4 | 4.476,8 | 87,76 | 233,0 | 2,344 | 4 chips bfp8-packed (d4096: 77,07) |

Medido en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, plain decode sin MTP, ttnn 0.83.0, telemetría hwmon a 4 Hz). TTFT en milisegundos, pp y tg en tokens/s, W en vatios, J/tok en julios por token.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole, mínimo 1 chip P150 con 32 GB GDDR6; configuración de referencia en TT-QuietBox 2 (p300c, 180 W TDP).
- Requiere Linux x86_64, TT-KMD >= 2.11 y tt-model-manager (`tt-model`).
- SFPI 7.96.0 se aprovisiona automáticamente en el venv del bundle si es necesario.
- Pesos: 5,41 GB en bfp8-packed; no cabe en GPU consumer porque no se ejecuta sobre CUDA, sino sobre el stack tt-metal/ttnn.
- Despliegue mediante `tt-model pull`, `tt-model serve`, `tt-model stop`; servidor HTTP compatible OpenAI.
- Primera ejecución: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia inicial.
- Rendimiento por usuario (batch 1): con p150, TTFT 182 ms, 2.812,6 tok/s en prefill y 54,18 tok/s en generación; con p300x2, 87,76 tok/s en generación a costa de 233 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware destino | Rendimiento de generacion | Disponibilidad |
|---|---|---|---|---|---|---|
| Nanbeige4.3-3B-tt-model | 3B | 4.224 tokens | Apache-2.0 | Tenstorrent Blackhole P150 | 54,18 tok/s (p150), 85,16 tok/s (p300), 87,76 tok/s (p300x2) | HF, 0 descargas, 0 likes (hasta 2026-12-27) |
| Nanbeige/Nanbeige4.3-3B | 3B | no disponible | no disponible | GPU generica | no disponible | HF (modelo base) |
| Xylolabs/Nanbeige4.3-3B-Tenstorrent-Tensix | 3B | no disponible | apache-2.0 | Tenstorrent Blackhole | no disponible | HF (pesos bfp8-packed, 5,41 GB) |
| Alternativas de 3B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos de terceros de la misma categoría.

## Limitaciones y advertencias

- Servicio de un solo usuario (`max_num_seqs: 1`); no apto para cargas concurrentes.
- Ventana de contexto por defecto de 4.224 tokens, limitada para conversaciones largas o documentos extensos.
- Confianza: la model card no detalla rendimiento de calidad del modelo base, por lo que el riesgo de alucinación no está cuantificado; se recomienda evaluar con datos propios.
- Idiomas soportados no disponibles en la information proporcionada.
- Requiere hardware específico (Blackhole P150, 32 GB GDDR6), Linux x86_64 y TT-KMD >= 2.11; no se ejecuta en GPU CUDA convencionales sin otro stack.
- La primera ejecución compila kernels TT-NN por longitud de prompt, generando latencia inicial y almacenamiento en `.tt-cache`.
- El bundle es 100 % Apache-2.0, pero los pesos heredan la licencia upstream de Nanbeige4.3-3B (`apache-2.0`); verificarlo antes de uso comercial.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Aviso de model card: las semanas de modelo publicadas el 2026-12-20 con 0 descargas y 0 likes; validar estabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-tt-model
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Pesos bfp8: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
