# sermonis-ai/Qwen4-35B-A3B-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-mtp es una cuantizacion mixta de precision del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario sermonis-ai. El modelo base es un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) con 35B parametros totales y 3B activos, desarrollado por el equipo Qwen. Esta version concreta esta empaquetada en formato MLX para su ejecucion en Apple Silicon y aplica el esquema de cuantizacion oQ4e, que combina precision mixta guiada por sensibilidad con una recalibracion por minimos cuadrados ponderados de escalas y sesgos.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE vision-lenguaje de 35B en equipos con memoria unificada de 96 GiB, algo imposible con los pesos en BF16. El checkpoint incluye el backbone de lenguaje, una tabla de embeddings n-gram de 20.48B parametros, el codificador visual de 27 capas y una cabeza nativa de prediccion multi-token (MTP) de 0.859B parametros. El tamaño total del checkpoint es de 32.80 GiB (35.22 GB), con una media efectiva de 4.958 bits por peso para el conjunto completo.

La model card reporta mediciones reales sobre un M2 Max con 96 GiB de memoria unificada usando oMLX 0.8.5, incluyendo tasas de decodificacion, aceptacion del borrador MTP y pruebas de equivalencia greedy frente a la version sin MTP. Es, por tanto, una ficha con datos de rendimiento verificables en hardware de consumo, algo poco habitual en modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje; backbone con Gated DeltaNet, Qwen Sparse Attention (QSA) y flujos residuales con compuerta; codificador visual de 27 capas |
| Parametros totales | 56.823.261.843 (segun safetensors); el modelo base se describe como 35B totales, 3B activos |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e mixta: affine 8-bit grupo 64 (501 modulos), affine 8-bit grupo 128 (123 modulos), affine 6-bit grupo 64 (1 modulo), affine 4-bit grupo 32 (128 modulos de la tabla n-gram); media efectiva 4.797 bits/peso en el backbone y 4.958 bits/peso en el checkpoint completo |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 32.80 GiB en 128 shards para la tabla n-gram |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE vision-lenguaje que combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuerta. Incluye un codificador visual de 27 capas y una cabeza nativa de prediccion multi-token (MTP) de una capa y 0.859B parametros, que permite decodificacion especulativa. Ademas incorpora una tabla de embeddings n-gram de 20.48B parametros, lo que explica que el recuento real de parametros en safetensors (56.8B) supere ampliamente los 35B nominales del modelo base.

Esta version concreta no reentrena el modelo: aplica una cuantizacion oQ4e con precision mixta guiada por sensibilidad, calibrada con una matriz de importancia de 1024 muestras por 512 tokens y un reajuste por minimos cuadrados ponderados de la escala y el sesgo de cada grupo. La tabla n-gram se cuantiza a 4 bits con grupo 32 en 128 shards, fuera del presupuesto de bits residente, y puede mantenerse en SSD mediante la opcion SSD N-gram Offload de oMLX. El codificador visual permanece en BF16 sin cuantizar (333 tensores). La calidad frente al checkpoint BF16 original, medida en el mismo runtime MLX, pasa de PPL 11.380 a 11.206 (-1.53%) con una KL media de 0.04211 nats sobre 9 fragmentos reservados.

## Capacidades

- Generacion de texto y razonamiento, con controles de esfuerzo de razonamiento (`reasoning_effort`) en cuatro niveles: `xhigh`, `high`, `low` y `off`.
- Comprension de imagen y texto (pipeline image-text-to-text) mediante el codificador visual de 27 capas.
- Decodificacion especulativa nativa mediante la cabeza MTP, con profundidades configurables (adaptive, depth1, depth2, depth3).
- Soporte de tool calling y function calling, segun la model card (menciona el serving de tool-calls).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tokenizador de referencia Qwen4Tokenizer con vocabulario de 248320; tokenizador rapido de compatibilidad con vocabulario de 248044.
- Plantilla de chat que preserva `<|im_start|>` / `<|im_end|>` y las instrucciones de `reasoning_effort`.

## Casos de uso

- Asistente multimodal local en Apple Silicon: el checkpoint cabe en 32.80 GiB y, con SSD N-gram Offload, reduce el uso residente a 20.88 GiB, lo que permite desplegarlo en un M2 Max de 96 GiB para tareas de descripcion de imagenes y dialogo.
- Serving de un solo flujo con baja latencia: con MTP en profundidad 2 se alcanzan 58.22 tok/s de decodificacion y 228.5 tok/s de prefill en M2 Max, adecuado para asistentes interactivos donde prima la latencia por peticion.
- Serving concurrente de 4 a 8 flujos: con MTP desactivado se obtienen 110.96 tok/s agregados a 4x y 129.79 tok/s a 8x, util para APIs internas con varios usuarios simultaneos.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o formularios en flujos de automatizacion documental.
- Integracion en pipelines de agentes con tool calling: la plantilla de chat preserva las instrucciones de esfuerzo de razonamiento, lo que permite ajustar el coste computacional segun la etapa del agente (niveles `low` para pasos simples, `high` o `xhigh` para planificacion).
- Evaluacion y comparacion de tecnicas de cuantizacion: la model card documenta paridad estructural y divergencias greedy frente a `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, lo que lo convierte en una referencia util para estudiar el impacto de la calibracion oQe.
- Prototipado de decodificacion especulativa: las tablas de aceptacion del borrador MTP (75.6% en adaptive, 88.2% en depth1, 74.8% en depth2, 65.6% en depth3) permiten validar estrategias de decodificacion en hardware de consumo.

## Benchmarks y rendimiento

Mediciones sobre M2 Max, 96 GiB de memoria unificada, oMLX 0.8.5 (HEAD-4acaf21). MTP con decodificacion greedy (temperatura 0), 5 prompts por 512 tokens.

| Brazo MTP | Decode tok/s | End-to-end tok/s | Prefill tok/s |
|---|---|---|---|
| off | 44.92 | 43.61 | 202.3 |
| adaptive | 53.52 | 52.27 | 206.7 |
| depth1 | 55.78 | 54.44 | 218.2 |
| depth2 | 58.22 | 56.86 | 228.5 |
| depth3 | 53.30 | 52.12 | 215.6 |

| Brazo MTP | Aceptados/borrador | Aceptacion | Tokens/ciclo |
|---|---|---|---|
| adaptive | 2665/3527 | 75.6% | 2.33 |
| depth1 | 2322/2633 | 88.2% | 2.02 |
| depth2 | 2886/3857 | 74.8% | 2.49 |
| depth3 | 3020/4605 | 65.6% | 2.64 |

| Brazo MTP | Prompts exactos | Divergencias por empate | Divergencias no por empate | Veredicto |
|---|---|---|---|---|
| adaptive | 5/5 | 0 | 0 | PASS |
| depth2 | 5/5 | 0 | 0 | PASS |

| Brazo MTP | Concurrencia | tok/s agregados | Decode tok/s por peticion |
|---|---|---|---|
| off | 1x | 49.84 | 50.67 |
| off | 2x | 73.45 | 38.11 |
| off | 4x | 110.96 | 28.81 |
| off | 8x | 129.79 | 17.00 |
| depth2 | 1x | 68.96 | 70.95 |
| depth2 | 2x | 81.06 | 43.80 |
| depth2 | 4x | 86.94 | 22.97 |
| depth2 | 8x | 97.43 | 12.94 |

Calidad frente al BF16 original: PPL 11.380 -> 11.206 (-1.53%), KL media de 0.04211 nats sobre 9 fragmentos reservados. Comparacion con `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`: paridad estructural PASS (mismo plan de 753 modulos y 32.797 GiB), con acuerdo greedy 0/5 prompts identicos a temperatura 0; decode de referencia 46.11 tok/s (MTP off) y 56.76 tok/s (MTP on).

## Requisitos de hardware

- Memoria en MLX con la tabla n-gram en memoria (por defecto): 32.80 GiB medidos con `mx.get_active_memory()` tras un forward; el cache KV y los buffers de runtime se suman a esa cifra.
- Memoria en MLX con SSD N-gram Offload activado (`qwen4_ple_ssd_offload`): 20.88 GiB, manteniendo en SSD los aproximadamente 12.8 GB de la tabla n-gram.
- Hardware de referencia: Apple Silicon con memoria unificada; las mediciones se realizaron en un M2 Max de 96 GiB. No se han publicado mediciones en otras GPU (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en equipos Apple con memoria unificada suficiente para 32.80 GiB mas cache KV, o en configuracion con offload a partir de 20.88 GiB.
- Despliegue: oMLX 0.8.5 o superior con Trust Remote Code habilitado; la model card solo documenta `omlx serve`.
- Throughput y latencia: ver la tabla de benchmarks; recomendacion del autor para M2 Max de 96 GiB: MTP activado en profundidad 2 para un solo flujo (+29.6% de decode) y MTP desactivado para serving de 4 a 8 flujos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas de rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-mtp (este) | 35B totales, 3B activos | no disponible | MLX safetensors, 32.80 GiB | apache-2.0 | 58.22 tok/s decode con MTP depth2 en M2 Max; PPL 11.206 |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 35B totales, 3B activos | no disponible | MLX safetensors, 32.797 GiB | no disponible | 56.76 tok/s con MTP, 46.11 tok/s sin MTP; mismo plan de bits |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, 3B activos | no disponible | safetensors BF16 | apache-2.0 | PPL 11.380; requiere memoria muy superior al no estar cuantizado |

## Limitaciones y advertencias

- Requiere Trust Remote Code: el repositorio incluye ficheros Python de tokenizador, codificador de chat y procesador (`tokenization_qwen4.py`, `encoding_qwen4.py`, `processing_qwen4.py`) que se ejecutan al cargar el modelo.
- El tokenizador remoto importa `xgrammar` dentro de `init_xgrammar()`; es necesario instalar oMLX con soporte de xgrammar o proporcionar un stub de importacion si solo se usa texto, vision o tool calls.
- El checkpoint no incluye pesos en BF16 ni GGUF; esta atado al runtime MLX y no es directamente utilizable en vLLM, llama.cpp, Ollama o TGI.
- La tabla n-gram de aproximadamente 12.8 GB eleva el uso de memoria; sin SSD N-gram Offload el consumo residente medido es de 32.80 GiB, al que hay que sumar cache KV y buffers.
- El acuerdo greedy con el checkpoint de referencia `mlx-community` es de 0/5 prompts identicos a temperatura 0; las divergencias se atribuyen a calibraciones oQe independientes, no a errores estructurales.
- La recomendacion de MTP en profundidad 2 esta medida solo en M2 Max de 96 GiB; el autor advierte de que debe remedirse en otros chips antes de reutilizar la configuracion.
- A alta concurrencia el MTP penaliza: 86.94 tok/s agregados a 4x frente a 110.96 sin MTP, y 97.43 frente a 129.79 a 8x.
- No se dispone de informacion sobre sesgos, tasas de alucinacion, cobertura idiomatica ni longitud de contexto en la informacion proporcionada.
- La licencia apache-2.0 del checkpoint no exime de verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/sermonis-ai/Qwen4-35B-A3B-oQ4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de referencia: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
