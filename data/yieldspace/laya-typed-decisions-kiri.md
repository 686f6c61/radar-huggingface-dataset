# yieldspace/laya-typed-decisions-kiri

## Resumen

`yieldspace/laya-typed-decisions-kiri` es un bundle optimizado para el runtime KIRI del modelo de clasificación de texto `convaiinnovations/laya-typed-decisions`. El original combina un encoder ModernBERT-large (arquitectura de 421M de parámetros, según la model card) con una cabeza de decisión de dos capas Pre-LN, un scorer y una cabeza act/escalate. Este repositorio no entrena un modelo nuevo: redistribuye los pesos cuantizados a W4 y empaquetados como `kiri_graph.json` + `model.safetensors` para su ejecución multiplataforma.

La relevancia del bundle está en el despliegue: reduce el tamaño de los pesos de 804 MB (FP16) a 218 MB (3,7 veces menos) manteniendo capas críticas (`scorer.*`, `act_head.*`, `type_emb`) fuera de la cuantización, y define un arena estática de 53,3 MB para la función `decide` con `max_seq_len=1024` y hasta 32 marcadores. El runtime KIRI (WebGPU, WASM SIMD128, C/C++20, Rust y Python solo con NumPy) permite ejecutarlo en navegador y en entornos sin dependencias pesadas, algo poco habitual en modelos de 400M+ parámetros.

El pipeline declarado es `text-classification` y el idioma soportado es únicamente inglés. El modelo no genera texto libre: produce decisiones tipadas y puntuaciones de acción/escalado sobre entradas tokenizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT-large + cabeza de decision Pre-LN de 2 capas + scorer + cabeza act/escalate |
| Parametros totales | 217.910.019 (pesos completos, metadatos del Hub); la model card indica 421M para el modelo base sin cuantizar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens en la funcion `decide` (arena estatica); no disponible el maximo del modelo base |
| Tipos de cuantizacion | W4 simetrica con `group_size=64` y fusion de hermanos; FP16 en el modelo original |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors + `kiri_graph.json` (bundle KIRI Runtime) |

## Arquitectura y entrenamiento

El modelo base emplea un encoder ModernBERT-large (aproximadamente 421M de parámetros según la model card) con una cabeza de decisión de dos capas Pre-LN, un scorer y una cabeza `act/escalate`. La tarea es clasificación de texto con decisiones tipadas: el modelo emite una clase o tipo de decisión junto con puntuaciones para acciones y escalado. El bundle KIRI mantiene las capas `scorer.*`, `act_head.*` y `type_emb` en precisión protegida y cuantiza el resto de los pesos a W4 simétrico con `group_size=64`, aplicando fusión de tensores hermanos para reducir el tamaño a 218 MB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO o qué dataset específico se usó para el ajuste de la cabeza de decisión. Tampoco se documentan innovaciones técnicas del entrenamiento más allá de la optimización de despliegue (cuantización W4, arena estática de 53,3 MB y definición de dos funciones, `decide` y `act_score`, con `preferred_backend: "auto"`).

## Capacidades

- Clasificación de texto con decisiones tipadas mediante la función `decide` (entradas: `input_ids`, `full_bias`, `slide_bias`, `qtype`, `marker_idx`).
- Puntuación de acciones y escalado mediante la función `act_score`.
- Procesamiento de secuencias de hasta 1024 tokens con hasta 32 marcadores en la ruta optimizada.
- Ejecución multiplataforma: WebGPU y WASM SIMD128 en navegador, y bindings en C/C++20, Rust y Python con NumPy.
- No soporta generación de texto libre, tool calling, agentes, visión, audio ni modo razonamiento (thinking): el pipeline es exclusivamente de clasificación.
- Multilingüismo: no disponible; solo inglés.

## Casos de uso

- Enrutado de decisiones en navegador: el bundle se carga con `KiriBundleSession.load` sobre WebGPU/WASM y clasifica entradas de usuario sin backend servidor, usando los 1024 tokens de contexto de la función `decide`.
- Moderación y triaje de contenido en cliente: al ejecutarse en WASM con 218 MB de pesos y 53,3 MB de arena, es viable en dispositivos de escritorio con GPU integrada o dedicada sin enviar datos a un servidor.
- Enrutado de conversaciones en atención al cliente: el modelo clasifica el tipo de decisión y la puntuación de escalado (`act/escalate`) para derivar tickets a un humano o a un flujo automatizado.
- Clasificación por lotes en Python sin dependencias pesadas: usando `BundleSession.load` con NumPy y dispositivo `auto` en pipelines de datos donde no se quiere instalar PyTorch.
- Integración en aplicaciones de escritorio en C++20 o Rust: el runtime nativo permite incorporar el clasificador en binarios sin cadena de herramientas de Python.
- Prototipado web y demos interactivas: la carga directa desde el repositorio de Hugging Face vía `resolve/main` facilita probar el clasificador en páginas estáticas sin infraestructura.
- Filtrado previo en pipelines de datos en inglés: clasificar y puntuar entradas antes de enviarlas a modelos generativos de mayor tamaño, aprovechando la ventana de 1024 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de optimización del bundle (tamaño de pesos 804 MB → 218 MB, cuantización W4, arena estática de 53,3 MB) y no incluye cifras de precisión como MMLU, GLUE o F1 en la tarea de clasificación.

## Requisitos de hardware

- VRAM estimada para inferencia: 218 MB de pesos más la arena estática de 53,3 MB en la función `decide`, lo que sitúa el consumo en torno a 300 MB o menos según el backend, sin contar buffers del runtime.
- GPU recomendadas: no hay recomendaciones oficiales; cualquier GPU con WebGPU o con soporte para C/C++20/Rust/WASM SIMD128 es candidata. Por tamaño, es ejecutable en GPUs de gama media y en iGPU recientes.
- Cabe en consumer GPU: sí, con margen amplio; también en la mayoría de iGPU con WebGPU y en CPU mediante WASM SIMD128 o Rust nativo.
- Opciones de despliegue: KIRI Runtime (WebGPU, WASM SIMD128, C/C++20, Rust y Python NumPy). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato del bundle es `kiri_graph.json` + `model.safetensors` y no GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Despliegue |
|---|---|---|---|---|---|
| yieldspace/laya-typed-decisions-kiri | 217,9M (W4) | 1024 tokens en `decide` | Clasificacion de texto / decisiones tipadas | Apache-2.0 | KIRI Runtime (WebGPU, WASM, C++, Rust, Python) |
| convaiinnovations/laya-typed-decisions | Aprox. 421M (FP16) segun model card | No disponible | Clasificacion de texto / decisiones tipadas | No disponible en la informacion proporcionada | Modelo original, sin optimizacion KIRI |
| ModernBERT-large (referencia arquitectonica) | Aprox. 395M | 8192 tokens | Encoder generalista para clasificacion | Apache-2.0 | Transformers, ONNX, etc. |

No hay datos de rendimiento publicados para realizar una comparación cuantitativa de precisión entre estos modelos.

## Limitaciones y advertencias

- Solo soporta inglés: cualquier entrada en otro idioma queda fuera de la distribución declarada.
- No es un modelo generativo: no puede usarse para chat, redacción ni razonamiento libre.
- Riesgo de alucinación: no aplica como tal, pero sí riesgo de clasificaciones erróneas y de calibración incorrecta de las puntuaciones de acción/escalado, no evaluada con benchmarks públicos.
- Sesgos conocidos: no disponible.
- Licencia Apache-2.0: permite uso comercial y modificación, pero exige mantener avisos de atribución y licencia.
- La cuantización W4 puede degradar la precisión respecto al FP16; las capas `scorer.*`, `act_head.*` y `type_emb` están protegidas, pero el resto no. No se publica una comparación de precisión W4 frente a FP16.
- El contexto en la función `decide` está limitado a 1024 tokens y 32 marcadores; entradas más largas requerirán truncado o segmentación.
- Licencia y términos del modelo base: la información proporcionada no detalla la licencia de `convaiinnovations/laya-typed-decisions`; conviene verificarla antes de producción.
- El repositorio figura con 0 descargas y 0 likes y se creó el 2027-01-01; no hay evidencia comunitaria de validación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yieldspace/laya-typed-decisions-kiri
- Modelo base: https://huggingface.co/convaiinnovations/laya-typed-decisions
- KIRI Runtime: https://github.com/yieldspace/kiri-runtime
