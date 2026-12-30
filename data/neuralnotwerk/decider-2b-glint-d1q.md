# NeuralNotwerk/decider-2b-Glint-d1q

## Resumen

decider-2b-Glint-d1q es un paquete de conversión del modelo de decisión clasificatorio Mapika/decider-2b (release v12) a los formatos calibrados `d1q` propios de Glint Decision Server (`gds`), un servidor de inferencia especializado que responde preguntas tipadas (`noul`, `choice`, `score`) sobre un estado. El autor de la redistribución es NeuralNotwerk, y el modelo base pertenece a Mapika. La publicación es de finales de diciembre de 2026 y sustituye a los pesos originales en float por variantes cuantizadas en entero de 8 y 4 bits, FP8 y MXFP8, además de un torre de visión separada sin cuantizar.

El paquete resuelve un problema muy concreto: desplegar un clasificador de decisión de 2B en hardware de matrices enteras (CPU, SYCL de Intel, HIP de AMD, CUDA de NVIDIA, Vulkan, Metal y NPU RK3588) con una degradación de calidad medida frente al modelo en float32. El autor documenta, para cada formato, cuántas de 251 respuestas cambian respecto a la referencia y con qué latencia medida. La relevancia actual es la del despliegue de clasificadores ligeros en entornos heterogéneos sin GPU dedicada: se reportan tasas de hasta 18.827 tokens/s en CUDA (hasta la arquitectura Ada) y 11.262 tokens/s en SYCL.

No se proporcionan datos sobre arquitectura de red, número de parámetros, contexto o idiomas en la model card; lo único que se indica es que el modelo base es de tipo transformer con torre de visión de Qwen3.5-2B-Base y que el tronco contiene 150 matrices mapeadas a 156 lineales enteros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Propietaria del modelo base; no disponible (el tronco tiene 150 matrices mapeadas a 156 lineales enteros; torre de visión de Qwen3.5-2B-Base) |
| Parámetros totales | No disponible (el identificador indica 2B) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 x int8, int4 x int8, int4 x int4 mixto, int4 x int4 completo, FP8 (E4M3), MXFP8 (E4M3 con escala de potencia de dos por 32); la torre de visión no está cuantizada |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (empaquetado `.d1q.safetensors`, solo ejecutable en Glint Decision Server) |
| Tarea / pipeline | text-classification (`decision-model`) |
| Modelo base | Mapika/decider-2b (relación: quantized) |
| Tamaño del repositorio | 24,2 GB |
| Formatos incluidos (peso) | w8a8 2,39 GB; w4a8 1,71 GB; int4 mixto 2,08 GB; int4-all 1,71 GB; fp8 2,39 GB; mxfp8 2,44 GB; vision 663 MB |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura interna del modelo base Mapika/decider-2b ni sobre su proceso de entrenamiento. Lo único documentado por la conversión es que el tronco está compuesto por 150 matrices (almacenadas como 156 lineales enteras) y que incluye secciones diferenciadas denominadas `gdn_out`, `gdn_in`, atención y feed-forward, con capas numeradas de L0 a L23. La torre de visión y el proyector provienen de Qwen3.5-2B-Base y se distribuyen sin cuantizar en `decider-2b.vision.safetensors` (663 MB), necesarios únicamente para entradas con imagen.

La innovación técnica del paquete es el esquema de cuantización calibrado `d1q`. Todas las variantes están calibradas: GPTQ resuelve cada código de peso frente a estadísticas de activación extraídas de peticiones reales, y las escalas de peso salen de una búsqueda sobre esas mismas estadísticas, de modo que ningún peso se redondea directamente. Las entradas enteras usan un factor de paso calibrado por matriz; los formatos en coma flotante derivan el paso de cada fila a partir de su máximo valor en tiempo de ejecución y sus pesos se resuelven contabilizando el ruido que esto introduce. El autor publica métricas de peor ejecución (media, percentil 99 y máximo de las respuestas modificadas de 251) para cada formato, e identifica explícitamente como "fuera de nuestros límites" a `decider-2b-int4-all`.

## Capacidades

- Clasificación de texto y decisión: responde preguntas tipadas sobre un estado en tres formatos de consulta: `noul` (booleana), `choice` (selección) y `score` (puntuación).
- Ejecución en Glint exclusivamente: los pesos `.d1q` solo funcionan dentro del servidor `gds`; no son cargables por transformers, vLLM u otros motores generalistas.
- Aceleración de matrices enteras nativa en CPU (lenta), SYCL de Intel, HIP de AMD, CUDA de NVIDIA hasta Ada (y en Blackwell, aunque sin probar), Vulkan sobre Intel, AMD y NVIDIA, y Metal en Apple.
- Cuantizaciones mixtas selectivas: `int4` combina secciones int4 x int4 (46 % del trabajo de multiplicación, 15 % del archivo) con secciones críticas en int8 x int8 (54 % del trabajo, 36 % del archivo), conservando precisión en capas sensibles.
- Capacidad multimodal de imagen condicionada: requiere cargar `decider-2b.vision.safetensors` con la bandera `--vision`; no está cuantizada.
- Soporte de tipos numéricos de hardware reciente: FP8 nativo en SYCL y CUDA; MXFP8 en SYCL y HIP como nativo con degradación a float16 en CUDA.
- Sin información disponible sobre soporte de tool calling, razonamiento multi-paso, agentes o capacidades multilingües.

## Casos de uso

- Servidor de decisión en CPU sin GPU: `decider-2b-w8a8` ejecuta en CPU a 229 tokens/s con código nativo, lo que permite desplegar un clasificador con paso de decisión en entornos sin acelerador dedicado ni contenedores de ML pesados.
- Clasificación de alto volumen en nodos Intel con SYCL: el formato w8a8 alcanza 11.262 tokens/s en SYCL con solo 2 respuestas alteradas sobre 251, adecuado para filtrar o etiquetar millones de registros por hora.
- Inferencia en clústeres AMD con HIP: w8a8 rinde 12.663 tokens/s en HIP nativo, lo que permite reutilizar flotas de GPU AMD existentes para fuera de línea o scoring masivo.
- Despliegue en CPU/GPU de supervisión con propósito general: w8a8 sobre CUDA y Vulkan alcanza entre 5.233 y 18.827 tokens/s según backend, útil para cabinas de decisión interactivas o análisis por lotes con latencia por paso acotada.
- Sistemas con restricción de memoria: `decider-2b-int4.d1q` y `decider-2b-w4a8.d1q` reducen el archivo a 1,71-2,08 GB (frente a 2,39 GB del w8a8) a costa de dejar 7-9 de 251 respuestas alteradas, lo que hace viable el modelo en estaciones de trabajo de gama media.
- Aplicaciones con GPU Blackwell con jugadas de baja precisión: mxfp8 y fp8 reducen el archivo a 2,39-2,44 GB y pueden multiplicarse como nativos, permitiendo sostenimiento de throughput más alto (el autor, sin embargo, admite no haber probado Blackwell).
- Modo con imagen (requiere `--vision`): se pueden incluir peticiones con imágenes si se sirve el archivo adicional de 663 MB; útil para clasificación multimodal limitada, aunque la torre no está cuantizada.
- Entornos Apple con Metal: w8a8 y fp8 pueden ejecutarse en shader arithmetic, aunque el autor no ha probado esta vía, lo que lo convierte en una opción experimental solo para pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas de fidelidad y rendimiento por formato:

| Formato | Tamaño | Peor ejecución (media / P99 / máx.; respuestas cambiadas de 251) | CPU | SYCL (Intel) | HIP (AMD) | CUDA ≤ Ada | CUDA Blackwell |
|---|---|---|---|---|---|---|---|
| w8a8 | 2,39 GB | 0,0060 / 0,037 / 0,061; 4 (1,6 %) | 229 tok/s, nativo, 4 camb. | 11.262 tok/s, nativo, 2 camb. | 12.663 tok/s, nativo, 1 camb. | 18.827 tok/s, nativo, 1 camb. | sin probar, nativo |
| w4a8 | 1,71 GB | 0,0251 / 0,151 / 0,258; 7 (2,8 %) | ensanchado a int8, sin juzgar | nativo, 7 camb. | ensanchado a int8, sin probar | ensanchado a int8, sin probar | ensanchado a int8, sin probar |
| int4 (mixto) | 2,08 GB | 0,0282 / 0,170 / 0,255; 9 (3,6 %) | ensanchado a int8, sin juzgar | nativo, 9 camb. | nativo, sin probar | nativo, sin probar | dos productos int8 (sin instrucción) |
| int4-all | 1,71 GB | 0,0597 / 0,272 / 0,320; 20 (8,0 %) - fuera de límites | ensanchado a int8, sin juzgar | nativo, 20 camb. | nativo, sin probar | nativo, sin probar | dos productos int8 |
| fp8 (E4M3) | 2,39 GB | 0,0125 / 0,064 / 0,078; 6 (2,4 %) | a float32, sin juzgar | a float16, 6 camb. | nativo, sin probar | a float16, 6 camb. | nativo, sin probar |
| mxfp8 | 2,44 GB | 0,0136 / 0,058 / 0,095; 4 (1,6 %) | a float32, sin juzgar | a float16, 4 camb. | nativo, sin probar | sin datos | sin datos |

Rendimiento de Vulkan (solo w8a8): 5.590 tok/s en Intel (3 camb.), 5.233 tok/s en AMD (0 camb.), 6.275 tok/s en NVIDIA (1 camb.).

## Requisitos de hardware

- Inferencia en CPU: `w8a8` se ejecuta en CPU con código nativo a 229 tokens/s; los demás formatos enteros requieren ensanchado a int8 y no se han juzgado; las variantes en coma flotante exigen ensanchado a float32.
- GPU con matrices enteras: SYCL (Intel), HIP (AMD) y CUDA (NVIDIA) ofrecen ejecución nativa de int8; `w4a8` e `int4` son nativos en SYCL, mientras que in HIP y CUDA requieren ensanchado a int8 (o int4 como opción más lenta en RK3588).
- Memoria: el archivo pesa entre 1,71 y 2,44 GB según formato, más el overhead de pesos por capa y activaciones; con `--vision` se añaden 663 MB de torre sin cuantizar.
- FP8 en Blackwell: soportado como nativo, pero el autor no lo ha ejecutado nunca; no se puede recomendar.
- MXFP8: nativo en SYCL y HIP, ensanchado a float16 en CUDA y AMD; la variante de menor error (4 respuestas cambiadas de 251).
- Vulkan: funcionativo solo en w8a8 sobre Intel, AMD y NVIDIA; para el resto de formatos las pruebas están sin hacer.
- Apple Metal: sin pruebas (w8a8 y fp8 mediante aritmética de shader; FP8 y MX a partir de macOS 27).
- NPU Rockchip RK3588: soporte nativo declarado pero sin pruebas.
- Latencia y throughput: véase la tabla de benchmarks; no hay datos de latencia p50/p99 separados del throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantizaciones | Licencia | Tarea | Ejecución |
|---|---|---|---|---|---|---|
| NeuralNotwerk/decider-2b-Glint-d1q | ~2B (no confirmados) | no disponible | int8, int4, FP8, MXFP8 | apache-2.0 | Clasificación de decisiones (`noul`, `choice`, `score`) | Solo Glint Decision Server |
| Mapika/decider-2b | ~2B (no confirmados) | no disponible | float original | no disponible | Clasificación de decisiones | Motores genéricos y Glint |
| Qwen3.5-2B-Base (torre de visión en el repo) | ~2B (no confirmados) | no disponible | no aplicable | no disponible | Generación de texto / visión | Transformers y similares |

Los únicos modelos comparables disponibles en la información son el base `Mapika/decider-2b` (pesos originales en float32, de los que este repositorio es conversión) y el componente Qwen3.5-2B-Base que aporta la torre de visión. No hay otros clasificadores comparables documentados en la información disponible.

## Limitaciones y advertencias

- Los pesos `.d1q` solo funcionan en Glint Decision Server (`gds`). No son cargables en transformers, vLLM, llama.cpp, Ollama ni TGI.
- `decider-2b-int4-all` está declarado explícitamente "fuera de nuestros límites": 20 de 251 respuestas cambian (8,0 %) respecto a float32, con un error máximo de 0,320.
- `int4` mixto y `w4a8` degradan notablemente respecto a `w8a8`: 7-9 respuestas cambiadas (2,8-3,6 %) frente a 1-4 (1,6 %).
- En CPU, `w4a8` e `int4` no se han juzgado: requieren ensanchado a int8, y las variantes flotantes ensanchan a float32.
- La ejecución en Blackwell, Metal, NPU RK3588 y Vulkan está documentada como sin pruebas en la mayoría de formatos; cualquier despliegue allí es experimental.
- La torre de visión no está cuantizada y debe cargarse aparte (663 MB); sin ella no hay procesamiento de imágenes.
- No hay información sobre sesgos, riesgo de alucinación, limitaciones de idioma, contexto máximo ni datos de entrenamiento; no se puede asumir comportamiento fuera de la tarea clasificatoria.
- Es un paquete con 0 descargas y 0 likes en el momento de la consulta y sin procedencia de publicación verificada más allá de la relación declarada con `Mapika/decider-2b`.
- La licencia apache-2.0 aplica al paquete; no se aclara qué licencia tiene el modelo base y si restringe el uso comercial derivado.
- La cuantización se calibró con estadísticas de peticiones reales del servidor del autor; la distribución de consultas en producción podría diferir de la de calibración y reducir la fidelidad observada.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/decider-2b-Glint-d1q
- Modelo base: https://huggingface.co/Mapika/decider-2b
- Repositorio del servidor: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Archivo de receta de conversión: `RECIPE.md` dentro del repositorio de Hugging Face
