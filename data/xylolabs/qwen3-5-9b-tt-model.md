# Xylolabs/Qwen3.5-9B-tt-model

## Resumen

Xylolabs/Qwen3.5-9B-tt-model es un paquete de despliegue ("bundle") que permite ejecutar el modelo Qwen/Qwen3.5-9B sobre aceleradores Tenstorrent Blackhole P150 mediante el stack tensix-runner y tensix-kernels sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI. No es un modelo nuevo: los pesos provienen de Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix en formato bfp8-packed (12,83 GB) y mantienen la licencia upstream Apache-2.0.

El interés del paquete es de infraestructura más que de modelado: ofrece una vía reproducible para servir un transformer de 9.000 millones de parámetros en hardware no-GPU (un chip Blackhole con 32 GB de GDDR6), con mediciones de TTFT, throughput de prefill (pp) y generación (tg), y consumo energético (W y J/tok). Está pensado para entornos Linux x86_64 con TT-KMD >= 2.11 y el gestor tt-model.

La ficha se centra en lo que la información disponible documenta explícitamente; los datos de arquitectura, entrenamiento y benchmarks del modelo base Qwen3.5-9B no aparecen en la model card y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-9B); detalles de capas y atención no disponibles |
| Parametros totales | 9B (según el nombre del modelo base; recuento exacto no disponible) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens por defecto en este bundle |
| Tipos de cuantizacion | bfp8-packed (formato de bloque de punto flotante de Tenstorrent) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y servidor: Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos bajo licencia upstream Apache-2.0) |
| Formato de pesos | bfp8-packed (directorio `bfp8-packed/`, 12,83 GB, commit `b9e46e40916e`) |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura interna del modelo base Qwen3.5-9B (número de capas, tipo de atención, dimensión oculta, datos de entrenamiento, uso de RLHF/DPO o innovaciones como decodificación especulativa). Lo que sí se especifica es la pila de ejecución: tensix-runner y tensix-kernels sobre ttnn 0.83.0, con pesos almacenados en bfp8-packed y un servidor HTTP compatible con OpenAI. La ejecución se describe como "plain decode without MTP" (decodificación simple sin multi-token prediction) en las mediciones de rendimiento.

El bundle requiere Linux x86_64, un chip Tenstorrent Blackhole (32 GB de GDDR6), TT-KMD >= 2.11 y tt-model-manager; install.sh aprovisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario. En el primer arranque se compilan kernels TT-NN por longitud de prompt en `.tt-cache`. No hay información sobre el dataset de entrenamiento, el proceso de alineación ni detalles del tokenizador.

## Capacidades

- Generación de texto en modo texto únicamente en este bundle (las entradas de imagen y audio no se enrutan por el endpoint HTTP).
- Servidor HTTP compatible con OpenAI, lo que permite integrarlo con clientes y frameworks que hablan ese protocolo.
- Soporte de tool calling verificado mediante el comando `tt-model check --tools`.
- Servicio mono-usuario (`max_num_seqs: 1`) con contexto por defecto de 4.224 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento ("thinking") u otras capacidades especiales: no disponibles.

## Casos de uso

- Prototipado de inferencia en hardware Tenstorrent: usar el bundle para validar pipelines de generación de texto sobre Blackhole P150 sin depender de GPUs NVIDIA, aprovechando el servidor compatible con OpenAI para conectar clientes existentes.
- Evaluación energética de despliegues: las métricas de vatios y julios por token (74,7 W y 1,625 J/tok en P150; 249,5 W y 2,289 J/tok en p300x2) permiten comparar eficiencia frente a alternativas GPU en cargas de un solo usuario.
- Asistentes internos de un solo usuario: con `max_num_seqs: 1` y 4.224 tokens de contexto, el modelo encaja en herramientas de escritorio o estaciones de trabajo donde un único operador interactúa con el asistente.
- Automatización con herramientas: el soporte de tool calling permite construir flujos donde el modelo invoca funciones locales (consulta de ficheros, cálculo, APIs internas) a través del endpoint HTTP.
- Banco de pruebas para cuantización bfp8: comparar la calidad de salida del formato bfp8-packed frente a otras cuantizaciones del mismo modelo base en tareas de generación de texto.
- Integración en entornos air-gapped: al ejecutarse sobre hardware local con pesos descargados mediante `tt-model pull`, es adecuado para despliegues sin acceso a servicios en la nube.
- Investigación en compilación de kernels: el cacheo de kernels TT-NN por longitud de prompt en `.tt-cache` sirve para estudiar el coste de compilación y el rendimiento de prefill en distintas longitudes de entrada.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (Blackhole p300c, TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple sin MTP, ttnn 0.83.0, telemetría hwmon a 4 Hz; ISL 512, OSL 128, 1 usuario):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 188,8 | 2.711,9 | 41,37 | 74,7 | 1,625 | 1 chip bfp8-packed (d4096: 41,63) |
| p300 | 512 | 128 | 1 | 136,4 | 3.752,7 | 67,48 | 137,2 | 1,910 | 2 chips bfp8-packed (d4096: 66,46) |
| p300x2 | 512 | 128 | 1 | 100,0 | 5.119,8 | 102,09 | 249,5 | 2,289 | 4 chips bfp8-packed (d4096: 100,25) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: pesos en bfp8-packed de 12,83 GB; el chip Blackhole P150 dispone de 32 GB de GDDR6.
- GPU/acelerador recomendado: un chip Tenstorrent Blackhole P150 (1 chip) para el perfil p150; configuraciones de 2 chips (p300) y 4 chips (p300x2) escalan el rendimiento hasta 102,09 tok/s de generación.
- No cabe en GPU de consumo convencional: el bundle está diseñado exclusivamente para hardware Tenstorrent Blackhole.
- Requisitos de sistema: Linux x86_64, TT-KMD >= 2.11, tt-model-manager, ttnn 0.83.0, SFPI 7.96.0 (aprovisionado por install.sh).
- Despliegue: `tt-model pull Xylolabs/Qwen3.5-9B-tt-model --with-weights`, `tt-model serve ... --port 20000`, verificación con `tt-model check` y `tt-model check --tools`, parada con `tt-model stop`.
- Latencia y throughput: TTFT de 188,8 ms (p150), 136,4 ms (p300) y 100,0 ms (p300x2); prefill de 2.711,9 a 5.119,8 tok/s; generación de 41,37 a 102,09 tok/s (batch 1).
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia inicial.

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para comparar con alternativas concretas en parámetros, contexto, rendimiento y licencia. La model card solo referencia el modelo base Qwen/Qwen3.5-9B y los pesos Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix, sin tablas comparativas frente a otros modelos.

## Limitaciones y advertencias

- Solo texto: las entradas de imagen y audio no se enrutan por el endpoint HTTP de este bundle.
- Servicio mono-usuario (`max_num_seqs: 1`) y contexto por defecto de 4.224 tokens, insuficiente para cargas con ventanas largas.
- El primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que puede introducir esperas y consumo de disco.
- Dependencia estricta de hardware y software: Linux x86_64, un chip Tenstorrent Blackhole (32 GB GDDR6), TT-KMD >= 2.11 y ttnn 0.83.0.
- Licencia Apache-2.0 en scripts y servidor, y Apache-2.0 en los pesos upstream; no se documentan restricciones adicionales de uso comercial, pero conviene revisar la licencia del modelo base Qwen3.5-9B.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Sesgos, riesgo de alucinación y limitaciones idiomáticas del modelo base: no disponibles en la información proporcionada.
- Las mediciones de rendimiento corresponden a un entorno concreto (TT-QuietBox 2, batch 1, sin MTP); no deben extrapolarse sin validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Pesos: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
