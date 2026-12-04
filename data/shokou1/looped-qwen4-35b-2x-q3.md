# Shokou1/looped-qwen4-35b-2x-q3

## Resumen

Looped Qwen4-35B-A3B · 2× UD-Q3_K_XL es un parche de runtime para llama.cpp desarrollado por el usuario Shokou1 que modifica el grafo de ejecución del modelo Qwen4-35B-A3B para repetir el bloque de capas intermedias 20 a 23 (indexadas desde cero) en dos pasadas totales. No se trata de un modelo nuevo con pesos entrenados, sino de una reconfiguración de inferencia sobre los pesos originales congelados del Qwen4-35B-A3B, que es un modelo de mezcla de expertos (MoE) de la familia Qwen4.

El paquete incluye el parche de runtime, scripts de lanzamiento, trazas de prueba y un script de descarga que obtiene y verifica el GGUF original UD-Q3_K_XL publicado por Unsloth. El grafo resultante ejecuta 44 pasos de capa manteniendo los 40 niveles de parámetros originales, con cachés de atención QSA e indexador separadas por pasada, así como estado recurrente y de convolución de Gated DeltaNet independiente para cada pasada.

La relevancia de esta ficha es acotada: se trata de un experimento de investigación de un autor independiente, con cero descargas y cero likes en el momento de la consulta, orientado a explorar el comportamiento de transformers con bucles (looped transformers) sobre arquitecturas MoE híbridas con atención linear. No hay evaluación de calidad, throughput ni comportamiento en contexto largo publicada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (Qwen4-35B-A3B) con parche de runtime looped-transformer sobre capas 20-23 |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | A3B (3B activos, según nomenclatura del modelo base) |
| Longitud de contexto | No disponible (el smoke test usa 1.024 tokens, sin especificar máximo) |
| Tipos de cuantizacion | UD-Q3_K_XL (GGUF, Unsloth Dynamic Q3_K_XL) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT para el parche y scripts; Apache-2.0 para los pesos Qwen4 |
| Formato de pesos | GGUF (llama.cpp) |
| Pasos de capa ejecutados | 44 (40 capas de parámetros + 4 pasos extra por el bucle 2×) |
| Tamaño en disco | 28,8 GiB |
| VRAM objetivo | 24 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura de mezcla de expertos con atención híbrida que combina QSA (atención con caché de clave/valor e indexador) y Gated DeltaNet (estado recurrente y de convolución). Sobre esta base, el parche de Shokou1 no entrena ni ajusta pesos: congela los parámetros originales y modifica el grafo de ejecución para que el bloque de cuatro capas en los índices 20 a 23 se ejecute dos veces. Cada pasada adicional mantiene cachés de atención QSA e indexador propias (27,50 MiB en total para 2×, frente a 25,00 MiB en 1×) y estado Gated DeltaNet independiente (69,38 MiB para 2×, frente a 63,09 MiB en 1×).

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, ya que el autor no entrena el modelo. La innovación técnica se limita al parche de runtime: reutilización de pesos compartidos entre pasadas, cachés separadas por pasada y omisión del bloque auxiliar MTP (multi-token prediction) presente en el archivo Q3 al cargar. La decodificación especulativa MTP está desactivada en este experimento. El runtime está fijado a la revisión 59b716523f1ba73be12a9f0f51eb4c072b7fa523 de llama.cpp y se compila con Docker sobre CUDA 12.8, con objetivo SM 120 por defecto.

## Capacidades

- Generación de texto en inglés y chino, según los idiomas declarados por el modelo base.
- Razonamiento y respuesta a preguntas simples: el smoke test verifica respuestas correctas a preguntas sobre capitales (Tokio y Pekín).
- Reutilización de caché de prompt: el autor confirma que la salida en inglés es idéntica token a token tras reutilizar caché y tras intercalar una petición en chino.
- Inferencia local en GPU de consumo: el paquete está diseñado para caber en 24 GB de VRAM.
- Soporte de tool calling: no disponible (no declarado por el autor).
- Soporte de agentes y razonamiento multi-paso: no disponible (no evaluado).
- Modo thinking: no disponible (no declarado).
- Visión o audio: no disponible; el experimento es solo texto.
- Decodificación especulativa MTP: desactivada explícitamente en este experimento.

## Casos de uso

- Investigación sobre looped transformers: el paquete permite reproducir la comparación 1×/2×/3× mediante `verify_matrix.py` para estudiar cómo afecta la repetición de capas intermedias a la salida y al uso de memoria en un MoE híbrido.
- Experimentación con arquitecturas híbridas QSA + Gated DeltaNet: los estados recurrentes y de convolución separados por pasada permiten analizar el coste de mantener múltiples estados en modelos con atención linear.
- Pruebas de inferencia local en GPU de consumo: con 28,8 GiB en disco y objetivo de 24 GB de VRAM, sirve para validar despliegues de GGUF Q3 en tarjetas como la RTX 5090 Laptop usada en el smoke test.
- Reproducibilidad de runtime llama.cpp: el parche fija una revisión concreta de llama.cpp y hashes en `variants.json`, lo que facilita replicar el entorno en un pipeline de CI para validar cambios del runtime.
- Evaluación de caché de prompt multilingüe: el test intercala peticiones en inglés y chino para comprobar la consistencia de la caché, útil para estudiar la reutilización de contexto en entornos bilingües.
- Docencia y demostraciones de parcheo de grafos: el paquete incluye Dockerfile, scripts de descarga y verificación, lo que lo hace adecuado como material didáctico sobre modificación de grafos de inferencia sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta un smoke test cualitativo (respuestas correctas a preguntas de capitales) y métricas de memoria del runtime:

| Configuración | Pasos de capa | QSA KV + indexer (MiB) | Estado GDN (MiB) | Tokens de prompt en caché |
|---|---:|---:|---:|---:|
| 1× | 40 | 25,00 | 63,09 | 43 / 47 |
| 2× | 44 | 27,50 | 69,38 | 43 / 47 |
| 3× | 48 | 30,00 | 75,66 | 43 / 47 |

El autor indica explícitamente que la calidad, el throughput y el comportamiento en contexto largo requieren evaluación separada.

## Requisitos de hardware

- VRAM estimada: objetivo de 24 GB; los pesos ocupan 28,8 GiB en disco y el runtime usa lecturas bajo demanda para el embedding por capa, colocando los buffers principales del modelo en GPU.
- GPU del smoke test: RTX 5090 Laptop GPU con 24 GB y CUDA 12.8.
- GPU recomendadas: no disponibles más allá de la RTX 5090 Laptop; el runtime apunta a SM 120 por defecto.
- ¿Cabe en GPU de consumo? Sí, según el autor, en tarjetas de 24 GB como la RTX 5090 Laptop.
- Opciones de despliegue: llama.cpp parcheado (revisión 59b7165), Docker con acceso a GPU NVIDIA, scripts `serve.py` y `verify.py` del propio repositorio.
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B 2× Q3 (este) | 35B totales / 3B activos | No disponible | MIT (parche) + Apache-2.0 (pesos) | GGUF en HF, 0 descargas | Parche de runtime, sin benchmarks |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Apache-2.0 | Pesos originales en HF | Modelo base sin bucle |
| Qwen4-35B-A3B UD-Q3_K_XL (Unsloth) | 35B totales / 3B activos | No disponible | Apache-2.0 | GGUF en HF | Cuantización original que consume este parche |
| Looped Qwen4-35B-A3B 3× Q3 (mismo autor) | 35B totales / 3B activos | No disponible | MIT (parche) + Apache-2.0 (pesos) | GGUF en HF | Variante con tres pasadas (48 pasos de capa) |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos están congelados y el cambio es solo de grafo de ejecución; no cabe esperar mejoras de calidad garantizadas.
- Sin evaluación de calidad: el autor solo verifica respuestas correctas a dos preguntas de capitales; no hay benchmarks de razonamiento, código ni matemáticas.
- Sin medición de throughput ni latencia: no se puede estimar el coste de las pasadas adicionales en producción.
- Contexto máximo no especificado: el smoke test usa 1.024 tokens y no se documenta la ventana real soportada.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- Riesgo de alucinación: no evaluado por el autor; aplican los sesgos del modelo base Qwen4-35B-A3B.
- Decodificación especulativa MTP desactivada y bloque MTP del GGUF omitido al cargar, lo que puede reducir el rendimiento frente al modelo base.
- Dependencia de una revisión concreta de llama.cpp (59b7165) y de un parche que puede romperse con actualizaciones upstream.
- Licencia: el parche es MIT y los pesos Apache-2.0, pero el uso comercial debe verificar ambas condiciones por separado.
- Proyecto independiente de la comunidad, con cero descargas y cero likes; sin soporte ni mantenimiento garantizado.
- El runtime usa lecturas bajo demanda del embedding por capa, lo que puede afectar a la latencia según el almacenamiento del host.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/looped-qwen4-35b-2x-q3
- Variante 2× Q4: https://huggingface.co/Shokou1/looped-qwen4-35b
- Variante 3× Q4: https://huggingface.co/Shokou1/looped-qwen4-35b-3x-q4
- Variante 3× Q3: https://huggingface.co/Shokou1/looped-qwen4-35b-3x-q3
- GGUF original UD-Q3_K_XL de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3ef64303abd0e81681d257437fc35d1ab0d49519
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
