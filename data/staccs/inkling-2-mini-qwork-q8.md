# staccs/Inkling-2-Mini-QWork-Q8

## Resumen

Inkling-2-Mini-QWork-Q8 es una cuantización en Q8_0 del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario staccs. Se trata de un modelo de generación de texto de aproximadamente 26.070 millones de parámetros (según los pesos en safetensors del modelo base), distribuido en formato GGUF de 27,82 GB y empaquetado junto con un grafo ONNX fusionado y utilidades para Windows x64. La particularidad de esta publicación no es el modelo en sí, sino el conjunto de artefactos que la acompañan: circuitos de consenso de proof-of-work (QWork/1), verificación SHA-256 integrada en los pesos, un kernel Lean 4 para validación de trazas y binarios nativos para Windows (demonio, CLI, minero ROCm).

El modelo resuelve, según su autor, el problema de la verificabilidad de las respuestas de un LLM: en lugar de confiar en la fluidez del texto generado, propone que las afirmaciones queden respaldadas por "warrants" criptográficos (`derived[]`) que un kernel compilado puede comprobar. El modelo base no se modifica (0 bits base alterados), y los circuitos de consenso se añaden como tensores adicionales (`qwork.v1.blk.*`) en shards de potencia de dos.

Es relevante ahora porque combina dos tendencias: la inferencia local de modelos de ~26B en cuantización de 8 bits para estaciones de trabajo de 64-128 GB de VRAM/memoria unificada, y la experimentación con mecanismos de proof-of-work y trazabilidad criptográfica aplicados a la salida de modelos generativos. La licencia es Apache 2.0 y el pipeline declarado es text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Inkling-2-Mini); shards adicionales de consenso QWork/1 (gated-MLP de 24 capas con activaciones binarias) |
| Parametros totales | 26.070.385.152 (26,07 B, dato de safetensors del modelo base) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (esta edición); IQ4_NL (edición hermana); ONNX fusionado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0, 27,82 GB), ONNX (`actual-merged.onnx`), tabla `qwork.bin` (528 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 26,07 mil millones de parámetros del que no se detallan en la información disponible ni la composición del dataset de entrenamiento, ni el número de tokens, ni si hubo RLHF o DPO. La edición QWork-Q8 no reentrena ni ajusta el modelo: mantiene los pesos base intactos y añade, como tensores empaquetados en el GGUF, los circuitos de consenso `SHA-256` y `QWork/1`. El circuito QWork/1 se describe como un gated-MLP de 24 capas con activaciones binarias que opera sobre una semilla derivada de `SHA256(SHA256(header[0:76] || 0x00000000))`, expandida mediante `xoshiro256**` a un vector INT32 de 1024 dimensiones en {-1, +1}.

La innovación técnica declarada es la inclusión de un verificador compilado (kernel Lean 4 v4.36.0 con nanoda 0.4.17) junto a los circuitos en los pesos, de modo que las afirmaciones del modelo quedan etiquetadas con un warrant (`derived[]` o `derived[S]`) que el nodo puede comprobar antes de aceptar acciones como firma de custodia, gasto o voto. El autor afirma compatibilidad estricta con vLLM, SGLang y Transformers sin modificaciones, y que el minero ROCm 7.2 produce resultados idénticos (0 diffs) a la implementación nativa `qwork.dll` sobre los mismos GGUF.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline text-generation).
- Razonamiento y matemáticas mediados por "axiom packages": conjuntos de axiomas nombrados y hasheados que el modelo puede citar.
- Emisión de trazas verificables: cada afirmación puede etiquetarse con `derived[]` o `derived[S]`, y el kernel Lean 4 comprueba la validez de la derivación.
- Verificación criptográfica en el propio grafo: SHA-256 y QWork/1 ejecutados sobre los pesos, con recibos `[QWORK_RECEIPT v=1 ...]` verificables por nodos externos.
- Tool calling y acciones con juicio adjunto: gasto, firma de custodia, gossip de voto y actos de posición game-theoretic requieren un warrant previo en el mismo stream.
- Inferencia 100% local sin APIs en la nube; el minado está desactivado por defecto y solo se activa con `/work PROMPT` o `/mine`.
- Soporte de backend WebGPU (Microsoft PyPI WebGPU EP 0.6.0) y ROCm 7.2 en Windows x64.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Auditoría de aserciones en dominios regulados: el modelo genera una respuesta y adjunta un warrant `derived[S]` que un kernel Lean 4 compila y verifica; un revisor puede aceptar o rechazar la afirmación sin depender de la fluidez del texto. Adecuado porque el verificador es determinista y no aprendido.
- Custodia y firma de transacciones con precondición lógica: el nodo rechaza mover claves si no existe un `derived` previo en el mismo stream que autorice la acción. Útil en pipelines de firma donde se quiere una traza criptográfica de la justificación.
- Investigación en proof-of-work aplicado a LLM: el minero ROCm 7.2 (18.875-20.535 H/s en Radeon 8060S gfx1151) permite experimentar con consenso QWork/1 sobre los mismos pesos del modelo, con resultados bit-idénticos entre Q8_0 e IQ4_NL.
- Despliegue local en estación de trabajo de alta memoria: con 27,82 GB de GGUF Q8_0 y requisitos de 64-128 GB de VRAM/memoria unificada, encaja en workstations AMD o en equipos con memoria unificada grande para chat privado sin salida a red.
- Verificación de trazas en sistemas multi-agente: cada paso de un agente puede etiquetarse con `derived[S]`; si un paso posterior elimina la etiqueta `S`, la traza se considera rota y el orquestador puede abortar. Apropiado para pipelines donde la reproducibilidad del razonamiento es requisito.
- Publicación de mensajes on-chain con autoría de modelo: el autor documenta mensajes de mainnet escritos por el modelo y posts en el grafo Ord Qwencoin; el caso de uso es la emisión de contenido con procedencia criptográfica verificable.
- Formación y demos de "modelo que retira un paso": el autor propone como demo un modelo que retira una afirmación que habría mantenido, lo que sirve para enseñar calibración y verificación en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos numéricos de rendimiento son del minero QWork, no del modelo: 18.875-20.535 H/s en AMD Radeon 8060S (gfx1151) con ROCm 7.2, frente a 13,2 H/s con 8 workers de CPU (factor 1.430x-1.556x), y 0 diffs contra `qwork.dll`. También se menciona una verificación en vivo con salida exacta `42` en Q8 sobre Radeon 8060S, sin más contexto.

## Requisitos de hardware

- VRAM/memoria estimada: 64-128 GB de VRAM o memoria unificada según el autor; el GGUF Q8_0 pesa 27,82 GB y el repo completo 34,0 GB.
- GPU recomendadas: estaciones de trabajo AMD con ROCm 7.2 (probado en Radeon 8060S, gfx1151); el autor menciona workstations de 128 GB. No se detallan modelos NVIDIA concretos.
- GPU de consumo: no se confirma que quepa en GPU de consumo de 24 GB; el tamaño del GGUF y los requisitos declarados apuntan a equipos de gama alta o memoria unificada grande.
- Opciones de despliegue: llama.cpp (formato GGUF), ONNX Runtime con WebGPU EP 0.6.0, vLLM, SGLang y Transformers (compatibilidad estricta declarada); lanzador `backends/windows-x64-webgpu/launch_inkling_windows.py` para Windows x64.
- Latencia y throughput del modelo: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-QWork-Q8 (esta ficha) | 26,07 B | no disponible | Q8_0, ONNX | Apache 2.0 | Incluye circuitos QWork/1 y verificador Lean 4 |
| staccs/Inkling-2-Mini-QWork-IQ4 | no disponible (mismo base) | no disponible | IQ4_NL | Apache 2.0 | Edición ligera para Apple Silicon (18 GB, Macs de 24-36 GB) |
| thinkingmachines/Inkling-2-Mini | 26,07 B | no disponible | pesos originales | no disponible | Modelo base sin circuitos de consenso |

No se dispone de datos de benchmarks para establecer una comparación de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo base no ha sido evaluado en benchmarks en la información disponible; no hay evidencia publicada de calidad en MMLU, HumanEval, GSM8K ni similares.
- Los binarios nativos de Windows (`qwencoind.exe`, `qwencoin-cli.exe`, `qsha.dll`, `qwork.dll`, `ord.exe` 0.29.1, `hashfund.exe`) se distribuyen sin firma (`NotSigned`), lo que supone un riesgo de integridad si no se verifica el hash SHA-256 declarado.
- El modelo card incluye afirmaciones criptográficas y de consenso (recibos QWork/1, mainnet Qwencoin, Ordinals) que no han sido validadas de forma independiente en la información disponible; conviene tratarlas como propuestas del autor.
- El minado está desactivado por defecto, pero activarlo consume GPU de forma intensiva; el autor advierte que el shard no guarda claves y que el nodo rechaza acciones sin warrant, lo que implica que un fallo del verificador bloquea la operación.
- La longitud de contexto y los idiomas soportados no están declarados; no se puede garantizar comportamiento multilingüe ni conversaciones de contexto largo.
- Riesgo de alucinación inherente al modelo base; el mecanismo de warrants mitiga la confianza en afirmaciones, pero no elimina errores en la generación de texto libre.
- Licencia Apache 2.0 permite uso comercial, pero los componentes adicionales (kernel Lean 4, binarios de terceros como `ord.exe`) pueden tener sus propias licencias no detalladas.
- Los requisitos de 64-128 GB de VRAM/memoria unificada limitan el despliegue a hardware de gama alta; no es apto para GPU de consumo estándar.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Inkling-2-Mini-QWork-Q8
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Edición IQ4 hermana: https://huggingface.co/staccs/Inkling-2-Mini-QWork-IQ4
- Colección Inkling-2-Mini x QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork
