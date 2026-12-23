# tsubaki39/Evil-1

## Resumen

Evil-1 es un modelo de lenguaje en chino simplificado a nivel de carácter (character-level), desarrollado por el usuario tsubaki39 y publicado en formato GGUF. Con 38 millones de parámetros en su variante Mini (la versión listada en el Hub) y 76 millones en la variante completa, está diseñado específicamente para puntuar candidatos de pinyin y decodificar frases completas en un contexto de método de entrada (input method) local.

A diferencia de los modelos basados en BPE o SentencePiece, Evil-1 opera con un vocabulario de 8.192 tokens donde cada token corresponde directamente a un carácter UTF-8: 8.012 caracteres chinos simplificados, 95 caracteres ASCII y 81 signos de puntuación, más cuatro tokens especiales. Esto permite alimentar `[CLS]`, contexto opcional y caracteres candidatos para obtener log-probabilidades del siguiente carácter.

El modelo es relevante porque aborda un nicho concreto —la desambiguación de homófonos en chino— con un tamaño muy reducido (38-76M parámetros) que cabe en CPU y en GPUs de consumo, usando una arquitectura llama estándar y una ventana de contexto de 512 tokens. Su licencia CC BY-SA 4.0 permite uso comercial con atribución y compartir-alike.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama (RMSNorm, RoPE, SwiGLU, GQA, sin bias, embeddings atados) |
| Parámetros totales | 38,0M (Evil-1 Mini) / 76,0M (Evil-1) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | Q8_0 (recomendado para CPU), F16 |
| Idiomas soportados | Chino simplificado (zh) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF |

Detalles de arquitectura por variante:

| Modelo | Capas | Hidden | Cabezas (Q/KV) | FFN | Contexto | Params | Q8_0 | F16 |
|---|---|---|---|---|---|---|---|---|
| Evil-1 | 16 | 640 | 10 / 2 | 1.792 | 512 | 76,0M | 77,2 MB | 145,2 MB |
| Evil-1 Mini | 12 | 512 | 8 / 2 | 1.408 | 512 | 38,0M | 38,7 MB | 72,6 MB |

## Arquitectura y entrenamiento

Evil-1 emplea una arquitectura transformer tipo llama estándar con normalización RMSNorm, RoPE (tipo `GGML_ROPE_TYPE_NORM`), activación SwiGLU, atención con query grouping (GQA) y embeddings atados entre entrada y salida. No utiliza sesgos en las capas lineales. La tokenización es a nivel de carácter mediante búsqueda directa UTF-8 en `tokenizer.ggml.tokens`, con un vocabulario de 8.192 tokens.

El entrenamiento se realizó sobre aproximadamente 8.800 millones de tokens de chino simplificado (convertidos con OpenCC `t2s`) procedentes de Ultra-FineWeb (zh), Fineweb-Edu-Chinese-V2.1, fineweb-2 (`cmn_Hani`), Wikipedia en chino y MNBVC (subconjuntos zhihu, pkuhole, tianya, smder, it_blog y news), empaquetados como mezcla de párrafos y frases sueltas con `seq_len = 256`. Evil-1 se entrenó con 9.800 millones de tokens en preentrenamiento WSD más 655 millones de tokens en una fase de cooldown consciente de homófonos. Evil-1 Mini se entrenó con 9.200 millones de tokens WSD más 655 millones de tokens de cooldown con destilación de logits desde Evil-1 y pérdida consciente de homófonos.

## Capacidades

- Generación de texto a nivel de carácter en chino simplificado.
- Puntuación de candidatos de pinyin: dado `[CLS]`, contexto previo y caracteres candidatos, devuelve log-probabilidades del siguiente carácter.
- Decodificación de frases completas mediante búsqueda en haz (beam search) sobre secuencias de pinyin.
- Desambiguación de homófonos, con una precisión top-1 del 92,13% en el conjunto interno de evaluación.
- Modelado de lenguaje puro (pure-LM) sin necesidad de diccionario previo.
- Soporte de contexto corto (512 tokens) para desambiguación dependiente de contexto.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Método de entrada (IME) en escritorio: el modelo puntúa candidatos de pinyin carácter a carácter y permite seleccionar la opción más probable en función del contexto, con un tamaño de 38-77 MB que cabe en memoria y se ejecuta en CPU con cuantización Q8_0.
- Decodificación de frases completas en IME: mediante beam search de ancho 8 sobre la secuencia de pinyin, el modelo puede convertir una frase entera de pinyin en caracteres chinos sin diccionario adicional.
- Corrección de homófonos en texto ya escrito: dado un contexto y un carácter dudoso, el modelo devuelve la probabilidad de cada candidato homófono, útil para posprocesado de transcripciones o OCR.
- Autocompletado de texto en chino en editores y formularios: con contexto de hasta 512 tokens, el modelo puede predecir el siguiente carácter en campos de entrada o en líneas de texto cortas.
- Evaluación de modelos de lenguaje en chino a nivel de carácter: sirve como línea base ligera para comparar técnicas de desambiguación de homófonos o de decodificación restringida.
- Investigación en modelos character-level: al tener un vocabulario cerrado de 8.192 tokens y una arquitectura llama estándar, es un banco de pruebas reproducible para estudiar el efecto de la tokenización a nivel de carácter en chino.
- Integración en pipelines de teclado en dispositivos de recursos limitados: al ejecutarse en CPU con Q8_0 y ocupar menos de 80 MB, es adecuado para entornos embebidos o móviles donde no cabe un modelo BPE grande.

## Benchmarks y rendimiento

Evaluación interna sobre un conjunto de 200 frases en pinyin mandarín (beam search puro de LM, ancho 8, Q8_0, sin diccionario previo):

| Modelo | Sentence Acc | Char Acc | Homophone Top-1 | Homophone PPL ↓ |
|---|---|---|---|---|
| Evil-1 | 86,50% | 99,00% | 92,13% | 1,270 |
| Evil-1 Mini | 83,50% | 98,47% | 91,04% | 1,305 |

Resultados por dominio (Char Acc / Sentence Acc):

| Modelo | Daily Chat | Formal / News | Tech & Mixed | Confusable | Context |
|---|---|---|---|---|---|
| Evil-1 | 98,3% / 84,4% | 99,7% / 92,5% | 98,5% / 75,0% | 99,3% / 88,9% | 97,9% / 93,3% |
| Evil-1 Mini | 98,4% / 82,2% | 99,7% / 92,5% | 96,9% / 67,5% | 98,7% / 84,4% | 97,9% / 93,3% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en Q8_0 (38,7 MB para Mini, 77,2 MB para Evil-1) y menos de 150 MB en F16 (72,6 MB y 145,2 MB respectivamente).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere GPU dedicada. Funciona en CPU con Q8_0.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en GPUs integradas.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y cualquier runtime compatible con GGUF. El autor recomienda Q8_0 para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los modelos de lenguaje character-level para chino con tamaño inferior a 100M parámetros y orientados a IME son poco frecuentes en el ecosistema open source, y no se han encontrado alternativas documentadas en la información disponible.

| Modelo | Params | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Evil-1 | 76,0M | 512 | CC BY-SA 4.0 | GGUF en Hugging Face |
| Evil-1 Mini | 38,0M | 512 | CC BY-SA 4.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta chino simplificado; no está entrenado para chino tradicional ni para otros idiomas.
- La ventana de contexto es de 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- El vocabulario está limitado a 8.012 caracteres chinos simplificados, 95 ASCII y 81 signos de puntuación; caracteres fuera de ese conjunto se mapean a `[UNK]`.
- Existe riesgo de alucinación y de selección incorrecta de homófonos en dominios técnicos o mixtos, donde la precisión de frase baja al 75,0% en Evil-1 y al 67,5% en Mini.
- La licencia CC BY-SA 4.0 permite uso comercial, pero exige atribución y compartir-alike: las obras derivadas deben distribuirse bajo la misma licencia.
- El modelo está orientado a puntuación de candidatos y decodificación de pinyin, no a generación de texto libre de propósito general; su uso fuera de ese nicho puede dar resultados pobres.
- No se documentan mecanismos de seguridad, filtrado de contenido ni mitigación de sesgos.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsubaki39/Evil-1
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Dataset Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset Fineweb-Edu-Chinese-V2.1: https://huggingface.co/datasets/opencsg/Fineweb-Edu-Chinese-V2.1
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset MNBVC: https://huggingface.co/datasets/liwu/MNBVC
