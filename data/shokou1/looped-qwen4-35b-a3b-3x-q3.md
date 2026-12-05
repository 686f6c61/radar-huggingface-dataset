# Shokou1/Looped-Qwen4-35B-A3B-3x-q3

## Resumen

Looped Qwen4-35B-A3B 3x-q3 es una distribucion cuantizada en GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, modificada por el autor independiente Shokou1 para introducir un esquema de "looping" en tiempo de ejecucion sobre las capas intermedias 20 a 23 (indexadas desde cero). En lugar de reentrenar pesos, el parche de llama.cpp hace que ese bloque de cuatro capas se ejecute tres veces en total, compartiendo los pesos originales pero manteniendo caches de atencion y estados recurrentes independientes por pasada. El grafo resultante ejecuta 48 pasos de capa sobre los 40 conjuntos de parametros originales.

El modelo base es un Mixture-of-Experts multimodal (entrada imagen-texto) con 56.376.690.560 parametros totales y aproximadamente 35B activos por token, segun la nomenclatura A3B del nombre. La cuantizacion empleada es UD-Q3_K_XL generada con imatrix, lo que reduce el peso del repositorio a unos 30,9 GB y permite inferencia en GPUs de consumo con 24 GB de VRAM. El modelo conserva la ruta de vision del original mediante un proyector multimodal separado (mmproj) que no se incluye en el repositorio.

La relevancia de esta publicacion es experimental: explora si reutilizar pesos en bucle mejora la eficiencia de tokens en tareas de razonamiento y codigo. El propio autor documenta una mejora marginal del 3,7% en tokens de salida en un unico caso de reparacion de codigo, y advierte explicitamente que no dispone de evaluaciones pareadas de capacidad que demuestren una mejora de calidad. Se trata, por tanto, de material de investigacion, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion QSA y capas Gated DeltaNet; parche de looping 3x sobre capas 20-23 |
| Parametros totales | 56.376.690.560 |
| Parametros activos | Aproximadamente 35B (nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (las pruebas se hicieron a 1.024 y 2.048 tokens) |
| Tipos de cuantizacion | UD-Q3_K_XL (unica incluida); el modelo base dispone de otras variantes GGUF |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos fragmentos), mas bloque auxiliar MTP que se omite en carga |
| Pasos de capa en el grafo | 48 (40 capas de parametros, bloque 20-23 ejecutado 3 veces) |
| Tamano del repositorio | 30,9 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina mecanismos de atencion QSA (con cache de clave/valor e indexador propios) y capas recurrentes Gated DeltaNet, organizadas en una arquitectura MoE dispersa. Sobre esa base, el autor aplica un parche de runtime que no modifica los pesos: el bloque de capas 20 a 23 se ejecuta tres veces, y cada pasada adicional mantiene su propia cache QSA (clave/valor e indexador) y su propio estado recurrente y de convolucion de Gated DeltaNet. Segun las mediciones del autor, la cache QSA pasa de 25,00 MiB (1 pasada) a 30,00 MiB (3 pasadas), y el estado GDN de 63,09 MiB a 75,66 MiB.

No se realizo entrenamiento adicional: los pesos estan congelados y el experimento se limita a inferencia de texto con decodificacion especulativa MTP desactivada. No se documentan en la informacion disponible el volumen de tokens de entrenamiento del modelo base, la composicion del dataset ni las etapas de RLHF o DPO aplicadas por el desarrollador original. La innovacion tecnica destacable es precisamente el esquema de pesos compartidos en bucle, que incrementa la profundidad efectiva del grafo sin aumentar el numero de parametros almacenados.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think), aunque el autor indica que la version Q3 no ha sido evaluada con pares de capacidad con el conmutador de pensamiento.
- Entrada multimodal imagen-texto: conserva la ruta de vision del modelo base mediante proyector mmproj separado.
- Reparacion y generacion de codigo: el unico caso documentado es una tarea de reparacion de codigo MSW con 6/6 tests superados.
- Reutilizacion de cache de prompt, verificada token a token en las pruebas del autor.
- Capacidad de ejecucion local en GPU de 24 GB gracias a la cuantizacion Q3.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de audio.

## Casos de uso

- Investigacion sobre eficiencia de tokens: comparar el numero de tokens generados (incluido razonamiento) entre el modelo de una pasada y el de tres pasadas en tareas de codigo, replicando el protocolo del autor con 6 tests de validacion.
- Reparacion de codigo en entornos con restriccion de VRAM: el modelo cabe en 24 GB y puede ejecutar tareas de depuracion con validacion por tests, como en el caso MSW documentado.
- Experimentacion con arquitecturas looped: servir como banco de pruebas para estudiar el efecto de reutilizar pesos en bucle sobre la calidad y el coste computacional, sin necesidad de reentrenar.
- Despliegue local de un MoE multimodal: usar la ruta de imagen con el proyector oficial para tareas sencillas de descripcion de imagenes y lectura de texto renderizado, sabiendo que no es un OCR fiable.
- Evaluacion de caches y estados recurrentes: medir el impacto del bucle en el consumo de memoria de cache QSA y GDN, util para planificar despliegues con contexto largo.
- Prototipado de asistentes bilingues en y zh: conversaciones multi-turno con reutilizacion de cache de prompt, aprovechando el soporte de ambos idiomas del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta un experimento cualitativo y de eficiencia de tokens:

| Metrica | 1 pasada (control) | 3 pasadas (3x-q3) |
|---|---|---|
| Tests superados en reparacion de codigo MSW | 6/6 | 6/6 |
| Tokens de salida generados (incluye razonamiento) | 8.888 | 8.557 |
| Reduccion de tokens | - | 331 (3,7%) |
| Cache QSA KV + indexer (MiB) | 25,00 | 30,00 |
| Estado GDN (MiB) | 63,09 | 75,66 |
| Pasos de capa en el grafo | 40 | 48 |

Las pruebas de humo se realizaron con batch 1, contexto 1.024, CUDA 12.8 y una RTX 5090 Laptop de 24 GB. El autor advierte que estas pruebas solo verifican el funcionamiento del runtime y la reutilizacion de cache, no la calidad, el throughput ni el comportamiento en contexto largo.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 30,9 GB en Q3_K_XL, por lo que la inferencia completa requiere aproximadamente 24 GB de VRAM si se carga todo en GPU; con offloading parcial puede ejecutarse en GPUs menores a costa de latencia.
- GPU validadas por el autor: RTX 5090 Laptop (24 GB) con CUDA 12.8.
- GPUs recomendadas por capacidad: RTX 4090 (24 GB), RTX 5090 (32 GB), A100 40/80 GB, H100 para mayor margen de contexto y batching.
- Cabe en GPU de consumo de 24 GB, aunque con contexto limitado; el proyector de vision puede mantenerse en CPU con la opcion `--mmproj-cpu`.
- Opciones de despliegue: llama.cpp con el parche incluido en el repositorio y el script `serve.py` (variantes 2x-q4, 3x-q4, 2x-q3, 3x-q3). No se documenta soporte para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles; el autor indica que el rendimiento y el comportamiento en contexto largo requieren evaluacion separada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B 3x-q3 | 56,4B totales, ~35B activos | No disponible | UD-Q3_K_XL | Apache 2.0 | Parche de bucle 3x, solo investigacion |
| Qwen4-35B-A3B (base) | 56,4B totales, ~35B activos | No disponible | Multiples GGUF | Apache 2.0 | Modelo original sin bucle, referencia de calidad |
| Looped Qwen4-35B-A3B 2x-q3 | 56,4B totales, ~35B activos | No disponible | UD-Q3_K_XL | Apache 2.0 | Variante con dos pasadas, menor coste de cache |
| Looped Qwen4-35B-A3B 3x-q4 | 56,4B totales, ~35B activos | No disponible | Q4 | Apache 2.0 | Variante de mayor precision, mismo experimento |

No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente al modelo base ni frente a alternativas de otros desarrolladores.

## Limitaciones y advertencias

- El propio autor afirma que no existen evaluaciones pareadas de capacidad que demuestren una mejora de calidad; la unica evidencia es un caso con mejora del 3,7% en tokens de salida.
- La version Q3 no ha sido evaluada con el conmutador de modo de pensamiento.
- El experimento usa pesos congelados y solo inferencia de texto; la decodificacion especulativa MTP esta desactivada y el bloque MTP auxiliar se omite al cargar.
- La precision OCR es limitada: digitos de siete segmentos en baja resolucion pueden leerse mal (un caso devolvio "31" en todas las variantes).
- El repositorio no incluye el proyector de vision; hay que descargarlo por separado desde el enlace oficial.
- El soporte linguistico se limita a ingles y chino; no se documenta castellano.
- Riesgo de alucinacion inherente al modelo base, no evaluado en esta distribucion.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un parche de investigacion sin validacion de calidad, no se recomienda su uso en produccion sin evaluacion propia.
- El contexto maximo no esta documentado; las pruebas se hicieron a 1.024 y 2.048 tokens, y el consumo de cache crece con cada pasada adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q3
- Variante 2x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q4
- Variante 3x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q4
- Variante 2x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q3
- Informe tecnico: https://huggingface.co/Shokou1/looped-qwen4-report
- PDF del informe: https://huggingface.co/Shokou1/looped-qwen4-report/blob/main/paper.pdf
- Repositorio GitHub: https://github.com/ShokouP/looped-qwen4
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF original UD-Q3_K_XL (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3ef64303abd0e81681d257437fc35d1ab0d49519
- Proyector de vision oficial: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/blob/139730111990ae9f6dee8c4660d15a3b7a127c95/mmproj-Qwen4-35B-A3B-BF16.gguf
