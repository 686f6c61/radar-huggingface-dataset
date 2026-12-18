# shardiolabs/gpt-oss-120b-MXFP4-FP8

## Resumen

`shardiolabs/gpt-oss-120b-MXFP4-FP8` es una cuantización derivada del modelo `openai/gpt-oss-120b` de OpenAI, publicada por el usuario shardiolabs bajo licencia Apache-2.0. La conversión mantiene intacta la arquitectura y el tokenizador originales, pero sustituye las 144 matrices de atención Q/K/V/O por FP8 E4M3 con una escala FP32 multiplicativa por canal de salida, mientras que los expertos MXFP4, las escalas E8M0 y los sesgos de experto se conservan en un layout Quark reversible por experto. El resto de componentes (cabeza de salida BF16, embeddings, routers, normas, sinks y otros sesgos) no se modifican.

El interés de esta variante es doble. Por un lado, reduce el peso serializado leído por token de 5,003 GB a 4,049 GB (un 19,076 % menos) según el recuento derivado de formas, lo que en teoría alivia la presión de ancho de banda de memoria durante la decodificación. Por otro, el autor documenta un hallazgo operativo relevante: con carga perezosa por defecto y carga ansiosa por fichero, la inicialización fallaba por fragmentación del asignador de CUDA; la combinación de carga perezosa explícita con `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` permite alcanzar el estado listo sin cambiar los bytes del checkpoint.

La ficha se centra en esta variante cuantizada, no en el modelo base de OpenAI, aunque se referencian los datos del original cuando el autor los aporta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de `openai/gpt-oss-120b` |
| Parámetros totales | 59.498.263.872 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens (receta de servicio probada) |
| Tipos de cuantización | MXFP4 en expertos, FP8 E4M3 en matrices de atención Q/K/V/O, BF16 en cabeza de salida y embeddings |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (28.263 tensores de salida; payload de 64.294.452.864 bytes) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `openai/gpt-oss-120b`: un transformer con mezcla de expertos. Esta variante no reentrena ni hace fine-tuning; es una conversión puramente de pesos. Los expertos MXFP4 originales, sus escalas E8M0 y sus sesgos se preservan en un layout Quark reversible por experto. Las 144 matrices de atención Q/K/V/O se convierten a E4M3 FP8 aplicando una escala FP32 por canal de salida calculada como `max(abs(weight))/448`, con recorte a FP32 positivo mínimo; los pesos se dividen por la escala, se recortan a [-448, 448] y se convierten a E4M3. No hay calibración ni ajuste fino.

El autor reporta una auditoría exhaustiva en CPU sobre 687 tensores de origen y 28.263 tensores de salida: los 216 tensores empaquetados de expertos (peso, escala y sesgo) reconstruyen byte a byte, los tensores retenidos no cambian y los bytes y escalas de atención coinciden con la regla de conversión. La innovación técnica destacable es, por tanto, la preservación reversible de los expertos MXFP4 junto con la cuantización FP8 de la atención, más la receta de carga que evita la fragmentación del asignador de CUDA.

## Capacidades

- Generación de texto conversacional y de código, heredadas del modelo base `openai/gpt-oss-120b`.
- Razonamiento con modo de razonamiento configurable (el autor menciona "low reasoning effort" en las pruebas de generación greedy) y plantilla Harmony original de OpenAI.
- Soporte de tool calling / function calling: la evaluación del autor incluye una suite de herramientas con 30/30 aciertos.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente en la información disponible, aunque el soporte de herramientas y la ventana de 131.072 tokens lo habilitan.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales: no se documentan visión ni audio en esta variante.

## Casos de uso

- Servicio de chat conversacional de largo contexto: con 131.072 tokens de ventana y decodificación sostenida de 31,7 tokens/s a 110k de contexto en la receta del autor, es adecuado para asistentes que mantienen conversaciones o documentos extensos en memoria.
- Generación de código asistida: el modelo base y esta variante puntúan 157/164 en HumanEval según las pruebas del autor, lo que lo hace utilizable en asistentes de programación con integración de herramientas.
- Razonamiento matemático en producción: 239/250 en GSM8K en la evaluación reportada, apto para resolución de problemas aritméticos y de varios pasos con modo de razonamiento de bajo esfuerzo.
- Agentes con tool calling: la suite de herramientas puntúa 30/30, por lo que puede integrarse en pipelines que requieran invocar funciones externas de forma fiable.
- Procesamiento de documentos largos y recuperación: el autor reporta 100/100 en copia estricta y 48/48 observaciones en recuperación para el checkpoint base emparejado, con una regresión menor en esta variante (47/48 observaciones, 143/144 códigos); útil para tareas de extracción y resumen sobre documentos de hasta 111k tokens.
- Despliegue en clústeres con vLLM: la receta probada (vLLM 0.32.0, expertos Marlin MXFP4, FP8 E4M3 KV de 8 GiB, ocho secuencias) ofrece 45,3 tokens/s en decodificación corta c1 y 112,1 tokens/s agregados con c8, adecuado para servicios de inferencia de alta concurrencia.
- Evaluación comparativa de cuantizaciones: al preservar los expertos MXFP4 byte a byte y documentar la conversión de atención, sirve como referencia reproducible para estudios de cuantización FP8 en modelos MoE.

## Benchmarks y rendimiento

El autor publica resultados de velocidad y calidad para esta variante ("Keystone") frente al checkpoint original de OpenAI, ambos con vLLM 0.32, y frente a la receta publicada de OpenAI con vLLM 0.30. Todas las velocidades están en tokens/s; c1 es decodificación tras el primer token, c2/c4/c8 son tokens de finalización totales divididos por el tiempo de ronda. Cada medición es la mediana de tres rondas tras calentamiento, con prompts fijos de chat/código, límite de 512 tokens de finalización y EOS normal.

| Configuración | c1 corto | c2 agregado | c4 agregado | c8 agregado | Decodificación 8k / 32k / 64k / 110k |
|---|---:|---:|---:|---:|---|
| Keystone · vLLM 0.32 | 45,345 | 66,911 | 88,191 | 112,054 | 43,848 / 40,259 / 35,882 / 31,735 |
| OpenAI · vLLM 0.32 | 34,796 | 57,685 | 79,736 | 104,849 | 33,874 / 31,721 / 29,242 / 26,123 |
| OpenAI publicado · vLLM 0.30 | 34,591 | 58,534 | 80,504 | 105,733 | 33,153 / 29,393 / 25,493 / 21,472 |

Las filas emparejadas con vLLM 0.32 usan segmentos expandibles, carga perezosa, contexto de 131.072, ocho secuencias, pool KV FP8 E4M3 de 8 GiB, expertos Marlin, sin drafter, sin caché de prefijos y LMCache desactivado. Las ganancias reportadas son 30,3 % en c1 corto, 6,9 % en c8 agregado y 21,5 % en decodificación a 110k. El barrido de 28 celdas de longitud/concurrencia está en `bench/final-matrix.json`; todas las celdas agregadas emparejadas de la variante son superiores, entre 5,3 % y 29,6 %.

En calidad, ambos checkpoints emparejados puntúan GSM8K 239/250, herramientas 30/30 y HumanEval 157/164, con cero errores HTTP y cero truncamientos. La generación greedy usa bajo esfuerzo de razonamiento, ocho peticiones concurrentes, límite total de 32.768 tokens de salida y registros de tarea fijados. El autor advierte de que esto no constituye equivalencia estadística ni cualificación amplia de capacidades.

Hay una regresión de recuperación: Keystone obtiene 47/48 observaciones y 143/144 códigos frente a 48/48 y 144/144 de OpenAI; el fallo es una de seis peticiones de una línea a 111k (5/6, 17/18 códigos). Ambos superan las seis peticiones de formato original a 111k y 100/100 casos de copia estricta. La receta publicada de vLLM 0.30 es una comparación de configuración de servicio, no solo de versión de motor: tiene caché de prefijos activada y KV automático, no FP8 KV confirmado; su calidad es solo una criba 50/30/50 (GSM8K 48/50, herramientas 30/30, HumanEval 49/50).

## Requisitos de hardware

- Tamaño del repositorio: 64,3 GB; payload de tensor de 64.294.452.864 bytes.
- VRAM estimada para inferencia: no disponible de forma explícita; la receta probada reserva un pool KV FP8 E4M3 de 8 GiB además de los pesos, con memoria disponible observada de 49–51 GB durante las 37 lecturas de shard y un mínimo de 41.606.955.008 bytes hasta alcanzar el estado listo.
- GPU recomendadas: no disponibles en la información; el autor menciona expertos Marlin MXFP4 y FP8 E4M3, lo que implica GPUs con soporte de FP8 (no se especifican modelos concretos).
- ¿Cabe en GPU de consumo? No disponible; el tamaño de pesos y la memoria observada sugieren que no cabe en GPUs de consumo habituales, pero no hay confirmación en la información.
- Opciones de despliegue: vLLM 0.32.0 con lineales densos Quark FP8 y expertos Marlin MXFP4; requiere `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` y carga perezosa de safetensors. El autor indica registrar el motor con `--approve-env PYTORCH_CUDA_ALLOC_CONF` y no eliminar la variable aunque el checkpoint quepa en disco.
- Latencia y throughput: 45,345 tokens/s en decodificación c1 corta, 112,054 tokens/s agregados con c8 y 31,735 tokens/s en decodificación a 110k (Keystone, vLLM 0.32). Tiempo de preparación: 480,64 s para Keystone frente a 529,67 s para OpenAI emparejado; mínimo de MemAvailable de toda la ejecución de 39.686.987.776 bytes frente a 25.940.623.360 bytes.
- Hallazgo de carga: la carga perezosa por defecto y la carga ansiosa por fichero fallaron durante las lecturas de shard antes de la asignación de KV o la captura de grafo, alcanzando la guarda de 3 GiB de memoria disponible (mínimos retenidos de 2.867.150.848 y 1.277.296.640 bytes). La combinación de carga perezosa explícita con segmentos expandibles alcanzó el estado listo sin cambiar los bytes del checkpoint ni los paquetes instalados. El autor interpreta esto como fragmentación del asignador de caché de CUDA, no como una copia viva extra del modelo, aunque la fragmentación no se midió directamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shardiolabs/gpt-oss-120b-MXFP4-FP8 | 59.498.263.872 | 131.072 (receta probada) | GSM8K 239/250, herramientas 30/30, HumanEval 157/164; 45,3 tok/s c1 corto | Apache-2.0 | Hugging Face (74 descargas, 0 likes) |
| openai/gpt-oss-120b | no disponible en la información | no disponible | Mismos resultados de calidad emparejados; 34,8 tok/s c1 corto con vLLM 0.32 | Apache-2.0 (según el derivado) | Hugging Face |
| openai/gpt-oss-120b (receta publicada, vLLM 0.30) | no disponible en la información | no disponible | Criba 50/30/50: GSM8K 48/50, herramientas 30/30, HumanEval 49/50; 34,6 tok/s c1 corto | Apache-2.0 (según el derivado) | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser una cuantización del modelo base, los sesgos del original se heredan, pero no se documentan.
- Riesgo de alucinación: no evaluado específicamente en la información; el autor advierte de que las pruebas de calidad no constituyen una cualificación amplia de capacidades.
- Limitaciones de contexto o idioma: la ventana probada es de 131.072 tokens; los idiomas soportados no están disponibles. Se documenta una regresión de recuperación en una de seis peticiones de una línea a 111k (5/6, 17/18 códigos).
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, siempre que se cumplan las condiciones de la licencia (atribución y aviso de cambios).
- Caveats para producción: la receta requiere vLLM 0.32.0, expertos Marlin MXFP4, lineales densos Quark FP8, `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` y carga perezosa de safetensors; sin esa configuración la inicialización falla por la guarda de memoria. La ejecución desde ruta local está probada, pero el aprovisionamiento desde el Hub en la revisión `628e2ca15177aaea61dfe8cb4fbe1be9737129dc` no se ha ejercitado. Las ganancias de velocidad son observaciones finitas, no cotas de incertidumbre ni afirmaciones universales. El recuento de lecturas por token excluye tráfico de KV, activaciones, padding, reutilización y caché, y no es un ancho de banda medido ni una predicción de velocidad. La comparación con vLLM 0.30 mezcla configuración de servicio y versión de motor, por lo que no debe interpretarse como un experimento aislado de versión. Los tiempos de TTFT de documentos largos repetidos incluyen aciertos de caché y no son comparables con prefill sin caché en 0.32. Se debe usar la plantilla Harmony original y la configuración de razonamiento/herramientas de GPT-OSS.

## Enlaces

- Hugging Face: https://huggingface.co/shardiolabs/gpt-oss-120b-MXFP4-FP8
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Revisión del modelo base citada: `b5c939de8f754692c1647ca79fbf85e8c1e70f8a`
- Revisión de pesos citada: `628e2ca15177aaea61dfe8cb4fbe1be9737129dc`
- Barrido de benchmarks del autor: `bench/final-matrix.json` (referenciado en la model card, sin URL directa en la información)
