# zhigui/catpaw-models

## Resumen

CatPaw Typing Models v1 es una colección de dos modelos convertidos a Core ML para su uso en CatPaw, un teclado para macOS. No se trata de modelos entrenados por el autor, sino de conversiones de modelos upstream: Wenzhong 2.0 (IDEA-CCNL, GPT-2 de 110M con tokenizador BERT) para chino y GPT-2 Small (OpenAI, 124M) para inglés. El repositorio lo publica el usuario zhigui y su función es la mejora de la entrada de texto en el teclado: el modelo chino reordena candidatos existentes y el inglés genera sugerencias de escritura.

La relevancia de esta ficha es limitada en el contexto de IA generativa general: no es un modelo de propósito general, sino un artefacto de inferencia en dispositivo (on-device) empaquetado como pesos Core ML con cuantización INT8 por canal y estado KV en FP16. Los archivos pesan 90,7 MB (chino) y 111,7 MB (inglés), lo que refleja el tamaño compacto de los modelos base. El repositorio completo ocupa 0,2 GB.

Ambos paquetes están pensados para Apple silicon, con objetivo macOS 15 (probados en macOS 26, no en macOS 15 según la model card). El teclado funciona sin descargar estos modelos, por lo que son componentes opcionales. La licencia es distinta para cada artefacto (Apache 2.0 para el chino, Modified MIT de OpenAI para el inglés), lo que condiciona su reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) en ambos casos; conversión a Core ML |
| Parametros totales | Chino: 110M (Wenzhong 2.0); inglés: 124M (GPT-2 Small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos INT8 con firma por canal; estado KV en FP16 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Por artefacto: Apache 2.0 (chino), Modified MIT de OpenAI (inglés) |
| Formato de pesos | Core ML compilado (paquetes .zip con modelos Core ML y tokenizadores) |

## Arquitectura y entrenamiento

Ambos modelos son transformers decoder-only de la familia GPT-2. El modelo chino parte de IDEA-CCNL Wenzhong 2.0, un GPT-2 de 110M parámetros con tokenizador BERT; el inglés parte de OpenAI GPT-2 Small, de 124M parámetros. No hay entrenamiento propio por parte de CatPaw: la model card indica explícitamente que son conversiones, no modelos entrenados por CatPaw.

La innovación técnica está en el proceso de conversión y despliegue: pesos cuantizados a INT8 con firma por canal y estado KV en FP16, empaquetados como modelos Core ML compilados para Apple silicon. Los tokenizadores upstream se incluyen en cada archivo. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO, ya que corresponden a los modelos upstream y no se detallan en la información disponible.

## Capacidades

- Generación de texto y sugerencias de escritura en inglés (GPT-2 Small).
- Reordenación (reranking) de candidatos existentes en chino (Wenzhong 2.0).
- Ejecución local en dispositivo sobre Apple silicon mediante Core ML.
- Soporte de dos idiomas: chino e inglés.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.
- No es un modelo de reconocimiento de voz (la model card lo aclara explícitamente).

## Casos de uso

- Mejora de entrada de texto en macOS: el paquete chino reordena los candidatos que ya genera el teclado CatPaw, de modo que el usuario ve primero las opciones más probables según el contexto.
- Sugerencias de escritura en inglés: el paquete basado en GPT-2 Small genera candidatos de continuación mientras el usuario escribe, integrado en el ajuste "Typing Enhancement" de CatPaw.
- Despliegue totalmente offline: al ejecutarse en local con Core ML, es adecuado para entornos sin conectividad o con requisitos de privacidad, ya que el texto no sale del dispositivo.
- Integración en aplicaciones de teclado de terceros: los paquetes Core ML pueden reutilizarse como componente de reranking o de generación de candidatos en otras apps de entrada para macOS, respetando las licencias upstream.
- Prototipado de IME sobre Apple silicon: sirve como ejemplo de conversión de GPT-2 a Core ML con INT8 y KV en FP16 para equipos que quieran replicar el pipeline.
- Evaluación de modelos pequeños en dispositivo: útil para comparar latencia y calidad de un GPT-2 de 110-124M cuantizado frente a alternativas en el mismo rango de tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; son modelos Core ML para Apple silicon y se ejecutan en memoria unificada. Los tamaños de archivo son 90,7 MB (chino) y 111,7 MB (inglés), lo que da una idea del peso en disco y en memoria.
- GPU recomendadas: Apple silicon (M-series) con Core ML; no se documentan requisitos para GPU NVIDIA.
- ¿Cabe en GPU de consumo? El despliegue previsto es en dispositivo Apple, no en GPU dedicada; por tamaño, un modelo de 110-124M cuantizado a INT8 cabría en cualquier GPU de consumo, pero no es el formato soportado.
- Opciones de despliegue: Core ML en macOS; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| CatPaw Typing Models v1 (zh) | 110M | No disponible | Apache 2.0 | Core ML, on-device |
| CatPaw Typing Models v1 (en) | 124M | No disponible | Modified MIT (OpenAI) | Core ML, on-device |
| Wenzhong 2.0 (upstream) | 110M | No disponible | Apache 2.0 | PyTorch / safetensors |
| GPT-2 Small (upstream) | 124M | 1024 tokens (estándar GPT-2) | Modified MIT | PyTorch / safetensors |

La comparación relevante es con los modelos upstream: CatPaw no aporta pesos nuevos, sino conversiones cuantizadas para Core ML. Frente a alternativas de teclado en dispositivo, no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No son modelos de propósito general: están diseñados para sugerencias y reranking de entrada de texto en un teclado concreto.
- El modelo chino solo reordena candidatos existentes; no genera texto libre de forma autónoma según la model card.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero heredados de los modelos upstream (GPT-2 y Wenzhong 2.0).
- Licencia por artefacto: el uso comercial exige revisar los términos de cada upstream (Apache 2.0 para el chino, Modified MIT de OpenAI para el inglés); no hay una licencia única para el repositorio.
- Compatibilidad: objetivo macOS 15, probado en macOS 26 y no en macOS 15 según la model card; requiere Apple silicon.
- Longitud de contexto no documentada; en GPT-2 el estándar es 1024 tokens, pero no se confirma para estas conversiones.
- Verificación de integridad: existen archivos .sha256 para descargas manuales; conviene comprobarlos.
- Idiomas limitados a chino e inglés; no hay soporte documentado de castellano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zhigui/catpaw-models
- Modelo upstream chino (Wenzhong 2.0, IDEA-CCNL): https://huggingface.co/IDEA-CCNL/Wenzhong2.0-GPT2-110M-BertTokenizer-chinese
- Modelo upstream inglés (GPT-2 Small, OpenAI): https://huggingface.co/openai-community/gpt2
- Licencia del artefacto chino: https://huggingface.co/zhigui/catpaw-models/blob/main/LICENSE-zh.txt
- Licencia del artefacto inglés: https://huggingface.co/zhigui/catpaw-models/blob/main/LICENSE-en.txt
- Sección de licencias del repositorio: https://huggingface.co/zhigui/catpaw-models#licenses
