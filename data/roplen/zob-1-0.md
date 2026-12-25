# roplen/zob-1.0

## Resumen

Zob 1.0 es un modelo de lenguaje a nivel de carácter (character-level) de aproximadamente 98.256 parámetros, desarrollado por el usuario roplen como proyecto personal "from scratch" entrenado en una única RTX 4060. Su objetivo no es competir con modelos de producción, sino demostrar de forma didáctica el ciclo completo de entrenamiento, exportación a GGUF y despliegue local con llama.cpp, LM Studio u Ollama.

La arquitectura es un transformer minúsculo de 3 capas con dimensión de modelo 48, 4 cabezas de atención y SwiGLU de 152 unidades, con una ventana de contexto de 128 caracteres. El vocabulario cubre los 95 caracteres ASCII imprimibles más el salto de línea, y el modelo se entrenó sobre el dataset `flytech/python-codes-25k` para generar código con apariencia de Python.

Es relevante ahora por su valor educativo y como referencia mínima reproducible: muestra resultados medibles (1.108 nats/char de pérdida en test, 34 % de salidas válidas como Python) y patrones de despliegue aplicables a cualquier modelo GGUF, con licencia Apache 2.0 y trazabilidad de la comparación frente al modelo original en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo `llama` (3 capas, d_model 48, 4 cabezas, SwiGLU 152), salida a nivel de caracter |
| Parametros totales | 98.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 caracteres |
| Tipos de cuantizacion | No soportada de forma util; el GGUF se distribuye en F32 porque cuantizar un modelo tan pequeno apenas ahorra espacio |
| Idiomas soportados | Ingles y Python |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, LM Studio y Ollama) |

## Arquitectura y entrenamiento

Modelo transformer decoder-only de 3 capas con dimensión de modelo 48, 4 cabezas de atención y bloque feed-forward SwiGLU de 152 unidades. No es MoE ni híbrido SSM: es un transformer estándar cuyo GGUF se exporta con la arquitectura `llama` de llama.cpp. El vocabulario es cerrado: los 95 caracteres ASCII imprimibles más el carácter de nueva línea; cualquier otro carácter (tildes, emoji) se descarta. No hay token de fin de texto, por lo que se emplea `~` como marcador de parada.

El entrenamiento consistió en 8.000 pasos de 256 × 128 caracteres con AdamW y precisión bf16 sobre una RTX 4060, partiendo de cero. El único dataset declarado es `flytech/python-codes-25k` (licencia MIT), complementado con ejemplos aritméticos generados por script y siempre correctos. No se documenta RLHF, DPO ni ningún otro tipo de ajuste por preferencias. El formato de prompt es un comentario de Python seguido de nueva línea, tras el cual el modelo escribe el código.

## Capacidades

- Generación de texto y código a nivel de carácter, en formato compatible con Python.
- Continuación de fragmentos con sintaxis de Python cuando el prompt se presenta como comentario.
- Generación de ejemplos aritméticos simples heredados del entrenamiento.
- Ejecución local en llama.cpp, LM Studio y Ollama.
- Detención de la generación al alcanzar el carácter `~` (sustituto de token de fin de texto).
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso ni modo de pensamiento.
- No soporta visión, audio ni multimodalidad.
- Capacidad multilingüe limitada a inglés y Python; el resto de caracteres no ASCII no forma parte del vocabulario.

## Casos de uso

- Aprendizaje de pipeline completo de entrenamiento de LLM: sirve para recorrer de principio a fin la preparación de datos, el entrenamiento desde cero, la exportación a GGUF y la comparación numérica de la salida con el modelo original en PyTorch.
- Verificación de tokenizadores y exportadores GGUF: el autor documenta que, frente al modelo original, obtiene los mismos tokens, la misma salida greedy y log-probabilities con una diferencia inferior a 0,01, lo que lo convierte en un caso de prueba reproducible para validar herramientas de conversión.
- Docencia de tokenización a nivel de carácter: la ventana de 128 caracteres y un vocabulario ASCII cerrado permiten ilustrar con precisión cómo los límites de vocabulario afectan al texto (las tildes y los emoji se descartan).
- Benchmark de referencia mínimo para frameworks: por su tamaño (0,00 GB de repo y 98.256 parámetros), es adecuado para comprobar que llama.cpp, LM Studio u Ollama cargan y ejecutan correctamente un GGUF antes de pasar a modelos reales.
- Pruebas de integración en endpoints compatibles: al estar marcado como `endpoints_compatible`, puede utilizarse como modelo de humo en servicios HTTP locales o en pruebas unitarias de clientes de inferencia.
- Experimentación con formato de prompt basado en comentarios de Python: permite estudiar cómo un modelo pequeño responde a instrucciones delimitadas por `#` y nueva línea sin necesidad de plantillas de chat impropias.
- Estudio del colapso fuera de distribución: el contexto de 128 caracteres hace evidente el deterioro de la coherencia más allá del límite entrenado, útil para demostrar la importancia de la ventana de contexto en modelos reales.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Perdida en test (Python) | 1.108 nats/char | equivalente a 1.59 bits/char |
| Respuestas que son Python valido | 34 % | del total generado |
| Respuestas validas en el propio dataset | 82 % | respuestas originales del dataset |
| Consistencia frente al modelo PyTorch original | mismos tokens, misma salida greedy, log-probabilities con diferencia inferior a 0,01 | verificado con llama.cpp (motor de LM Studio) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,1 GB. Con 98.256 parámetros en F32 los pesos ocupan menos de 1 MB, por lo que el consumo lo determina el framework y no el modelo.
- GPU recomendadas: cualquiera; el entrenamiento se realizó en una RTX 4060 y el modelo cabe en cualquier GPU consumer, integrada o incluso en CPU.
- Cabe sobradamente en GPU consumer (RTX 4090, RTX 4060, portátiles, Raspberry Pi en CPU).
- Opciones de despliegue documentadas: LM Studio (búsqueda de `roplen/zob-1.0`), Ollama (`ollama run hf.co/roplen/zob-1.0` o `ollama create` con un Modelfile) y llama.cpp (`llama-cli -m zob-1.0.gguf`).
- Latencia y throughput estimados: no disponibles de forma explícita; dada la ventana de 128 caracteres y el tamaño de los pesos, la generación es prácticamente instantánea en cualquier hardware.
- Recomendación de cuantización: mantener F32, ya que cuantizar un modelo tan pequeño apenas ahorra espacio y puede degradar la salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zob 1.0 | 98.256 | 128 caracteres | Nivel de caracter (ASCII imprimible + nueva linea) | Apache 2.0 | GGUF en Hugging Face |
| Modelos tipo Karpathy char-level | no disponible | no disponible | Nivel de caracter | variable | repositorios educativos |
| GPT-2 small | ~124 M | 1.024 tokens | BPE | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre Zob 1.0 y estos modelos en la informacion disponible; la diferencia de cuatro órdenes de magnitud en parámetros convierten a Zob en una categoría aparte, orientada a didáctica y no a uso productivo.

## Limitaciones y advertencias

- El autor advierte de que estos modelos tan pequeños "se equivocan en los hechos, inventan cosas y a menudo pierden el hilo"; no son adecuados para uso real.
- Contexto máximo de 128 caracteres: más allá de ese límite el modelo no fue entrenado y el texto se desmorona.
- Riesgo de alucinación alto en términos de contenido factual y de corrección sintáctica: solo el 34 % de las salidas son Python válido.
- Vocabulario cerrado: se descartan tildes, emoji y cualquier carácter fuera del ASCII imprimible, lo que impide tratar texto no inglés o identificadores internacionalizados.
- No existe token de fin de texto; se usa `~` como marcador de parada, lo que puede truncar salidas legítimas que contengan ese carácter.
- Licencia Apache 2.0 para los pesos, pero los datasets conservan sus propias licencias (como MIT en `flytech/python-codes-25k`); una reutilización de datos para reentrenar debe respetar esas licencias.
- No se documentan sesgos conocidos, pero el entrenamiento en un único dataset de código Python limita la diversidad temática y lingüística.
- No hay evaluación de seguridad, ni filtros de contenido, ni soporte de plantillas de chat; no debe exponerse como servicio público.
- El modelo se entrenó en una sola máquina doméstica en 8.000 pasos, sin validación con datasets independientes más allá del test interno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roplen/zob-1.0
- Dataset de entrenamiento: https://huggingface.co/datasets/flytech/python-codes-25k
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
