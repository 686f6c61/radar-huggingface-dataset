# Xylolabs/Qwen3.6-35B-A3B-tt-model

## Resumen

Qwen3.6-35B-A3B-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo base Qwen/Qwen3.6-35B-A3B, un transformer de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, sobre hardware Tenstorrent Blackhole P150. No se trata de un modelo entrenado desde cero, sino de una integración de inferencia que incluye pesos cuantizados en formato bfp4-packed, kernels Tensix y un servidor HTTP compatible con la API de OpenAI.

El paquete resuelve un problema muy concreto: llevar un modelo MoE de 35B a una única tarjeta Blackhole de 32 GB de GDDR6 sin depender de GPUs de NVIDIA. La cuantización bfp4 reduce el peso total a 23,59 GB, lo que permite cargar el modelo completo en memoria de la tarjeta. El bundle se apoya en tensix-runner, tensix-kernels y tt-model-manager, y expone un endpoint de generación de texto con soporte de tool calling.

Es relevante ahora porque amplía el ecosistema de inferencia más allá de CUDA: ofrece una vía reproducible para servir modelos MoE grandes en aceleradores Tenstorrent, con métricas de rendimiento publicadas (TTFT, tokens por segundo y consumo energético) y un flujo de instalación gestionado mediante `tt-model`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; modelo base Qwen/Qwen3.6-35B-A3B |
| Parametros totales | 35B (según el nombre del modelo base) |
| Parametros activos | A3B, aproximadamente 3B activos por token (según el nombre del modelo base) |
| Longitud de contexto | 4.224 tokens por defecto en este bundle (configuración de servicio) |
| Tipos de cuantizacion | bfp4-packed (formato de pesos propio de Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | bfp4-packed (23,59 GB); pesos alojados en Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.6-35B-A3B, un transformer con arquitectura Mixture of Experts de 35B parámetros totales y aproximadamente 3B activos por token. El bundle de Xylolabs no modifica la arquitectura ni el entrenamiento del modelo base: se limita a cuantizar los pesos a bfp4-packed y a compilar kernels Tensix específicos para el chip Blackhole mediante tensix-runner y tensix-kernels sobre `ttnn==0.83.0`.

No hay información disponible en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones de entrenamiento del modelo base. La innovación técnica destacable de este paquete es de despliegue: la cuantización bfp4-packed permite que un MoE de 35B quepa en los 32 GB de GDDR6 de una Blackhole P150, y el runtime compila kernels TT-NN por longitud de prompt y empaqueta cachés locales de MoE en el primer arranque.

## Capacidades

- Generación de texto en un endpoint HTTP compatible con la API de OpenAI.
- Soporte de tool calling, verificable con `tt-model check --tools`.
- Razonamiento multi-paso y uso como agente, siempre que el cliente orqueste las llamadas.
- Capacidades multilingües del modelo base: no detalladas en la documentación disponible.
- Modo texto únicamente en este bundle: las entradas de imagen y audio no se enrutan a través del endpoint HTTP.
- Servicio de un solo usuario (`max_num_seqs: 1`) con contexto por defecto de 4.224 tokens.
- Decodificación estándar sin MTP (multi-token prediction) en las mediciones publicadas.

## Casos de uso

- Asistente conversacional local en un puesto de trabajo con Blackhole: el bundle expone un servidor OpenAI-compatible en el puerto 20000, de modo que cualquier cliente que hable con la API de OpenAI puede conectarse sin cambios de código. Es adecuado para entornos con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Automatización de tareas con tool calling: el soporte de function calling permite integrar el modelo en flujos que consultan APIs internas, bases de datos o sistemas de ticketing. La verificación `tt-model check --tools` facilita validar el soporte antes de desplegar.
- Generación y revisión de código en un pipeline de desarrollo: el modelo base Qwen3.6-35B-A3B está orientado a tareas de código y razonamiento; con 4.224 tokens de contexto se pueden revisar funciones, generar tests o explicar fragmentos de código en un servidor local.
- Prototipado de agentes de un solo usuario: con `max_num_seqs: 1` el bundle está pensado para un único flujo de conversación, lo que encaja en entornos de desarrollo, demos y pruebas de concepto de agentes con razonamiento multi-paso.
- Evaluación de hardware Tenstorrent en I+D: investigadores que comparan el rendimiento de Blackhole frente a GPUs pueden usar las métricas publicadas (TTFT de 261,5 ms y 80,31 tokens/s en P150 con ISL 512 y OSL 128) como referencia reproducible.
- Despliegue en entornos con restricciones energéticas: las mediciones indican 54,8 W en P150 y 0,606 J/token, lo que hace viable el servicio en equipos con presupuesto térmico y eléctrico ajustado, como un TT-QuietBox 2.
- Servicio de resumen y extracción de información sobre documentos cortos: con 4.224 tokens de contexto se pueden procesar correos, informes breves o fichas técnicas y devolver resúmenes estructurados mediante el endpoint HTTP.

## Benchmarks y rendimiento

El autor publica métricas de rendimiento del bundle (no benchmarks de calidad del modelo como MMLU o HumanEval, que no están disponibles en la información proporcionada):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 261,5 | 1.958,0 | 80,31 | 54,8 | 0,606 | 1 chip, bfp4-packed (d4096: 81,43) |
| p300 | 512 | 128 | 1 | 203,1 | 2.521,3 | 97,85 | 103,1 | 0,952 | 2 chips, bfp4-packed (d4096: 95,80) |
| p300x2 | 512 | 128 | 1 | 176,2 | 2.906,2 | 104,99 | 183,9 | 1,573 | 4 chips, bfp4-packed (d4096: 101,87) |

Mediciones realizadas en Blackhole p300c (TT-QuietBox 2, TDP de 180 W, batch 1, decodificación simple sin MTP, ttnn 0.83.0, telemetría hwmon a 4 Hz).

## Requisitos de hardware

- VRAM: los pesos bfp4-packed ocupan 23,59 GB, por lo que se necesita una tarjeta con al menos 32 GB de memoria (Blackhole P150).
- GPU recomendadas: Tenstorrent Blackhole P150 (1 chip, 32 GB GDDR6); configuraciones multi-chip p300 (2 chips) y p300x2 (4 chips) para mayor throughput.
- No cabe en GPUs de consumo convencionales: el bundle está compilado para el stack TT-NN y Tensix, no para CUDA.
- Requisitos de sistema: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0` y tt-model-manager; `install.sh` instala SFPI 7.96.0 en el venv del bundle si es necesario.
- Despliegue: `tt-model pull Xylolabs/Qwen3.6-35B-A3B-tt-model --with-weights` y `tt-model serve ... --port 20000`; el endpoint es compatible con la API de OpenAI.
- Latencia y throughput: TTFT de 261,5 ms y 80,31 tokens/s de generación en P150 con ISL 512 y OSL 128; 104,99 tokens/s en la configuración de 4 chips.
- Primer arranque: empaqueta cachés locales de MoE y compila kernels TT-NN por longitud de prompt, lo que añade tiempo de inicialización.

## Comparativa con modelos similares

| Criterio | Qwen3.6-35B-A3B-tt-model (P150) | Qwen/Qwen3.6-35B-A3B (base) | Alternativas CUDA de 35B MoE |
|---|---|---|---|
| Parámetros totales | 35B | 35B | no disponible |
| Parámetros activos | ~3B | ~3B | no disponible |
| Contexto en servicio | 4.224 tokens | no disponible | no disponible |
| Cuantización | bfp4-packed | pesos originales | GGUF/AWQ habituales |
| Hardware | Tenstorrent Blackhole P150 | GPU con VRAM suficiente | GPU NVIDIA/AMD |
| Rendimiento publicado | TTFT 261,5 ms, 80,31 tok/s, 0,606 J/tok | no disponible | no disponible |
| Licencia | apache-2.0 | apache-2.0 | no disponible |
| Disponibilidad | Hugging Face + tt-model-manager | Hugging Face | no disponible |

No se dispone de datos de benchmarks de calidad ni de comparativas con modelos concretos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modo texto únicamente: las entradas de imagen y audio no se enrutan a través del endpoint HTTP de este bundle.
- Servicio de un solo usuario (`max_num_seqs: 1`) y contexto por defecto de 4.224 tokens, inferior al contexto que el modelo base pueda soportar.
- El primer arranque empaqueta cachés locales de MoE y compila kernels TT-NN por longitud de prompt, lo que incrementa el tiempo de puesta en marcha.
- Dependencia estricta de hardware y software: Linux x86_64, un chip Tenstorrent Blackhole (32 GB GDDR6), TT-KMD >= 2.11 y `ttnn==0.83.0`.
- Riesgo de alucinación inherente al modelo base: no se han publicado evaluaciones de calidad en esta ficha.
- Sesgos conocidos del modelo base: no disponibles en la documentación proporcionada.
- Restricciones de licencia: scripts y servidor bajo Apache-2.0 (Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.); los pesos mantienen la licencia upstream apache-2.0, que permite uso comercial con atribución.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Pesos cuantizados: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
