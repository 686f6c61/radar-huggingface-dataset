# Xylolabs/Ornith-1.5-35B-A3B-tt-model

## Resumen

Ornith-1.5-35B-A3B-tt-model es un paquete de despliegue creado por Xylolabs que permite ejecutar el modelo MoE `ornith-ai/Ornith-1.5-35B-A3B` sobre hardware Tenstorrent Blackhole, concretamente en una única tarjeta P150. No es un modelo entrenado desde cero por Xylolabs, sino un bundle de configuración, scripts y pesos cuantizados en formato bfp4 empaquetado (21,24 GB) destinado a su uso con el stack `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`.

El modelo base sigue una arquitectura de mezcla de expertos (MoE) con 35B de parámetros totales y aproximadamente 3B activos por token, lo que permite servir un modelo de gran capacidad con un coste computacional por token reducido. El bundle expone un servidor HTTP compatible con OpenAI a través de `tt-model-manager` y está orientado a desarrolladores que experimentan con aceleradores Tenstorrent en lugar de GPU convencionales.

Su relevancia actual es doble: por un lado, amplía la disponibilidad de modelos MoE relevantes en hardware no NVIDIA; por otro, documenta de forma transparente métricas de rendimiento (TTFT, throughput, vatios y joules por token) sobre Blackhole, un dato poco común en este ecosistema. La licencia MIT de los pesos y Apache-2.0 de los scripts facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE, segun el sufijo A3B del nombre) |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | 3B (segun el sufijo A3B) |
| Longitud de contexto | 4.224 tokens (valor por defecto documentado) |
| Tipos de cuantizacion | bfp4 empaquetado (`text-bfp4-packed`) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); Apache-2.0 (scripts y servidor del bundle) |
| Formato de pesos | Pesos bfp4-packed para Tenstorrent (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base `ornith-ai/Ornith-1.5-35B-A3B` emplea una arquitectura de mezcla de expertos con 35B de parámetros totales y unos 3B activos por token. Esta cifra de parámetros activos es la que permite que una única tarjeta P150 (32 GB GDDR6) pueda alojar el modelo una vez cuantizado a bfp4, con un tamaño en disco de 21,24 GB.

No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento, el número de tokens visto, la composición del dataset ni si hubo fases de RLHF o DPO. El bundle de Xylolabs no entrena pesos nuevos: reempaqueta y cuantiza los pesos del modelo base para ejecutarlos en el stack de Tenstorrent, e incluye compilación de kernels TT-NN por longitud de prompt y empaquetado local de cachés MoE en el primer arranque. La inferencia se realiza en decodificación estándar, sin MTP (multi-token prediction), según las notas de rendimiento.

## Capacidades

- Generación de texto en pipeline `text-generation`.
- Soporte de tool calling: el propio bundle incluye una comprobación explícita (`tt-model check --tools`).
- Razonamiento y generación de código como capacidades esperables del modelo base, si bien no se detallan en la información disponible.
- Capacidad de mezcla de expertos con activación dispersa (aproximadamente 3B activos de 35B totales).
- Despliegue como servidor HTTP compatible con la API de OpenAI.
- Caché local de expertos MoE durante el servicio.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Servicio local de generación de texto en una P150: el bundle levanta un servidor compatible con OpenAI en el puerto indicado (por ejemplo 20000), lo que permite sustituir llamadas a APIs en la nube por inferencia local sobre hardware Tenstorrent sin reescribir el cliente.
- Asistentes con tool calling: la opción `tt-model check --tools` sugiere que el stack soporta invocación de herramientas; encajaría en flujos de automatización donde el modelo decide qué función invocar, siempre que las herramientas estén a cargo del cliente.
- Evaluación de modelos en entornos no NVIDIA: investigadores que quieran medir calidad de un MoE de 35B/A3B sin depender de GPUs pueden desplegarlo en una QuietBox 2 (p300c) y comparar consumo (63,7 W en p150, 106,4 W en p300).
- Desarrollo de aplicaciones con restricción de presupuesto energético: las métricas publicadas (0,796 J/tok en una P150) permiten dimensionar el coste energético de un asistente interno de baja concurrencia.
- Prototipado de microservicios de texto con un único usuario simultáneo: dado `max_num_seqs: 1`, resulta adecuado para pruebas de integración y demos locales donde no se necesita concurrencia.
- Pruebas de cuantización bfp4: el bundle sirve como referencia reproducible para estudiar el impacto de cuantizar a 4 bits en un MoE, ya que se publican los mismos resultados para p150, p300 y p300x2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se han publicado métricas de rendimiento del bundle por perfil:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Vatios | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 | 512 | 128 | 1 | 265,7 | 1.926,8 | 73,79 | 63,7 | 0,796 |
| p300 | 512 | 128 | 1 | 207,7 | 2.465,2 | 86,86 | 106,4 | 1,106 |
| p300x2 | 512 | 128 | 1 | 180,4 | 2.837,6 | 95,27 | 185,7 | 1,722 |

Medidas tomadas en Blackhole p300c (TT-QuietBox 2, TDP 180 W, batch 1, decodificación sin MTP, ttnn 0.83.0, telemetría hwmon a 4 Hz). Se mencionan también valores con d4096 como nota: 71,62 en p150, 85,50 en p300 y 93,54 en p300x2.

## Requisitos de hardware

- VRAM/DRAM necesaria: 32 GB GDDR6 en una única tarjeta Tenstorrent Blackhole P150; el paquete de pesos bfp4 ocupa 21,24 GB.
- GPU/hardware recomendado: Blackhole P150 (1 chip), p300 (2 chips) o p300x2 (4 chips, TT-QuietBox 2).
- Compatibilidad con GPU de consumo: no disponible; el bundle no está pensado para GPUs NVIDIA/AMD, sino para aceleradores Tenstorrent.
- Sistema operativo y drivers: Linux x86_64, TT-KMD >= 2.11 y SFPI 7.96.0 (provisionado por `install.sh` en el venv del bundle).
- Opciones de despliegue: `tt-model-manager` (`tt-model pull`, `tt-model serve`), servidor HTTP compatible con OpenAI, ttnn 0.83.0, `tensix-runner` y `tensix-kernels`. Se menciona vLLM como etiqueta, aunque la ruta documentada es la del stack de Xylolabs.
- Latencia y throughput estimados: TTFT de 265,7 ms en p150 y 95,27 tok/s de generación en p300x2 con ISL 512 y OSL 128; consumo de 63,7 W a 185,7 W según configuración.

## Comparativa con modelos similares

| Modelo / pack | Parametros | Activos | Contexto | Hardware | Licencia |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-tt-model | 35B | 3B | 4.224 tokens | Blackhole P150/P300 | MIT (pesos) + Apache-2.0 (scripts) |
| ornith-ai/Ornith-1.5-35B-A3B | 35B | 3B | no disponible | GPU convencional (por confirmar) | no disponible |
| Alternativas MoE de ~35B en GPU | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de otros bundle equivalentes para Tenstorrent Blackhole en la información proporcionada para una comparación cuantitativa.

## Limitaciones y advertencias

- Servicio de un solo usuario: `max_num_seqs: 1` impide atender peticiones concurrentes.
- Contexto reducido por defecto: 4.224 tokens, insuficientes para tareas de contexto largo.
- Primer arranque costoso: el bundle empaqueta cachés locales de MoE y compila kernels TT-NN por longitud de prompt.
- Compatibilidad de plataforma muy acotada: solo Linux x86_64, TT-KMD >= 2.11 y hardware Tenstorrent Blackhole.
- Rendimiento inferior en TTFT y throughput frente a GPUs modernas del mismo orden; el valor está en el ahorro energético y la alternativa de hardware.
- Calidad del modelo base no documentada en esta ficha: no hay benchmarks de razonamiento, código o matemáticas.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Herramientas y sistema de licencias: los pesos mantienen la licencia MIT del modelo base, mientras que los scripts y el servidor son Apache-2.0; se debe revisar el proyecto `XylolabsInc/tensix-bfp-gptq` para los términos exactos.
- Proyecto comunitario no afiliado a Tenstorrent Inc.; las marcas mencionadas son propiedad de sus titulares.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-tt-model
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Pesos bfp4 empaquetados: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
