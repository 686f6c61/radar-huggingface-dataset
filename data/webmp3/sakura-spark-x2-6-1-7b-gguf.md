# webmp3/Sakura-Spark-X2.6-1.7B-GGUF

## Resumen

Sakura-Spark-X2.6-1.7B-GGUF es una cuantización comunitaria del modelo base XHToken/Spark-X2.6-1.7B-Base, publicada por el usuario webmp3 en Hugging Face. No se trata de un modelo original, sino de una conversión a formato GGUF de un checkpoint BF16 ya existente, pensada para su ejecución local con llama.cpp y herramientas compatibles. El modelo base emplea una arquitectura denominada `spark2_5` y cuenta con 1.707.657.216 parámetros totales (aproximadamente 1,7 mil millones), lo que lo sitúa en la categoría de modelos pequeños.

La relevancia de esta publicación radica en que ofrece cuatro niveles de cuantización (Q2_K, Q3_K_M, Q4_K_M y Q5_K_M) que reducen el tamaño del archivo original de 3,4 GB hasta los 0,8 GB del Q2_K, permitiendo desplegar el modelo en hardware modesto. La model card documenta con detalle el proceso de cuantización, incluyendo hashes SHA-256 de cada archivo, la matriz de importancia (imatrix) utilizada y pruebas de inferencia real con llama.cpp, lo que aporta trazabilidad y verificabilidad al artefacto.

El modelo soporta inglés y chino según los metadatos declarados, se distribuye bajo licencia Apache 2.0 y está etiquetado como conversacional. No obstante, la información pública disponible sobre el modelo base es limitada: no se documentan datos de entrenamiento, benchmarks ni detalles arquitectónicos más allá del identificador `spark2_5`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | spark2_5 (transformer; detalles internos no disponibles) |
| Parametros totales | 1.707.657.216 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa -c 8192, no confirmado como máximo) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura identificada como `spark2_5`, de la que no se publican detalles estructurales en la información disponible (número de capas, dimensión de atención, tipo de activación, uso de GQA o attention lineal, etc.). Se trata presumiblemente de un transformer decoder-only de 1,7 mil millones de parámetros, pero esta afirmación no puede confirmarse con los datos proporcionados. El checkpoint original se distribuye en BF16 GGUF de 3,4 GB.

Esta publicación es una recuantización de un GGUF BF16 ya existente, no una conversión desde safetensors. El autor generó una matriz de importancia con `llama-imatrix` a partir de un texto de calibración fijo de 6144 bytes (inglés, alemán y chino, con código y formatos de datos, en 12 fragmentos de 128 tokens) y la aplicó con `llama-quantize --imatrix`. El propio autor advierte que el texto de calibración es corto y que no se reclama ninguna mejora de calidad sin benchmark. No se documentan datos de entrenamiento, composición del dataset, ni procesos de RLHF o DPO para el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y chino, según las etiquetas declaradas.
- Inferencia local mediante llama.cpp, llama-server (API compatible con OpenAI) y potencialmente LM Studio y Ollama.
- Ejecución verificada: cada archivo GGUF fue cargado y utilizado para generar texto con llama.cpp build `b11669-620d2225c`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión, audio o modo thinking: no disponibles.
- Capacidades multilingües adicionales más allá de en/zh: no disponibles.

## Casos de uso

- Prototipado rápido en local: gracias al tamaño reducido del Q4_K_M (1,1 GB), un desarrollador puede cargar el modelo con llama-cli o llama-server en un portátil para experimentar con generación de texto sin depender de la nube.
- Chat conversacional ligero embebido: el modelo está etiquetado como conversacional y puede servir como backend de un chatbot de bajo coste en inglés o chino, siempre que el contexto requerido no supere la ventana real del modelo (no documentada).
- Servicio de API compatible con OpenAI en local: el comando `llama-server -hf webmp3/Sakura-Spark-X2.6-1.7B-GGUF:Q4_K_M -c 8192 --port 8080` expone un endpoint `/v1` que permite integrar el modelo en aplicaciones existentes que ya consumen la API de OpenAI.
- Evaluación de cuantizaciones: al ofrecer cuatro niveles con hashes verificables y recuento de tensores por tipo, el repositorio es útil para estudiar el impacto de Q2_K frente a Q5_K_M en un modelo pequeño concreto.
- Despliegue en dispositivos con poca memoria: el Q2_K (0,8 GB) permite ejecutar el modelo en entornos con restricciones de RAM o VRAM, como mini-PC o contenedores con límites ajustados.
- Traducción o asistencia bilingüe inglés-chino: dado el soporte declarado de ambos idiomas, puede emplearse para tareas sencillas de generación o reformulación entre estos dos idiomas, con las cautelas propias de un modelo de 1,7B.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y disponer de un checkpoint base identificado, puede servir como punto de partida para ajustes específicos, aunque requeriría el formato original en safetensors o BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama ningún benchmark de código, perplejidad ni puntuación de calidad sin una medición listada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (el modelo completo debe caber en memoria):
  - Q2_K: ~0,8 GB
  - Q3_K_M: ~0,9 GB
  - Q4_K_M: ~1,1 GB
  - Q5_K_M: ~1,3 GB
- Cabe holgadamente en cualquier GPU de consumo con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.), e incluso en CPU con suficiente RAM.
- GPU profesionales (A100, H100) no son necesarias; el modelo es demasiado pequeño para aprovecharlas.
- Opciones de despliegue documentadas: llama.cpp (llama-cli, llama-server), LM Studio y Ollama. Se requiere una versión de llama.cpp que soporte la arquitectura `spark2_5`; el autor verificó con el build `b11669-620d2225c`.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sakura-Spark-X2.6-1.7B-GGUF | 1,7B | no disponible | Apache 2.0 | GGUF | Cuantización comunitaria, en/zh |
| XHToken/Spark-X2.6-1.7B-Base | 1,7B | no disponible | Apache 2.0 | safetensors/BF16 GGUF | Modelo original |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (tipico) | Apache 2.0 | safetensors, GGUF | Referencia de la categoria; datos no verificados en esta ficha |

No se dispone de información suficiente para comparar rendimiento con alternativas. La comparación con Qwen2.5-1.5B se incluye solo como referencia de categoría y debe tratarse con cautela, ya que no se han contrastado sus especificaciones en la información proporcionada.

## Limitaciones y advertencias

- No es una publicación oficial del autor del modelo base; es una cuantización comunitaria de webmp3.
- No se han publicado benchmarks, perplejidad ni evaluaciones de calidad; el propio autor lo indica.
- El texto de calibración de la imatrix es muy corto (6144 bytes) y el autor no reclama mejora de calidad alguna.
- La arquitectura `spark2_5` requiere versiones recientes de llama.cpp; LM Studio y Ollama no fueron probados por el autor y pueden no soportarla.
- La longitud de contexto real no está documentada; el valor `-c 8192` del ejemplo es solo una configuración de servidor.
- Idiomas limitados a inglés y chino según los metadatos; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación y sesgos: no documentados, pero esperables en un modelo de 1,7B sin información de alineación publicada.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_M) pueden degradar la calidad de forma notable; no hay mediciones que cuantifiquen esa pérdida.
- Licencia Apache 2.0 permite uso comercial con atribución, pero el usuario debe verificar las condiciones del modelo base y de cualquier dependencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Spark-X2.6-1.7B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-1.7B-Base
- Repositorio GGUF del autor original: https://huggingface.co/XHToken/Spark-X2.6-1.7B-GGUF
- Model card del modelo base en el commit referenciado: https://huggingface.co/XHToken/Spark-X2.6-1.7B-GGUF/blob/7e0f9a16bda4e6e2dd32db4604f63e458fe39d42/README.md
- llama.cpp (repositorio del runtime): https://github.com/ggml-org/llama.cpp
