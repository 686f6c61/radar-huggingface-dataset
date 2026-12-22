# qusaialtair/nemochonk-nano-95b

## Resumen

NemoChonk-Nano-95B es una cuantización comunitaria del modelo Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview), un mixture-of-experts de 95.000 millones de parámetros totales con aproximadamente 7.000 millones activos por token. Lo publica el usuario qusaialtair en dos packs en formato Basalt empaquetados específicamente para el motor de inferencia CUDA nemochonk-engine, con el objetivo de ejecutar el modelo completo a 262.000 tokens de contexto en una única GPU de consumo.

La propuesta técnica es relevante porque demuestra que un MoE de 95B puede servirse con 16 GB de VRAM y 64 GB de RAM manteniendo el tronco denso en Q8 residente en VRAM, sin acceso a NVMe en la ruta de servicio, e incluyendo la cabeza nativa de decodificación especulativa MTP. El pack recomendado (EXL3, 3,12 bits por peso) ocupa 42,05 GiB y reduce a la mitad el error de cuantización de la proyección down de los expertos frente al pack Q3_K/Q2_K original.

El modelo se publica bajo licencia Mistral 5 Ecosystem Open-Weight, con restricciones para operadores de Model-as-a-Service y organizaciones con ingresos superiores a 1.000 millones de dólares.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con cabeza nativa MTP de decodificación especulativa |
| Parámetros totales | 95B (NemoChonk-Nano-95B-A7B) |
| Parámetros activos | ~7B por token |
| Longitud de contexto | 262K tokens |
| Tipos de cuantización | EXL3 3,12 bpw (tipo 166, K=3 relu²); Q3_K up + Q2_K down asimétrico con imatrix |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | Basalt (packs `.basalt` para nemochonk-engine) |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts con 95B de parámetros totales y ~7B activos, lo que permite un coste computacional por token comparable a un modelo denso de ~7B mientras se conserva la capacidad representacional de un modelo de 95B. La arquitectura incluye una cabeza MTP (multi-token prediction) nativa que actúa como mecanismo de decodificación especulativa dentro del propio modelo, con una ganancia efectiva medida de ~2,2–2,5 tokens por ronda en cargas greedy.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización comunitaria sí está documentada en detalle: el pack EXL3 emplea 3,12 bits por peso en los expertos enrutados con transformada tipo EXL3 (tipo 166, K=3 relu²), mientras que el pack original usa Q3_K en las proyecciones up y Q2_K en las down con una matriz de importancia asimétrica (imatrix). El tronco denso se mantiene en Q8 completamente residente en VRAM.

## Capacidades

- Generación de texto en código y prosa, con throughput medido de 140,6–143 tok/s en código y 94,45 tok/s en prosa (pico de 104,73) sobre RTX 5080.
- Razonamiento matemático: 98,0% en GSM8K (n=200) con el pack EXL3.
- Generación de código: ~90% pass@1 en HumanEval (n=164), paridad estadística con el pack Q3_K/Q2_K.
- Decodificación especulativa nativa mediante cabeza MTP, con `--spec 8` como configuración de referencia.
- Servicio concurrente: 4 slots con ~160 tok/s agregados y reparto uniforme por slot.
- Prefill por lotes: 1.712,7 tok/s con 1.024 tokens y 1.274,0 tok/s con 4.096 tokens.
- Contexto largo de 262K tokens sin acceso a NVMe en la ruta de servicio.
- Soporte de cuantización de KV cache (`--kv q4`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Servicio de código en una sola GPU de consumo: el pack EXL3 mantiene ~90% pass@1 en HumanEval y 140+ tok/s en decodificación de código, lo que permite autocompletado y generación de funciones en un equipo de desarrollo con una RTX 5080 de 16 GB, sin infraestructura de servidor dedicada.
- Asistente de contexto largo sobre documentación técnica: los 262K tokens de ventana permiten cargar repositorios completos, expedientes o manuales extensos sin troceado agresivo, con el tronco denso en Q8 residente en VRAM y los expertos servidos desde RAM.
- Razonamiento matemático y resolución de problemas: con 98,0% en GSM8K, es adecuado para tutores automáticos de matemáticas de nivel escolar y para verificación de cálculos en pipelines de datos.
- Servicio multiusuario de baja concurrencia: con 4 slots concurrentes a ~160 tok/s agregados, encaja en un backend de chat interno para equipos pequeños donde no se justifica un clúster.
- Evaluación e investigación de cuantización: los packs publicados incluyen métricas de error relativo L2 por proyección (0,141–0,145 en up y 0,158–0,209 en down para EXL3), lo que los convierte en material reutilizable para estudiar el impacto de la cuantización en MoE.
- Despliegue en Windows con WDDM: la documentación indica `--vram-reserve-mib 2048` para evitar que la caché de expertos invada la reserva del sistema operativo, un escenario real en estaciones de trabajo Windows con GPU única.
- Validación de decodificación especulativa: el harness público en `ouroborosofficial/basalt` (`tools/dflash2bench`) permite reproducir las mediciones de aceptación del drafter DFlash2 frente a la cabeza MTP nativa.

## Benchmarks y rendimiento

| Medida | Pack q3k2k | Pack EXL3 |
|---|---:|---:|
| Error rel-L2 expert up-projection | 0,148–0,149 | 0,141–0,145 |
| Error rel-L2 expert down-projection | 0,307–0,338 | 0,158–0,209 |
| GSM8K (n=200) | 95,0% | 98,0% |
| HumanEval pass@1 (n=164) | 90,9% | paridad estadística (~90%) |

Rendimiento medido en RTX 5080 16 GB + Ryzen 9 9950X3D, contexto 262K, servicio residente:

| Carga | Throughput |
|---|---:|
| Decodificación individual, código (`--spec 8` MTP) | 140,6 tok/s (q3k2k) / ~143 tok/s (EXL3) |
| Decodificación individual, prosa (`--spec 8` MTP) | 94,45 tok/s (pico 104,73) |
| Decodificación individual sin especulación | 80,3 tok/s |
| Decodificación concurrente, 4 slots | ~160 tok/s agregados |
| Prefill por lotes, 1.024 tokens | 1.712,7 tok/s |
| Prefill por lotes, 4.096 tokens | 1.274,0 tok/s |

Aceptación del drafter DFlash2 de TensorFold (921M parámetros, bloque 16) medida contra la ruta de servicio cuantizada MXFP4: 2,33 tok/rd en JSON agéntico, 2,32 en código Python, 2,31 en markdown estructurado, 1,75–1,85 en prosa creativa, con una media global de 2,08 tok/rd frente a los 2,57 publicados por el autor del drafter. La aceptación estocástica (T=1,0) medida fue de 0,58 de media. El autor atribuye la brecha a que el artefacto publicado omite el embedding de máscara aprendido y a que el drafter se entrenó sobre salidas bf16 mientras el servicio usa cuantización.

## Requisitos de hardware

- VRAM: 16 GB en la configuración de referencia (RTX 5080), con tronco denso en Q8 residente en VRAM y caché de expertos apoyada en RAM.
- RAM del sistema: 64 GB en la configuración de referencia.
- Almacenamiento: 42,05 GiB para el pack EXL3; 45,72 GB para el pack Q3_K/Q2_K. No se requiere NVMe en la ruta de servicio.
- GPU recomendadas: RTX 5080 16 GB como referencia medida; no se documentan mediciones en A100, H100 ni otras GPUs de centro de datos.
- Cabe en GPU de consumo: sí, en el rango de 16 GB de VRAM con 64 GB de RAM del sistema.
- Despliegue: exclusivamente mediante nemochonk-engine (`basalt serve`), con cuantización de KV cache configurable (`--kv q4`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks; la decodificación sin especulación cae a 80,3 tok/s frente a ~143 tok/s con la cabeza MTP activa.
- Ajuste en Windows: usar `--vram-reserve-mib 2048` para evitar que la caché de expertos invada la reserva del sistema operativo y del WDDM.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B (EXL3) | 95B | ~7B | 262K | Mistral 5 Ecosystem Open-Weight | Basalt / nemochonk-engine |
| NemoChonk-Nano-95B (q3k2k) | 95B | ~7B | 262K | Mistral 5 Ecosystem Open-Weight | Basalt / nemochonk-engine |
| Mistral 5 Nano (base, sin cuantizar) | 95B | ~7B | 262K | Mistral 5 Ecosystem Open-Weight | pesos originales, no disponible en esta ficha |

No se dispone en la información proporcionada de datos de modelos de terceros comparables en la misma categoría (MoE de ~95B con ~7B activos y contexto de 262K), por lo que no se incluyen cifras de alternativas externas.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de factualidad ni de calibración.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe.
- La cuantización introduce error medible: rel-L2 de 0,141–0,145 en proyecciones up y 0,158–0,209 en down de los expertos enrutados con el pack EXL3, y 0,307–0,338 en down con el pack Q3_K/Q2_K. El pack original degrada notablemente la calidad.
- Licencia restrictiva: la Mistral 5 Ecosystem Open-Weight License permite redistribución con atribución, pero restringe el uso comercial a operadores de Model-as-a-Service y a organizaciones con ingresos superiores a 1.000 millones de dólares, que requieren licencia comercial de Mistral.
- Dependencia total del motor nemochonk-engine: los packs `.basalt` no son compatibles con vLLM, llama.cpp, Ollama ni TGI según la documentación disponible.
- El drafter DFlash2 publicado no ofrece ganancia sobre la cabeza MTP nativa en cargas greedy tal como se distribuye (2,08 tok/rd medidos frente a 2,57 publicados), por la omisión del embedding de máscara aprendido y por el desajuste bf16/cuantizado.
- En Windows es necesario reservar VRAM explícitamente (`--vram-reserve-mib 2048`) para evitar conflictos con la reserva del sistema operativo.
- El modelo y las salidas se proporcionan "as-is", sin garantías.
- La model card no documenta soporte de tool calling, agentes, visión ni audio; no debe asumirse su disponibilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/qusaialtair/nemochonk-nano-95b
- Motor de inferencia nemochonk-engine: https://github.com/ouroborosofficial/nemochonk-engine
- Drafter DFlash2 de TensorFold: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Harness de medición y extracción (rama mistral5-dflash2): https://github.com/ouroborosofficial/basalt/tree/mistral5-dflash2
- Licencia: LICENSE.md en el repositorio de Hugging Face del modelo
