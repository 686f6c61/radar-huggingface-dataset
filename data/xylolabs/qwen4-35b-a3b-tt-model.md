# Xylolabs/Qwen4-35B-A3B-tt-model

## Resumen

Qwen4-35B-A3B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo Qwen/Qwen4-35B-A3B sobre hardware Tenstorrent Blackhole, concretamente una tarjeta P150 (un chip Blackhole), mediante el runtime tensix-runner y los kernels tensix-kernels sobre TT-NN 0.83.0. No se trata de un modelo nuevo entrenado desde cero, sino de una adaptación de inferencia (un bundle de tt-model v6) que expone el modelo subyacente a través de un servidor HTTP compatible con la API de OpenAI. Los pesos no se almacenan en este repositorio: se cargan directamente desde Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí el sufijo A3B), según la nomenclatura habitual de la familia Qwen. La licencia del bundle y de los pesos es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las del modelo original.

Su relevancia es acotada pero específica: demuestra que un MoE de 35B puede servirse en un único acelerador Blackhole de 32 GB de GDDR6 con un contexto por defecto de 2.048 tokens y un throughput de decodificación de unos 74 tokens por segundo por usuario en batch 1. Es útil para equipos que ya trabajan con el stack de Tenstorrent y quieren validar cargas de trabajo de generación de texto en hardware no NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), según el modelo base Qwen4-35B-A3B |
| Parámetros totales | 35B (35.000 millones) |
| Parámetros activos | ~3B (aproximado, derivado del sufijo A3B) |
| Longitud de contexto | 2.048 tokens por defecto en este runtime (`max_model_len: 2048`) |
| Tipos de cuantización | bfp4 (block floating point de 4 bits) en el runtime Tenstorrent |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos cargados desde Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix; formato exacto no disponible |
| Hardware objetivo | 1 chip Tenstorrent Blackhole P150 (32 GB GDDR6) |
| Runtime | tensix-runner + tensix-kernels sobre ttnn 0.83.0 |
| Servidor | HTTP compatible con la API de OpenAI |
| Concurrencia | `max_num_seqs: 1` (un usuario, peticiones en cola) |
| Requisitos de sistema | Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen4-35B-A3B, es un transformer con capas de mezcla de expertos en las que solo se activa una fracción de los parámetros por token, lo que reduce el coste computacional por paso de decodificación frente a un modelo denso del mismo tamaño total. El bundle de Xylolabs no aporta información sobre el entrenamiento del modelo base: no se detallan el número de tokens, la composición del corpus ni si hubo etapas de RLHF o DPO. Esos datos corresponden a la model card original de Qwen, que no se incluye en la información disponible.

La innovación técnica de este repositorio es de despliegue, no de entrenamiento. El runtime utiliza decodificación trazada simple (plain traced decode) con el cabezal de decodificación especulativa MTP desactivado. La primera ejecución construye cachés locales de MoE y PLE y compila los kernels TT-NN, de modo que cada nueva longitud de prompt se compila una vez y queda almacenada en caché para usos posteriores. La cuantización bfp4 permite acomodar el modelo en los 32 GB de memoria del chip.

## Capacidades

- Generación de texto en modo conversacional de un solo turno o multiturno corto, limitado por el contexto de 2.048 tokens.
- Soporte de tool calling: el bundle incluye una comprobación específica (`tt-model check --tools`) que valida el funcionamiento de llamadas a herramientas.
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B, aunque no se documentan evaluaciones específicas en este runtime.
- Servidor compatible con la API de OpenAI, lo que facilita la integración con clientes y SDK existentes.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: no activa en este runtime; el codificador visual no está incluido en la ejecución de un solo chip.
- Decodificación especulativa: no activa (MTP deshabilitado).

## Casos de uso

- Validación de hardware Tenstorrent en laboratorio: el bundle permite comprobar el rendimiento real de un chip Blackhole P150 con una carga MoE de 35B, midiendo TTFT, prefill y decodificación con telemetría de potencia a 4 Hz.
- Prototipado de asistentes conversacionales de contexto corto: con 2.048 tokens de ventana, encaja en diálogos de atención al cliente con historial breve y respuestas de hasta 128 tokens.
- Integración en pipelines con SDK de OpenAI: al exponer una API compatible, se puede apuntar cualquier cliente existente al puerto 20000 sin reescribir código.
- Evaluación de tool calling en entornos edge: la comprobación `--tools` permite verificar flujos de llamadas a funciones antes de desplegar agentes sencillos.
- Investigación sobre eficiencia energética: los datos de potencia (59,9 W) y energía por token (0,803 J/token) permiten comparar el coste energético de la inferencia MoE frente a alternativas GPU.
- Despliegue en entornos con restricciones de suministro de GPU: para equipos que ya disponen de infraestructura Tenstorrent, este bundle ofrece una vía para servir un modelo de 35B sin depender de NVIDIA.
- Pruebas de regresión de kernels: desarrolladores de tensix-kernels pueden usar el modelo como carga de referencia para validar cambios en TT-NN.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de rendimiento del runtime, no de calidad del modelo.

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prefill (tok/s) | Decode (tok/s/usuario) | Potencia (W) | Energía (J/token) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 | 512 | 128 | 1 | 351,5 | 1.456,4 | 74,33 | 59,9 | 0,803 |
| p150 | 1536 | 128 | 1 | 1.054,7 | 1.456,4 | 74,44 | 59,9 | 0,803 |

Medido en un chip Blackhole p300c (TT-QuietBox 2, límite de TDP de 125 W de fábrica), batch 1, decodificación trazada simple con MTP desactivado, ttnn 0.83.0 y telemetría de potencia hwmon a 4 Hz. El valor de decodificación en régimen estable con tg512 es de 74,54 tok/s.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en los 32 GB de GDDR6 del chip Blackhole P150.
- GPU: no requiere GPU NVIDIA; el hardware objetivo es un chip Tenstorrent Blackhole P150 (por ejemplo, en un TT-QuietBox 2).
- No cabe en GPU de consumo convencional a través de este bundle, ya que el runtime es específico de Tenstorrent.
- Sistema operativo: Linux x86_64.
- Controlador: TT-KMD >= 2.11.
- Toolchain: SFPI 7.96.0, instalado automáticamente en el venv del bundle si difiere del host.
- Despliegue: `tt-model pull`, `tt-model serve` y `tt-model check` desde tt-model-manager; servidor HTTP compatible con OpenAI en el puerto configurado.
- Latencia y throughput: TTFT de 351,5 ms con ISL 512 y de 1.054,7 ms con ISL 1536; prefill de 1.456,4 tok/s; decodificación de ~74 tok/s por usuario en batch 1.
- Concurrencia: una sola secuencia simultánea; las peticiones concurrentes se encolan de forma secuencial.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-tt-model (este) | 35B totales, ~3B activos | 2.048 tokens | 1 chip Blackhole P150 | Apache 2.0 | Hugging Face, bundle tt-model |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible en esta ficha | GPU convencional | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otras implementaciones del mismo modelo base ni con modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Solo acepta prompts de texto; el codificador visual y el cabezal especulativo MTP no están activos en este runtime de un solo chip.
- El contexto por defecto está limitado a 2.048 tokens por la memoria de 32 GB del chip.
- Servicio de un solo usuario (`max_num_seqs: 1`); las peticiones concurrentes se atienden en cola, lo que descarta cargas de producción con alta concurrencia.
- La primera ejecución compila kernels TT-NN y construye cachés de MoE y PLE, lo que añade latencia inicial y requiere espacio en disco.
- Dependencia estricta de hardware y software: Linux x86_64, un chip Blackhole, TT-KMD >= 2.11 y SFPI 7.96.0.
- Riesgo de alucinación y sesgos: no documentados en esta ficha; son los heredados del modelo base Qwen4-35B-A3B, cuya model card no se incluye.
- Idiomas soportados: no disponibles; no se puede confirmar el comportamiento multilingüe en este runtime.
- Licencia Apache 2.0 tanto para los scripts como para los pesos, sin restricciones comerciales adicionales conocidas.
- El repositorio no almacena pesos; depende de la disponibilidad del repositorio Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix (revisión e17c55cd6207).
- Sin descargas ni valoraciones registradas en Hugging Face en el momento de la consulta, lo que limita la evidencia de uso en producción.

## Enlaces

- Repositorio del bundle: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos para Tenstorrent: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/4643e3a330d8e5e4f9b9e2ecf6ba9015f36c9fa6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/d402c27338b8f267a45f9dcf790f3bef5800e62b
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
