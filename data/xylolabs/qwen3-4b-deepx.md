# Xylolabs/Qwen3-4B-DEEPX

## Resumen

Qwen3-4B-DEEPX es un empaquetado en formato DXNN v9 con cuantizacion INT8 del modelo Qwen/Qwen3-4B, orientado a la inferencia en el acelerador NPU DEEPX DX-M1. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a DEEPX Co., Ltd., y se distribuye bajo licencia Apache 2.0 heredada del modelo base. El repositorio ocupa 10,3 GB e incluye el pack de pesos, los grafos compilados y los directorios de prefill necesarios para ejecutar el modelo con el runtime abierto `dx-open-runtime`.

El modelo resuelve el problema de desplegar un LLM de 4.000 millones de parametros en hardware de borde con NPU dedicada, algo que ni los runtimes habituales (llama.cpp, vLLM) ni las GPU de consumo cubren de forma nativa. La cuantizacion a INT8 reduce la huella a 3,76 GiB en decodificacion (7,16 GiB con prefill de secuencia 16), lo que permite ejecutar el modelo completo en un modulo M.2 DX-M1.

Su relevancia radica en que demuestra un flujo completo de compilacion y ejecucion para un modelo de la familia Qwen3 en un NPU de borde, con metricas de fidelidad frente al modelo original (KL de 0,00959 en WikiText-2, equivalente al 96,5 % de coincidencia) y una tasa de decodificacion de 7,94 tokens por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen/Qwen3-4B) |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea `--ctx 512`) |
| Tipos de cuantizacion | INT8 (formato DXNN v9) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN v9 (pack + grafos compilados para DX-M1) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion INT8 del Qwen3-4B original, compilada al formato propietario DXNN v9 para el NPU DEEPX DX-M1. No se ha entrenado desde cero: los pesos proceden de la revision `1cfa9a720891` del repositorio oficial de Qwen y se transforman mediante un proceso de cuantizacion (los tags del repositorio mencionan `tensix-bfp-gptq`, lo que sugiere una cuantizacion post-entrenamiento basada en GPTQ con representacion de punto flotante de bloque). El pack incluye grafos separados para decodificacion y para prefill con secuencia 16 (`prefill_s16`).

La innovacion tecnica principal no esta en el modelo sino en el pipeline de despliegue: el runtime `dx-open-runtime` (escrito en Rust, con binario `dx_open_llm`) ejecuta el pack sobre el NPU DX-M1 en formato M.2, con soporte de prefill y decodificacion greedy. Las metricas de fidelidad publicadas (KL de 0,00959 en WikiText-2 y 0,01233 en chat, con 29/33 aciertos en la comprobacion de respuestas) cuantifican la degradacion introducida por la cuantizacion INT8 frente al modelo original.

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy (el benchmark emplea 128 tokens de entrada y 128 de salida).
- Razonamiento y conocimiento general heredados de Qwen3-4B (no se documentan capacidades especificas en la model card).
- Ejecucion en NPU de borde DEEPX DX-M1 mediante el runtime `dx_open_llm`.
- Soporte de prefill por lotes de secuencia 16 (`prefill_s16`) para reducir el tiempo hasta el primer token.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidades multilingues: no disponibles en la model card (el modelo base Qwen3-4B es multilingue, pero no se detalla en este empaquetado).

## Casos de uso

- Inferencia en dispositivos de borde sin GPU: el modelo cabe en 3,76 GiB de huella en decodificacion, por lo que puede ejecutarse en un modulo M.2 DX-M1 integrado en equipos industriales, kioscos o sistemas embebidos donde no hay espacio ni presupuesto para una GPU dedicada.
- Asistentes locales con requisitos de privacidad: al ejecutarse integramente en el NPU local, los datos del usuario no salen del dispositivo, lo que resulta adecuado para entornos sanitarios, legales o industriales con restricciones de confidencialidad.
- Procesamiento de documentos en el borde: con un contexto de al menos 512 tokens (segun el ejemplo de uso) y prefill optimizado, el modelo puede resumir o clasificar fragmentos de documentos en un dispositivo autonomo.
- Prototipado de pipelines de IA en NPU: el repositorio incluye el runtime y los grafos compilados, lo que permite a desarrolladores evaluar el rendimiento real de Qwen3-4B sobre DX-M1 antes de comprometerse con un despliegue mayor.
- Generacion de texto en tiempo casi real para aplicaciones de baja concurrencia: con 7,94 tokens por segundo y un TTFT de 1.434,4 ms, es viable para interfaces conversacionales de un solo usuario donde la latencia de un segundo es aceptable.
- Validacion de cuantizacion INT8: las metricas de KL y la comprobacion de respuestas (29/33) permiten usar este pack como referencia para comparar la calidad de otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos sobre DEEPX DX-M1 M.2 con `dx_open_llm`, `dxm1-open 3.2.2`, 128 tokens de entrada y 128 de salida en modo greedy, mediana de 10 ejecuciones:

| Metrica | Valor |
|---|---|
| Huella (decodificacion) | 3,76 GiB |
| Huella (con prefill S = 16) | 7,16 GiB |
| TTFT | 1.434,4 ms |
| Decodificacion | 7,94 tok/s (125,90 ms/tok) |
| WikiText-2 KL | 0,00959 (96,5 %) |
| Chat KL | 0,01233 (95,2 %) |
| Answer check | 29/33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas KL y la comprobacion de respuestas miden la fidelidad frente al modelo base, no el rendimiento absoluto en tareas.

## Requisitos de hardware

- VRAM/huella: 3,76 GiB en decodificacion y 7,16 GiB con prefill de secuencia 16, segun las metricas del autor.
- Hardware objetivo: NPU DEEPX DX-M1 en formato M.2. No se documenta ejecucion en GPU (A100, H100, RTX 4090) ni en CPU.
- No cabe en GPU de consumo en el sentido habitual: el formato DXNN v9 es especifico del NPU DX-M1 y no es compatible con CUDA ni con llama.cpp.
- Despliegue: runtime `dx-open-runtime` (Rust), binario `dx_open_llm`, compilado con `cargo build --release`. El ejemplo de uso emplea `--threads 6`, `--fast` y `--fast-math`.
- Latencia y throughput: TTFT de 1.434,4 ms y 7,94 tok/s en decodificacion sobre DX-M1 M.2 (mediana de 10 ejecuciones).
- Descarga: `huggingface-cli download Xylolabs/Qwen3-4B-DEEPX --local-dir qwen3-4b-dxm1` (repositorio de 10,3 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-4B-DEEPX | 4.000 M (INT8) | No disponible | DXNN v9 | Apache 2.0 | NPU DEEPX DX-M1 |
| Qwen/Qwen3-4B (original) | 4.000 M (BF16) | No disponible en esta ficha | Safetensors | Apache 2.0 | GPU/CPU genericos |
| Cuantizaciones GGUF de Qwen3-4B | 4.000 M (Q4/Q8) | No disponible en esta ficha | GGUF | Apache 2.0 | CPU/GPU via llama.cpp |

La comparativa se limita al mismo modelo base en distintos formatos, ya que no se dispone de datos de otros empaquetados para NPU DX-M1 en la informacion proporcionada. Frente al Qwen3-4B original en BF16, este pack reduce la huella a 3,76 GiB y habilita ejecucion en NPU de borde, a costa de una degradacion medida de aproximadamente 3,5-4,8 puntos porcentuales en fidelidad (KL) y de quedar restringido al hardware DX-M1.

## Limitaciones y advertencias

- Restriccion de hardware: el formato DXNN v9 solo funciona en el NPU DEEPX DX-M1 con el runtime `dx-open-runtime`; no es portable a GPU, CPU ni a otros NPU.
- Fidelidad reducida por cuantizacion: la KL de 0,00959 en WikiText-2 y de 0,01233 en chat indica una degradacion medible frente al modelo original, y la comprobacion de respuestas es de 29/33.
- Rendimiento limitado: 7,94 tok/s en decodificacion restringe el uso a aplicaciones de baja concurrencia o un solo usuario.
- Contexto: no se documenta la longitud maxima de contexto soportada por el pack; el ejemplo de uso emplea `--ctx 512`, por lo que no debe asumirse el contexto completo de Qwen3-4B.
- Idiomas: no se detallan los idiomas soportados en la model card.
- Licencia: los pesos mantienen la licencia Apache 2.0 del modelo base; los cambios de empaquetado se describen en el archivo NOTICE del repositorio.
- Proyecto comunitario: no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de dicha empresa.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinacion especificas en la informacion disponible; al derivar de Qwen3-4B, hereda los riesgos habituales de un LLM de 4.000 millones de parametros.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las fechas de creacion y actualizacion son de diciembre de 2026, lo que indica un proyecto reciente y sin validacion comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- Runtime abierto: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio de cuantizacion (referenciado en los assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face)
- Manifiesto: MANIFEST.json (en el repositorio de Hugging Face)
