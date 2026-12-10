# theguywhosucks/major-1

## Resumen

Major 1 Flash es un modelo de lenguaje conversacional de 43,36 millones de parámetros desarrollado por el usuario theguywhosucks, diseñado específicamente para ejecutarse en microcontroladores, concretamente en una placa ESP32-S3 con 16 MB de flash y 8 MB de PSRAM. Se entrenó desde cero con una arquitectura propia denominada Needle 2, que incorpora MLP con transformada de Hadamard, tablas de engramas y un flujo residual de cuatro carriles. Su peso cuantizado a 2 bits ocupa 13,2 MB, lo que lo convierte en uno de los modelos conversacionales más pequeños publicados con intención de uso práctico en hardware embebido.

El modelo resuelve un problema muy concreto: ofrecer respuestas conversacionales inmediatas y algunas operaciones aritméticas de un solo paso en un dispositivo sin capacidad de cómputo relevante. Para las sumas utiliza un mecanismo de calculadora externa: el modelo escribe la operación, el programa que lo ejecuta rellena el resultado y el modelo continúa la frase. La versión publicada el 9 de diciembre de 2026 sustituye a la Major 1 original y mejora de forma sustancial en pruebas propias de matemáticas de un paso (de 14 a 142 aciertos sobre 155) y de conocimiento de hechos enseñados (del 10 % al 78 %).

Es relevante ahora porque demuestra que es viable entrenar desde cero un modelo conversacional funcional dentro de un presupuesto de memoria de un microcontrolador moderno, y porque publica un formato de pesos propio (`.cact`) que integra pesos de 2 bits y tokenizador en un único archivo de 13,2 MB. No obstante, sus capacidades son extremadamente limitadas: contexto de 512 tokens, solo inglés, sin soporte de código y con una tasa de acierto conversacional del 51 % en las pruebas del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Needle 2 (MLP con Hadamard, tablas de engramas, flujo residual de 4 carriles), entrenada desde cero |
| Parametros totales | 43.361.908 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | 2 bits en pesos, 4 bits en embeddings (formato `.cact`, 13,2 MB); GGUF en FP16 (86,9 MB) solo para conversión e investigación |
| Idiomas soportados | inglés |
| Licencia | AGPL-3.0 (las partes heredadas de Needle 2 mantienen Apache-2.0) |
| Formato de pesos | `.cact` (pesos 2 bits + tokenizador), GGUF FP16, código Python y C en el repositorio |

## Arquitectura y entrenamiento

La arquitectura Needle 2, heredada de Cactus Compute (Apache-2.0) aunque sin reutilizar sus pesos, se aparta del transformer estándar: emplea capas MLP con transformada de Hadamard, tablas de engramas para memorizar asociaciones y un flujo residual de cuatro carriles. El modelo se entrenó desde cero y la versión Flash es una mezcla a partes iguales de dos ejecuciones de entrenamiento, seleccionada por su rendimiento en las pruebas internas del autor. Los datos de entrenamiento combinan FineWeb-Edu, Cosmopedia, TinyStories, Simple English Wikipedia, smol-smoltalk, everyday-conversations, OASST1, Dolly 15k, conversaciones generadas por Qwen2.5-7B-Instruct y conjuntos sintéticos; parte de ellos son share-alike (CC BY-SA). No se documenta el número total de tokens ni si hubo RLHF o DPO.

La innovación técnica principal es la integración de una calculadora externa en el bucle de generación: cuando el modelo emite el patrón `<número> <signo> <número> =`, el programa de inferencia añade el resultado y el modelo continúa. El archivo `.cact` empaqueta pesos de 2 bits y tokenizador en 13,2 MB, y el motor en C replica el mismo motor que se ejecuta en el chip. El GGUF publicado no es ejecutable en Ollama, LM Studio ni llama.cpp porque ninguno soporta aún la arquitectura `needle2`.

## Capacidades

- Generación de texto conversacional breve en inglés, con respuestas inmediatas.
- Aritmética de un solo paso mediante calculadora externa (requiere `--calc 1` o implementar el rellenado del resultado en el bucle propio).
- Recuerdo de hechos enseñados durante el entrenamiento cuando se le preguntan de formas nuevas (78 % en pruebas propias).
- Seguimiento de conversación multi-turno dentro de la ventana de 512 tokens, con retención de un dato tras 1 a 9 preguntas intermedias (54 sobre 60 en pruebas propias).
- Identificación de su propio nombre ante preguntas formuladas de distintas maneras (27 sobre 30).
- Respuestas de seguimiento cortas del tipo "¿y Alemania?" (32 sobre 39).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido. Existe una variante separada, Major 1 Think, que escribe un plan breve antes de responder.

## Casos de uso

- Demostración educativa de inferencia en microcontrolador: ejecutar un chatbot completo en una ESP32-S3 con 16 MB de flash y 8 MB de PSRAM para ilustrar técnicas de cuantización extrema a 2 bits y arquitecturas alternativas al transformer.
- Asistente de bolsillo para consultas factuales muy acotadas: si el despliegue se limita a un conjunto cerrado de hechos enseñados (por ejemplo, datos de un producto o de una instalación), el modelo puede responder preguntas reformuladas con una tasa de acierto del 78 % en las pruebas del autor.
- Calculadora conversacional embebida: con el modo calculadora activado, resuelve sumas y operaciones de un paso y las verbaliza, útil en dispositivos de bajo consumo sin pantalla táctil.
- Pruebas de concepto de interfaces de voz o texto en hardware restringido: sirve como componente de generación de respuestas cortas en prototipos donde no cabe ningún modelo mayor.
- Investigación sobre formatos de pesos y motores de inferencia: el par `.cact` más el motor en C del repositorio constituyen una referencia para estudiar empaquetado de pesos de 2 bits y ejecución sin framework.
- Evaluación de límites de arquitecturas no transformer: útil para comparar MLP con Hadamard y tablas de engramas frente a transformers pequeños en tareas de memorización y conversación.
- No es adecuado para atención al cliente real, generación de código, soporte emocional, seguridad ni aplicaciones médicas.

## Benchmarks y rendimiento

Resultados publicados por el autor en su model card (pruebas propias, tamaños de muestra pequeños):

| Prueba | Major 1 original | Major 1 Flash |
|---|---|---|
| Matemáticas de un paso, reformuladas (155) | 14 | 142 |
| Problemas de varios pasos (40) | no ejecutado | 14 |
| Hechos enseñados, preguntados de nuevas formas (225) | 10 % | 78 % |
| Hechos nunca enseñados (45) | no ejecutado | 3 |
| Seguimientos cortos, tipo "¿y Alemania?" (39) | 7 | 32 |
| Comprobaciones de conversación (160) | 32 % | 51 % |
| Recuerdo de un hecho tras 1 a 9 preguntas (60) | 52 | 54 |
| Dice su propio nombre de distintas formas (30) | 21 | 27 |

Las puntuaciones de matemáticas de Flash son con la calculadora activada. El autor advierte que Flash es una mezcla de dos ejecuciones elegida por su rendimiento en algunas de estas pruebas, por lo que las cifras pueden estar algo favorecidas. Los benchmarks públicos (ARC, PIQA, HellaSwag) no se repitieron para Flash; la Major 1 original promedió 35,9, cercano al azar.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en `.cact` ocupa 13,2 MB, por lo que cabe en cualquier GPU consumer y en la memoria de un microcontrolador; el GGUF FP16 ocupa 86,9 MB.
- Hardware objetivo: ESP32-S3 con 16 MB de flash y 8 MB de PSRAM. También funciona en cualquier CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. No se requiere GPU dedicada.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) sin problema de memoria.
- Opciones de despliegue: motor en C del repositorio (`nd_chat`, el mismo que en el chip) o `chat.py` en Python. No es compatible con vLLM, llama.cpp, Ollama, LM Studio ni TGI, que fallan con `unknown model architecture: 'needle2'`.
- Latencia y throughput: en Python la implementación recalcula todo el chat en cada palabra, por lo que una respuesta puede tardar de unos segundos a un minuto según el equipo. El motor en C es la vía rápida recomendada. No se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Ejecutable en microcontrolador | Notas |
|---|---|---|---|---|---|
| Major 1 Flash | 43,36 M | 512 tokens | AGPL-3.0 | Sí (ESP32-S3) | Pesos de 2 bits, 13,2 MB, solo inglés, sin soporte en frameworks estándar |
| TinyStories-style (modelos de ~10-50 M) | variable | variable | variable | Parcialmente | Entrenados para narrativa simple; no conversacionales de propósito general |
| SmolLM-135M | 135 M | 2.048 tokens (versión base) | Apache-2.0 | No | Requiere al menos varios cientos de MB en FP16; soportado por llama.cpp y transformers |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | Apache-2.0 | No | Mucho mayor; soporte amplio de tool calling y multilingüe |

La comparación directa es difícil porque Major 1 Flash ocupa un nicho distinto: ningún modelo de la tabla anterior se ejecuta en un microcontrolador con 8 MB de PSRAM. Frente a modelos de tamaño similar en parámetros, la diferencia clave es el soporte de ecosistema: Major 1 Flash solo funciona con su propio motor, mientras que SmolLM o Qwen2.5 se despliegan en llama.cpp, vLLM y Ollama.

## Limitaciones y advertencias

- A menudo no capta la intención del mensaje y responde con una frase hecha; la tasa de acierto conversacional es del 51 % en pruebas propias.
- Conoce los hechos enseñados y muy pocos más; inventa el resto. En hechos nunca enseñados acertó 3 de 45.
- Las matemáticas solo funcionan de un paso; los problemas de varios pasos fallan mayoritariamente (14 de 40).
- Si no se le ha dicho el nombre del usuario, a veces se lo inventa.
- El rendimiento se degrada en conversaciones que superan los 512 tokens de memoria.
- No es apto para código.
- No comprende mensajes serios o angustiosos; el autor prohíbe explícitamente su uso para soporte, seguridad o preguntas médicas.
- Solo inglés; no hay capacidades multilingües.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes para uso en red; las partes de Needle 2 mantienen Apache-2.0.
- El GGUF publicado no es ejecutable en los frameworks habituales; hay que usar el archivo `.cact` y el motor propio.
- Los benchmarks son internos, con muestras pequeñas, y el autor reconoce que las cifras de Flash pueden estar favorecidas por la selección de la mezcla de entrenamiento.
- El modelo se publicó bajo un identificador de autor poco convencional y con pocas descargas (39) y ningún "like", lo que limita la validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theguywhosucks/major-1
- Variante con planificación previa: https://huggingface.co/theguywhosucks/major-1-think
- Repositorio GitHub: https://github.com/yixuanxu-ai/major
- Demo web: https://yixuanxu-ai.github.io/major/chat/
- White paper: https://yixuanxu-ai.github.io/major/paper/
- Historial de la Major 1 original: https://huggingface.co/theguywhosucks/major-1-flash/commits/main
