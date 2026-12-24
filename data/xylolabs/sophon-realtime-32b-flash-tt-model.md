# Xylolabs/Sophon-Realtime-32B-Flash-tt-model

## Resumen

Sophon-Realtime-32B-Flash-tt-model es un paquete de despliegue preparado por Xylolabs para ejecutar el modelo de texto adventists-ai/Sophon-Realtime-32B-Flash-BF16 sobre hardware Tenstorrent Blackhole, concretamente en una tarjeta P150 o configuraciones P300/P300x2. No es un modelo entrenado desde cero: es una conversión y empaquetado del modelo base a formato propietario bfp4d-packed (4 bits en bloque) junto con scripts de instalación, servidor HTTP compatible con OpenAI y utilidades de gestión (tt-model-manager, tensix-runner, tensix-kernels) sobre ttnn 0.83.0.

El objetivo es habilitar la inferencia de un modelo de 32.000 millones de parámetros en aceleradores Tenstorrent, fuera del ecosistema habitual de GPU NVIDIA/AMD, con un entorno reproducible y un servidor compatible con la API de OpenAI. La versión cuantizada ocupa 28,16 GB y permite servir el modelo con un único usuario concurrente (max_num_seqs = 1) y una ventana máxima de 4224 tokens.

Su relevancia radica en que demuestra que un modelo de 32B puede ejecutarse en inferencia real sobre Blackhole P150 y en QuietBox 2 con latencias medidas (TTFT de 538,6 ms y throughput de 17,31 tokens/s en una P150), lo que abre la puerta a despliegues on-premise alternativos al ecosistema CUDA. La licencia del bundle y de los pesos es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Sophon-Realtime-32B-Flash-BF16; no se detalla en la ficha) |
| Parametros totales | 32B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (max_model_len del servidor) |
| Tipos de cuantizacion | bfp4d-packed (bloque de 4 bits, formato Tenstorrent Tensix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | bfp4d-packed (28,16 GB); el modelo base en BF16 esta en safetensors |

## Arquitectura y entrenamiento

El modelo base es adventists-ai/Sophon-Realtime-32B-Flash-BF16, del que solo se conoce el tamaño (32B) y que actúa como base para el paquete tt-model. No se dispone en la información proporcionada de detalles sobre el número de capas, dimensión oculta, mecanismo de atención, datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO.

La innovación de este paquete reside en el proceso de cuantización y despliegue: los pesos se convierten a bfp4d-packed (cuantización de 4 bits en bloques, implementada por Xylolabs en tensix-bfp-gptq) y se ejecutan sobre Tenstorrent Blackhole mediante ttnn 0.83.0, tensix-runner y tensix-kernels. El bundle incluye compilación JIT de kernels TT-NN almacenados en `.tt-cache`, lo que provoca una compilación inicial por longitud de prompt en el primer arranque.

## Capacidades

- Generación de texto en streaming a través de un servidor HTTP compatible con la API de OpenAI.
- Soporte de tool calling comprobable mediante `tt-model check --tools`.
- Servicio de inferencia con prompts largos hasta 4224 tokens.
- Funcionamiento sobre aceleradores Tenstorrent Blackhole (P150, P300, P300x2) con perfiles de despliegue definidos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento (thinking), visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- **Inferencia de texto on-premise fuera de NVIDIA**: desplegar un modelo de 32B en una QuietBox 2 o en una P150 mediante `tt-model serve`, ofreciendo un endpoint compatible con OpenAI sin depender de GPU CUDA.
- **Automatización interna con tool calling**: usar `tt-model check --tools` y las utilidades del servidor para integrar el modelo en flujos internos que requieran invocar funciones (consulta de bases de datos, APIs internas) gracias al soporte de function calling verificado por el propio bundle.
- **Prototipado de agentes de un solo turno**: con max_num_seqs = 1 y 4224 tokens de ventana, encaja en tareas de chat técnico o análisis de documentos de tamaño medio enviados en un único prompt.
- **Evaluación comparativa de hardware Tenstorrent**: los perfiles P150, P300 y P300x2 con TTFT y throughput medidos permiten dimensionar despliegues y comparar economía de tokens frente a GPU.
- **Entornos aislados con red restringida**: el bundle con gestor tt-model y caché local `.tt-cache` permite servir el modelo sin acceso continuo a la red, algo útil en laboratorios o instalaciones industriales con datos sensibles.
- **Integración en pipelines CI/CD de inferencia**: el servidor HTTP compatible con OpenAI permite sustituir el endpoint de un proveedor externo en pruebas de integración sin cambiar el código cliente.

## Benchmarks y rendimiento

Rendimiento medido en QuietBox 2 (4x Blackhole p300c, TDP 180 W, ttnn 0.83.0), con ISL 512 y OSL 128, un usuario concurrente:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 538,6 | 950,7 | 17,31 | 88,9 | 5,086 | 1 chip bfp4d-packed (d4096: 16,28 tok/s tg) |
| p300 | 512 | 128 | 1 | 312,9 | 1636,4 | 28,94 | 165,9 | 5,542 | 2 chips bfp4d-packed (d4096: 26,67 tok/s tg) |
| p300x2 | 512 | 128 | 1 | 232,3 | 2203,6 | 37,65 | 280,6 | 7,144 | 4 chips bfp4d-packed (d4096: 34,77 tok/s tg) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; la model card remite a Xylolabs/Sophon-Realtime-32B-Flash-Tenstorrent-Tensix para datos de divergencia KL y precisión de "answer-check".

## Requisitos de hardware

- **Acelerador Tenstorrent Blackhole**: hardware específico; no es compatible con GPU NVIDIA/AMD en este formato bfp4d-packed.
- **Configuraciones mínimas**: 1 chip Blackhole P150 (perfil p150, 88,9 W), 2 chips P300 (165,9 W) o 4 chips P300x2 en QuietBox 2 (280,6 W).
- **Sistema operativo**: Linux x86_64 con TT-KMD >= 2.11.
- **Software**: ttnn 0.83.0, tt-model-manager, tensix-runner y tensix-kernels (commits fijados en install.sh); SFPI 7.96.0 se provee en el venv del bundle si hace falta.
- **Comandos de despliegue**: `tt-model pull ... --with-weights`, `tt-model serve ... --port 20000`, `tt-model check` y `tt-model stop`.
- **Latencia y throughput**: TTFT de 538,6 ms a 232,3 ms según número de chips; generación de 17,31 a 37,65 tokens/s.
- **Consumo**: 88,9 W en P150 hasta 280,6 W en configuración de 4 chips.
- **Primer arranque**: compila kernels TT-NN por longitud de prompt en `.tt-cache`, con el coste inicial correspondiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sophon-Realtime-32B-Flash-tt-model | 32B | 4224 tokens | Tenstorrent Blackhole | Apache-2.0 | HF (Xylolabs) |
| adventists-ai/Sophon-Realtime-32B-Flash-BF16 | 32B | no disponible | GPU (BF16) | Apache-2.0 | HF |
| Xylolabs/Sophon-Realtime-32B-Flash-Tenstorrent-Tensix | 32B | no disponible | Tenstorrent | Apache-2.0 | HF |

No se proporcionan en la información disponible otros modelos comparables de la misma categoría ni sus métricas, por lo que la comparación se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- Servidor OpenAI HTTP de una sola petición concurrente (`max_num_seqs = 1`): no apto para cargas multiusuario sin un planificador propio.
- Ventana máxima de 4224 tokens, menor que la de muchos modelos de 32B en BF16; limita documentos largos.
- La primera ejecución compila kernels TT-NN por cada longitud de prompt en `.tt-cache`, generando latencias elevadas y consumo de disco.
- Requiere hardware Tenstorrent Blackhole y TT-KMD >= 2.11; no se puede ejecutar en GPU convencional.
- Riesgo de alucinación y sesgos: no se documentan en la model card; debe asumirse el comportamiento del modelo base, sin evaluación publicada en esta ficha.
- Idiomas soportados no documentados.
- Licencia Apache-2.0 en el bundle y los pesos, pero el proyecto es comunitario e independiente de Tenstorrent; no cuenta con respaldo oficial de la compañía.
- El estado del repositorio (0 descargas, 0 likes, fecha de creación 20-12-2026) indica que es un paquete recién publicado, sin validación amplia de la comunidad.

## Enlaces

- Ficha del modelo: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-tt-model
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
