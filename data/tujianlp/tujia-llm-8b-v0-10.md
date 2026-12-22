# TujiaNLP/tujia-llm-8b-v0.10

## Resumen

tujia-llm-8b-v0.10 es un adaptador LoRA de generacion de texto para la lengua tujia, desarrollado por TujiaNLP sobre el modelo base Qwen/Qwen3-8B (version base, no instruct). Se distribuye como un release de investigacion (research preview) cuyo objetivo es establecer disponibilidad y mejorar la recuperacion lexica y la preservacion del tono respecto a versiones anteriores, no alcanzar calidad de traduccion autoritativa. Cubre busqueda de palabras chino-tujia y traduccion de frases en ambos sentidos, ademas de tujia-ingles.

El modelo se entrena e infiere con la conversion MLX del base (mlx-community/Qwen3-8B-bf16), por lo que esta orientado a entornos Apple Silicon. La etapa v0.10 corresponde al checkpoint de 2.500 pasos de un entrenamiento acumulado de 101.500 pasos, con 335.978 filas de entrenamiento y 218.945 pares prompt-respuesta unicos. Es relevante ahora porque aborda un idioma de muy bajos recursos con normalizacion IPA que preserva los valores tonales originales por variedad dialectal, un detalle tecnico poco comun en este tipo de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3-8B) con adaptador LoRA |
| Parametros totales | No disponible (el adaptador LoRA tiene rango 16 en 16 capas; el repo ocupa 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con secuencia de 512 tokens) |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia en bf16 via MLX) |
| Idiomas soportados | zh, en (tareas chino-tujia y tujia-ingles) |
| Licencia | other / research-preview (enlace a NOTICE en GitHub) |
| Formato de pesos | MLX (adaptador LoRA; base en bf16 MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B en su version base, no instruct, de modo que todo el comportamiento de seguimiento de instrucciones proviene del SFT aplicado mediante el adaptador. El ajuste fino usa LoRA con rango 16, 16 capas, escala 32 y dropout 0,05. El entrenamiento acumula 101.500 pasos repartidos en ocho etapas (v0.1 a v0.10), con batch size 4, longitud de secuencia 512 y learning rate de 2e-5 a 1e-5 en las primeras etapas y 5e-6 desde v0.7.

La receta de datos de v0.10 combina 273.982 filas heredadas de v0.9 (tras eliminar 30.143 prompts de dialecto comarcal), 333 pares de frases verificados en ambos sentidos con sobremuestreo x4, 6.063 entradas de encuesta linguistica y 315 frases de cuatro puntos de encuesta (保靖, 龙山, 碗米坡, 泸溪潭溪), 8.443 entradas de diccionario por punto de origen y 6 entradas nuevas verificadas. El texto de entrenamiento usa pinyin Ye en ASCII y la IPA se emite como campo de salida para evitar que el tokenizador divida simbolos foneticos. Toda la IPA se normaliza con TujiaNLP 0.7.1 (aspiracion h a ʰ, variantes de glifos y superindices tonales unificados), preservando los valores tonales originales sin fusionarlos entre dialectos. La mezcla de tareas incluye 87.713 filas de traduccion chino-tujia, 82.843 tujia-chino, 62.419 de busqueda chino-tujia, 70.908 de busqueda tujia-chino y 30.500 de traduccion tujia-ingles.

## Capacidades

- Generacion de texto y traduccion de frases entre chino y tujia en ambos sentidos, y de tujia a ingles.
- Busqueda lexica de palabras (chino a tujia y tujia a chino) con etiquetas de punto dialectal opcionales, por ejemplo (保靖话).
- Salida en IPA normalizada con preservacion de tonos y estilo ASCII.
- Seguimiento de instrucciones derivado exclusivamente del SFT del adaptador, ya que el base no es instruct.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas a zh, en y tujia; no se documenta vision ni audio.

## Casos de uso

- Anotacion asistida en investigacion linguistica: el modelo genera candidatos lexicos y frases que un linguista revisa, aprovechando la normalizacion IPA con tonos preservados.
- Borradores de traduccion en prototipos: util para obtener primeras versiones de frases chino-tujia o tujia-chino que despues se validan manualmente.
- Verificacion cruzada en lexicografia: las entradas de diccionario por punto dialectal permiten contrastar candidatos con confirmacion humana obligatoria.
- Encuestas y documentacion dialectal: las etiquetas de punto (保靖, 龙山, 永顺, 来凤, 碗米坡, 泸溪潭溪, 仙仁) permiten generar variantes asociadas a cada variedad.
- Investigacion sobre idiomas de bajos recursos: sirve como referencia reproducible de un pipeline LoRA sobre un base de 8B con datos internos y evaluacion congelada.
- Exploracion de traduccion tujia-ingles: cubre el par tujia-ingles con 30.500 filas de entrenamiento, util para materiales de divulgacion preliminares.

## Benchmarks y rendimiento

Evaluacion con conjuntos gold congelados (seed 42) y normalizacion unificada con preservacion de tono:

| Metrica | v0.6 | v0.8 | v0.9 | v0.10 |
|---|---|---|---|---|
| Lexicon 500, primer candidato exacto | 6,8% | 16,2% | 17,6% | 19,2% |
| Lexicon 500, similitud de edicion | 0,5052 | 0,6161 | 0,6237 | 0,6381 |
| Lexicon 500, similitud >= 0,8 | 14,8% | 32,0% | 34,4% | 36,6% |
| Single-entry 250, exacto | 2,8% | 2,0% | 3,2% | 3,2% |
| Single-entry 250, similitud | 0,4391 | 0,4508 | 0,4464 | 0,4691 |
| Single-entry 250, similitud >= 0,8 | 9,2% | 10,4% | 8,0% | 13,6% |
| Frases 100, similitud IPA | 0,3577 | 0,4767 | 0,4703 | 0,4938 |

Conjunto suplementario de uso real (100 prompts):

| Tarea | v0.10-2.5k |
|---|---|
| Chino palabra a tujia (lookup_zh, similitud) | 0,4252 |
| Tujia palabra a chino (lookup_tj, similitud) | 0,2167 |
| Chino a tujia frase (translate_zh, similitud) | 0,4936 |
| Tujia a chino frase (translate_tj, similitud) | 0,1500 |

La similitud de frases es una ratio de similitud de secuencias de caracteres sobre IPA con tonos, no una tasa de acierto. La decodificacion usa frases completas con limite de 320 tokens.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el base Qwen3-8B en bf16 requiere aproximadamente 16 GB de memoria.
- Entorno objetivo: Apple Silicon con MLX (la libreria declarada es mlx); no se documentan requisitos para GPU NVIDIA.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- No se documentan latencia ni throughput estimados.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. Como referencia, el propio base Qwen/Qwen3-8B es el punto de partida, pero no se ofrecen datos de comparacion con otros modelos de traduccion para idiomas de bajos recursos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tujia-llm-8b-v0.10 | No disponible (adaptador sobre 8B) | No disponible | research-preview | Hugging Face, MLX |
| Qwen/Qwen3-8B (base) | 8B | No disponible | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- La busqueda exacta sigue por debajo del 20%; el modelo emite a menudo varios candidatos (por ejemplo zɤ⁵³；zɤ⁵⁵).
- Es un research preview: no apto para publicacion, materiales educativos ni documentos oficiales sin revision.
- No apto para contextos medicos, legales o de seguridad publica.
- No apto para canciones populares, lenguaje ritual, poesia u otros registros de bajos recursos.
- El tujia del sur (Luxi) es la variedad mas debil en todas las versiones.
- Sin etiqueta de punto dialectal, el modelo sigue las formas norteñas dominantes.
- Riesgo de alucinacion en traduccion y recuperacion lexica; se requiere confirmacion humana.
- Licencia research-preview con restricciones para uso comercial; consultar el NOTICE en GitHub.
- El base no es instruct, por lo que el seguimiento de instrucciones depende por completo del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/TujiaNLP/tujia-llm-8b-v0.10
- Licencia (NOTICE): https://github.com/ibaibing/tujia-llm/blob/main/NOTICE
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Conversion MLX del base: https://huggingface.co/mlx-community/Qwen3-8B-bf16
