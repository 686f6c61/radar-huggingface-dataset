# sahilgaund0310/nexus-gen0-exp1b

## Resumen

NEXUS Gen-0 v0.1 (`Exp-1b`) es un transformer decoder-only causal de 17.465.088 parametros (~17,47 M) entrenado desde cero en PyTorch por sahilgaund0310 como proyecto personal de ingenieria open source. Se distribuye en formato ONNX (FP32 con cache KV explicita) y esta disenado para ejecutarse directamente en el navegador mediante ONNX Runtime Web sobre WASM SIMD monohilo, sin servidor de inferencia ni API externa. El modelo no parte de pesos preentrenados: todas las inicializaciones son aleatorias (`std=0.02`).

El interes actual es mas metodologico que funcional. El autor publica de forma inusualmente detallada todos los hashes, manifiestos de corpus y cifras de perdida por etapa, lo que convierte al modelo en un caso de estudio de trazabilidad de entrenamiento, exportacion a ONNX y validacion de paridad numerica entre Python y navegador (8/8 coincidencias exactas en generacion greedy). La ventana de contexto esta limitada a 512 tokens y el propio autor advierte de que el modelo no debe usarse como asistente general.

Con 54 descargas y 0 likes en el momento de la consulta, y una licencia declarada como `mixed-upstream-unverified`, el modelo debe considerarse un artefacto experimental y educativo, no una base para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (`nexus-20m`) |
| Parametros totales | 17.465.088 (~17,47 M), embeddings ligados (*weight tying*) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 512 tokens (maximo de la codificacion posicional aprendida) |
| Tipos de cuantizacion | FP32 (exportacion ONNX sin cuantizar); no se documentan otras variantes |
| Idiomas soportados | Ingles (etiqueta `en` en la model card); rendimiento no verificado |
| Licencia | `mixed-upstream-unverified` (licencia `other`, estado legal de redistribucion no verificado) |
| Formato de pesos | ONNX FP32 con cache KV explicita (`past_key_0..7` / `past_value_0..7`) |

Datos adicionales: 8 capas, 6 cabezas de atencion, `head_dim=64`, `d_model=384`, `d_ff=1536`, activacion GELU, pre-norm `LayerNorm`, `bias=true`, tokenizer ByteLevel BPE propio con `vocab_size=8000`. Tamano del repositorio: 0,1 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only convencional, sin innovaciones estructurales como MoE, SSM ni atencion lineal. Usa embeddings posicionales aprendidos acotados a 512 posiciones y comparte matriz entre la entrada y la cabeza de salida. El tokenizer es un ByteLevel BPE entrenado especificamente para el proyecto, con tokens especiales `<|pad|>=0`, `<|unk|>=1`, `<|bos|>=2` y `<|eos|>=3`, y un formato de prompt de un solo turno: `Question: {question}\nAnswer:`.

El entrenamiento consta de dos etapas en Google Colab sobre Tesla T4 a precision `torch.float16`. La etapa 1 (pretraining, `nexus-20m-stem-main`) se ejecuto durante 18.000 pasos, equivalentes a 294.912.000 tokens vistos, sobre 52.012 documentos de entrenamiento (54.104.334 tokens unicos) y 2.743 documentos de validacion (2.750.819 tokens) sin solapamiento exacto; la mejor perdida de validacion fue 2,9604 con perplejidad de 19,30. El corpus combina `HuggingFaceTB/cosmopedia`, `HuggingFaceFW/fineweb-edu`, `HuggingFaceTB/smoltalk` y `openai/gsm8k`.

La etapa 2 (SFT, `exp1b_curated_sft_run`) partio del mejor checkpoint de la etapa 1 y duro 2.000 pasos sobre 11.329 filas y 1.545.540 tokens supervisados. La mezcla fue 49,65 % de `smoltalk` (`smol-magpie-ultra`), 36,41 % de `gsm8k` y 13,93 % de reutilizacion de datos `stem_replay`. En un split de validacion de 515 filas y 68.566 tokens supervisados se obtuvo la mejor perdida de 1,7529 (perplejidad 5,7712). Sobre los mismos 2.750.464 tokens de validacion de la etapa 1, la perplejidad subio a 31,99, evaluacion explicita de olvido catastrófico frente al 19,30 anterior. No se documenta RLHF, DPO ni ninguna otra fase de alineamiento posterior.

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy y cache KV explicita, ejecutable en el navegador.
- Respuesta a preguntas en formato de un solo turno (`Question: ... Answer:`); no hay soporte de conversacion multi-turno.
- Capacidad aritmetica de varios pasos: practicamente nula segun la propia evaluacion del autor (0/100 soluciones genuinas).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo agente: no disponible.
- Capacidades multilingues: no verificadas; el entrenamiento y las etiquetas son en ingles.
- Capacidades multimodales (vision, audio): no disponibles.
- Ejecucion offline en navegador con ONNX Runtime Web 1.31.1, WASM SIMD monohilo, sin necesidad de cabeceras COOP/COEP ni `SharedArrayBuffer`.

## Casos de uso

- Evaluacion de inference en navegador: el modelo sirve para reproducir un pipeline completo PyTorch -> ONNX -> ONNX Runtime Web y comprobar paridad numerica con la implementacion de referencia; el autor documenta 8/8 coincidencias exactas en decodificacion greedy.
- Educacion sobre transformers desde cero: con 17,47 M de parametros y arquitectura explicita (8 capas, 6 cabezas, `d_model=384`), es viable seguir una implementacion completa y analizar perdida y perplejidad por etapa sin infraestructura pesada.
- Taller de trazabilidad de datasets: los hashes de manifiesto de corpus, hashes SHA-256 de checkpoints y conteos de solapamiento permiten ensenar auditoria de datos de entrenamiento y reproduccion de splits.
- Prototipado de demos web que no pueden llamar a APIs externas: el modelo corre integramente en el cliente, lo que resulta util para pruebas de interfaz, medicion de latencia en worker y gestion de cancelacion de generacion (max_new_tokens, `<|eos|>` o cancelacion del usuario).
- Investigacion sobre olvido durante el SFT: los datos publicados de la etapa 1 frente a la etapa 2 (perplejidad 19,30 -> 31,99 en validacion identica) permiten estudiar el efecto del ajuste en un modelo diminuto.
- Validacion de flujos de exportacion ONNX de cache KV: las entradas y salidas `past_key_i` / `past_value_i` y `present_key_i` / `present_value_i` sirven como referencia para implementar cache KV en otros modelos exportados.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| GSM8K test (`[:100]`, `T=0.0`, `rep=1.0`, `max_new_tokens=192`) | 2/100 aciertos exactos, confirmados como coincidencias accidentales; 0/100 soluciones genuinas | `repeat_4gram = 0.5078`, tasa de finalizacion con EOS = 0,66 |
| Rendimiento en navegador (Chrome 159 escritorio, SIMD WASM monohilo) | ~41-56 tok/s; 55,57 tok/s con 64 tokens, 41,29 tok/s con 128 tokens, 42,18 tok/s con tope de 192 y 171 hasta EOS | Paridad 8/8 con generacion Python greedy |

No se han publicado resultados de benchmarks adicionales en la informacion disponible (MMLU, HumanEval ni otros).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 17,47 M de parametros en FP32, los pesos ocupan del orden de 70 MB, mas la cache KV, muy por debajo de la capacidad de cualquier GPU consumer.
- GPU recomendadas: no se documentan; el entrenamiento se realizo en una Tesla T4 de Google Colab.
- GPU consumer: el modelo cabe en cualquier GPU consumer y en CPU; el objetivo declarado es ejecucion en navegador sobre WASM SIMD.
- Opciones de despliegue: ONNX Runtime Web 1.31.1 en un Web Worker con `numThreads = 1` y `simd = true`; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 41-56 tokens/s medidos en Chrome 159 de escritorio; sin pruebas en Firefox o Safari de escritorio ni en dispositivos moviles (iOS Safari, Android Chrome).
- Restriccion de secuencia: `prompt_tokens + max_new_tokens` limitado estrictamente a 512 tokens, sin truncado silencioso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEXUS Gen-0 v0.1 (`Exp-1b`) | 17,47 M | 512 | GSM8K test[:100]: 0/100 genuinos | `other` / `mixed-upstream-unverified` | ONNX, Hugging Face, 54 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de modelos comparables del mismo orden de tamano en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo no es un asistente de proposito general y no debe usarse para respuestas factuales, consejo medico, legal o financiero, tareas de programacion ni calculos matematicos.
- Aritmetica multi-paso practicamente inexistente: 0/100 soluciones genuinas en GSM8K test[:100], con una tasa de repeticion de 4-gramas de 0,5078.
- Solo soporta un turno: los turnos previos nunca se introducen en el prompt, por lo que no hay conversacion contextual.
- Contexto maximo de 512 tokens, muy limitado para documentos o dialogos largos.
- Olvido catastrófico documentado tras el SFT: perplejidad en validacion identica de la etapa 1 empeora de 19,30 a 31,99.
- Riesgo de alucinacion alto y de generacion repetitiva con un modelo de este tamano y con 19,30 de perplejidad base.
- Idiomas soportados: solo ingles declarado; sin evaluacion en castellano.
- Licencia `other` con nombre `mixed-upstream-unverified`: el propio autor indica que el estado legal de redistribucion de los pesos es `UNVERIFIED` y que la model card no acredita autorizacion legal formal. Antes de cualquier uso comercial debe revisarse `docs/THIRD_PARTY_NOTICES.md`, por los terminos de los datasets upstream (`cosmopedia`, `fineweb-edu`, `smoltalk`, `gsm8k`).
- Rendimiento en navegador verificado unicamente en Chrome 159 de escritorio; sin pruebas en Firefox, Safari ni moviles. El pico de memoria RSS del worker WASM no es medible con las APIs estandar del heap de JavaScript.
- Proyecto experimental y personal, sin garantias de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahilgaund0310/nexus-gen0-exp1b
- Repositorio fuente: https://github.com/sahil-gaund03/nexus-llm
- Frontend en vivo (pesos aun no habilitados): https://nexus-llm.sahilgaund42.workers.dev/
- Data card: https://github.com/sahil-gaund03/nexus-llm/blob/main/docs/DATA_CARD.md
- Third-party notices: https://github.com/sahil-gaund03/nexus-llm/blob/main/docs/THIRD_PARTY_NOTICES.md
- Registro de publicacion independiente: https://github.com/sahil-gaund03/nexus-llm/blob/main/docs/GEN0_INDEPENDENT_RELEASE_RECORD.md
- Datasets referenciados: `HuggingFaceTB/cosmopedia`, `HuggingFaceFW/fineweb-edu`, `HuggingFaceTB/smoltalk`, `openai/gsm8k`
- Articulo referenciado en las etiquetas: arXiv 2502.02737 (no verificada su relacion con este modelo en la informacion disponible)
