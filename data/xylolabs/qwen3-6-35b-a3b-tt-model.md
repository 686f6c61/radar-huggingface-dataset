# Xylolabs/Qwen3.6-35B-A3B-tt-model

## Resumen

Qwen3.6-35B-A3B-tt-model es un empaquetado de despliegue creado por Xylolabs que permite ejecutar el modelo Qwen/Qwen3.6-35B-A3B, un transformer MoE de 35.000 millones de parámetros totales y 3.000 millones activos, sobre acceleradores Tenstorrent Blackhole (chip único P150 o configuraciones multichip p300/p300x2). No es un reentrenamiento: el bundle aporta scripts de instalación, servidor HTTP compatible con la API de OpenAI y kernels Tensix compilados para ttnn 0.83.0, cargando los pesos desde el repositorio hermano Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix en formato bfp4-packed (23,59 GB).

El interés está en que demuestra inferencia MoE cuantizada a 4 bits (bfp4, block floating point de 4 bits) fuera de la pila CUDA habitual, sobre 1 a 4 chips Blackhole, con cifras medidas de throughput de generación de 80 a 105 tokens/s y TTFT de 176 a 262 ms para ISL 512 / OSL 128 con batch 1. Para desarrolladores que trabajan con hardware Tenstorrent o que necesitan evaluar alternativas de inference fuera de NVIDIA, es uno de los pocos bundles que expone el modelo mediante un endpoint HTTP estándar y soporte de tool calling.

El proyecto es de comunidad independiente: no está afiliado ni respaldado por Tenstorrent Inc., y su licencia (Apache-2.0) procede del modelo base Qwen. No hay todavía descargas ni likes registrados, y el bundle está recién publicado (creado el 20 de diciembre de 2026, actualizado el 22 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), cuantizado a bfp4-packed para Tensix |
| Parametros totales | 35.000 millones (según el ID del modelo, Qwen3.6-35B-A3B) |
| Parametros activos | 3.000 millones (denominación A3B del modelo base) |
| Longitud de contexto | 4.224 tokens por defecto en este bundle (`max_num_seqs: 1`) |
| Tipos de cuantizacion | bfp4-packed (block floating point de 4 bits); pesos de 23,59 GB en `bfp4-packed/` |
| Idiomas soportados | no disponible (la model card no los detalla; hereda los del modelo base) |
| Licencia | Apache-2.0 (scripts y servidor: Jiyong Youn / Xylolabs Inc.; pesos: Apache-2.0 upstream) |
| Formato de pesos | bfp4-packed (carga desde Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix, commit d4b3949c68e0) |
| Hardware objetivo | Tenstorrent Blackhole: 1 chip P150 (32 GB GDDR6), p300 (2 chips) o p300x2 (4 chips) |
| Runtime | ttnn 0.83.0, tensix-runner, tensix-kernels, tt-model-manager |
| Sistema operativo | Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de tipo Mixture of Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token. Xylolabs no reentrena el modelo: reempaqueta los pesos a formato bfp4-packed para que los kernels Tensix del chip Blackhole puedan ejecutar las operaciones MoE y de atención. El bundle compila kernels TT-NN por longitud de prompt en el primer arranque y empaqueta cachés locales de MoE, de ahí que la primera ejecución sea sensiblemente más lenta (la model card advierte explícitamente de este comportamiento).

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO, ya que esos datos corresponden a la model card del modelo base y no se han incluido. Tampoco se documentan innovaciones de la parte Qwen (decodificación especulativa, atención lineal, modo de razonamiento con etiquetas think, etc.) en el material proporcionado, más allá del uso de "etiquetas think" asociado a la familia Qwen3. El bundle sí especifica que la decodificación se mide en modo plano, sin MTP (multi-token prediction).

## Capacidades

- Generación de texto en inglés y otros idiomas del modelo base (la lista concreta no está disponible).
- Razonamiento y respuesta conversacional multi-turno, limitado a un usuario concurrente (`max_num_seqs: 1`) y 4.224 tokens de contexto.
- Soporte de tool calling / function calling mediante el endpoint HTTP compatible con OpenAI; el bundle incluye `tt-model check --tools` para verificarlo.
- Integración con agentes a través de la API HTTP estándar (formato OpenAI), aunque sin concurrencia.
- Modo de razonamiento del modelo base Qwen3 (etiquetas think) según la familia del modelo; no confirmado explícitamente en la model card del bundle.
- Capacidades multimodales (imagen, audio) presentes en Qwen3.6 no están enrutadas por este endpoint: es serving solo de texto.
- Cuantización bfp4 con bloques para reducir el peso en memoria a 23,59 GB.

## Casos de uso

- Inferencia local en hardware Tenstorrent: despliegue de un MoE de 35B en un Blackhole P150 con 32 GB GDDR6 mediante `tt-model serve`, útil para equipos que no quieren depender de CUDA.
- Evaluación comparativa entre accelerators: usar las métricas del bundle (TTFT 261 ms, tg 80 tok/s en p150; 176 ms y 105 tok/s en p300x2) para dimensionar si merece la pena escalar de 1 a 4 chips.
- Asistentes conversacionales de un solo usuario: la ventana de 4.224 tokens y `max_num_seqs: 1` cubren casos de chat personal, copilotos de escritorio o asistentes de desarrollo individuales.
- Automatización con tool calling: el endpoint compatible con OpenAI permite integrar el modelo en flujos que llaman a APIs externas, siempre que las peticiones se serialicen.
- Prototipos de agentes: aunque no hay concurrencia, el soporte de function calling y la API estándar hacen viable validar razonamiento multi-paso en un entorno de desarrollo antes de moverlo a producción.
- Validación de la pila software Tenstorrent: el bundle sirve como referencia reproducible (ttnn 0.83.0, tensix-runner, tensix-kernels) para equipos que desarrollan kernels o modelos para Blackhole.
- Docencia o laboratorio de cuantización: el formato bfp4-packed y sus scripts de empaquetado sirven para estudiar cómo se degrada o mantiene la calidad al pasar un MoE de Pizarra a 4 bits bloqueados, aunque no hay evaluación de perplejidad incluida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni similares en la model card). Sí hay métricas de rendimiento de inferencia medidas en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode plano sin MTP, ttnn 0.83.0, telemetría hwmon a 4 Hz):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 261,5 | 1.958,0 | 80,31 | 54,8 | 0,606 | 1 chip bfp4-packed (d4096: 81,43) |
| p300 | 512 | 128 | 1 | 203,1 | 2.521,3 | 97,85 | 103,1 | 0,952 | 2 chips bfp4-packed (d4096: 95,80) |
| p300x2 | 512 | 128 | 1 | 176,2 | 2.906,2 | 104,99 | 183,9 | 1,573 | 4 chips bfp4-packed (d4096: 101,87) |

`pp` es el prefill en tokens/s, `tg` la generación, y `d4096` una medición con contexto de 4096 tokens. El rendimiento por chip es mejor en p150 (80,3 tok/s con 54,8 W) que en las configuraciones multichip para generación, mientras que el prefill escala más.

## Requisitos de hardware

- Memoria: 32 GB GDDR6 por chip Blackhole; los pesos bfp4-packed ocupan 23,59 GB en disco.
- Hardwares validados: 1 chip P150, 2 chips p300 y 4 chips p300x2 (TT-QuietBox 2 con TDP de 180 W).
- GPU consumer: no aplica; no es un modelo para RTX 4090 ni GPUs NVIDIA. El bundle no está pensado para CUDA.
- Requisitos de sistema: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (se instala en el venv del bundle si falta), tt-model-manager (`tt-model`).
- Despliegue: `tt-model pull ... --with-weights`, `tt-model serve --port 20000`, con servidor HTTP compatible con OpenAI; no se mencionan vLLM (aparte del tag) ni llama.cpp/Ollama, y el runtime real es tensix-runner + tensix-kernels sobre ttnn 0.83.0.
- Latencia y throughput medidos: ver tabla de benchmarks (TTFT 261,5 ms / 176,2 ms según configuración; tg 80,3 a 105,0 tok/s con batch 1).
- Primer arranque: compila kernels TT-NN por longitud de prompt y empaqueta cachés locales de MoE, por lo que la latencia inicial es mayor.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de información sobre bundles equivalentes de otros aceleradores en la documentación proporcionada. Como referencia de categoría (MoE de ~35B totales y ~3B activos):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-tt-model | 35B totales / 3B activos | 4.224 tokens (por defecto en este bundle) | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.6-35B-A3B (modelo base) | 35B / 3B activos | no disponible en la información | Apache-2.0 | Hugging Face |
| Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix (pesos) | 35B / 3B activos | no disponible en la información | Apache-2.0 | Hugging Face, 23,59 GB bfp4-packed |

No se ha encontrado en la información un bundle de tres modelos independientes con los que comparar rendimiento; la comparativa relevante es entre configuraciones de chips en la propia tabla de benchmarks.

## Limitaciones y advertencias

- Serving solo de texto: las entradas de imagen y audio de Qwen3.6 no se enrutan por el endpoint HTTP.
- Concurrencia limitada: `max_num_seqs: 1`, un solo usuario, y contexto por defecto de 4.224 tokens.
- Primer arranque lento: compila kernels TT-NN por longitud de prompt y empaqueta cachés locales de MoE.
- Dependencias concretas: Linux x86_64, un chip Tenstorrent Blackhole (32 GB GDDR6) y TT-KMD >= 2.11; no es desplegable en GPU conventional.
- Cuantización agresiva (bfp4): no hay evaluación publicada de degradación de calidad (perplejidad, MMLU, etc.) para esta cuantización, un riesgo a validar antes de despliegue.
- Licencia: Apache-2.0 permite uso comercial, pero el bundle conserva la licencia upstream (Apache-2.0 del modelo Qwen) y no hay información sobre términos adicionales del fabricante Tenstorrent para el hardware.
- Proyecto comunitario: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Riesgo de alucinación inherente a los LLM de 35B: no se documenta en la model card del bundle ninguna tasa de error ni mitigación.
- Idiomas soportados no documentados en el bundle; debe consultarse la model card de Qwen/Qwen3.6-35B-A3B.
- Adopción nula: 0 descargas y 0 likes en el momento de leer la ficha; el proyecto se actualizó por última vez el 22 de diciembre de 2026.
- Los benchmarks publicados son de rendimiento, no de calidad; no permiten inferir capacidades de razonamiento o código.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Pesos Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix
- tensix-runner (repositorio): https://github.com/XylolabsInc/tensix-runner
- tensix-kernels (repositorio): https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (repositorio, assets de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
