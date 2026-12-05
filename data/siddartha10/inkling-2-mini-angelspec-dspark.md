# Siddartha10/Inkling-2-Mini-AngelSpec-DSpark

## Resumen

Inkling-2-Mini AngelSpec DSpark es un modelo borrador (drafter) para decodificación especulativa sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Lo desarrolla el usuario Siddartha10 y se ha entrenado con AngelSpec, el framework de decodificación especulativa de Tencent. Su función no es generar respuestas de forma autónoma, sino proponer tokens candidatos que el modelo base verifica, acelerando la inferencia sin alterar sustancialmente la calidad de las salidas.

El checkpoint se distribuye en el formato DSpark de DeepSeek (`Qwen3DSparkModel`), lo que permite servirlo con vLLM estándar sin parches. Cuenta con 881.970.955 parámetros en safetensors y un repositorio de 3,5 GB. La relevancia actual reside en que reduce de forma medible la latencia de decodificación en un modelo de la familia Qwen3: en una H100, el borrador multiplica por 2,6 la velocidad de decodificación codiciosa en un solo usuario (456 frente a 172 tok/s) y mantiene ganancias de 1,6 a 1,9 veces en documentos largos de 1,5K a 12K tokens.

La versión `main` corresponde a la v2, que añade una tercera etapa de entrenamiento orientada a documentos largos. La v1 sigue disponible como revisión fijable para tráfico exclusivamente de prompts cortos. La licencia es Apache 2.0 y el modelo está pensado para despliegues en producción con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 en formato DSpark (`Qwen3DSparkModel`), modelo borrador para decodificacion especulativa |
| Parametros totales | 881.970.955 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Inkling-2-Mini determina el contexto; se han probado prompts de hasta 12K tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Libreria de inferencia | vLLM (probado con nightly `0.34.1rc1.dev224+g16910e78d`) |
| Dataset de entrenamiento | Siddartha10/inkling-2-mini-selfdistill |
| Tamano del repositorio | 3,5 GB |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa construido sobre la arquitectura Qwen3 y empaquetado en el layout DSpark de DeepSeek. No es un modelo generativo independiente: su salida son propuestas de tokens que el modelo base Inkling-2-Mini verifica en cada paso. Se entrenó con AngelSpec, el framework de Tencent para decodificación especulativa, y el dataset asociado es `Siddartha10/inkling-2-mini-selfdistill`, un conjunto de autodestilación generado a partir del propio modelo base.

La v2 incorpora una tercera etapa de entrenamiento centrada en documentos largos, que mejora la longitud de aceptación (τ) en contextos de 8K y 12K tokens respecto a la v1 (2,45 y 2,33 frente a 2,05 y 2,04). El checkpoint se sirve con `num_speculative_tokens: 7` y el método `dspark` en la configuración de vLLM. La verificación de carga por ID de Hub en un contenedor limpio confirmó que las estadísticas de aceptación coinciden exactamente con las del checkpoint previo a la subida.

## Capacidades

- Aceleración de decodificación especulativa sobre Inkling-2-Mini: propone hasta 7 tokens por paso que el modelo base verifica.
- Compatibilidad con vLLM estándar sin parches, gracias al layout DSpark (`Qwen3DSparkModel`).
- Funcionamiento en decodificación codiciosa y con temperatura 1.0 (406 tok/s con τ 3,24).
- Rendimiento mantenido en cargas concurrentes: 1,67× a 8 peticiones concurrentes y 1,36× a 32.
- Mejora específica en documentos largos de 1,5K a 12K tokens (1,59× a 1,88×).
- Rendimiento destacado en código: 531 tok/s en HumanEval+ y 461 tok/s en MBPP+ (held-out).
- Preservación de la precisión de tareas: +0,69 puntos en el agregado de 1.873 ítems (intervalo de confianza del 95 % [+0,05, +1,28]).
- No soporta de forma nativa la verificación adaptativa por confianza de DSpark en vLLM 0.34.1rc1 para Inkling, con ningún borrador.

## Casos de uso

- Servicio de chat interactivo de baja latencia: con prompts cortos y decodificación codiciosa, el borrador eleva el rendimiento de 172 a 456 tok/s en una H100, lo que reduce de forma directa el tiempo hasta el primer token útil en asistentes conversacionales.
- Resumen de documentos largos: para pasajes de 1,5K a 12K tokens, mantiene ganancias de 1,59× a 1,88×, adecuado para pipelines de resumen sobre libros o informes extensos (el caso de prueba usa libros de PG-19 con la instrucción de resumen detallado).
- Generación de código en producción: alcanza 531 tok/s en HumanEval+ y 461 tok/s en MBPP+ con el mismo harness, por lo que encaja en tareas de autocompletado y generación de funciones donde la latencia de decodificación es crítica.
- Procesamiento de archivos Python largos: con archivos de 3K a 8K tokens sostiene 344 tok/s (τ 3,18), útil en asistentes de revisión de código o generación de tests sobre repositorios reales.
- Despliegue con concurrencia moderada: a 8 peticiones concurrentes ofrece 1.259 tok/s agregados frente a 752 sin borrador (1,67×), apropiado para APIs internas con carga media.
- Evaluación comparativa de borradores: sirve como referencia reproducible para medir el impacto de la decodificación especulativa en un modelo Qwen3 con el mismo harness y controles emparejados.
- Integración en pipelines vLLM existentes: al no requerir parches, se puede activar mediante `speculative_config` en un despliegue ya existente de Inkling-2-Mini, sin cambios en el código de aplicación.

## Benchmarks y rendimiento

Velocidad de decodificación en un solo usuario (c1, tok/s, H100 80 GB, vLLM estándar):

| Configuracion | Sin borrador | v2 (esta) | v1 | Cabecera integrada de Inkling | intuit/Inkling-2-Mini-dspark |
|---|---|---|---|---|---|
| Codiciosa, esfuerzo "low" | 172 | 456 (2,64×) | 468 (2,72×) | 379–387 | 456–460 |
| Codiciosa, esfuerzo por defecto | — | 497 (τ 3,65) | 485 (τ 3,67) | 405 (τ 3,42) | 477 (τ 3,98) |
| Temperatura 1.0 | — | 406 (τ 3,24) | 425 (τ 3,24) | 323 (τ 3,09) | 379 (τ 3,43) |
| Extractos de 1,5K tokens | 170 | 320 (1,88×, τ 2,75) | 321 (τ 2,71) | 270 (τ 2,46) | — |
| Extractos de 8K tokens | 166 | 279 (1,68×, τ 2,45) | 234 (τ 2,05) | 253 (τ 2,29) | 257 (τ 2,35) |
| Extractos de 12K tokens | 165 | 262 (1,59×, τ 2,33) | 227 (τ 2,04) | 239 (τ 2,29) | — |

Codigo (c1, tok/s):

| Prueba | Sin borrador | v2 | v1 | Cabecera integrada |
|---|---|---|---|---|
| HumanEval+ | 173 | 531 | 538 | 461 |
| MBPP+ (held-out) | 173 | 461 | 461 | 393 |
| Archivos Python largos (3–8K tokens) | 170 | 344 (τ 3,18) | 282 (τ 2,78) | 342 (τ 3,58) |

Longitud de aceptación τ (1 + borradores aceptados por paso, 7 borradores, 444 prompts held-out, codiciosa, esfuerzo "low"):

| | MT-Bench | HumanEval | GSM8K | MATH-500 | Todos |
|---|---|---|---|---|---|
| v2 | 2,83 | 3,87 | 4,92 | 4,05 | 3,76 |
| v1 | 2,86 | 3,92 | 4,93 | 4,11 | 3,81 |
| Cabecera integrada | 2,59 | 3,87 | 3,82 | 3,71 | 3,51 |
| intuit | 3,03 | 4,20 | 4,91 | 4,51 | 4,07 |

Concurrencia (tok/s agregados, mediana de 3 repeticiones en caliente): c8 1.259 frente a 752 sin borrador (1,67×); c32 2.807 frente a 2.071 (1,36×, aproximado por variabilidad entre repeticiones).

Calidad preservada (precisión con y sin borrador, codiciosa, emparejada por ítem):

| | Sin borrador | Con v2 | Δ (IC 95 %) | McNemar p |
|---|---|---|---|---|
| GSM8K-Platinum (1.209) | 99,26 % | 99,26 % | 0,0 pt [−0,33, +0,33] | 1,0 |
| MATH-500 (500) | 80,2 % | 81,6 % | +1,4 pt [−0,4, +3,2] | 0,19 |
| HumanEval (164) | 90,2 % | 93,9 % | +3,7 pt [0,0, +7,9] | 0,15 |
| Todos (1.873) | 93,38 % | 94,07 % | +0,69 pt [+0,05, +1,28] | 0,047 |
| EvalPlus HumanEval+/MBPP+ (540) | 84,3 % | 83,5 % | −0,7 pt [−2,6, +0,9] | 0,54 |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,5 GB en safetensors; en inferencia se suma al modelo base Inkling-2-Mini, que debe residir en la misma GPU.
- GPU probada: 1× H100 80 GB, con vLLM nightly `0.34.1rc1.dev224+g16910e78d` e Inkling-2-Mini revisión `c9d0283`.
- GPU consumer: no disponible; no se han publicado pruebas en GPUs de consumo.
- Despliegue: vLLM con `--speculative-config '{"method": "dspark", "model": "Siddartha10/Inkling-2-Mini-AngelSpec-DSpark", "num_speculative_tokens": 7}'`; también mediante la API Python `LLM(..., speculative_config=...)`.
- Latencia y throughput: 456 tok/s en decodificación codiciosa a un usuario (2,64× sobre 172 sin borrador); 1.259 tok/s agregados a 8 peticiones concurrentes y 2.807 tok/s a 32 (aproximado).
- No se documentan requisitos para llama.cpp, Ollama ni TGI; el formato DSpark está orientado a vLLM.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (c1, codiciosa "low") | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini AngelSpec DSpark (v2) | Borrador DSpark | 881,97 M | no disponible | 456 tok/s (τ 3,76 global) | Apache 2.0 | Hugging Face, vLLM estándar |
| Cabecera integrada de Inkling-2-Mini | Borrador nativo | no disponible | no disponible | 379–387 tok/s (τ 3,51 global) | la del modelo base | Integrada en el modelo base |
| intuit/Inkling-2-Mini-dspark | Borrador DSpark | no disponible | no disponible | 456–460 tok/s (τ 4,07 global) | no disponible | Hugging Face |
| Inkling-2-Mini sin borrador | Modelo base | no disponible | no disponible | 172 tok/s | la del modelo base | Hugging Face |

La v2 no supera al borrador de intuit en longitud de aceptación global (3,76 frente a 4,07), pero iguala su velocidad en prompts cortos y mejora a la cabecera integrada en todos los tramos de longitud de prompt probados. Frente a la v1, la v2 cede cerca de un 3 % en prompts cortos y gana en documentos largos.

## Limitaciones y advertencias

- Prompts cortos: la v2 sacrifica alrededor de un 3 % de velocidad en prompts cortos a cambio de mejorar en documentos largos; para tráfico exclusivamente de chat corto conviene fijar `revision: "v1"`.
- Archivos de código largos: la longitud de aceptación es 3,18 frente a 3,58 de la cabecera integrada; la velocidad se mantiene a la par gracias a la cabecera podada.
- Concurrencia alta: las ganancias se reducen, como en toda decodificación especulativa (1,36× a 32 peticiones concurrentes).
- Funciones de vLLM: la verificación adaptativa por confianza de DSpark no está disponible para Inkling en vLLM 0.34.1rc1 con ningún borrador, porque requiere CUDA graphs completos que Inkling no admite.
- No equivalencia bit a bit: la decodificación especulativa en Inkling con vLLM no es idéntica a la decodificación simple con ningún borrador, incluida la cabecera integrada; las salidas codiciosas largas divergen tras unos 80 tokens de media por los cambios en las formas de batch durante la verificación.
- HumanEval+: tanto la v2 (−3,1 pt, p = 0,13) como la cabecera integrada (−4,9 pt, p = 0,06) puntúan por debajo de la decodificación simple; las diferencias se concentran en problemas frágiles (17 de 163 cambian entre ejecuciones).
- Sesgos y alucinaciones: no disponibles en la información proporcionada; al ser un borrador, la calidad final depende del modelo base.
- Idiomas: no disponibles en la información proporcionada.
- Licencia: Apache 2.0, sin restricciones comerciales conocidas; conviene verificar la licencia del modelo base Inkling-2-Mini para uso en producción.
- Sin resultados publicados en GPUs de consumo ni en cuantizaciones distintas de la nativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Siddartha10/Inkling-2-Mini-AngelSpec-DSpark
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de autodestilización: https://huggingface.co/datasets/Siddartha10/inkling-2-mini-selfdistill
- Framework AngelSpec (Tencent): https://github.com/Tencent/AngelSpec
- Borrador alternativo: https://huggingface.co/intuit/Inkling-2-Mini-dspark
- Paper citado (arXiv 2607.05147): https://arxiv.org/abs/2607.05147
- Paper citado (arXiv 2602.06036): https://arxiv.org/abs/2602.06036
