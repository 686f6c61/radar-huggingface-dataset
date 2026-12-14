# yusufefeerg/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ1_M-DSpark-NInfer-v3

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ1_M-DSpark-NInfer-v3 es una conversión experimental de solo texto publicada por el usuario yusufefeerg, derivada de dos checkpoints previos: OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored (versión sin censura del modelo base) y AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF (cuantización GGUF del backbone). El paquete está pensado para ejecutarse en una única GPU NVIDIA RTX PRO 6000 de 96 GB con offload de pesos a memoria host, e incluye un drafter DSpark 1214 y una tabla Engram independiente en IQ4_NL.

La arquitectura es un transformer MoE (mixture of experts) heredado del modelo DeepSeek V4.1 Flash, con cuantización mixta (Q8_0, MXFP4, BF16, IQ1_M e IQ4_NL según el tensor). El runtime utilizado es NInfer, una implementación propia del autor del repositorio de runtime, con endpoint compatible con la API de OpenAI en `http://127.0.0.1:18314/v1` y model ID `ds1214`.

Su relevancia es acotada pero concreta: demuestra que un MoE de gran tamaño puede servirse en una sola GPU de 96 GB con decodificación especulativa activada (DSpark), alcanzando entre 119 y 178 tokens por segundo según el idioma del prompt, frente a unos 80 tokens por segundo en modo baseline. No obstante, se trata de una conversión mixta sin calibración GSQ completa ni entrenamiento adicional, por lo que no hay garantía de equivalencia con el checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con drafter especulativo DSpark y tabla Engram separada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens en la configuración de lanzamiento incluida (una petición concurrente) |
| Tipos de cuantizacion | Mixta: IQ1_M (backbone y expertos enrutados), Q8_0 (32 matrices de salida de atención, 30 down projections de shared experts y 25 proyecciones densas del drafter), MXFP4 (bloques de expertos del drafter), BF16 (tablas Markov del drafter), IQ4_NL (tabla Engram) |
| Idiomas soportados | Inglés (en) y turco (tr) |
| Licencia | MIT |
| Formato de pesos | NInfer (archivos `.ninfer*`), con SHA256SUMS para verificación; el modelo base está en GGUF |
| Tamano del repositorio | 240,2 GB |
| Tamano en disco de pesos | 129,61 GB (texto + drafter) + 110,6 GB (Engram) = ~240 GB decimales |
| Libreria / runtime | NInfer (build ac56427) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer MoE derivado de DeepSeek V4.1 Flash 1214. La conversión es mixta y documentada tensor a tensor: el backbone cuantizado IQ1_M, los expertos enrutados y el archivo DSpark 1214 provienen de AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF; las 32 matrices de salida de atención y las 30 down projections de shared experts provienen del checkpoint OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored, decodificadas desde FP8 con escalas E8M0 de 32 × 32 y recuantizadas a Q8_0. Los 62 hashes de payload se verificaron en el modelo final y hay comprobaciones por tensor en `overlay.json`.

El drafter DSpark utiliza Q8_0 para 25 proyecciones densas, bloques MXFP4 para expertos y tablas Markov en BF16. La tabla Engram se sirve por separado en IQ4_NL y se lee desde disco durante la inferencia. El conversor emplea la plantilla de chat de DeepSeek de NInfer.

No se realizó calibración GSQ completa ni entrenamiento adicional sobre el modelo convertido. El autor indica explícitamente que las pruebas de humo y velocidad no establecen equivalencia con el checkpoint fuente, no evalúan comportamiento de rechazo ni verifican calidad en contexto largo. La visión queda omitida en esta build.

## Capacidades

- Generación de texto en inglés y turco.
- Razonamiento y respuesta a prompts conversacionales mediante plantilla de chat compatible con la API de OpenAI (`chat/completions`).
- Modo de razonamiento controlable mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Decodificación especulativa con DSpark, que acelera la generación entre 1,5× y 2,2× según el idioma.
- Recuperación de información en prompts largos: la prueba `long.py` con 2.229 tokens de prompt recuperó una clave exacta entre 112 registros y generó 512 tokens con explicación.
- No soporta visión ni audio en esta build.
- No hay evidencia publicada de soporte de tool calling, function calling ni razonamiento multi-paso con agentes.

## Casos de uso

- Servicio de chat local en una sola GPU: el modelo puede desplegarse en una RTX PRO 6000 de 96 GB con offload a RAM host y servir un endpoint compatible con OpenAI en `127.0.0.1:18314/v1`, adecuado para prototipos y entornos de laboratorio con un único usuario concurrente.
- Evaluación de decodificación especulativa: el paquete incluye `bench.py` y `benchmark.json` para comparar `serve.sh baseline` frente a `serve.sh dspark` en tres prompts (turco, Python, inglés) y medir el impacto real de DSpark en hardware propio.
- Procesamiento de prompts en turco: la prueba de recuperación con 2.229 tokens y 112 registros demuestra utilidad para tareas de extracción de claves y resumen en turco, con 135,46 tokens/s de decode.
- Generación de código en Python: el benchmark incluye un prompt de Python y reporta 178,64 tokens/s con DSpark, lo que permite usarlo como asistente de código en un entorno de desarrollo individual.
- Investigación sobre cuantización mixta: el repositorio documenta procedencia tensor a tensor (`overlay.json`, `verification.json`, `lock.json`) y scripts de reconstrucción (`rebuild/`), lo que lo convierte en un caso de estudio reproducible para quienes estudian cuantización IQ1_M, Q8_0 y MXFP4 en MoE.
- Experimentación con modelos sin censura: al derivar de OpenUncensored, permite estudiar el efecto de la eliminación de rechazos en un MoE grande, siempre que se asuman los riesgos éticos y legales correspondientes.
- Benchmarking de runtime NInfer: sirve para validar el runtime en un caso real con offload de expertos a RAM host y lectura de Engram desde NVMe.

## Benchmarks y rendimiento

Rendimiento medido en una NVIDIA RTX PRO 6000 Blackwell Server Edition de 96 GB, instancia AWS g7e.8xlarge con 32 vCPU, NInfer build ac56427, driver 595.112.13, ECC activado, temperatura 0, thinking desactivado, límite de 256 tokens, prompts de 35 a 72 tokens. Tres pasadas sobre los mismos tres prompts tras un calentamiento aritmético. Tasas en tokens por segundo.

| Modo de lanzamiento | Turco | Python | Inglés | Mediana decode | Mediana end-to-end |
|---|---:|---:|---:|---:|---:|
| baseline | 80,26 | 79,96 | 80,33 | 80,14 | 77,25 |
| dspark | 147,57 | 178,64 | 119,83 | 147,57 | 135,28 |

Prueba adicional de recuperación en turco (`long.py`): prompt de 2.229 tokens tras arranque limpio del servidor, clave exacta encontrada entre 112 registros, generación de 512 tokens con explicación a 135,46 tokens/s decode y 95,92 tokens/s end-to-end. El autor advierte que es una única comprobación funcional.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: el paquete está diseñado para una única GPU de 96 GB (RTX PRO 6000 Blackwell Server Edition), con offload de pesos de expertos a RAM host y lectura de Engram desde NVMe.
- RAM del sistema: 256 GiB probados en el host de referencia.
- Almacenamiento: al menos 260 GB libres para el modelo, más espacio para runtime y cachés. La reconstrucción desde fuentes requiere al menos 550 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell Server Edition de 96 GB (probada). No hay datos para A100, H100, RTX 4090 ni otras GPU.
- No cabe en GPU de consumo (RTX 4090 de 24 GB o similares) con el esquema de offload documentado.
- Despliegue: runtime NInfer (build ac56427) con Docker, driver NVIDIA compatible y NVIDIA Container Toolkit; scripts `serve.sh` (modos `dspark` y `baseline`) y `bench.py`.
- Latencia y throughput: 80,14 tokens/s decode en baseline y 147,57 tokens/s decode en dspark (mediana sobre tres prompts); end-to-end de 77,25 y 135,28 tokens/s respectivamente. Contexto limitado a 4.096 tokens y una petición concurrente en la configuración incluida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ1_M-DSpark-NInfer-v3 | no disponible (MoE) | 4.096 tokens en la config incluida | 119–178 tok/s decode con DSpark según idioma | MIT | Hugging Face, 0 descargas |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF (base) | no disponible | no disponible en la información | no disponible | no disponible en la información | Hugging Face, formato GGUF |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored (base) | no disponible | no disponible en la información | no disponible | no disponible en la información | Hugging Face, checkpoint FP8 |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otros desarrolladores (por ejemplo, otros MoE cuantizados de tamaño similar).

## Limitaciones y advertencias

- Conversión mixta sin calibración GSQ completa ni entrenamiento: no hay garantía de equivalencia con el checkpoint fuente.
- Las pruebas de humo y velocidad no evalúan comportamiento de rechazo ni calidad en contexto largo.
- Contexto limitado a 4.096 tokens y una única petición concurrente en la configuración de lanzamiento incluida.
- Solo inglés y turco; no hay evidencia de cobertura multilingüe amplia.
- Visión omitida en esta build.
- Al derivar de un checkpoint "Uncensored", el modelo puede producir contenido sensible o inapropiado; el autor no ha evaluado comportamiento de rechazo.
- Riesgo de alucinación no cuantificado; no hay benchmarks de calidad publicados.
- Licencia MIT declarada en el repositorio, pero el modelo base y el checkpoint de cuantización tienen licencias propias que no se detallan en la información proporcionada; conviene verificarlas antes de uso comercial.
- Requisitos de hardware muy altos (96 GB VRAM + 256 GiB RAM + 260 GB de disco), lo que limita su uso fuera de entornos de servidor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; soporte comunitario inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/yusufefeerg/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ1_M-DSpark-NInfer-v3
- Modelo base (sin censura): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base (GGUF): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Informe de bake del modelo base: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored/blob/7b60ecce700e218b50989e5863c0dc64b075b9a8/bake_report.json
- Runtime NInfer: https://github.com/iamwavecut/ninfer-all/tree/ac56427dc3eea85d9e438581cfc471946e206515
- Archivos de verificación citados en la model card: `benchmark.json`, `overlay.json`, `verification.json`, `lock.json`, `SHA256SUMS`, `serve.sh`, `bench.py`, `long.py`, `rebuild/` (todos dentro del repositorio de Hugging Face)
