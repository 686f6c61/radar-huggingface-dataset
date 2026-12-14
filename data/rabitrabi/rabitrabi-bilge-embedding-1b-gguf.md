# rabitrabi/rabitrabi-Bilge-embedding-1B-GGUF

## Resumen

rabitrabi-Bilge-embedding-1B-GGUF es una conversión no oficial a formato GGUF del modelo de embeddings BILGEM-AI/Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM (Turquía). Se trata de un modelo de extracción de características y similitud semántica orientado al turco como idioma principal, con soporte secundario de inglés, que emplea atención bidireccional, mean pooling y produce vectores de 2048 dimensiones.

La relevancia de esta conversión radica en que permite ejecutar el modelo en entornos de inferencia locales como Ollama y llama.cpp, sin necesidad de infraestructura de transformers. El autor proporciona dos variantes de tokenización: archivos "uyumlu" (compatibles) que funcionan en versiones estándar de Ollama y llama.cpp con el pre-tokenizador `llama-bpe`, y archivos que conservan la tokenización original y requieren un parche específico de llama.cpp.

El repositorio ocupa 7,8 GB e incluye cuantizaciones Q8_0 (1,4 GB) y F16 (2,5 GB) en ambas variantes de tokenización. La licencia es Bilge Community License 1.0, con términos adicionales de marca registrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención bidireccional y mean pooling (modelo de embeddings) |
| Parametros totales | No disponible (el nombre del modelo indica 1B, dato no verificado en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 y F16 |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Bilge Community License 1.0 (other) |
| Formato de pesos | GGUF |
| Dimension de embeddings | 2048 |
| Pipeline | sentence-similarity / feature-extraction |
| Modelo base | BILGEM-AI/Bilge-embedding-1B |
| Tamano del repositorio | 7,8 GB |

## Arquitectura y entrenamiento

El modelo base es un encoder transformer con atención bidireccional diseñado para generar embeddings de frases mediante mean pooling sobre las representaciones de los tokens, con una dimensión de salida de 2048. Está optimizado para turco como idioma principal, con capacidad secundaria en inglés. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO.

La conversión a GGUF no añade entrenamiento adicional. El autor ofrece dos rutas de tokenización: los archivos "uyumlu" emplean el pre-tokenizador `llama-bpe` para funcionar en Ollama y llama.cpp estándar, mientras que los archivos sin sufijo conservan la tokenización original y requieren aplicar el parche `bilge-llama.cpp.patch` sobre el commit `7bc9394` de llama.cpp. Existe un PR abierto en el repositorio de llama.cpp (PR #34397) para integrar esta tokenización.

## Capacidades

- Generación de embeddings de frases y documentos con vectores de 2048 dimensiones.
- Similitud semántica y recuperación de información (sentence-similarity).
- Búsqueda semántica y ranking de pasajes, con prefijos específicos para consultas (`Yönerge: …\nSorgu: `) y documentos (espacio único).
- Extracción de características (feature-extraction) para pipelines de NLP.
- Soporte multilingüe limitado a turco e inglés.
- Integración con Ollama mediante el endpoint `/api/embed` y con llama.cpp mediante el binario `llama-embedding`.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling ni agentes, al ser un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en corpus turcos: el modelo genera embeddings de 2048 dimensiones que permiten indexar y recuperar documentos por similitud semántica, con prefijos específicos para consultas y pasajes que mejoran la precisión del ranking.
- Sistemas RAG (retrieval-augmented generation) en turco: se puede usar como componente de recuperación en pipelines RAG, ejecutándose localmente vía Ollama o llama.cpp sin depender de APIs externas.
- Clasificación de textos por similitud: comparar embeddings de documentos contra prototipos de categorías para tareas de clasificación zero-shot o few-shot en turco.
- Deduplicación y agrupamiento de documentos: calcular similitud coseno entre embeddings para detectar duplicados o agrupar documentos temáticamente en corpus turcos.
- Motores de recomendación basados en contenido: representar ítems y consultas de usuario como vectores para recuperar elementos relevantes según similitud semántica.
- Evaluación de calidad de traducción o paráfrasis: medir la similitud semántica entre textos originales y traducidos o reformulados en turco e inglés.
- Filtrado de contenido y moderación semántica: comparar embeddings de mensajes contra vectores de referencia de contenido indeseado para detectar casos similares.

## Benchmarks y rendimiento

El autor publica una evaluación de recuperación sobre XQuAD turco (`google/xquad`, `xquad.tr`: 1190 preguntas, 240 párrafos), midiendo la posición del párrafo correcto en el ranking:

| Modelo | 1.ª posición | Top 5 | MRR |
|---|---|---|---|
| Bilge-embedding-1B original (transformers) | 89,7 % | 98,2 % | 0,935 |
| Uyumlu Q8 (Ollama) | 89,7 % | 98,2 % | 0,935 |
| Birebir Q8 (llama.cpp parcheado) | 89,2 % | 98,2 % | 0,933 |
| bge-m3 (Ollama, comparación) | 91,8 % | 98,8 % | 0,950 |

Además, el autor compara la similitud coseno de los embeddings GGUF frente al modelo original en 7 textos cortos en turco:

| Archivo | Similitud mínima | Similitud media |
|---|---|---|
| F16 (llama.cpp) | 0,988 | 0,997 |
| Q8_0 (llama.cpp) | 0,988 | 0,996 |
| Uyumlu Q8_0 (llama.cpp / Ollama) | 0,964 | 0,991 |

El autor advierte que estas pruebas no constituyen un benchmark formal y que los archivos F16 no se midieron en el test de XQuAD. También señala que la referencia de vectores debe generarse con transformers 4.57.1, no con la versión 5, donde se observaron pequeñas diferencias.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB para Q8_0 y 2,5 GB para F16, según el tamaño de los archivos GGUF publicados.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores. También puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, tanto en Q8_0 como en F16.
- Opciones de despliegue: Ollama (para archivos "uyumlu"), llama.cpp con el binario `llama-embedding` (para archivos parcheados o "uyumlu"), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (XQuAD tr MRR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-embedding-1B (original) | ~1B (según nombre) | No disponible | 0,935 | Bilge Community 1.0 | Hugging Face (transformers) |
| rabitrabi-Bilge-embedding-1B-GGUF | ~1B (según nombre) | No disponible | 0,935 (uyumlu Q8) / 0,933 (birebir Q8) | Bilge Community 1.0 | Hugging Face (GGUF) |
| bge-m3 | No disponible | No disponible | 0,950 | No disponible en la información | Ollama |

El autor indica que en el test de XQuAD turco, bge-m3 obtuvo resultados ligeramente superiores a Bilge, aunque la evaluación se limita a un único dataset y recomienda probar en el dominio propio.

## Limitaciones y advertencias

- Conversión no oficial: no está aprobada, probada ni soportada por TÜBİTAK ni TÜBİTAK BİLGEM.
- No se ha realizado entrenamiento adicional durante la conversión; los posibles cambios de calidad se deben únicamente a la cuantización y a la tokenización.
- Los archivos sin sufijo "uyumlu" requieren un parche específico de llama.cpp (commit `7bc9394` más `bilge-llama.cpp.patch`), lo que complica su despliegue en entornos estándar.
- Es obligatorio aplicar los prefijos correctos (`Yönerge: …\nSorgu: ` para consultas y un espacio para documentos) para obtener resultados comparables a los del modelo original.
- La referencia de vectores debe generarse con transformers 4.57.1; la versión 5 introduce pequeñas diferencias.
- El modelo está orientado principalmente al turco; su rendimiento en inglés u otros idiomas no está documentado.
- La licencia Bilge Community 1.0 incluye términos adicionales de marca registrada (`TRADEMARK.md`); es necesario revisar las restricciones de uso comercial antes de desplegarlo en producción.
- El autor advierte que las evaluaciones publicadas no constituyen un benchmark formal y se basan en un único dataset (XQuAD turco).
- Riesgo de sesgos y alucinación: no disponible en la información proporcionada; al ser un modelo de embeddings, el riesgo se manifiesta como recuperación de pasajes irrelevantes en lugar de generación de texto.

## Enlaces

- Hugging Face: https://huggingface.co/rabitrabi/rabitrabi-Bilge-embedding-1B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge: https://bilge.gov.tr/license
- PR en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/34397
- Dataset XQuAD: https://huggingface.co/datasets/google/xquad
