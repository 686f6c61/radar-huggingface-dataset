# Shokou1/Qwen4-35B-A3B-Looped-3x-Q3

## Resumen

Looped Qwen4-35B-A3B · 3x-q3 es una distribución GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario independiente Shokou1 bajo licencia Apache 2.0. No se trata de un modelo nuevo entrenado desde cero, sino de un parche de runtime para llama.cpp que hace ejecutar tres veces consecutivas el bloque de capas intermedias 20-23 (indexación desde cero) del modelo base, compartiendo los pesos originales y manteniendo cachés de atención y estados recurrentes independientes por cada pasada. El grafo resultante ejecuta 48 pasos de capa sobre los 40 niveles de parámetros originales.

El objetivo declarado es explorar la eficiencia de tokens mediante un transformer "looped" (con reutilización de bloques), una técnica de investigación que busca mejorar el razonamiento por token sin aumentar el número de parámetros. En una prueba de reparación de código MSW, la variante 3x Q4 generó un 3,7 % menos de tokens de salida (8.557 frente a 8.888) manteniendo los mismos 6/6 tests superados, aunque el autor reconoce que no dispone de evaluaciones pareadas de capacidad que demuestren una mejora de calidad significativa.

La relevancia actual es doble: por un lado, demuestra que es viable aplicar técnicas de looping a un MoE de gran tamaño en hardware de consumo (24 GB de VRAM); por otro, expone las limitaciones de la aproximación, ya que el propio autor admite que las pruebas realizadas solo verifican corrección de ejecución y reutilización de caché, no calidad ni comportamiento en contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas QSA (atención con indexador) y Gated DeltaNet; parche de runtime con bloque 20-23 ejecutado 3 veces (48 pasos de capa sobre 40 capas de parámetros) |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base) |
| Parametros activos | No disponible (el modelo base es MoE, pero la model card no desglosa parámetros activos) |
| Longitud de contexto | No disponible (la prueba de humo usa 1.024 tokens; el modelo base Qwen4-35B-A3B probablemente soporta más, pero no se especifica) |
| Tipos de cuantizacion | UD-Q3_K_XL (GGUF); existen variantes 2x-q4, 3x-q4 y 2x-q3 en la misma colección |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el proyector de visión es un archivo mmproj separado en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) que combina capas de atención QSA (con caché de clave/valor e indexador propios) y capas Gated DeltaNet con estado recurrente y convolucional. Sobre esta arquitectura, el parche de Shokou1 introduce un bucle de runtime: las capas 20 a 23 se ejecutan tres veces en total, compartiendo los pesos congelados del modelo original pero manteniendo cachés QSA y estados GDN independientes por pasada. Esto eleva el cómputo efectivo de 40 a 48 pasos de capa, con un coste adicional de memoria de aproximadamente 5 MiB de caché QSA y 12,6 MiB de estado GDN en la variante 3x frente a la 1x (según la tabla de la model card).

No se ha realizado ningún entrenamiento adicional: los pesos están congelados y el autor lo describe explícitamente como un experimento de inferencia. La decodificación especulativa MTP está desactivada; el archivo Q3 incluye un bloque MTP auxiliar que el runtime omite al cargar. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la documentación proporcionada. La innovación técnica principal es el propio mecanismo de looping con cachés separadas, presentado en un informe técnico titulado "Sparse-Loop Hybrid: from a 4B training study to a 2×/3× Qwen4-35B-A3B runtime".

## Capacidades

- Generación de texto conversacional en inglés y chino, con soporte de respuestas cortas verificadas en pruebas de humo.
- Razonamiento multi-paso mediante el bucle de capas 20-23, orientado a reducir el número de tokens de salida necesarios para tareas de razonamiento y reparación de código.
- Generación y reparación de código: la prueba documentada resuelve un caso de reparación de código MSW superando 6/6 tests.
- Entrada de imagen y texto: el runtime conserva la ruta multimodal del modelo base mediante el proyector oficial Qwen4 (mmproj), que se descarga por separado.
- Reutilización de caché de prompt: los tokens cacheados se reutilizan correctamente entre peticiones, incluso tras insertar una petición intermedia en otro idioma.
- Compatibilidad con endpoints: la model card incluye la etiqueta `endpoints_compatible`, lo que sugiere integración con APIs compatibles con OpenAI.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en esta variante (el autor indica que la versión Q3 no ha sido evaluada con pares de capacidad con el modo thinking activado/desactivado).

## Casos de uso

- Reparación de código en pipelines de CI/CD: el modelo puede integrarse en flujos automatizados de corrección de tests, como demuestra el caso MSW con 6/6 tests superados y un 3,7 % menos de tokens generados, lo que reduce coste por reparación en entornos con presupuesto de tokens ajustado.
- Inferencia local en estaciones de trabajo con 24 GB de VRAM: gracias a la cuantización UD-Q3_K_XL y al parche de runtime, un MoE de 56B parámetros totales puede ejecutarse en una GPU de consumo como la RTX 5090 Laptop, algo inviable con los pesos en BF16.
- Experimentación en investigación sobre transformers looped: el paquete incluye el parche de llama.cpp, scripts de lanzamiento y trazas de test, lo que permite reproducir y extender el estudio de eficiencia de tokens en otros modelos o configuraciones de bucle.
- Análisis de imágenes con descripción de contenido: con el proyector mmproj cargado, el modelo lee números y describe formas y colores en imágenes renderizadas, útil para tareas de verificación visual sencilla o moderación de contenido gráfico.
- Asistentes conversacionales bilingües inglés-chino: el modelo mantiene coherencia entre peticiones en ambos idiomas y reutiliza caché de prompt, adecuado para atención al cliente en mercados con esos dos idiomas.
- Evaluación comparativa de arquitecturas MoE híbridas: sirve como banco de pruebas para medir el impacto del looping en latencia, uso de memoria y calidad frente al modelo base sin bucle, en entornos de investigación con hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo documenta una prueba de reparación de código y una prueba de humo:

| Prueba | Resultado |
|---|---|
| Reparación de código MSW (3x Q4 vs. single-pass) | Ambos 6/6 tests superados; 8.557 vs. 8.888 tokens de salida (3,7 % menos en el bucle) |
| Prueba de humo (capitales, contexto 1.024, RTX 5090 Laptop 24 GB) | Respuestas correctas (Tokio, Pekín) en inglés y chino; salida idéntica con reutilización de caché |
| Lectura de imagen (dígito "42", formas y colores) | Correcta en 2x y 3x; el control single-pass dio las mismas respuestas de color/forma |
| Transcripción de texto en imagen ("QWEN4 37") | Exacta |
| Dígitos de siete segmentos de baja resolución | No fiable: una imagen devolvió "31" en todas las variantes probadas |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 30,9 GB en disco, pero la cuantización UD-Q3_K_XL está diseñada para caber en 24 GB de VRAM (etiqueta `24gb-vram`). El estado adicional del bucle 3x consume unos 30 MiB de caché QSA y 75,66 MiB de estado GDN a contexto 1.024, cantidades que crecen con la longitud de contexto.
- GPU recomendadas: RTX 5090 Laptop (24 GB) verificada en las pruebas; se espera compatibilidad con RTX 4090 (24 GB), RTX 3090 (24 GB) y GPUs profesionales como A100 o H100 para contextos más largos o mayor throughput.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB con la cuantización Q3; las variantes Q4 requieren más memoria y podrían no caber en 24 GB.
- Opciones de despliegue: llama.cpp con el parche incluido en el repositorio (obligatorio para habilitar el bucle); el script `serve.py` acepta los modos `2x-q3`, `3x-q3`, `2x-q4` y `3x-q4`, además de `--mmproj` para el proyector de visión y `--mmproj-cpu` para mantenerlo en CPU. No se documenta soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. La model card no proporciona métricas de velocidad; solo indica que el bucle añade cómputo (48 pasos frente a 40) y memoria de caché adicional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B 3x-q3 (este) | 56,4B totales (MoE) | No disponible | Apache 2.0 | GGUF Q3_K_XL | Bucle 3x sobre capas 20-23; requiere parche de llama.cpp |
| Qwen4-35B-A3B (base) | 56,4B totales (MoE) | No disponible | Apache 2.0 | Safetensors, GGUF | Modelo original sin bucle; referencia de comparación directa |
| Looped Qwen4-35B-A3B 2x-q3 | 56,4B totales (MoE) | No disponible | Apache 2.0 | GGUF Q3_K_XL | Variante con 2 pasadas (44 pasos de capa) |
| Looped Qwen4-35B-A3B 3x-q4 | 56,4B totales (MoE) | No disponible | Apache 2.0 | GGUF Q4 | Variante de mayor precisión, usada en el ejemplo de reparación de código |

No se dispone de datos de benchmarks comparativos con otras familias de modelos (Llama, Mistral, DeepSeek) en la información proporcionada, por lo que la comparativa se limita a las variantes del propio proyecto y al modelo base.

## Limitaciones y advertencias

- Calidad no demostrada: el autor reconoce explícitamente que "no hay puntuaciones pareadas de capacidad que demuestren una mejora significativa de calidad"; las pruebas solo cubren corrección de ejecución y reutilización de caché.
- Modo thinking sin evaluar: la versión Q3 no ha sido sometida a evaluaciones pareadas con el modo thinking activado y desactivado, por lo que se desconoce su comportamiento en tareas de razonamiento extendido.
- OCR no fiable: la lectura de dígitos de siete segmentos de baja resolución falla de forma consistente (una imagen devolvió "31" en todas las variantes); las pruebas de imagen verifican la ruta multimodal, no la precisión de OCR.
- Contexto limitado en pruebas: la prueba de humo usa solo 1.024 tokens; no se ha evaluado el comportamiento en contexto largo, y el estado recurrente del bucle crece con la longitud de contexto.
- Dependencia de un parche de runtime: requiere el llama.cpp modificado incluido en el repositorio; no funciona con llama.cpp estándar ni con otros motores de inferencia sin adaptación.
- Idiomas limitados: solo inglés y chino; no se documenta soporte para castellano ni otros idiomas.
- Pesos congelados y sin entrenamiento: no es un modelo afinado ni mejorado mediante RLHF; cualquier mejora proviene únicamente del cómputo adicional en inferencia.
- Licencia Apache 2.0 permite uso comercial, pero el parche de runtime y el proyector de visión son componentes separados que deben verificarse individualmente.
- Riesgo de alucinación: no evaluado en la documentación; al ser un modelo base sin ajuste específico, se aplican los riesgos habituales de generación no verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/Qwen4-35B-A3B-Looped-3x-Q3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF original UD-Q3_K_XL (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3ef64303abd0e81681d257437fc35d1ab0d49519
- Informe técnico: https://huggingface.co/Shokou1/looped-qwen4-report
- PDF del informe: https://huggingface.co/Shokou1/looped-qwen4-report/blob/main/paper.pdf
- Repositorio GitHub: https://github.com/ShokouP/looped-qwen4
- Colección Looped Qwen4-35B-A3B: https://huggingface.co/collections/Shokou1/looped-qwen4-35b-a3b-6b14dcff7612721c640595b9
- Página del proyecto (Space): https://huggingface.co/spaces/Shokou1/Looped-Qwen4
- Variante 2x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q4
- Variante 3x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q4
- Variante 2x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q3
- Proyector de visión Qwen4 (mmproj BF16): https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/blob/139730111990ae9f6dee8c4660d15a3b7a127c95/mmproj-Qwen4-35B-A3B-BF16.gguf
