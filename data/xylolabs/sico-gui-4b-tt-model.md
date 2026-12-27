# Xylolabs/Sico-GUI-4B-tt-model

## Resumen

Sico-GUI-4B-tt-model es un bundle de despliegue (no un modelo nuevo) publicado por Xylolabs que permite ejecutar `microsoft/Sico-GUI-4B` sobre hardware Tenstorrent Blackhole, concretamente sobre la tarjeta P150 de un solo chip y sobre configuraciones multi-chip P300 y P300x2. El paquete incluye scripts de instalación, un manifiesto y los pesos cuantizados en `bfp8` (formato nativo de Tenstorrent Tensix), con un tamaño de 9,10 GB, cargados desde el repositorio `Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix`.

El objetivo es ofrecer una vía reproducible de despliegue en aceleradores Blackhole mediante `tensix-runner`, `tensix-kernels` y `tt-model-manager`, exponiendo un servidor HTTP compatible con OpenAI sobre `ttnn==0.83.0`. Es relevante porque demuestra la portabilidad real de un modelo de 4B de la familia Qwen3 (modelo base empleado por microsoft/Sico-GUI-4B) a un stack de aceleradores alternativo al ecosistema NVIDIA, con métricas de latencia y eficiencia energética publicadas.

Los pesos del modelo siguen la licencia MIT de `microsoft/Sico-GUI-4B`, mientras que los scripts del bundle son Apache-2.0. La model card no aporta detalles de arquitectura, contexto de entrenamiento ni idiomas soportados más allá de lo heredado del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de microsoft/Sico-GUI-4B, familia Qwen3 según tags) |
| Parametros totales | 4B (indicado en el nombre del paquete) |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor HTTP del bundle) |
| Tipos de cuantizacion | bfp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); scripts y manifiesto del bundle: Apache-2.0 |
| Formato de pesos | bfp8 (formato Tenstorrent Tensix), 9,10 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura ni el proceso de entrenamiento del modelo base. Los tags del repositorio apuntan a `qwen3`, por lo que la familia arquitectónica subyacente de `microsoft/Sico-GUI-4B` sería Qwen3, con 4B parámetros, pero no se confirman capas, atención, ni datos de entrenamiento (tokens, composición de dataset, RLHF/DPO) en la información disponible.

Lo específico de este repositorio es la adaptación de inferencia: los pesos se cuantizan a `bfp8` (bloque de formato de punto flotante nativo de Tensix) y se ejecutan con kernels personalizados de `tensix-kernels` sobre `ttnn==0.83.0`. El bundle expone un servidor HTTP compatible con la API de OpenAI, gestionado por `tt-model-manager`, con compilación de kernels TT-NN por longitud de prompt en `.tt-cache` en el primer arranque.

## Capacidades

- Generación de texto a través de un servidor HTTP con API compatible con OpenAI (`/v1/chat/completions`).
- Soporte de tool calling / function calling (`tt-model check --tools`), con resultados de herramientas en el formato propio del modelo y etiquetas de herramientas conservadas en las respuestas (según el changelog del 2026-12-27).
- Modo de razonamiento ("thinking") desactivable por request con `"chat_template_kwargs": {"enable_thinking": true}`.
- Capacidad de agente de escritorio (GUI) heredada del modelo base `microsoft/Sico-GUI-4B`, según su nombre y origen.
- Capacidades multimodales (imagen y audio) no enrutadas por el endpoint HTTP de este bundle: el servicio es solo texto.
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- **Automatización de interfaces gráficas**: el modelo base (Sico-GUI-4B) está orientado a tareas de agente de escritorio; el bundle permite servirlo sobre Blackhole para prototipos de automatización de GUI en entornos de laboratorio con hardware Tenstorrent.
- **Evaluación de la cadena de compilación TT-NN**: el bundle incluye `install.sh`, `tt-model` y compilación de kernels por longitud de prompt, útil para ingenieros que necesiten validar el rendimiento real de un modelo 4B sobre P150/P300/P300x2 antes de moverlo a producción.
- **Inferencia con tool calling en un endpoint compatible con OpenAI**: gracias al soporte de `--tools` y al servidor OpenAI-compatible, puede integrarse como backend en clientes que ya hablan el protocolo OpenAI sin cambiar código de aplicación.
- **Prototipos de agentes de un solo usuario**: con `max_num_seqs = 1`, es adecuado para asistentes interactivos de uso individual donde la concurrencia no es requisito, como demos o pruebas de concepto internas.
- **Benchmark energético en plataformas Blackhole**: la model card publica medidas de W y J/tok (1,169 J/tok en P150 a 60,2 W; 1,782 J/tok en P300x2 a 220 W), lo que permite comparar el consumo de inferencia frente a alternativas GPU.
- **Investigación sobre formatos de cuantización bfp8**: permite analizar el impacto de la cuantización bfp8 en la fidelidad del modelo (la model card enlaza a la ficha de `Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix` para divergencia KL y precisión de respuesta).

## Benchmarks y rendimiento

Métricas de rendimiento de inferencia publicadas en la model card (medidas en QuietBox 2 con 4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`, ISL=512, OSL=128, 1 usuario):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 172,4 | 2.969,2 | 49,71 | 60,2 | 1,169 | 1 chip bfp8 (d4096: 48,81) |
| p300 | 512 | 128 | 1 | 105,1 | 4.869,6 | 76,34 | 119,1 | 1,477 | 2 chips bfp8 (d4096: 72,25) |
| p300x2 | 512 | 128 | 1 | 102,5 | 4.996,9 | 111,17 | 220,0 | 1,782 | 4 chips bfp8 (d4096: 109,62) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- **Hardware imprescindible**: Linux x86_64, tarjeta Tenstorrent Blackhole `P150` (1 chip), además de `TT-KMD >= 2.11` y `tt-model-manager`. Los perfiles P300 (2 chips) y P300x2 (4 chips) están soportados y requieren configuraciones multi-chip.
- **VRAM/modelo en memoria**: los pesos en `bfp8` ocupan 9,10 GB; no aplica VRAM de GPU NVIDIA porque el destino es Tensix.
- **GPU consumer**: no aplicable en este bundle (no está pensado para RTX 4090 ni similares); el destino es hardware Blackhole.
- **Despliegue**: `tt-model pull Xylolabs/Sico-GUI-4B-tt-model --with-weights`, `tt-model serve ... --port 20000`, `tt-model check` y `tt-model check --tools`, con `ttnn==0.83.0`. El servidor HTTP expuesto es compatible con OpenAI.
- **Latencia y throughput**: según la tabla anterior, 49,71 tok/s de generación en 1 chip P150 y 111,17 tok/s en P300x2, con TTFT entre 102,5 y 172,4 ms a ISL=512.
- **Primer arranque**: compila kernels TT-NN por longitud de prompt en `.tt-cache`, por lo que la latencia inicial es mayor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / hardware |
|---|---|---|---|---|
| Xylolabs/Sico-GUI-4B-tt-model | 4B (bfp8, 9,10 GB) | 4224 tokens en este bundle | MIT (pesos) / Apache-2.0 (scripts) | Blackhole P150/P300/P300x2 vía `tt-model` |
| microsoft/Sico-GUI-4B (modelo base) | 4B | no disponible | MIT | Hugging Face; ejecución en GPU/CPU estándar no detallada en la información disponible |
| Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix | 4B en bfp8 | no disponible | MIT (pesos) | Pesos cuantizados; incluye métricas de KL y precisión de respuesta |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría (agentes GUI 4B sobre aceleradores no NVIDIA).

## Limitaciones y advertencias

- Servidor de un solo request (`max_num_seqs = 1`): no soporta concurrencia; inadecuado para producción con múltiples usuarios.
- Contexto limitado a 4224 tokens en este bundle (`max_model_len`), por debajo de otros despliegues habituales del modelo base.
- Solo texto en el endpoint HTTP: no se enrutan entradas de imagen ni audio, pese a que el modelo base pueda soportarlas en otro entorno.
- El primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia inicial.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No hay información sobre sesgos, tasas de alucinación ni idiomas soportados; conviene asumir los riesgos habituales del modelo base MIT de 4B.
- Licencia MIT en los pesos y Apache-2.0 en los scripts del bundle permiten uso comercial, pero deben respetarse las atribuciones (LICENSE, NOTICE, LICENSE-MODEL).
- Dependencia fuerte de versiones fijadas: `ttnn==0.83.0`, `TT-KMD >= 2.11`, SFPI 7.96.0 y commits fijados de `tensix-runner`/`tensix-kernels`, lo que puede complicar la reproducibilidad a futuro.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-tt-model
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Pesos cuantizados (bfp8): https://huggingface.co/Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- `tensix-bfp-gptq` (scripts de cuantización): https://github.com/XylolabsInc/tensix-bfp-gptq
- `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
