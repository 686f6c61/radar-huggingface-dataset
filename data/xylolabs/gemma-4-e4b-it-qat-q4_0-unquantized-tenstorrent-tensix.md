# Xylolabs/gemma-4-E4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix

## Resumen

`Xylolabs/gemma-4-E4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix` es una exportación cuantizada de `google/gemma-4-E4B-it-qat-q4_0-unquantized`, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante la librería `ttnn`/`tt-metal` y el runner propio `tensix-runner` (v0.2.0 o superior). El modelo base es la variante instruct de Gemma 4 en su checkpoint cuantizado con QAT q4_0 (quantization-aware training), con pipeline `any-to-any`, es decir, entrada y salida multimodal (texto, imagen y audio), en un tamaño E4B.

El problema que resuelve no es la calidad del modelo en sí, sino la portabilidad hardware: los NPUs Tensix no ejecutan cuantizaciones de punto flotante arbitrarias de forma nativa, así que Xylolabs reformatea los pesos de atención y MLP a `bfloat8_b` empaquetado en tiles, manteniendo en `bf16` las cabeceras, embeddings y torres de visión y audio. El resultado ocupa 12,268 GB en disco y reporta una pérdida mínima frente al original: KL medio de 0,0014 y top-1 del 98,41 %.

Es relevante porque ofrece una vía concreta de servir Gemma 4 multimodal en Blackhole p300c con cifras de rendimiento publicadas: hasta 60,84 tok/s de decode sostenido en un chip, 78,44 tok/s en dos chips y 3.074 tok/s de prefill en configuración de un solo chip. El proyecto es un trabajo comunitario independiente, no afiliado a Tenstorrent, publicado bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (`any-to-any`) heredada del base Gemma 4 E4B; pesos de atencion y MLP en `bfloat8_b` empaquetado en tiles Tensix, resto en `bf16` |
| Parametros totales | No disponible explicitamente; la nomenclatura E4B corresponde a la clase E4B de Gemma 4 (tamano exacto no publicado en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la ficha; los benchmarks reportan pruebas con prompts de 4.096 tokens (d4096) |
| Tipos de cuantizacion | `bfloat8_b` block-floating-point (formato nativo Tensix para atencion y MLP); `bf16` para cabeza, embeddings, torres de audio y vision; base entrenado con QAT `q4_0` |
| Idiomas soportados | Ingles (`en`) y coreano (`ko`) segun los tags del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` en `transformers`; carpeta `bfp8-packed/` con tiles Tensix; se puede desempaquetar a `bf16` con `python -m tensix_bfp.packed unpack` (repo `tensix-bfp-gptq`) |

Datos adicionales del repositorio: ID `Xylolabs/gemma-4-E4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix`, 12,3 GB de repositorio, 0 descargas y 0 likes en el momento de la consulta, creado el 29 de noviembre de 2026 y actualizado el 24 de diciembre de 2026. Requiere `tensix-runner` v0.2.0 o superior.

## Arquitectura y entrenamiento

La arquitectura de red es la del modelo base `google/gemma-4-E4B-it-qat-q4_0-unquantized`: un transformer multimodal con torres de vision y audio, del que no se detallan en la informacion disponible el numero de capas, dimensiones de atencion, esquema de atencion ni presupuesto de entrenamiento (tokens, composicion del corpus, fases de RLHF/DPO). El checkpoint original fue entrenado con QAT en configuracion `q4_0`, lo que reduce la degradacion cuando los pesos se cuantizan posteriormente.

La innovacion de esta exportacion es el reformateo a block-floating-point: los pesos de atencion y MLP se convierten a `bfloat8_b` (bloques de 8 bits con exponente compartido) y se empaquetan en tiles compatibles con `ttnn 0.83.0`, mientras que las capas sensibles a precision (embeddings, cabeza de salida y torres multimodales) permanecen en `bf16`. Xylolabs informa una fidelidad numerica alta: coincidencia exacta con `transformers` en 32 de 32 tokens greedy con 1, 2 y 4 chips, y PCC minimo por capa de 0,999945. El paquete `tensix-bfp-gptq` proporciona las utilidades de empaquetado y desempaquetado, y el repositorio incluye un `NOTICE` con el listado de cambios respecto al modelo base.

## Capacidades

- Generacion de texto multimodal `any-to-any`: acepta texto, imagen y audio y produce texto, segun el pipeline declarado y las banderas `--image` y `--audio` del runner.
- Razonamiento y generacion de codigo y matematicas: capacidades propias de la familia instruct de Gemma 4, si bien no hay evaluaciones publicadas en esta ficha.
- Soporte multilingue limitado a ingles y coreano segun los metadatos del repositorio; no se acredita castellano.
- Ejecucion sobre NPUs Tensix en configuraciones de 1, 2 y 4 chips con paralelismo tensorial (TP2 y TP4 con `FABRIC_1D_RING`).
- Decode trazado con `--kernels` (`tensix-runner`) y modo greedy reproducible frente a `transformers`.
- Soporte de tool calling y de agentes: no se documenta en la informacion disponible, aunque la variante `-it` del base suele estar alineada para instrucciones.
- Capacidades de modo pensamiento (thinking): no disponible en la ficha.

## Casos de uso

- Inferencia en borde sobre NPU Tenstorrent: desplegar un modelo multimodal de 12,3 GB en Blackhole p300c consumiendo 66,2 W a 1 chip y 60,84 tok/s sostenidos, util para estaciones de trabajo o appliances con presupuesto termico y energetico restringido.
- Servicio de preguntas y respuestas sobre imagenes en entornos off-grid: la bandera `--image` permite procesar capturas o fotografias junto con el texto de la consulta sin depender de GPUs NVIDIA.
- Transcripcion y analisis de audio con salida textual: `--audio` habilita pipelines de resumen de grabaciones o clasificacion de contenido hablado en ingles y coreano.
- Experimentacion con cuantizacion block-floating-point: el par de repositorios `tensix-bfp-gptq` y `tensix-runner` permite reproducir la conversion, desempaquetar a `bf16` y comparar perdida (KL 0,0014) frente al modelo original de Google.
- Evaluacion de escalado tensorial: TP2 alcanza 78,44 tok/s y TP4 77,82 tok/s, por lo que los equipos pueden medir la eficiencia marginal de anadir chips antes de invertir en un TT-QuietBox completo.
- Prototipado agente: la tarjeta propone integrar el comando de descarga en un agente de programacion, lo que permite automatizar la puesta en marcha de demos de inferencia bajo demanda.
- Benchmark energetico comparado: con 1,088 J/token a 1 chip y 2,460 J/token a 4 chips, sirve para estudios de eficiencia frente a GPUs consumer en modelos de la misma clase.

## Benchmarks y rendimiento

Rendimiento medido en chips Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode plano, `--kernels` trazado, `ttnn 0.83.0`, fuente de `tensix-runner` del 15/12/2026 para 1 chip y del 18/12/2026 para TP2 y TP4):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 1 | 3.074,91 | 53,77 | 52,63 | 60,84 | 66,2 | 1,088 |
| `bfp8-packed/` | 2 | 4.235,38 | 69,97 | 68,20 | 78,44 | 112,8 | 1,438 |
| `bfp8-packed/` | 4 | 2.866,94 | 68,26 | 68,15 | 77,82 | 191,4 | 2,460 |

Metricas de calidad de la conversion (carpeta `bfp8-packed/`, 12,268 GB):

| Metrica | Valor |
|---|---|
| KL medio frente al base | 0,0014 |
| Top-1 coincidencia (%) | 98,41 |
| Coincidencia greedy con `transformers` | 32/32 tokens en 1, 2 y 4 chips |
| PCC minimo por capa | 0,999945 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: no aplica como VRAM; el despliegue es sobre NPU Tensix. El repositorio ocupa 12,3 GB y la carpeta `bfp8-packed/` 12,268 GB, por lo que se necesita memoria de dispositivo equivalida o transferencia entre host y NPU.
- Hardware objetivo documentado: Tenstorrent Blackhole p300c (1, 2 o 4 chips, TT-QuietBox 2 con TDP de 180 W); la tarjeta menciona compatibilidad de linea Wormhole via las librerias de Tenstorrent.
- GPU consumer: no es la via soportada. No es una exportacion GGUF ni un modelo para RTX 4090 sin reconvertir; el uso se hace con `tensix-runner` y `ttnn`.
- Opciones de despliegue: `tensix-runner` v0.2.0 o posterior (`tensix-runner run <carpeta> "prompt"`), descarga con `hf download ... --include "bfp8-packed/*"`, y desempaquetado a `bf16` con `python -m tensix_bfp.packed unpack`. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta exportacion.
- Latencia y throughput: prefill de 2.866 a 4.235 tok/s segun numero de chips; decode de 52,63 a 78,44 tok/s; coste energetico de 1,088 a 2,460 J/token segun configuracion.

## Comparativa con modelos similares

| Aspecto | Xylolabs Gemma 4 E4B Tenstorrent Tensix | `google/gemma-4-E4B-it-qat-q4_0-unquantized` | Otras exportaciones de Gemma 4 E4B (GGUF, vLLM) |
|---|---|---|---|
| Autor | Xylolabs (comunidad) | Google | Distintos autores |
| Formato | Tiles Tensix `bfloat8_b` + `bf16` (safetensors) | Pesos originales sin reformatear | GGUF, FP16/BF16 safetensors |
| Tamano | 12,268 GB | No disponible en esta ficha | No disponible |
| Hardware objetivo | NPU Tenstorrent Blackhole/Wormhole | GPU NVIDIA/AMD, CPU | GPU consumer (GGUF), servidores GPU |
| Calidad reportada | KL 0,0014 y top-1 98,41 % frente al base | Referencia | No disponible |
| Licencia | Apache 2.0 | Apache 2.0, segun el repositorio base declarado | Depende del empaquetado |
| Disponibilidad | Repositorio con 0 descargas en la consulta | Modelo publico de Google | Amplia, no cuantificada |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada; la unica comparativa cuantitativa publicada es la fidelidad de la conversion frente al modelo base.

## Limitaciones y advertencias

- Cobertura idiomatica limitada: los metadatos declaran unicamente `en` y `ko`; no se acredita castellano ni otros idiomas, por lo que el uso en produccion en espanol requiere evaluacion previa.
- Riesgo de alucinacion: no se publican evaluaciones de factualidad o de seguridad en esta ficha; el modelo no ha sido auditado en este repositorio.
- Dependencia fuerte del ecosistema Tenstorrent: requiere `ttnn 0.83.0` y `tensix-runner` v0.2.0 o superior; no es ejecutable en GPU consumer sin reconvertir a otro formato.
- Rendimiento no monotonico con el numero de chips: la configuracion TP4 (77,82 tok/s y 2,460 J/token) rinde peor en prefill y en energia que TP2 (78,44 tok/s y 1,438 J/token), asi que escalar a cuatro chips no compensa en este caso de uso.
- La ficha del modelo no documenta longitud de contexto maxima, esquema de atencion ni soporte explicito de tool calling, de modo que no deben asumirse en produccion.
- Restricciones de licencia: Apache 2.0 en este repositorio, pero conviene verificar los terminos del modelo base de Google antes de uso comercial, ya que la ficha referencia `google/gemma-4-E4B-it-qat-q4_0-unquantized`.
- Marcas registradas: proyecto comunitario independiente; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc., sin afiliacion ni respaldo declarado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy nuevo (creado en noviembre de 2026), sin validacion de terceros mas alla de las cifras del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Runner: https://github.com/XylolabsInc/tensix-runner
- Utilidades de cuantizacion block-floating-point: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-qat-q4_0-unquantized-tenstorrent-tensix/
- Benchmarks completos: `BENCHMARKS.md` dentro del repositorio de Hugging Face
