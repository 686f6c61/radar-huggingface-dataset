# Shokou1/LOOPED-Qwen4-35B-A3B-2X-UD-Q3_K_XL

## Resumen

Looped Qwen4-35B-A3B · 2x-q3 es una modificación en tiempo de ejecución del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario independiente Shokou1. No se trata de un reentrenamiento: los pesos originales permanecen congelados y lo que cambia es el grafo de cómputo. Concretamente, el bloque de cuatro capas comprendido entre los índices 20 y 23 (numeración desde cero) se ejecuta dos veces en lugar de una, de modo que el grafo realiza 44 pasos de capa sobre los mismos 40 conjuntos de parámetros almacenados.

El modelo base es un transformer híbrido con mezcla de expertos (MoE) que acepta entrada de imagen y texto, con arquitectura Qwen4 que combina atención QSA (con caché de clave/valor e indexador propios) y capas Gated DeltaNet con estado recurrente y convolucional. La propuesta del autor es explorar la eficiencia de tokens mediante el reuso de capas intermedias, manteniendo el mismo presupuesto de pesos en memoria. El paquete se distribuye en formato GGUF cuantizado UD-Q3_K_XL y requiere un parche específico de llama.cpp incluido en el repositorio.

La relevancia actual es doble: por un lado, demuestra que es viable ejecutar una variante "looped" de un MoE de gran tamaño en una GPU de consumo de 24 GB; por otro, introduce una metodología de evaluación honesta que separa la corrección del runtime de las supuestas ganancias de calidad, que el propio autor reconoce que aún no ha demostrado con mediciones pareadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención QSA y capas Gated DeltaNet; bloque de capas 20-23 ejecutado 2 veces (44 pasos de capa sobre 40 capas de parámetros) |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (las pruebas se hicieron con 1.024 y 2.048 tokens) |
| Tipos de cuantizacion | UD-Q3_K_XL (GGUF); el autor publica también variantes 2x-q4, 3x-q4 y 3x-q3 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos fragmentos) más sidecar MTP auxiliar; el proyector de visión se descarga por separado en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que alterna capas de atención QSA con capas Gated DeltaNet. La modificación "looped" no altera los pesos: el parche de llama.cpp reejecuta el bloque de las capas 20 a 23 (índices desde cero) dos veces en total, manteniendo cachés de clave/valor e indexador independientes para cada pasada, así como estados recurrentes y convolucionales separados para las capas Gated DeltaNet. El grafo resultante ejecuta 44 pasos de capa mientras conserva los 40 conjuntos de parámetros originales, por lo que el coste en memoria de pesos no aumenta, pero sí lo hacen las cachés: el informe del autor mide 27,50 MiB de caché QSA KV más indexador y 69,38 MiB de estado GDN en la variante 2×, frente a 25,00 y 63,09 MiB en la pasada única.

No hay entrenamiento adicional ni ajuste fino: los pesos están congelados y el autor lo indica explícitamente. La evaluación se limita a inferencia de texto con MTP (decodificación especulativa) desactivado; el bloque MTP auxiliar incluido en el archivo Q3 se omite al cargar. El autor publica un informe técnico que describe un estudio de entrenamiento previo sobre un modelo de 4B y su traslación a este runtime de 2× y 3× pasadas sobre Qwen4-35B-A3B, aunque los detalles de composición del dataset de entrenamiento del modelo base no se recogen en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés y chino, con soporte de respuestas cortas verificadas en las pruebas de humo del autor.
- Entrada de imagen y texto: el runtime conserva la ruta multimodal del modelo base mediante el proyector de visión oficial de Qwen4, que se descarga aparte.
- Razonamiento de múltiples pasos en modo "thinking", aunque el autor señala que la variante Q3 no ha sido evaluada con pares de pruebas que activen y desactiven este modo.
- Reparación de código: el autor reporta un caso de corrección de código MSW donde la variante 3× Q4 pasó 6 de 6 pruebas generando 8.557 tokens frente a 8.888 del modelo de una pasada (3,7% menos).
- Reutilización de caché de prompt: las pruebas confirman que la caché se reutiliza correctamente entre peticiones idénticas e intercaladas con peticiones en otro idioma.
- No se documenta soporte explícito de tool calling ni de function calling en la información proporcionada.
- No se documenta soporte de audio.

## Casos de uso

- Investigación sobre eficiencia de tokens en arquitecturas looped: el modelo sirve como banco de pruebas reproducible para medir si el reuso de capas intermedias reduce el número de tokens de salida manteniendo la corrección, con trazas de evidencia publicadas por el autor.
- Despliegue local en GPU de consumo: con cuantización Q3_K_XL y 24 GB de VRAM es posible ejecutar un MoE de 56.000 millones de parámetros totales y 3.000 millones activos en una RTX 5090 Laptop, útil para prototipado sin infraestructura de servidor.
- Reparación de código asistida en entornos con presupuesto de tokens ajustado: el caso documentado de corrección de código con 6 de 6 pruebas superadas y un 3,7% menos de tokens de salida sugiere utilidad en pipelines donde el coste por token es crítico.
- Procesamiento de documentos con imagen y texto: al conservar la ruta multimodal del modelo base, puede emplearse para describir figuras, transcribir texto renderizado en imágenes y responder preguntas sobre capturas, siempre que se cargue el proyector de visión.
- Evaluación comparativa de variantes de bucle: el autor publica cuatro versiones (2x-q3, 2x-q4, 3x-q4, 3x-q3) que permiten estudiar el compromiso entre número de pasadas, cuantización y calidad en un mismo modelo base.
- Docencia y divulgación sobre parches de runtime en llama.cpp: el paquete incluye el parche, los lanzadores y los scripts de descarga y verificación, lo que facilita explicar cómo se modifica el grafo de cómputo de un transformer sin tocar los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor proporciona únicamente datos de pruebas de humo y de un caso de reparación de código, que se recogen a continuación.

| Prueba | Resultado |
|---|---|
| Prueba de humo (capitales, EN/ZH) | 3 de 3 ejecuciones correctas (Tokio, Pekín) con contexto de 1.024 tokens en RTX 5090 Laptop 24 GB |
| Reutilización de caché | Salidas idénticas token a token tras reuso de caché e intercalado de petición en chino |
| Reparación de código MSW (3× Q4) | 6 de 6 pruebas superadas; 8.557 tokens generados frente a 8.888 del modelo de una pasada (3,7% menos) |
| Lectura de imagen (Q4, 2× y 3×) | Lectura correcta del número 42 y de tres formas con sus colores; transcripción exacta de "QWEN4 37" |
| Lectura de dígitos de siete segmentos | Un caso de baja resolución devolvió 31 en todas las variantes probadas |
| Caché QSA KV + indexador (2×) | 27,50 MiB frente a 25,00 MiB en 1× |
| Estado GDN (2×) | 69,38 MiB frente a 63,09 MiB en 1× |

## Requisitos de hardware

- VRAM estimada: el autor valida la ejecución en 24 GB de VRAM con la cuantización UD-Q3_K_XL y contexto de 1.024 tokens; el tamaño del repositorio es de 30,9 GB, por lo que se recomienda al menos 32 GB de VRAM para contextos mayores o para mantener el proyector de visión en GPU.
- GPU recomendadas: RTX 5090 Laptop (24 GB) es la única configuración verificada por el autor. Para el proyector de visión en GPU se necesita espacio adicional; existe la opción `--mmproj-cpu` para mantenerlo en CPU cuando la GPU está llena.
- GPU de consumo: sí cabe en GPUs de 24 GB con cuantización Q3; las variantes Q4 requieren más margen.
- Opciones de despliegue: llama.cpp con el parche incluido en el repositorio (obligatorio para habilitar el bucle), lanzador `serve.py` con argumentos `2x-q3` o `2x-q4`, y descarga mediante `hf download`. No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. El autor indica explícitamente que la velocidad y el comportamiento en contexto largo requieren evaluación separada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B 2x-q3 (este) | 56,4B totales / 3B activos | No disponible | Apache 2.0 | GGUF Q3_K_XL | Runtime looped con parche propio de llama.cpp |
| Qwen4-35B-A3B (base) | 56,4B totales / 3B activos | No disponible | Apache 2.0 | Safetensors, GGUF | Modelo original de Alibaba, sin bucle |
| Looped Qwen4-35B-A3B 3x-q4 | 56,4B totales / 3B activos | No disponible | Apache 2.0 | GGUF Q4 | Tres pasadas sobre capas 20-23, mayor coste de caché |
| Looped Qwen4-35B-A3B 2x-q4 | 56,4B totales / 3B activos | No disponible | Apache 2.0 | GGUF Q4 | Dos pasadas con cuantización Q4 |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente al modelo base ni frente a otras alternativas de la misma categoría.

## Limitaciones y advertencias

- No hay evidencia publicada de mejora de calidad: el autor indica que los registros existentes solo cubren la corrección del runtime y que no hay puntuaciones pareadas que demuestren una mejora significativa.
- La variante Q3 no ha sido evaluada con pares de pruebas que activen y desactiven el modo de razonamiento (etiquetas think), por lo que se desconoce su comportamiento en ese régimen.
- El modelo base solo declara inglés y chino; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- La lectura de imágenes de baja resolución, como dígitos de siete segmentos, no es fiable: un caso devolvió 31 en todas las variantes probadas. Las pruebas de imagen verifican la ruta multimodal, no la precisión de OCR.
- Requiere el parche de llama.cpp incluido en el repositorio; no funciona con llama.cpp estándar ni con otros motores de inferencia sin adaptación.
- El bloque MTP auxiliar del archivo Q3 se omite al cargar y la decodificación especulativa está desactivada en las pruebas, por lo que no se aprovecha esa vía de aceleración.
- El autor es un particular, no el equipo de Qwen; el soporte y la continuidad del proyecto no están garantizados.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y las condiciones del modelo base Qwen4-35B-A3B y del proyector de visión descargado por separado.
- Riesgo de alucinación inherente al modelo base, no mitigado por el bucle; no se han publicado evaluaciones específicas de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/LOOPED-Qwen4-35B-A3B-2X-UD-Q3_K_XL
- Variante 2x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q4
- Variante 3x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q4
- Variante 2x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q3
- Variante 3x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q3
- Informe técnico: https://huggingface.co/Shokou1/looped-qwen4-report
- PDF del informe: https://huggingface.co/Shokou1/looped-qwen4-report/blob/main/paper.pdf
- Repositorio GitHub: https://github.com/ShokouP/looped-qwen4
- Colección: https://huggingface.co/collections/Shokou1/looped-qwen4-35b-a3b-6b14dcff7612721c640595b9
- Página del proyecto (Space): https://huggingface.co/spaces/Shokou1/Looped-Qwen4
- GGUF original UD-Q3_K_XL: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3ef64303abd0e81681d257437fc35d1ab0d49519
- Proyector de visión oficial: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/blob/139730111990ae9f6dee8c4660d15a3b7a127c95/mmproj-Qwen4-35B-A3B-BF16.gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
