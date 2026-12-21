# Xylolabs/granite-4.2-30b-tt-model

## Resumen

Xylolabs/granite-4.2-30b-tt-model es un paquete de despliegue listo para producción que permite ejecutar el modelo de lenguaje ibm-granite/granite-4.2-30b (30.000 millones de parámetros) sobre aceleradores Tenstorrent Blackhole P150, utilizando el stack TT-NN y el servidor HTTP compatible con OpenAI de tensix-runner. El modelo base es un transformer denso de IBM, cuantizado en bfp4 (block floating point de 4 bits) y empaquetado para ejecutarse en una única chip Blackhole P150 o escalar a configuraciones de 2 y 4 chips (p300 y p300x2).

La relevancia de este paquete radica en que ofrece una alternativa de hardware no-GPU para inferencia de un modelo de 30B con licencia Apache-2.0, con pesos cuantizados de 17,66 GB y un servidor compatible con la API de OpenAI. El bundle incluye scripts de instalación, manifiesto y gestión de caché de kernels TT-NN, lo que reduce la fricción de despliegue en entornos Tenstorrent.

El modelo está orientado a generación de texto y soporta tool calling (verificable con `tt-model check --tools`). No se dispone de información sobre idiomas soportados, arquitectura detallada ni datos de entrenamiento en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base ibm-granite/granite-4.2-30b); detalles no disponibles |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.224 tokens (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp4 (block floating point 4 bits), bfp4-packed |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos y scripts) |
| Formato de pesos | bfp4-packed (17,66 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es ibm-granite/granite-4.2-30b, un transformer denso de 30.000 millones de parámetros desarrollado por IBM. La model card de este paquete no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se describen innovaciones arquitectónicas específicas del modelo base.

La contribución técnica de este paquete es la cuantización en bfp4 y el empaquetado para el stack TT-NN de Tenstorrent. Los pesos se cargan desde Xylolabs/granite-4.2-30b-Tenstorrent-Tensix en formato bfp4-packed (17,66 GB). El despliegue utiliza tensix-runner sobre ttnn==0.83.0, con compilación de kernels TT-NN por longitud de prompt en la caché `.tt-cache` durante el primer arranque. El servidor HTTP es compatible con OpenAI y está limitado a una sola petición concurrente (`max_num_seqs = 1`).

## Capacidades

- Generación de texto en inglés y otros idiomas (idiomas no especificados en la documentación).
- Soporte de tool calling / function calling (verificable mediante `tt-model check --tools`).
- Razonamiento multi-paso y uso en agentes (implícito en el soporte de tool calling del modelo base).
- Servidor HTTP compatible con OpenAI para integración con clientes estándar.
- Ejecución en aceleradores Tenstorrent Blackhole P150 (1, 2 o 4 chips).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un contexto de hasta 4.224 tokens, suficiente para diálogos con historial moderado, y se integra mediante la API compatible con OpenAI.
- Generación de código en producción: el soporte de tool calling permite integrar el modelo en pipelines de CI/CD para tareas de generación y revisión de código, aunque la concurrencia limitada a una petición restringe su uso en entornos de alto tráfico.
- Asistentes de documentación técnica: con 30B parámetros y cuantización bfp4, el modelo puede resumir y responder preguntas sobre documentación extensa dentro de la ventana de 4.224 tokens.
- Prototipado de agentes en hardware Tenstorrent: el paquete permite validar flujos de agentes con tool calling en Blackhole P150 sin depender de GPUs NVIDIA.
- Inferencia en entornos de bajo consumo: la configuración de 1 chip P150 con 65,2 W y 6,410 J/token lo hace adecuado para despliegues con restricciones energéticas.
- Evaluación comparativa de cuantización bfp4: investigadores pueden medir la divergencia KL y la precisión de respuestas frente al modelo base en fp16/bf16 (datos disponibles en el repositorio de pesos).
- Servicio de generación de texto de un solo usuario: adecuado para aplicaciones interactivas donde la latencia de 382,7 ms hasta el primer token (TTFT) y 10,20 tokens/s son aceptables.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 382,7 | 1.338,0 | 10,20 | 65,2 | 6,410 | 1 chip bfp4 (d4096: 9,80) |
| p300 | 512 | 128 | 1 | 268,7 | 1.905,2 | 13,38 | 103,4 | 7,772 | 2 chips bfp4-packed (d4096: 12,73) |
| p300x2 | 512 | 128 | 1 | 266,0 | 1.924,9 | 14,16 | 183,7 | 13,030 | 4 chips bfp4-packed (d4096: 13,44) |

Mediciones realizadas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn==0.83.0). Los datos de divergencia KL y precisión de respuestas están en el repositorio Xylolabs/granite-4.2-30b-Tenstorrent-Tensix. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/espacio de pesos: 17,66 GB en formato bfp4-packed.
- GPU/acelerador recomendado: Tenstorrent Blackhole P150 (1 chip) como mínimo; configuraciones p300 (2 chips) y p300x2 (4 chips) para mayor rendimiento.
- No cabe en GPU consumer convencional porque está diseñado para el stack TT-NN de Tenstorrent; no se documenta soporte para CUDA.
- Sistema operativo: Linux x86_64.
- Requisitos de software: TT-KMD >= 2.11, ttnn==0.83.0, tt-model-manager, SFPI 7.96.0 (instalado automáticamente por install.sh).
- Opciones de despliegue: tt-model (pull, serve, check, stop) con servidor HTTP compatible con OpenAI en el puerto 20000.
- Latencia y throughput: TTFT de 382,7 ms y 10,20 tok/s en p150; 268,7 ms y 13,38 tok/s en p300; 266,0 ms y 14,16 tok/s en p300x2 (ISL 512, OSL 128, 1 usuario).
- Consumo: 65,2 W (p150), 103,4 W (p300), 183,7 W (p300x2); eficiencia de 6,410 a 13,030 J/token.
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-30b-tt-model | 30B | 4.224 | bfp4 | Apache-2.0 | Tenstorrent Blackhole |
| ibm-granite/granite-4.2-30b | 30B | No disponible | No disponible (pesos originales) | Apache-2.0 | GPU (CUDA) |
| Xylolabs/granite-4.2-30b-Tenstorrent-Tensix | 30B | No disponible | bfp4-packed | Apache-2.0 | Tenstorrent Blackhole |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada. La diferencia principal entre el paquete tt-model y el repositorio Tenstorrent-Tensix es que el primero incluye scripts de despliegue, manifiesto y servidor HTTP listo para usar, mientras que el segundo contiene únicamente los pesos cuantizados.

## Limitaciones y advertencias

- Servidor de una sola petición concurrente (`max_num_seqs = 1`), lo que impide atender múltiples usuarios simultáneamente.
- Contexto máximo de 4.224 tokens, inferior al de muchos modelos de 30B actuales.
- Primer arranque lento por compilación de kernels TT-NN en `.tt-cache`.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- Idiomas soportados no especificados; no se puede garantizar cobertura multilingüe más allá del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero los pesos siguen la licencia de ibm-granite/granite-4.2-30b (Apache-2.0).
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.
- Requiere hardware Tenstorrent específico; no es desplegable en GPUs NVIDIA/AMD con el stack documentado.
- Los datos de rendimiento se midieron en QuietBox 2 con condiciones específicas; el rendimiento real puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-tt-model
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Pesos cuantizados: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/a3c29e141217ef172358f0f30cc47465f9adde4d
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
