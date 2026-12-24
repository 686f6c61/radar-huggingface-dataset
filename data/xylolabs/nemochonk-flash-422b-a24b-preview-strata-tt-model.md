# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview sobre cuatro chips Tenstorrent Blackhole P300 conectados en anillo 1x4. No se trata de un modelo nuevo: los pesos se cargan desde el repositorio original de Mistral (sin copias locales) y el repositorio aporta la configuración, scripts e infraestructura necesarios para servir el modelo en hardware Tenstorrent mediante tt-strata, tensix-runner y la librería ttnn 0.83.0.

El modelo subyacente es un Mixture of Experts de 422.000 millones de parámetros totales con 24.000 millones activos por token y 52 bloques. La variante Strata utiliza paralelismo tensorial y de expertos con factor 4 (TP4+EP4), por lo que requiere los cuatro chips para repartir los pesos en memoria GDDR6. El contexto soportado en este entorno está limitado a 4.224 tokens.

Su relevancia radica en que es un ejemplo pionero de inferencia de un MoE de gran tamaño sobre aceleradores Tenstorrent en lugar de GPU convencionales, con métricas publicadas de rendimiento energético (176,6 W y 11,74 tok/s en un único usuario) y una calidad medida frente a la referencia nativa MXFP4. Está orientado a entornos de investigación y evaluación de hardware, no a producción multiusuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), 52 bloques |
| Parametros totales | 422B |
| Parametros activos | 24B (solo si es MoE) |
| Longitud de contexto | 4.224 tokens (entorno Strata) |
| Tipos de cuantizacion | Formato MXFP4 de referencia (comparativa); pesos servidos mediante almacén EP4 Strata |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (pesos); Apache-2.0 (scripts y configuración) |
| Formato de pesos | Cargados desde el repo upstream; almacén local EP4 Strata (~138 GiB NVMe); no se almacenan copias en este repositorio |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de 422B parámetros con 24B activos dividido en 52 bloques. El paquete Strata configura paralelismo TP4 y EP4 repartiendo los expertos y pesos tensoriales entre los cuatro chips Blackhole P300, con un tamaño de contexto de 4.224 tokens y un límite de una única secuencia concurrente (`max_num_seqs: 1`). La decodificación utiliza trazado plano sin MTP especulativo activado.

El entrenamiento del modelo base no se documenta en la información disponible: no hay datos sobre número de tokens, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones arquitectónicas más allá de lo inferido por el número de bloques y parámetros activos. Los scripts del paquete fijan las versiones de tt-strata, tensix-runner, tensix-kernels (commits indicados en `install.sh`), ttnn 0.83.0 y SFPI 7.96.0 para reproducibilidad.

## Capacidades

- Generación de texto en modalidad únicamente texto; no se menciona visión, audio ni otras modalidades.
- Razonamiento y generación de código heredados del modelo base NemoChonk-Flash-422B-A24B-Preview, aunque no se detallan capacidades específicas en la model card.
- Servicio HTTP en el puerto 20000 mediante tt-model serve, con comprobación rápida a través de tt-model check.
- Compatibilidad con el cliente de API de OpenAI para verificación en vivo (10/10 chequeos superados, según la model card).
- Modo thinking: no se menciona soporte de etiquetas think en la documentación disponible.
- Multilingüe: no disponible.

## Casos de uso

- Evaluación de rendimiento en silicio Tenstorrent: sirve para medir latencia, consumo o calidad de un MoE de 422B sobre Blackhole P300, usando las métricas publicadas (TTFT 3,40 s, 150,47 tok/s de prefill, 11,74 tok/s de decodificación) como línea base.
- Investigación de formatos de cuantización: la comparativa calidad vs referencia MXFP4 (KL medio 0,570260, top-1 72,71 %, top-5 93,14 %) permite estudiar el impacto de cuantizar un MoE de este tamaño.
- Prototipado de pipelines de generación de texto en entornos de laboratorio con una sola secuencia concurrente, validando prompts de hasta 4.224 tokens.
- Benchmarking de tt-model-manager: el flujo `tt-model pull/serve/check/stop` se presta a pruebas de integración continua sobre el stack de Tenstorrent.
- Validación de despliegues de API compatible con OpenAI en entornos dedicados, comprobando respuestas con el cliente estándar.
- Reproducción de un caso de estudio de paralelismo TP4+EP4 sobre hardware no-GPU, útil para quienes diseñan despliegues de MoE en aceleradores especializados.

## Benchmarks y rendimiento

| Profile | ISL | OSL | Usuarios | TTFT | Prefill (pp) | Decode (tg) | Potencia | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 3,40 s | 150,47 tok/s | 11,74 tok/s | 176,6 W | 15,04 | TP4+EP4 d0; d4096: 10,24 tok/s, 175,5 W; 31,40 GiB/chip |

Calidad frente a la referencia MXFP4 nativa: KL medio de 3 textos 0,570260, top-1 72,71 %, top-5 93,14 %. 10/10 chequeos en vivo de OpenAI superados. Entorno: TT-QuietBox 2 (4× Blackhole P300C, anillo FABRIC_1D_RING, TDP 180 W/chip), batch 1, decodificación trazada sin MTP, ttnn 0.83.0, medición hwmon a 4 Hz (suma de 4 chips).

No se han publicado resultados de benchmarks académicos como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: 4 chips Tenstorrent Blackhole en anillo 1x4 (2× P300C, 128 GB GDDR6 total, 31,40 GiB por chip en el perfil d0).
- Sistema operativo Linux x86_64 con TT-KMD >= 2.11.
- Almacenamiento: el primer arranque construye un almacén local EP4 Strata de aproximadamente 138 GiB en NVMe, salvo que se pase `--store`.
- Tiempo de carga del servidor de en torno a 94 s una vez empaquetado el almacén.
- No cabe en GPU de consumo: no es desplegable sobre RTX 4090 u otras GPU convencionales con este paquete.
- Despliegue mediante tt-model (tt-model-manager); la model card menciona vLLM en los tags pero no detalla instrucciones para esa ruta.
- Consumo observado: 176,6 W totales (4 chips) en el perfil p300x2; TDP de cada chip 180 W.
- Throughput: 150,47 tok/s de prefill y 11,74 tok/s de decodificación con un solo usuario; 10,24 tok/s a 4.096 tokens de secuencia.
- No se recomienda para cargas multiusuario: `max_num_seqs: 1`.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Hardware | Licencia |
|---|---|---|---|---|---|
| Xylolabs Strata (este paquete) | 422B | 24B | 4.224 tokens | 4× Blackhole P300 | Mistral 5 Ecosystem Open-Weight + Apache-2.0 en scripts |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B | 24B | no disponible en la información | GPU (MXFP4) | Mistral 5 Ecosystem Open-Weight |
| Alternativas de igual tamaño o tarea | no disponible | — | — | — | — |

La diferencia frente al modelo base está en el hardware y la cuantización: el paquete Strata aporta métricas de calidad frente a la referencia MXFP4 y un perfil de servicio específico para Tenstorrent. No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Requiere exactamente 4 chips Blackhole en anillo 1x4; no funciona con menos ni en GPU.
- Contexto efectivo limitado a 4.224 tokens, muy inferior al de despliegues típicos de modelos de este clase.
- Monousuario (`max_num_seqs: 1`): no apto para producción con cargas concurrentes.
- Primera ejecución costosa: ~138 GiB de almacén NVMe y ~94 s de carga del servidor.
- Calidad degradada frente a la referencia: KL medio de 0,570260 y top-1 del 72,71 % indican pérdida de fidelidad respecto a la distribución de referencia.
- Riesgo de alucinación estándar de modelos generativos de texto; no hay informes específicos de sesgos en la documentación.
- Restricciones de licencia: los pesos mantienen la Mistral 5 Ecosystem Open-Weight License, que debe revisarse para uso comercial; los scripts son Apache-2.0.
- Proyecto comunitario no afiliado ni respaldado por Tenstorrent; las marcas Blackhole, Tensix y Wormhole pertenecen a Tenstorrent Inc.
- Sin datos sobre idiomas soportados ni evaluación multilingüe.
- Requiere versiones muy específicas del stack (ttnn 0.83.0, SFPI 7.96.0 y commits fijados de las librerías de Xylolabs), lo que complica el mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio tt-strata: https://github.com/XylolabsInc/tt-strata
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (recursos de imagen): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
