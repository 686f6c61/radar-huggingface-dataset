# ShiWarai/kev-0.8b-rknn

## Resumen
kev-0.8b-rknn es un modelo de decisión (decision-model) derivado de Qwen3.5-0.8B-Base y del adaptador Kev 0.8B, empaquetado en formato RKLLM para su despliegue sobre la NPU del SoC Rockchip RK3588. Su autor, ShiWarai, publica una versión cuantizada w8a8 en la que el backbone lingüístico se ejecuta en la NPU y una cabeza de puntero fp32 (mapas lineales de 1024 a 256 para query y key) puntúa opciones mediante el producto escalar (k(h_opt) · q(h_decide)) / sqrt(256).

La novedad relevante frente a los RKNN convencionales es que el fichero `.rkllm` expone el estado oculto de la última capa de cada token (`RKLLM_INFER_GET_LAST_HIDDEN_LAYER`) en lugar de generar texto: es un modelo de clasificación/selección de opciones con una sola pasada de forward. Se apoya en Qwen3.5-0.8B-Base y su arquitectura Gated DeltaNet, con LoRA fusionada mediante PEFT (`merge_and_unload`), y se orienta a inferencia local en placas RK3588 con la librería raíz en `rlib` `librkllmrt` 2.0.0.

Con 0,8B parámetros, 42 descargas y licencia Apache-2.0, es una propuesta de bajo consumo para decidir entre opciones (rúbricas, etiquetado, selección de acciones) sin coste de decodificación autoregresiva. El propio autor advierte de que el modelo no genera texto y de que la longitud de contexto se fija en tiempo de ejecución en la build 2.0.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con componente Gated DeltaNet (base Qwen3.5-0.8B-Base) y cabeza de puntero de dos mapas lineales 1024 a 256 |
| Parametros totales | 0,8B (según nombre del modelo; dato exacto no disponible) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | Configurable en runtime en la build 2.0.0 (`RKLLMParam.max_context_len`); 16384 en la build 1.3.1 `ctx16384` |
| Tipos de cuantizacion | w8a8 (pesos y activaciones 8 bits, algoritmo `normal`, `optimization_level=0`); cabeza de puntero en fp32 |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | RKLLM (`.rkllm`) para NPU RK3588; cabeza de puntero en NumPy (`.npy`); `tokenizer.json` de Qwen3.5-0.8B-Base |
| Modelo base | jaredpalmer/kev-0.8b sobre Qwen/Qwen3.5-0.8B-Base |
| Libreria | rkllm (RKLLM-Toolkit 2.0.0) |
| Tamano del repo | 5,2 GB |
| Runtime requerido | librkllmrt 2.0.0 (aarch64) para el fichero 2.0.0; librkllmrt 1.3.1 o superior para la build `ctx16384` |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-0.8B-Base, cuyo bloque de atención usa Gated DeltaNet (atención lineal recurrente sin máscara de atención estándar), y le fusiona el adaptador LoRA de jaredpalmer/kev-0.8b mediante `merge_and_unload` de PEFT, exportándose como `Qwen3_5ForCausalLM`. No hay RLHF ni DPO en la documentación disponible; el proceso descrito es una fusión del adaptador, cuantización w8a8 con RKLLM-Toolkit 2.0.0 y una refit de temperatura empírica sobre el conjunto de calibración.

La innovación técnica está en el mecanismo de decisión: en lugar de autogenerar texto, se lee el estado oculto de la última capa de cada token en una única pasada y se calcula una puntuación coseno escalada entre la representación de cada opción y la de la decisión, con dos matrices `(256, 1024)` en fp32. El cálculo de la cabeza de puntero corre en CPU (NumPy); el backbone corre en la NPU usando las tres cores disponibles. Los tokens especiales que el modelo espera son `<|fim_prefix|>`, `<|fim_middle|>`, `<|box_start|>`, `<|box_end|>` y `<|fim_suffix|>`.

## Capacidades
- Selección de opciones y clasificación de texto mediante puntuación de opciones candidatas (no generación libre).
- Decisión tipo rúbrica con etiquetas predefinidas: el autor muestra una rúbrica de 14 comandos para "panda" y argmax sobre `give_paw`.
- Extracción de representaciones por token vía `RKLLM_INFER_GET_LAST_HIDDEN_LAYER`.
- Procesamiento multilingüe (consta `en` y `multilingual`).
- Limpieza de tokens y trabajo con tokens especiales propios (FIM, box).
- No soporta, según la documentación: generación de texto autoregresivo, tool calling, uso como agente o razonamiento multi-paso.
- No es un modelo de visión ni de audio.
- No se documentan capacidades de modo "thinking"; las etiquetas think no aparecen mencionadas en la model card.

## Casos de uso
- Evaluación rúbrica en robótica y control simbólico: en un RK3588 embebido, dada una instrucción del usuario y un conjunto de comandos candidatos (por ejemplo, 14 acciones del panda), el modelo puntúa cada opción con una única pasada y devuelve la acción más probable en unos cientos de milisegundos.
- Enrutamiento de intenciones en asistentes embebidos: se envía la frase del usuario junto a las etiquetas del sistema y se selecciona la intención sin coste de decodificación, lo que reduce latencia frente a un LLM generativo.
- Clasificación de seguridad de prompts: el modelo puntúa cada opción de riesgo (permitir, revisar, bloquear) en una pasada, integrable en un filtro previo a un LLM mayor en el mismo dispositivo.
- Etiquetado de conjuntos de datos offline: ejecución sobre placas RK3588 para asignar categorías a textos cortos con una pasada por ejemplo, liberando GPU y evitando generación de texto.
- Selección de acciones en automatización de calidad: decidir entre alternativas (aprobar, rechazar, escalar) a partir de una descripción textual, con la cabeza de decisión haciendo visible la probabilidad relativa de cada opción.
- Verificación semántica en pipelines de recuperación: puntuar pasajes candidatos frente a una consulta, usando las puntuaciones de la cabeza como re-ranking ligero en el propio SoC.
- Demostración y evaluación en investigación: como caso de estudio de un LLM convertido a decision-model con cabeza externa, permitiendo reproducir la fusión LoRA, calibración y cuantización con los scripts del repo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Acierto en conjunto etiquetado de 24 preguntas (2.0.0, RK3588) | 19/24 (referencia fp32 CPU: 18/24) |
| Coincidencia de argmax con referencia fp32 | 23/24 |
| Prefill en RK3588, fila de 292 tokens, build 2.0.0 en pod | alrededor de 400 ms (~5,5x más rápido que 2.372 ms de la build 1.3.1 en la misma petición) |
| Prefill en RK3588, 292 tokens, runtime 1.3.1, tres cores | 1.674 ms |
| Coste de prefill por token | alrededor de 5,7 ms/token en RK3588 (292 tokens ≈ 1,7 s; 16384 tokens ≈ 90 s) |
| Similitud coseno de logits frente a fp32 CPU (una pregunta, temperatura 1) | 0,983 |
| Referencia PyTorch en CPU sin kernels flash-linear-attention (misma pasada) | 11,2 s |
| Comparativa interna del propio autor con la tabla oficial de Rockchip Qwen3.5-0.8B w8a8 | 588 ms TTFT a 128 tokens (extrapolado ~1,3 s a 292 tokens) |
| Temperatura de la cabeza de puntero | 1,350 en la refit NLL de la placa (publicada en `pointer.json`: 2,351; no cambia ningún argmax; NLL baja de 0,48 a 0,46) |

No hay resultados publicados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware
- Despliegue objetivo: SoC Rockchip RK3588 con NPU (tres cores usadas por la build) y librería `librkllmrt` 2.0.0 aarch64; la build 2.0.0 no carga con el runtime 1.3.1.
- Cabeza de puntero en CPU con NumPy; memoria del buffer de la cabeza: alrededor de 4 KB por token en fp32 (oculta de 1024).
- Repo de 5,2 GB por los ficheros `.rkllm` incluidos; el fichero `kev-0.8b-w8a8-200.rkllm` es el principal.
- No se documenta VRAM para GPU estándar: no disponible. Este modelo no está empaquetado para llama.cpp, Ollama ni vLLM, y el formato `.rkllm` es específico de RKLLM.
- Latencia observada: alrededor de 400 ms en fila de 212 tokens en el pod de pruebas con la build 2.0.0; 1.674 ms de prefill en 292 tokens con runtime 1.3.1.
- Los relojes de NPU, CPU y DDR estaban al máximo durante las medidas; el prefill no es solo limitado por NPU.
- No se documentan estimaciones de throughput en otros modelos de placas ni en GPUs de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kev-0.8b-rknn (este) | 0,8B | configurable en runtime en 2.0.0; 16384 en 1.3.1 | 19/24 en conjunto de 24 preguntas; coseno 0,983 frente a fp32 | apache-2.0 | Hugging Face, formato RKLLM |
| jaredpalmer/kev-0.8b | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face, adaptador y cabeza de puntero |
| Qwen/Qwen3.5-0.8B-Base | 0,8B | no disponible | no disponible salvo tabla oficial de Rockchip (588 ms TTFT a 128 tokens en RK3588 w8a8) | no disponible en la informacion | Hugging Face |
| Qwen3.5-0.8B w8a8 de Rockchip (según tabla citada) | 0,8B | no disponible | 588 ms TTFT a 128 tokens en RK3588 | no disponible en la informacion | Referenciado en la model card |

## Limitaciones y advertencias
- No genera texto: cualquier uso que espere decodificación autoregresiva es inadecuado; el modelo solo puntúa opciones.
- La arquitectura Gated DeltaNet no usa máscara de atención; según el autor, empaquetar varias preguntas en la misma fila de estado hace que las posteriores contaminen el estado recurrente de las anteriores, por lo que hay que enviar una única pregunta por pasada.
- Se deben pasar los token ids con plantilla de chat vacía, `max_new_tokens=0` y `keep_history=0`; si el runtime antepone tokens, hay que desplazar los índices de `<decide>` y `</opt>`.
- El runtime debe ser exactamente `librkllmrt` 2.0.0 para el fichero 2.0.0; mezclar con otras copias de la librería puede impedir la carga.
- La build 1.3.1 tiene una ventana fija de 16384 tokens; las filas más largas no caben. En la build 2.0.0 la ventana se fija en tiempo de ejecución, pero el prefill escala con los tokens y puede acercarse a 90 s en ventanas maximas.
- Riesgo de alucinación y sesgos: no se proporcionan análisis de sesgo ni de robustez; la verificación se limita a un conjunto de 24 preguntas y a una prueba de 292 tokens.
- La refit de temperatura de la placa (1.350) no está aplicada en `pointer.json` publicado (2.351), aunque según el autor no altera los argmax.
- Licencia Apache-2.0, por lo que el uso comercial está permitido en los términos de la licencia; no se detallan restricciones adicionales.
- Los datos de idiomas son `en` y `multilingual`, sin garantías detalladas por idioma.
- El repo pesa 5,2 GB y no incluye `librkllmrt.so`, que hay que obtener aparte desde `airockchip/rknn-llm`.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ShiWarai/kev-0.8b-rknn
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Adaptador Kev: https://huggingface.co/jaredpalmer/kev-0.8b
- Repositorio RKNN-LLM de Rockchip: https://github.com/airockchip/rknn-llm
