# roplen/zob-1.0-pycoder

## Resumen

Zob 1.0 PyCoder es un modelo de lenguaje minúsculo (98.920 parámetros) entrenado desde cero por el usuario roplen como proyecto personal, especializado en generación de código Python. Se distribuye en formato GGUF para su uso con llama.cpp, Ollama y LM Studio, y emplea una arquitectura tipo transformer de 4 capas con una dimensión oculta de 40 y un contexto de apenas 128 caracteres.

El modelo se entrenó específicamente sobre el dataset flytech/python-codes-25k y su interés residuo es académico y educativo: sirve para experimentar con el ciclo completo de entrenamiento e inferencia de un LLM con recursos muy limitados (una única RTX 4060). No es un modelo para uso en producción bajo ningún criterio; el propio autor advierte de que alucina, pierde el hilo y solo el 42 % de sus respuestas son Python válido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (4 capas, d_model 40, 4 cabezas, SwiGLU 144) |
| Parametros totales | 98.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 caracteres |
| Tipos de cuantizacion | F32 (sin cuantizacion; el autor indica que cuantizar ahorra casi nada) |
| Idiomas soportados | Ingles y Python (vocabulario ASCII imprimible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (arquitectura `llama` estandar), tambien pesos PyTorch originales |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer estándar muy compacta: 4 capas, dimensión de modelo 40, 4 cabezas de atención y bloque feed-forward SwiGLU de 144 unidades. Se entrenó desde cero con un barrido pequeño sobre tasa de aprendizaje y forma de la red, seleccionando el mejor resultado tras 10.000 pasos. El conjunto de entrenamiento principal es flytech/python-codes-25k, complementado con ejemplos aritméticos generados por script (siempre correctos). No se empleó RLHF ni DPO.

Una innovación práctica destacable es la gestión del vocabulario y del fin de secuencia: el vocabulario cubre los 95 caracteres ASCII imprimibles más el salto de línea, descartando otros caracteres como tildes o emoji, y se usa el carácter `~` como token de fin de texto (la generación se detiene al emitirlo). El autor verificó la fidelidad de la conversión GGUF frente al modelo PyTorch original: mismo token y misma salida greedy en todas las pruebas, con log-probabilidades con una diferencia inferior a 0,01.

## Capacidades

- Generación de código Python a partir de una instrucción escrita como comentario Python seguido de salto de línea.
- Generación de texto genérico en inglés a nivel muy básico (vocabulario ASCII).
- Modelo condicionado por prompt de formato fijo: `# instruccion` y nueva línea.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidades de visión, audio ni modo thinking.
- Multilingüe: no; solo inglés y Python en ASCII.

## Casos de uso

- Docencia introductoria sobre LLM: un ejemplo perfecto para que estudiantes comprendan el entrenamiento completo desde cero y la conversión a GGUF con recursos de consumo (RTX 4060).
- Experimentos de tokenización extrema: probar cómo un vocabulario de 96 caracteres afecta a la calidad y la longitud de contexto, en un aula o laboratorio de investigación.
- Banco de pruebas de pipelines llama.cpp / Ollama / LM Studio: por su tamaño mínimo y su salida determinista greedy, sirve para validar integraciones de inferencia local.
- Comparativas de formato: verificar tolerancia a cuantizaciones (el autor concluye que no merece la pena en este tamaño) como caso límite de las herramientas.
- Generación de plantillas de código triviales con fines de estudio (por ejemplo, esbozos de bucles o funciones sencillas) aceptando que el 58 % de las salidas no serán Python válido.
- Experimentación con decodificación y temperatura en modelos pequeños para investigar la degradación de salida con contexto limitado (128 caracteres).
- Reproducción educativa de un pipeline completo de entrenamiento-evaluación-despliegue en un único archivo GGUF de pequeño tamaño.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Python test loss | 1,035 nats/char |
| Respuestas Python validas | 42 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: menos de 1 MB en F32 por el tamaño del modelo (98.920 pesos), insignificante en cualquier GPU o CPU.
- GPU recomendadas: cualquiera; el modelo cabe en CPU y en GPUs integradas.
- Cabe en cualquier GPU de consumo (RTX 4060, incluso iGPU) y en CPUs modestas.
- Opciones de despliegue: llama.cpp (`llama-cli -m zob-1.0-pycoder.gguf`), Ollama (`ollama run hf.co/roplen/zob-1.0-pycoder`) y LM Studio (buscando `roplen/zob-1.0-pycoder`).
- Latencia y throughput: no disponibles explícitamente; por el tamaño y el contexto de 128 caracteres, la generación es prácticamente instantánea incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Zob 1.0 PyCoder | 98.920 | 128 caracteres | Apache 2.0 | Python, entrenado desde cero |
| Zob 1.0 (modelo base) | no disponible | no disponible | no disponible en la informacion | igual dataset, forma más ancha y menos profunda |
| Otros modelos desde cero de autor (p. ej. nanoGPT) | variable, muy pequeño | variable | variable | didactico |
| Modelos LLM de codigo de referencia (p. ej. Codex, StarCoder) | miles de millones | miles de tokens | varias | produccion |

No hay disponibles resultados comparativos publicados frente a modelos similares en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de juguete: el autor indica explícitamente que es para diversión y aprendizaje, no para uso real.
- Alto riesgo de alucinación y pérdida de coherencia; 58 % de respuestas no son Python válido.
- Contexto de solo 128 caracteres: más allá de eso la salida se degrada completamente al no haber sido entrenado para ello.
- Vocabulario restringido a ASCII imprimible: los caracteres acentuados, emoji y Unicode se eliminan.
- El token `~` actúa como fin de texto, por lo que aparecerá en prompts o salidas y truncará la generación.
- Licencia Apache 2.0 para los pesos; el dataset flytech/python-codes-25k tiene su propia licencia MIT, que hay que respetar por separado.
- Sin soporte de herramientas (tool calling), agentes ni capacidades multimodales; no apto para pipelines de producción.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/roplen/zob-1.0-pycoder
- Dataset de entrenamiento: https://huggingface.co/datasets/flytech/python-codes-25k
