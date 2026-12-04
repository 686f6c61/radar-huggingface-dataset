# Shokou1/looped-qwen4-35b

## Resumen

Looped Qwen4-35B-A3B es un parche de runtime para llama.cpp que modifica el grafo de ejecución del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. El parche hace que el bloque de cuatro capas comprendido entre los índices 20 y 23 (base cero) se ejecute dos veces, de modo que el grafo total pasa de 40 a 44 pasos de capa mientras se conservan los 40 conjuntos de pesos originales. La segunda pasada reutiliza los mismos pesos pero mantiene cachés de atención QSA e indexador independientes, así como estado recurrente y de convolución separado para Gated DeltaNet.

El paquete no redistribuye pesos: incluye el parche, los lanzadores, las trazas de prueba y un script que descarga y verifica el GGUF original Q4_K_M del repositorio oficial de ggml-org. Está pensado para investigación sobre transformers con bucles ("looped transformers") en inferencia local, con un objetivo declarado de 24 GB de VRAM. El autor publica cuatro variantes (2× y 3× pasadas, en Q4 y Q3).

La relevancia es acotada pero interesante: demuestra que es posible experimentar con profundidad efectiva variable sin reentrenar, a costa de un aumento moderado de memoria de estado. No obstante, la validación publicada se limita a un smoke test de dos preguntas, por lo que no hay evidencia de calidad, throughput ni comportamiento en contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas QSA (atención) y Gated DeltaNet (recurrente/convolutional), modificado mediante bucle de runtime en las capas 20-23 |
| Parametros totales | No disponible (el modelo base se denomina 35B-A3B; el paquete no declara el recuento exacto) |
| Parametros activos | No disponible con cifra exacta (la nomenclatura A3B sugiere aproximadamente 3B activos en el modelo base) |
| Longitud de contexto | No disponible (el smoke test usa 1.024 tokens; no se declara el máximo del modelo base) |
| Tipos de cuantizacion | Q4_K_M (esta variante); Q3 en las variantes 2× Q3 y 3× Q3 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT para el parche, scripts y documentación; los pesos Qwen4 descargados conservan Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con parche de runtime aplicado sobre una revisión fijada de llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos que combina capas de atención QSA (con caché de clave/valor e indexador propios) y capas Gated DeltaNet, un mecanismo recurrente con estado de convolución. El parche no entrena ni ajusta pesos: opera en tiempo de inferencia sobre pesos congelados. Concretamente, replica la ejecución del bloque de capas 20-23, de forma que el grafo ejecuta 44 pasos de capa en lugar de 40, manteniendo 40 capas de parámetros almacenadas. Cada pasada adicional dispone de caché QSA KV e indexador independientes y de estado recurrente y de convolución Gated DeltaNet separado.

No se documenta ningún proceso de entrenamiento adicional, RLHF, DPO ni composición de dataset para este paquete, porque no se ha entrenado nada: es una modificación del grafo de cómputo. El experimento se realizó con pesos congelados, inferencia solo de texto y decodificación especulativa MTP desactivada. La revisión de llama.cpp está fijada al commit 59b716523f1ba73be12a9f0f51eb4c072b7fa523 y el objetivo de compilación por defecto es SM 120 (arquitectura Blackwell). El runtime usa lecturas bajo demanda para el embedding por capa y coloca los búferes principales del modelo en la GPU.

## Capacidades

- Generación de texto en inglés y chino, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento y conocimiento general: el smoke test verifica respuestas correctas a preguntas de capitales (Tokio, Pekín).
- Reutilización de caché de prompt: se comprobó que la salida codiciosa en inglés coincide token a token tras reutilizar caché y tras intercalar una petición en chino.
- Profundidad efectiva configurable: variantes de 1×, 2× y 3× pasadas sobre el bloque central, con coste de estado creciente pero pesos idénticos.
- Inferencia solo de texto; no se declaran capacidades de visión ni audio.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico multi-paso en la información disponible.
- Decodificación especulativa MTP desactivada en este experimento.

## Casos de uso

- Investigación sobre transformers con bucles: permite comparar 1×, 2× y 3× pasadas sobre los mismos pesos para estudiar el efecto de la profundidad efectiva en calidad y latencia, sin necesidad de reentrenar.
- Experimentación en hardware de consumo: con 33,5 GiB de pesos en disco y un objetivo de 24 GB de VRAM, sirve para probar modelos MoE de gran tamaño en una GPU consumer de gama alta (por ejemplo, RTX 5090 Laptop) usando lecturas bajo demanda.
- Reproducción de resultados: los scripts `verify.py` y `verify_matrix.py` permiten reproducir la matriz completa 1×/2×/3× y comparar trazas de ejecución.
- Estudio de gestión de caché: las cachés QSA KV e indexador y el estado Gated DeltaNet separados por pasada ofrecen un banco de pruebas para analizar el coste de memoria de estados recurrentes frente a atención.
- Docencia y divulgación técnica: el paquete incluye Dockerfile, parche y evidencia verificable, lo que facilita explicar cómo se modifica un grafo de llama.cpp sin tocar pesos.
- Evaluación de cuantizaciones: las variantes Q4_K_M y Q3 permiten medir el compromiso entre precisión y huella de memoria en un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica explícitamente que la calidad, el throughput y el comportamiento en contexto largo requieren evaluación separada. Los únicos datos medidos son de memoria de estado y de ejecución del smoke test:

| Configuracion | Pasos de capa | QSA KV + indexer (MiB) | Estado GDN (MiB) | Tokens de prompt en cache |
|---|---:|---:|---:|---:|
| 1× | 40 | 25,00 | 63,09 | 43 / 47 |
| 2× | 44 | 27,50 | 69,38 | 43 / 47 |
| 3× | 48 | 30,00 | 75,66 | 43 / 47 |

Medición realizada con lote 1, contexto 1.024, CUDA 12.8 y RTX 5090 Laptop GPU (24 GB). No se aportan cifras de latencia ni de tokens por segundo.

## Requisitos de hardware

- Pesos en disco: 33,5 GiB para la variante Q4_K_M.
- VRAM: el paquete apunta a 24 GB; el runtime coloca los búferes principales del modelo en la GPU y usa lecturas bajo demanda para el embedding por capa, lo que permite operar con menos memoria que el tamaño total de los pesos a costa de latencia.
- GPU probada: RTX 5090 Laptop GPU (24 GB) con CUDA 12.8. El objetivo de compilación por defecto es SM 120 (Blackwell); otras arquitecturas requerirían ajustar la compilación.
- GPU de datacenter (A100, H100) no se mencionan en la documentación; no hay datos de rendimiento para ellas.
- Despliegue: exclusivamente mediante llama.cpp parcheado, compilado con Docker (Dockerfile incluido), con `serve.py` como lanzador y `verify.py` para validación.
- No se declaran cifras de latencia ni throughput; el smoke test es de un solo lote con contexto 1.024.
- Python 3.11+, Git y Docker con acceso a GPU NVIDIA son requisitos del procedimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B 2× Q4 | No disponible (base 35B-A3B) | No disponible | GGUF + parche llama.cpp | MIT (parche) / Apache-2.0 (pesos) | 44 pasos de capa, estado extra de caché |
| Qwen4-35B-A3B (original) | 35B-A3B (aprox. 3B activos) | No disponible | GGUF oficial (ggml-org) | Apache-2.0 | 40 pasos de capa, sin bucle |
| Variantes 3× Q4 y 2×/3× Q3 del mismo autor | No disponible | No disponible | GGUF + parche | MIT / Apache-2.0 | 48 pasos de capa (3×); cuantización Q3 reduce huella |

No se dispone de datos de benchmarks que permitan comparar rendimiento con el modelo base ni con alternativas de la misma categoría.

## Limitaciones y advertencias

- Validación mínima: el smoke test solo comprueba dos preguntas de capitales y la reutilización de caché; no hay evidencia publicada de calidad, razonamiento, código ni matemáticas.
- Sin datos de contexto largo: el máximo de contexto del modelo base no se declara y las pruebas usan 1.024 tokens; el comportamiento más allá de esa ventana es desconocido.
- Riesgo de alucinación: inherente al modelo base y no evaluado en esta variante; la modificación del grafo podría alterar la distribución de salidas de formas no medidas.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- Solo texto: no hay visión ni audio, y la decodificación especulativa MTP está desactivada.
- Dependencia de una revisión concreta de llama.cpp (commit 59b7165) y de un parche binario; actualizar llama.cpp puede romper la compatibilidad.
- Compilación orientada a SM 120 por defecto; en GPUs anteriores habrá que recompilar y el rendimiento no está caracterizado.
- Licencia: el parche es MIT, pero los pesos Qwen4 descargados siguen Apache-2.0; el uso comercial debe atenerse a esa licencia y a las condiciones del modelo base.
- Proyecto comunitario independiente, sin relación con el equipo Qwen; cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validación por terceros.
- El consumo de VRAM real con lecturas bajo demanda puede degradar la latencia de forma significativa; no se aportan cifras.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Shokou1/looped-qwen4-35b
- Variante 3× Q4: https://huggingface.co/Shokou1/looped-qwen4-35b-3x-q4
- Variante 2× Q3: https://huggingface.co/Shokou1/looped-qwen4-35b-2x-q3
- Variante 3× Q3: https://huggingface.co/Shokou1/looped-qwen4-35b-3x-q3
- Pesos GGUF originales: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/tree/139730111990ae9f6dee8c4660d15a3b7a127c95
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (revisión fijada): https://github.com/ggml-org/llama.cpp/commit/59b716523f1ba73be12a9f0f51eb4c072b7fa523
