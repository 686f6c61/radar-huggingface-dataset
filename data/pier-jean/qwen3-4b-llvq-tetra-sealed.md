# Pier-Jean/Qwen3-4B-LLVQ-Tetra-sealed

## Resumen

Qwen3-4B-LLVQ-Tetra-sealed es una versión cuantizada a muy baja precisión del modelo Qwen3-4B de Alibaba, publicada por el desarrollador independiente Pier-Jean. El modelo comprime los pesos originales a 2,73 bits por parámetro mediante una combinación de códigos sobre el retículo de Leech Λ₂₄ (esquema Tetra) y matrices int4, empaquetando todo el modelo en un único fichero de 1,42 GB que incluye el embedding. El objetivo es permitir la ejecución de un modelo de 4B parámetros en hardware con recursos muy limitados, manteniendo un rendimiento razonable en tareas de lenguaje.

La característica diferencial es que el fichero no está pensado para `transformers`, sino para el motor propio en Rust del autor (`llvq`), que incluye un kernel CUDA fusionado capaz de decodificar y multiplicar los pesos en una sola pasada sin materializarlos en memoria. El autor publica este fichero "sellado" con su SHA-256 porque es el que se usa para replicar las mediciones del paper asociado. Existe una versión hermana en safetensors para su uso con `transformers`.

El modelo está orientado a investigación en cuantización extrema y a despliegues en entornos con VRAM muy ajustada. Su licencia Apache 2.0 y su reducido tamaño lo hacen atractivo para experimentación, aunque la pérdida de calidad frente a FP16 es medible y significativa en tareas de razonamiento matemático.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B) con pesos cuantizados mediante retículo de Leech Λ₂₄ (Tetra) e int4 |
| Parámetros totales | 4B (modelo base Qwen3-4B); 2,73 bits por parámetro en esta versión |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantización | Tetra (48 bits por bloque de 24 pesos, una escala por fila), int4 con grupos de 128 y de 64, f16 para normas |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | binario propietario `.bin` para el motor llvq (no safetensors, no GGUF); versión safetensors disponible en repo hermano |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B, un transformer decoder-only de 4B parámetros. Sobre él se aplica un esquema de cuantización post-entrenamiento (PTQ) que combina dos técnicas: por un lado, 168 de las 252 proyecciones se almacenan como códigos sobre el retículo de Leech Λ₂₄ con el esquema Tetra, usando 48 bits por bloque de 24 pesos y una escala por fila, dejando una pequeña cola sin cuantizar. Por otro, las proyecciones `v_proj` y `o_proj` de todas las capas, `down_proj` de las capas 12 a 23 y el embedding (atado a la cabeza de salida) se almacenan en int4 con grupos de 128 y 64 respectivamente. Las normas y los tensores no tocados por el cuantizador permanecen en f16.

Los códigos Tetra se ajustaron con correcciones de estilo GPTQ sobre 131.072 tokens de DCLM-edu. Posteriormente se reentrenaron las escalas de cada fila de pesos contra el modelo FP16 con los códigos congelados. El autor documenta la evolución del MMLU en cada paso: 57,95 con los códigos Tetra e int4 en `v_proj`; 61,11 tras reentrenar las escalas por fila; y 63,37 al añadir int4 en `o_proj`, `down_proj` de las capas 12 a 23 y embedding de 4 bits. La innovación técnica principal es el kernel CUDA fusionado que decodifica y multiplica en una sola pasada, evitando materializar los pesos en memoria.

## Capacidades

- Generación de texto en inglés.
- Razonamiento y resolución de problemas matemáticos (GSM8K), con calidad degradada respecto a FP16.
- Conocimiento general y respuesta a preguntas de opción múltiple (MMLU).
- Modo "thinking" del modelo base Qwen3 (la plantilla de chat se usa con el bloque de pensamiento vacío en las evaluaciones).
- Compatibilidad con el motor llvq en CUDA (kernel fusionado) y en Metal (reconstrucción densa).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Investigación en cuantización extrema: el fichero sirve para replicar las mediciones del paper del autor, ya que publica su SHA-256 y permite verificar bytes exactos. Adecuado para grupos que estudian límites de compresión a menos de 3 bits por parámetro.
- Despliegue en GPU de consumo con VRAM muy limitada: con 1,38 GB de pesos en GPU, el modelo cabe en tarjetas de gama baja donde un 4B en FP16 (8,04 GB) no entraría, permitiendo inferencia local de un modelo de 4B.
- Evaluación comparativa de esquemas de cuantización: útil como referencia frente a AWQ w4g128 (5,30 bits/parámetro) o IQ2_XXS (2,48 bits/parámetro) en estudios de compromiso calidad/tamaño.
- Prototipado de motores de inferencia: el formato binario y el kernel fusionado permiten probar pipelines de decodificación sin materializar pesos, útil para desarrolladores de runtimes.
- Generación de texto en inglés con requisitos de memoria mínimos: tareas de completado o resumen donde la pérdida de ~6,8 puntos de MMLU sea aceptable a cambio de reducir el peso a una sexta parte.
- Experimentación en Apple Silicon: la ruta Metal con reconstrucción densa permite ejecutar el modelo en Mac, aunque el camino fusionado Metal aún rechaza este fichero por el límite de `d_in` 8192 frente a los 9728 de `down_proj`.

## Benchmarks y rendimiento

| Métrica | Este fichero | FP16 | AWQ w4g128 | IQ2_XXS |
|---|---|---|---|---|
| Bits por parámetro (modelo completo) | 2,73 | 16,00 | 5,30 | 2,48 |
| Bytes de pesos | 1,38 GB | 8,04 GB | 2,67 GB | 1,25 GB |
| Decodificación, batch 1 (tok/s) | 113,8 (motor propio) | 83,1 (vLLM) | 200,5 (vLLM) | 312,9 (llama.cpp) |
| MMLU, 5-shot, 14.042 preguntas | 63,37 | 70,14 | 68,14 | 39,78 |
| GSM8K, zero-shot, 1.319 problemas | 82,49 | 92,12 | 89,01 | no evaluado |
| Perplejidad WikiText-2 | 12,58 | 12,24 | 13,52 | no evaluado |

El autor reporta que, emparejado en las mismas preguntas con intervalos del 95 %, el modelo está 6,77 puntos MMLU [6,05; 7,50] y 9,63 puntos GSM8K [7,69; 11,57] por debajo de FP16, y frente a AWQ 4,76 [4,02; 5,49] y 6,52 [4,39; 8,65]. En GSM8K comete un 17,5 % de errores frente al 7,9 % de FP16. Las velocidades se miden en motores distintos, por lo que el autor advierte que no son directamente comparables. Los ficheros hermanos de 8B y 14B alcanzan 69,58 y 75,66 en MMLU y 88,63 y 92,04 en GSM8K respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,38 GB solo de pesos en GPU; el total dependerá de la caché KV y del contexto.
- GPU recomendadas: NVIDIA L40S es la usada en las mediciones; cualquier GPU NVIDIA con soporte CUDA para el kernel fusionado.
- Cabe en GPU de consumo: sí, con 1,38 GB de pesos es viable en tarjetas con 4-8 GB de VRAM, aunque no se especifican modelos concretos.
- Opciones de despliegue: motor llvq en Rust con features `cuda` (kernel fusionado) o `metal` (reconstrucción densa); no compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible. Para `transformers` debe usarse el repo hermano en safetensors.
- Latencia y throughput: 113,8 tok/s en decodificación batch 1 con el motor propio en una L40S, mediana de cinco rondas con 256 tokens greedy.
- Limitación en Apple Silicon: la ruta fusionada Metal rechaza este fichero porque `tv_q4_metal` se detiene en `d_in` 8192 y `down_proj` es 9728; el lector Python en safetensors no tiene ese límite.

## Comparativa con modelos similares

| Modelo | Parámetros | Bits/parámetro | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-LLVQ-Tetra-sealed | 4B | 2,73 | 63,37 | 82,49 | apache-2.0 | HF, motor llvq |
| Qwen3-4B FP16 | 4B | 16,00 | 70,14 | 92,12 | apache-2.0 | HF, transformers/vLLM |
| Qwen3-4B AWQ w4g128 | 4B | 5,30 | 68,14 | 89,01 | apache-2.0 | HF, vLLM |
| Qwen3-4B IQ2_XXS | 4B | 2,48 | 39,78 | no evaluado | apache-2.0 | llama.cpp |

Frente a IQ2_XXS, el esquema Tetra ofrece una ventaja muy notable en MMLU (63,37 frente a 39,78) con un tamaño ligeramente superior. Frente a AWQ, sacrifica unos 4,8 puntos de MMLU y 6,5 de GSM8K a cambio de reducir el peso de 2,67 GB a 1,38 GB.

## Limitaciones y advertencias

- Pérdida de calidad medible: 6,77 puntos MMLU y 9,63 puntos GSM8K por debajo de FP16 en las mismas preguntas; en GSM8K el porcentaje de errores sube del 7,9 % al 17,5 %.
- Idiomas: solo se declara inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Compatibilidad restringida: el fichero `.bin` no funciona con `transformers`, vLLM, llama.cpp ni Ollama; requiere el motor llvq. Para `transformers` hay que usar el repo hermano en safetensors.
- Limitación en Metal: la ruta fusionada Metal no soporta este fichero por el límite de `d_in` 8192 frente a `down_proj` de 9728; solo funciona la reconstrucción densa.
- Riesgo de alucinación: heredado del modelo base y potencialmente agravado por la cuantización agresiva, sin datos específicos publicados.
- Sesgos: no se documentan sesgos concretos en la información disponible; se heredan los del modelo base Qwen3-4B.
- Contexto: la longitud de contexto no se especifica en la información proporcionada.
- Uso comercial: la licencia apache-2.0 lo permite, pero la dependencia del motor llvq y la falta de soporte en runtimes estándar pueden complicar un despliegue en producción.
- Madurez: el repositorio tiene 0 descargas y 0 likes, y el modelo está marcado con `inference: false` en la model card, lo que indica que no es un artefacto listo para uso general.

## Enlaces

- Hugging Face: https://huggingface.co/Pier-Jean/Qwen3-4B-LLVQ-Tetra-sealed
- Repo hermano en safetensors: https://huggingface.co/Pier-Jean/Qwen3-4B-LLVQ-Tetra
- Fichero hermano 8B: https://huggingface.co/Pier-Jean/Qwen3-8B-LLVQ-Tetra-sealed
- Fichero hermano 14B: https://huggingface.co/Pier-Jean/Qwen3-14B-LLVQ-Tetra-sealed
- Repositorio del motor llvq: https://github.com/pjmalandrino/llvq
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper 1 (referencia arXiv): arxiv:2609.35465
- Paper 2 (referencia arXiv): arxiv:2603.11021
