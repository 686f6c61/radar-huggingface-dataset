# optimainetwork/tweet-qwen35-4b-v2-GGUF

## Resumen

`optimainetwork/tweet-qwen35-4b-v2-GGUF` es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-4B orientado a una tarea muy concreta: convertir una idea breve ("spark") en un post de X (Twitter) con tono humano, respetando instrucciones de estilo, longitud y formato, incluidos hilos numerados. Lo publica el usuario `optimainetwork` y se distribuye en formato GGUF (cuantización Q4_K_M) para su uso en Ollama o llama.cpp.

El modelo tiene 4.326.350.848 parámetros (4,33 mil millones) y un tamaño de repositorio de 2,8 GB. Está pensado para proveedores comunitarios de OptimAI Router que lo ejecutan localmente con Ollama, no como asistente conversacional general. Su relevancia radica en que demuestra un caso de uso de ajuste fino muy especializado sobre un modelo pequeño, con una evaluación centrada en la detección de texto humano frente a IA.

La licencia es Apache 2.0, heredada del modelo base, y el idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; detalles internos no disponibles) |
| Parámetros totales | 4.326.350.848 (4,33 mil millones) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (2.783.446.464 bytes) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen3.5-4B (relación: finetune) |
| Tamaño del repositorio | 2,8 GB |
| Librería | gguf |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,33 mil millones de parámetros. No se proporciona información sobre la arquitectura interna detallada del modelo base ni sobre innovaciones técnicas específicas (atención lineal, decodificación especulativa, etc.). Los pesos del modelo base fueron modificados mediante ajuste fino.

El entrenamiento se realizó sobre un conjunto pequeño de publicaciones públicas de X. No se especifica el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que el modelo espera su propio system prompt (definido en el Modelfile de Ollama) y muestreo por temperatura simple; conviene desactivar el modo de razonamiento (etiquetas think) durante la inferencia.

## Capacidades

- Generación de texto orientada a la redacción de posts de X (tweets) a partir de una idea breve.
- Seguimiento de instrucciones de tono: formal, divertido, triste, entre otros.
- Control de longitud: posts cortos y posts largos.
- Generación de hilos numerados (por ejemplo, hilos de 4 partes con formato 1/4 a 4/4).
- Escritura en inglés únicamente.
- No es un asistente conversacional general ni verifica hechos.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso.
- El modo de razonamiento (etiquetas think) debe desactivarse según las instrucciones del autor.

## Casos de uso

- Redacción de borradores de posts para redes: el modelo transforma una idea aproximada en un tweet con tono natural, útil para equipos de contenido que quieren acelerar la creación de borradores antes de revisión humana.
- Generación de hilos explicativos: a partir de un resumen de un lanzamiento o métrica (por ejemplo, una reducción de latencia de 800 ms a 120 ms), el modelo produce hilos numerados de 4 partes, adecuados para comunicar novedades técnicas en X.
- Variantes de tono para A/B testing de mensajes: permite generar versiones formal, divertida o triste de un mismo mensaje para comparar engagement, dado que el modelo sigue instrucciones de tono de forma explícita.
- Automatización de borradores en pipelines de contenido: integrado vía Ollama en un flujo que recibe ideas desde un CMS o una cola de tareas y devuelve borradores para revisión editorial, aprovechando su despliegue local y su tamaño reducido (2,8 GB).
- Proveedores comunitarios en OptimAI Router: el modelo fue construido específicamente para proveedores que ejecutan modelos en Ollama, por lo que encaja en infraestructuras distribuidas de inferencia local.
- Prototipado de asistentes de escritura especializados: sirve como ejemplo de fine-tune pequeño y ligero para tareas de redacción acotadas, ejecutable en hardware de consumo.
- Evaluación de detección humano/IA: el modelo puede emplearse en experimentos sobre naturalidad de texto generado, ya que el autor publica métricas con un detector de tweets humano frente a IA.

## Benchmarks y rendimiento

El autor publica una evaluación con 71 "sparks" retenidos de 10 autores no vistos en entrenamiento, puntuados por un detector abierto de tweets humano frente a IA (ensemble de 3 modelos, 92,6 % ROC-AUC en autores no vistos). La métrica es la probabilidad media (en porcentaje) de que el detector juzgue el borrador como escrito por un humano (una sola semilla para el GGUF Q4_K_M).

| Modelo | Media p(humano) |
|---|---|
| Qwen3.5-4B base (subconjunto de 12 sparks) | 20,4 |
| Este modelo, GGUF Q4_K_M | 53,8 |
| Tweets humanos reales para los mismos sparks | 59,5 |

El autor indica además que, en comprobaciones locales, el modelo siguió correctamente instrucciones de tono `formal`, `funny`, `sad`, posts largos e hilos numerados de 4 partes. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 2,78 GB, por lo que se necesita aproximadamente 3-4 GB de VRAM o memoria unificada para cargar el modelo con margen para el contexto.
- GPU recomendadas: no se especifican; por tamaño, cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4090, así como en Apple Silicon con memoria unificada suficiente.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs con 6 GB o más de VRAM.
- Opciones de despliegue: Ollama 0.40.21 o posterior (probado en 0.40.21) o llama.cpp con soporte para Qwen3.5. El autor proporciona un Modelfile con parámetros recomendados: temperatura 0,72, top_k 0, top_p 1, min_p 0, repeat_penalty 1, num_predict 1024 y stop `<|im_end|>`. Es obligatorio fijar explícitamente `top_k 0` y `top_p 1`, ya que Ollama aplica por defecto top_k 40 y top_p 0,9.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados frente a otros fine-tunes especializados en redacción de tweets. Como referencia estructural, se compara con el modelo base del que deriva:

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| tweet-qwen35-4b-v2-GGUF | 4,33 mil millones | No disponible | Apache 2.0 | GGUF (Q4_K_M) | Fine-tune para tweets en inglés; p(humano) 53,8 en la evaluación del autor |
| Qwen/Qwen3.5-4B (base) | 4,33 mil millones | No disponible | Apache 2.0 | No disponible | Modelo base general; p(humano) 20,4 en subconjunto de 12 sparks |

Otros modelos comparables de la misma categoría (fine-tunes pequeños para redacción social): no disponible.

## Limitaciones y advertencias

- Escribe únicamente tweets e hilos cortos en inglés a partir de una idea o instrucción simple; no es un asistente conversacional general.
- No verifica hechos: puede inventar detalles o alterar cifras (el autor documenta un caso en el que `120ms` se convirtió en `12ms` en una prueba de hilo). Es necesario revisar los borradores antes de publicar.
- Los posts largos y los hilos pueden sonar ligeramente más formales o ensayísticos que los tweets cortos e informales.
- Memorización: en los 71 sparks retenidos, ningún borrador compartió 8 palabras consecutivas con ningún tweet de entrenamiento, según el autor.
- Riesgo de uso indebido: una puntuación de detector no prueba que un texto sea humano; el autor advierte explícitamente contra usar el modelo para engañar, suplantar a personas reales o gestionar cuentas falsas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un derivado de Qwen3.5-4B conviene revisar también los términos del modelo base.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de contexto: la longitud de contexto no está especificada.
- El modelo requiere su propio system prompt; en Ollama, un mensaje de sistema del llamador sustituye al del Modelfile, lo que puede degradar el comportamiento si no se respeta.

## Enlaces

- Hugging Face: https://huggingface.co/optimainetwork/tweet-qwen35-4b-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
