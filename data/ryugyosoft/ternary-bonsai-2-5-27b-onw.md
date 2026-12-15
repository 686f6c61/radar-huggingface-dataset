# ryugyosoft/Ternary-Bonsai-2.5-27B-onw

## Resumen

Ternary Bonsai 2.5 27B onw es una conversión del modelo Ternary-Bonsai-2.5-27B de Prism ML (a su vez un reentrenamiento con pesos ternarios de Qwen3.8-27B) al formato OpenVINO para su ejecución en NPU de Intel a partir de Lunar Lake. Mantiene los pesos ternarios (-1, 0, +1) codificados en 2 bits y los ejecuta sin reempaquetado ni recuantización, de modo que el modelo completo cabe en el subsistema NPU de un PC con 16 GB de memoria.

El problema que resuelve es práctico: en la versión anterior (Bonsai 2 27B) el procesamiento de prompt era de un solo token por paso, unos 4 tok/s, porque los grafos con lotes de 64 tokens requerían tablas de pesos que elevaban el consumo a 13,8 GB de memoria NPU. La versión 2.5, junto con el kit NPU de onw 3.14, elimina esas tablas del grafo y las reconstruye en tiempo de ejecución a partir de factores de escala, reduciendo el uso a unos 8,4-8,7 GB y multiplicando por unas 20 veces la velocidad de procesamiento de prompt (hasta unos 80 tok/s).

Es relevante porque demuestra inferencia de un modelo de 27B con cuantización ternaria de 2 bits íntegramente en NPU de consumo, sin GPU dedicada, con soporte de texto e imagen, y con licencia Apache-2.0. La arquitectura es de tipo híbrido Qwen3.5 con Gated DeltaNet y atención con compuertas, con caché KV INT8 paginada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (Gated DeltaNet + atención con compuertas), pesos ternarios de 2 bits |
| Parametros totales | 27B (según nombre del modelo y model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria de 2 bits (valores -1, 0, +1, grupo 128), tipo `u2` de OpenVINO; KV cache INT8 paginada |
| Idiomas soportados | japonés (ja) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO (repo de 8,0 GB; descarga de 7,6 GB) |
| Modelo base | prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit |
| Libreria | openvino |
| Hardware objetivo | Intel NPU 4000 (Lunar Lake, Core Ultra serie 2) o superior, incluido NPU 5010 (Panther Lake) |

## Arquitectura y entrenamiento

El modelo deriva de Prism ML Ternary-Bonsai-2.5-27B, que reentrena Qwen3.8-27B con pesos ternarios (-1, 0, +1). La conversión a onw conserva los valores 2-bit del formato MLX (grupo 128) y los entrega a la NPU como constantes `u2` de OpenVINO, sin reempaquetado ni recuantización (pérdida nula según la model card). La arquitectura subyacente es la de Qwen3.5: Gated DeltaNet combinada con atención con compuertas, más una caché KV INT8 paginada.

La innovación clave está en el runtime: el kit NPU de onw 3.14 modifica el compilador y el plugin NPU de OpenVINO para que las tablas de pesos requeridas por la NPU (16 bytes por cada 128 pesos; 3,4 GB por juego en un 27B) no residan en el grafo, sino que se construyan en tiempo de ejecución a partir de factores de escala. Además, las capas de estructura idéntica comparten resultado de compilación, lo que acorta el primer arranque. Como Bonsai se entrenó en una base rotada, onw aplica una rotación de Hadamard a la entrada antes de la multiplicación de matrices, calculada dentro del grafo. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Modo de razonamiento (etiquetas think), desactivado por defecto; al activarlo puede generar miles de tokens antes de responder.
- Comprensión de imágenes: la model card indica que puede leer imágenes (verificado en Panther Lake), con compilación del codificador de imagen de aproximadamente 1 minuto en el primer uso.
- Ejecución íntegra en NPU de Intel a partir de Lunar Lake, sin GPU dedicada.
- Procesamiento de prompt por lotes de 64 tokens y generación con grafo de 1 token, ambos cargados simultáneamente.
- No se indica soporte de tool calling, function calling ni comportamiento de agente multi-paso en la información disponible.
- No se indica soporte de audio.

## Casos de uso

- Asistente local en portátiles con Core Ultra serie 2: un modelo de 27B en 2 bits que ocupa unos 8,4-8,7 GB de memoria NPU y funciona en un PC de 16 GB, útil para asistentes de escritorio sin GPU dedicada.
- Procesamiento de documentos largos en local: con unos 80 tok/s de prompt, se pueden ingerir prompts de cientos de tokens en segundos (829 tokens en aproximadamente 10 segundos en Lunar Lake), adecuado para resúmenes y preguntas sobre documentos.
- Generación de texto en japonés e inglés en entornos sin conexión: el soporte nativo de ambos idiomas permite aplicaciones de redacción y traducción en local.
- Análisis de imágenes en local: la capacidad de visión (con compilación inicial del codificador de unos 60 segundos) sirve para descripción de imágenes o extracción de información en equipos de escritorio.
- Prototipado de aplicaciones de IA en NPU: el servidor de onw (`onw serve`) expone el modelo para pruebas de integración en pipelines locales.
- Evaluación de cuantización ternaria en producción: útil para medir la pérdida de precisión frente a INT4 en un 27B y decidir si la cuantización de 2 bits es viable para un caso concreto.
- Chat conversacional de baja latencia percibida: aunque la generación es de 4,6-5,1 tok/s, el prompt rápido permite respuestas interactivas en conversaciones cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí aporta mediciones de rendimiento de inferencia en onw 3.14.0:

| Metrica | Lunar Lake (NPU 4000, 16 GB, Linux) | Panther Lake (NPU 5010, 64 GB, Windows) |
|---|---|---|
| Procesamiento de prompt (829 tokens) | aprox. 80 tok/s | aprox. 75 tok/s |
| Velocidad de generación | aprox. 4,6-5,0 tok/s | aprox. 5,1 tok/s |
| Memoria NPU | aprox. 8,4 GB | aprox. 8,7 GB |
| Primer arranque (compilación NPU) | aprox. 2,5 min | aprox. 6,5 min |
| Arranques posteriores | aprox. 70 s | aprox. 35 s |
| Descarga | 7,6 GB | 7,6 GB |

Como referencia, la model card indica que Bonsai 2 27B tardaba unos 147 segundos en procesar los mismos 829 tokens en Panther Lake (aprox. 5,6 tok/s), frente a los aprox. 75 tok/s de esta versión.

## Requisitos de hardware

- NPU Intel 4000 (Lunar Lake, Core Ultra serie 2) o superior; NPU 5010 (Panther Lake) verificado. Los pesos de 2 bits solo se calculan en NPU 4 o posterior.
- Memoria NPU: aproximadamente 8,4 GB en Lunar Lake y 8,7 GB en Panther Lake, con ambos grafos (prompt de 64 tokens y generación de 1 token) cargados.
- PC de 16 GB de RAM: cabe, pero la compilación del codificador de imagen puede agotar la memoria (en pruebas quedó menos de 1 GB libre).
- No requiere GPU dedicada; no se indica compatibilidad con GPU o CPU para estos pesos.
- Despliegue: exclusivamente mediante onw 3.14 o posterior (aplicación con ventana y servidor `onw serve`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Primer arranque con compilación para NPU de 2,5 a 6,5 minutos; los arranques posteriores reutilizan la compilación (35-70 s).
- Descarga de 7,6 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Rendimiento prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B onw (este) | 27B | Ternaria 2 bits | no disponible | aprox. 75-80 tok/s | Apache-2.0 | Hugging Face, runtime onw |
| Ternary Bonsai 2 27B onw | 27B | Ternaria 2 bits | no disponible | aprox. 4 tok/s (1 token por paso) | Apache-2.0 | Hugging Face, runtime onw |
| Ternary-Bonsai-2.5-27B (Prism ML, MLX 2-bit) | 27B | Ternaria 2 bits | no disponible | no disponible | Apache-2.0 | Hugging Face, ecosistema MLX (Apple Silicon) |
| Qwen3.8-27B (modelo original) | 27B | Original (no ternaria) | no disponible | no disponible | no disponible en la información | no disponible en la información |

La comparativa se limita a los modelos mencionados en la información proporcionada; no hay datos de benchmarks de calidad para establecer diferencias de precisión más allá de la afirmación de la model card de que la precisión es inferior a la de un 27B en INT4.

## Limitaciones y advertencias

- Precisión inferior a la de un modelo de 27B en INT4, por el entrenamiento ternario.
- El modo de razonamiento está desactivado por defecto; activarlo puede generar miles de tokens y, a 4,6-5,1 tok/s, retrasar mucho la respuesta.
- No se admite MTP (multi-token prediction) ni decodificación especulativa.
- La compilación del codificador de imagen en el primer uso puede agotar la memoria en PCs de 16 GB (Lunar Lake).
- Exclusivo para NPU 4 o posterior (Lunar Lake en adelante) con onw 3.14+; no funciona en hardware anterior ni en GPU.
- Primer arranque lento (2,5-6,5 minutos) por la compilación para NPU.
- Idiomas limitados a japonés e inglés.
- No se indica soporte de tool calling ni de agentes; no asumir su disponibilidad en producción.
- Riesgo de alucinación y sesgos no documentados en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del runtime onw.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryugyosoft/Ternary-Bonsai-2.5-27B-onw
- Modelo base (Prism ML, MLX 2-bit): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit
- Runtime onw: https://huggingface.co/ryugyosoft/onw
- Documentación técnica de onw: https://huggingface.co/ryugyosoft/onw/blob/main/TECHNICAL.md
- Versión anterior (Bonsai 2 27B onw): https://huggingface.co/ryugyosoft/Ternary-Bonsai-2-27B-onw
