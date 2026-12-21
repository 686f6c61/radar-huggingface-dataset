# Xylolabs/granite-4.2-8b-tt-model

## Resumen

`Xylolabs/granite-4.2-8b-tt-model` es un paquete de despliegue (bundle) que permite ejecutar el modelo de lenguaje `ibm-granite/granite-4.2-8b` de IBM sobre aceleradores Tenstorrent Blackhole, concretamente sobre una o varias chips P150/P300. No es un modelo nuevo: es una adaptación de inferencia con pesos cuantizados en `bfp8-packed` (10,12 GB) y un servidor HTTP compatible con la API de OpenAI, gestionado mediante `tt-model-manager` y el stack `ttnn==0.83.0`.

El interés práctico reside en que ofrece una vía de ejecución de un LLM de 8.000 millones de parámetros sobre hardware no-GPU (ASIC Tensix de Tenstorrent), con métricas medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP): 28,00 tokens/s en una sola chip P150 y 34,31 tokens/s con cuatro chips en configuración p300x2, con un TTFT de 95,6 ms para ISL 512 y OSL 128.

El proyecto es de código abierto bajo Apache-2.0 (tanto scripts como pesos, heredando la licencia del modelo base de IBM) y se presenta como proyecto comunitario independiente, sin afiliación con Tenstorrent Inc. Su relevancia actual está en la experimentación con alternativas de hardware para inferencia de LLM en entornos de bajo consumo energético.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: ibm-granite/granite-4.2-8b) |
| Parametros totales | 8.000 millones (segun el nombre del modelo base, granite-4.2-8b) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | bfp8-packed (formato Tensix, 10,12 GB de pesos) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y pesos; hereda la del modelo base) |
| Formato de pesos | bfp8-packed (carga desde Xylolabs/granite-4.2-8b-Tenstorrent-Tensix, commit 6eb00f978d72) |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip), P300 (2 chips), P300x2 (4 chips) |
| Servidor | HTTP compatible OpenAI, `max_num_seqs = 1` |
| Stack software | ttnn==0.83.0, tensix-runner (rama eabf478), tt-model-manager, SFPI 7.96.0 |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna ni el proceso de entrenamiento del modelo base `ibm-granite/granite-4.2-8b` en la información disponible. Lo que sí se documenta es la capa de adaptación: los pesos originales se han convertido a formato `bfp8-packed` (bloque de punto flotante de 8 bits propio de la arquitectura Tensix de Tenstorrent) y se ejecutan mediante `tensix-runner` sobre la ruta estándar TT-NN (`ttnn==0.83.0`).

El despliegue se gestiona con `tt-model-manager` (`tt-model pull`, `tt-model serve`, `tt-model check`), que levanta un servidor HTTP compatible con la API de OpenAI en el puerto configurado. En el primer arranque, los kernels TT-NN se compilan por longitud de prompt en el directorio `.tt-cache`, lo que introduce una latencia inicial dependiente de la longitud de entrada. El repositorio hermano `Xylolabs/granite-4.2-8b-Tenstorrent-Tensix` contiene datos de divergencia KL y precisión de respuesta (answer-check accuracy) que no se detallan en esta ficha.

## Capacidades

- Generación de texto en inglés y otros idiomas según las capacidades del modelo base `granite-4.2-8b` (no se detallan idiomas soportados).
- Soporte de tool calling / function calling: el bundle incluye el comando de verificación `tt-model check --tools`.
- Servidor HTTP compatible con la API de OpenAI, lo que permite integrarlo con clientes y frameworks que hablan dicho protocolo.
- Ejecución sobre hardware Tenstorrent Blackhole (P150, P300, P300x2) con cuantización bfp8-packed.
- Modo de una sola petición simultánea (`max_num_seqs = 1`): no soporta batching concurrente.
- Capacidades de razonamiento, código, matemáticas o visión: no disponibles en la información proporcionada (dependen del modelo base).

## Casos de uso

- Evaluación de hardware alternativo a GPU: el bundle permite medir throughput (28-34 tokens/s) y latencia (TTFT de 94,6-117,7 ms) de un LLM de 8B sobre Blackhole P150/P300, útil para comparar con GPUs en términos de vatios por token (2,497-5,307 J/tok).
- Inferencia de bajo consumo energético en el borde: con 69,7 W en P150 y 101,4 W en P300 para 28-31 tokens/s, encaja en despliegues donde el presupuesto térmico o eléctrico es la restricción principal.
- Prototipado de asistentes con tool calling: el servidor expone la API de OpenAI y se verifica con `tt-model check --tools`, lo que permite conectar agentes o frameworks existentes sin reescribir el cliente.
- Demostraciones y desarrollo en QuietBox 2: el bundle está pensado para el chasis QuietBox 2 (4x Blackhole p300c), lo que facilita montar un entorno de pruebas reproducible con `tt-model pull` y `tt-model serve`.
- Generación de texto en flujos de una sola petición: tareas como resumen, redacción o respuesta a preguntas con prompts de hasta 4224 tokens, donde la ausencia de batching no es limitante.
- Investigación en cuantización bfp8: el paquete permite reproducir la conversión de pesos a `bfp8-packed` y comparar métricas de calidad (KL divergence, answer-check accuracy) frente al modelo original en BF16.
- Integración en pipelines internos compatibles con OpenAI: cualquier herramienta que apunte a un endpoint `/v1/chat/completions` puede redirigirse al servidor local en el puerto 20000.

## Benchmarks y rendimiento

Datos de rendimiento medidos en QuietBox 2 (4x Blackhole p300c, 180 W TDP, `ttnn==0.83.0`), con ISL 512 y OSL 128, 1 usuario:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 117,7 | 4.348,2 | 28,00 | 69,7 | 2,497 | 1 chip bfp8-packed (d4096: 26,38) |
| p300 | 512 | 128 | 1 | 94,6 | 5.411,9 | 30,92 | 101,4 | 3,309 | 2 chips bfp8-packed (d4096: 28,82) |
| p300x2 | 512 | 128 | 1 | 95,6 | 5.357,1 | 34,31 | 180,9 | 5,307 | 4 chips bfp8-packed (d4096: 31,75) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El repositorio de pesos (`Xylolabs/granite-4.2-8b-Tenstorrent-Tensix`) referencia métricas de divergencia KL y answer-check accuracy que no se detallan aquí.

## Requisitos de hardware

- Hardware obligatorio: acelerador Tenstorrent Blackhole. Perfiles soportados: P150 (1 chip), P300 (2 chips) y P300x2 (4 chips, p. ej. QuietBox 2 con 4x p300c).
- Memoria de pesos: 10,12 GB en formato `bfp8-packed`.
- Sistema operativo y controladores: Linux x86_64, TT-KMD >= 2.11.
- Software: `tt-model-manager`, `ttnn==0.83.0`, `tensix-runner` (rama eabf478), SFPI 7.96.0 (instalado por `install.sh` en el venv del bundle si es necesario).
- Consumo medido: 69,7 W (P150), 101,4 W (P300), 180,9 W (P300x2) durante la inferencia.
- No es compatible con GPU NVIDIA/AMD ni con CPU: el despliegue depende de la ruta TT-NN sobre Tensix.
- Opciones de despliegue: servidor HTTP compatible OpenAI incluido en el bundle (`tt-model serve ... --port 20000`), gestionado con `tt-model pull/serve/check/stop`.
- Latencia y throughput: TTFT de 94,6-117,7 ms y 28,00-34,31 tokens/s de generación según perfil (ver tabla de benchmarks).
- Primer arranque: compilación de kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia inicial.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el paquete se compara con el propio modelo base `ibm-granite/granite-4.2-8b` (misma arquitectura y pesos, ejecutado en GPU/CPU con cuantizaciones estándar como BF16 o GGUF), pero no se han incluido métricas de ese despliegue en la documentación disponible.

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-8b-tt-model | 8B | 4224 (servidor) | Blackhole P150/P300/P300x2 | Apache-2.0 | Hugging Face (bundle) |
| ibm-granite/granite-4.2-8b | 8B | No disponible | GPU/CPU | Apache-2.0 | Hugging Face |
| Alternativas de 8B en GPU | No disponible | No disponible | GPU | No disponible | No disponible |

## Limitaciones y advertencias

- Servidor de una sola petición simultánea (`max_num_seqs = 1`): no soporta concurrencia ni batching, lo que limita su uso en producción multi-usuario.
- Ventana de contexto efectiva limitada a 4224 tokens (`max_model_len = 4224`), inferior a la del modelo base en otros despliegues.
- Dependencia estricta de hardware Tenstorrent Blackhole y de versiones concretas de software (`ttnn==0.83.0`, TT-KMD >= 2.11, SFPI 7.96.0); no funciona en GPU ni CPU.
- Latencia de primer arranque por compilación de kernels TT-NN en `.tt-cache` según la longitud del prompt.
- La cuantización bfp8-packed puede introducir degradación de calidad frente al modelo en BF16; el autor remite a métricas de KL divergence y answer-check accuracy en el repositorio de pesos, no incluidas aquí.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; son los inherentes al modelo base `granite-4.2-8b`.
- Idiomas soportados no especificados en la ficha del bundle.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Licencia Apache-2.0 en scripts y pesos, pero los pesos heredan las condiciones de `ibm-granite/granite-4.2-8b`; conviene revisar la licencia del modelo base antes de uso comercial.

## Enlaces

- Hugging Face (bundle): https://huggingface.co/Xylolabs/granite-4.2-8b-tt-model
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Pesos cuantizados: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix
- Repositorio tensix-runner (rama eabf478): https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
