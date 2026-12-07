# theguywhosucks/major-1-think

## Resumen

Major 1 Think es un modelo de lenguaje conversacional extremadamente compacto (43,36 millones de parámetros) desarrollado por el usuario theguywhosucks y derivado de su predecesor Major 1. Está diseñado específicamente para ejecutarse en microcontroladores, con el ESP32-S3 (16 MB de flash y 8 MB de PSRAM) como objetivo principal, y también en cualquier CPU convencional. Su innovación radica en un ajuste fino que obliga al modelo a escribir un plan breve antes de cada respuesta, lo que mejora notablemente su capacidad de mantenerse en el tema.

La arquitectura es Needle 2, entrenada desde cero, que incorpora un MLP con transformada de Hadamard, tablas de engramas y un flujo residual de cuatro carriles. Los pesos se almacenan en 2 bits (embeddings en 4 bits), ocupando tan solo 13,2 MB en el formato propietario `.cact`, que incluye pesos y tokenizador en un único archivo. El contexto es de 512 tokens y el modelo solo soporta inglés.

Su relevancia actual reside en demostrar que es posible desplegar un chatbot funcional en hardware con recursos ínfimos, aunque con limitaciones severas de conocimiento factual y razonamiento. No es un modelo de propósito general, sino una prueba de concepto de inferencia en el borde (edge computing) con restricciones extremas de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Needle 2 (MLP con Hadamard, tablas de engramas, flujo residual de 4 carriles) |
| Parametros totales | 43.361.908 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | 2 bits (pesos), 4 bits (embeddings); GGUF en FP16 para conversion |
| Idiomas soportados | ingles |
| Licencia | AGPL-3.0 (componentes Needle 2 bajo Apache-2.0) |
| Formato de pesos | `.cact` (2 bits + tokenizador), `.gguf` (FP16, solo para conversion/investigacion) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Needle 2, desarrollada por Cactus Compute, que no es un transformer convencional. Combina un MLP con transformada de Hadamard, tablas de engramas (memoria asociativa) y un flujo residual de cuatro carriles. El entrenamiento se realizó desde cero sobre aproximadamente 1.600 millones de tokens, utilizando un corpus compuesto por FineWeb-Edu, Cosmopedia, TinyStories, Simple English Wikipedia, smol-smoltalk, everyday-conversations, OASST1, Dolly 15k y conversaciones generadas por Qwen2.5-7B-Instruct, entre otros conjuntos generados.

La innovación principal de esta variante "Think" es el ajuste fino para que el modelo genere un plan corto antes de cada respuesta, con un formato estructurado que incluye las secciones "Thinking:", "asks:", "remember:", "key:" y "Answer:". Este plan actúa como enrutamiento (no como razonamiento real) e indica qué se preguntó y qué copiar, añadiendo unos 38 tokens por respuesta. No se menciona el uso de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés, con respuestas breves y centradas en el tema.
- Modo "thinking": genera un plan estructurado antes de cada respuesta para mejorar la coherencia.
- Memoria de hechos a corto plazo dentro de la ventana de 512 tokens (con un rendimiento limitado: 56/60 en la prueba de recordar un hecho tras 1 a 9 preguntas).
- Aritmética básica (sumas pequeñas), con un rendimiento bajo (47/130 en pruebas aritméticas).
- Conversación multi-turno, siempre que se eliminen los planes antiguos del historial para no saturar el contexto.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni otros modos.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Chatbot embebido en ESP32-S3: el modelo cabe en 13,2 MB y se ejecuta en 8 MB de PSRAM, lo que permite integrar un asistente conversacional básico en dispositivos IoT con restricciones extremas de memoria y sin conexión a la nube.
- Demostración educativa de inferencia en el borde: sirve para ilustrar técnicas de cuantización extrema (2 bits) y arquitecturas alternativas al transformer en cursos y talleres de sistemas embebidos.
- Prototipado rápido de interfaces conversacionales: al ejecutarse en cualquier CPU y en Python, permite validar flujos de chat con planes estructurados antes de invertir en infraestructura mayor.
- Pruebas de concepto de "thinking" en modelos minúsculos: investigadores pueden estudiar cómo el enrutamiento explícito (planes) afecta a la coherencia en modelos de muy baja capacidad, comparando Major 1 y Major 1 Think.
- Asistente de consultas simples en inglés dentro de una aplicación de escritorio o script: para preguntas factuales muy básicas y conversación casual, con la advertencia de que los hechos son poco fiables.
- Investigación sobre formatos de pesos y tokenizadores unificados: el archivo `.cact` y el motor en C asociado permiten estudiar el despliegue de modelos en formatos compactos propietarios frente a GGUF.
- Juguete o demo interactiva en web: la versión alojada en el sitio del proyecto permite probar el modelo sin instalación, útil para divulgación.

## Benchmarks y rendimiento

Los únicos datos disponibles son las pruebas propias del autor, de tamaño reducido y con diferencias de pocos puntos consideradas ruido:

| Prueba | Major 1 | Major 1 Think |
|---|---|---|
| Se mantiene en el tema (123 comprobaciones) | 32 | 82 |
| Recuerda un hecho tras 1 a 9 preguntas (60) | 52 | 56 |
| Aritmética (130) | 44 | 47 |
| Hechos nunca entrenados (31) | 4 | 4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo ocupa 13,2 MB en formato `.cact` (2 bits) y 86,9 MB en GGUF FP16.
- GPU recomendadas: no necesita GPU; se ejecuta en CPU. El objetivo principal es el ESP32-S3 con 16 MB de flash y 8 MB de PSRAM.
- Cabe en cualquier GPU de consumo (incluso integradas) y en microcontroladores con PSRAM suficiente.
- Opciones de despliegue: motor en C incluido en el repositorio (compilación con CMake), script `chat.py` en Python (lento, recalcula todo el chat por cada palabra), y versión web alojada. El GGUF no funciona en Ollama, LM Studio ni llama.cpp porque no soportan la arquitectura `needle2`.
- Latencia y throughput: en Python, una respuesta puede tardar de unos segundos a un minuto según el equipo; en C es más rápido (mismo motor que el chip), pero no se proporcionan cifras concretas de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de modelos directamente comparables en la información proporcionada. Como referencia cualitativa, se puede comparar con:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Major 1 Think | 43,36 M | 512 | AGPL-3.0 | Hugging Face, GitHub, web |
| Major 1 (predecesor) | 43,36 M | 512 | AGPL-3.0 | Hugging Face |
| Needle 2 (arquitectura base) | no disponible | no disponible | Apache-2.0 | Cactus Compute |

No hay datos de rendimiento comparativo con otros modelos de tamaño similar en la información disponible.

## Limitaciones y advertencias

- El plan es enrutamiento, no razonamiento: indica qué se preguntó y qué copiar; un plan erróneo produce una respuesta errónea.
- Cada plan añade unos 38 tokens, lo que ralentiza las respuestas.
- Entradas ilegibles pueden hacer que el modelo repita letras dentro del plan; se debe detener si el mismo texto se repite.
- Los hechos son poco fiables: un modelo de 13 MB entrenado con 1.600 millones de tokens sabe muy poco.
- No es adecuado para código ni para matemáticas más allá de sumas pequeñas.
- No comprende mensajes serios o angustiosos; no debe usarse para soporte, seguridad ni preguntas médicas.
- El contexto es de solo 512 tokens y el idioma es únicamente inglés.
- Licencia AGPL-3.0: impone obligaciones de compartir el código fuente si se usa en servicios en red; los componentes Needle 2 mantienen Apache-2.0.
- El GGUF no es compatible con Ollama, LM Studio ni llama.cpp; requiere el motor propio o el script Python.
- Si se escribe un bucle propio, es necesario eliminar los planes antiguos del historial para evitar que llenen el contexto y el modelo olvide.
- Sesgos conocidos: no se detallan en la información disponible, pero al entrenarse con datos web y conversacionales en inglés es probable que herede sesgos de esas fuentes.

## Enlaces

- Hugging Face: https://huggingface.co/theguywhosucks/major-1-think
- Modelo predecesor: https://huggingface.co/theguywhosucks/major-1
- GitHub del proyecto: https://github.com/yixuanxu-ai/major
- Demo web: https://yixuanxu-ai.github.io/major/chat/
- White paper: https://yixuanxu-ai.github.io/major/paper/
- Needle 2 (Cactus Compute): no disponible en la información proporcionada
