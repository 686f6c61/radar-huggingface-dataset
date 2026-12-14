# off-grid-ai/qwen4-35b-a3b-phone

## Resumen

Qwen4-35B-A3B-phone es una cuantización extrema del modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetada por el colectivo off-grid-ai para ejecución íntegra en un teléfono Android. Se trata de un transformer con arquitectura mixture-of-experts (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, comprimido hasta unos 23 GB mediante cuantización selectiva: los expertos enrutados se reducen a unos 2 bits por peso, mientras que atención, expertos compartidos, normas y embeddings se mantienen en un tronco GGUF de mayor precisión.

El objetivo del proyecto es claro: inferencia privada, sin nube ni suscripción, en hardware móvil de gama media. El autor reporta 11,9 tokens por segundo en código y entre 9 y 12 tokens por segundo en chat sobre un OnePlus Nord AC2001 (Snapdragon 765G, 12 GB de RAM), con un consumo de 7,9 GB de memoria. La pieza técnica diferencial es un esquema de decodificación especulativa basado en la cabeza de predicción multi-token (MTP) de Qwen4, reentrenada para 4 expertos por token, que permite verificar hasta 10 tokens candidatos en una sola pasada.

La relevancia del modelo es doble: por un lado demuestra que un MoE de 35B puede caber y funcionar en un dispositivo de 2020; por otro, establece un patrón de empaquetado (tronco + expertos + router + cabezas de borrador) que otros pueden replicar. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su reutilización comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | Aproximadamente 3B por token (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados a ~2 bits (NVQ2 v3hi); tronco GGUF; router y densos en IQ4 y formatos propietarios; cabezas de borrador en Q2R |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tronco, router, densos, MTP) y NVQ (expertos enrutados); archivos auxiliares .bin y .gguf |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parámetros totales y ~3B activos por token, organizado en 40 capas con 256 expertos enrutados por capa (según la nomenclatura del pack: "40 × 256 routed experts"). El pack incluye además un tronco con atención, expertos compartidos, normas y embeddings; un router en formato GGUF; pesos densos específicos para QKV; y una cabeza de predicción multi-token (MTP) reentrenada para generar borradores de decodificación especulativa.

La innovación principal no está en el entrenamiento del modelo base, sino en el proceso de cuantización y adaptación: cada experto enrutado se comprime a ~2 bits mediante un esquema NVQ ("tuned against the full model"), es decir, ajustado para que las salidas se mantengan próximas al modelo de referencia. El pack incluye un archivo `nvq-rank-chat.bin` que registra qué expertos se activan con más frecuencia, de modo que el motor mantiene los más "calientes" en RAM y carga el resto desde almacenamiento flash bajo demanda. Además, el motor enruta cada token por 4 expertos en lugar de 8, decisión que según el autor mantiene la calidad y mejora la velocidad en el dispositivo.

El esquema de decodificación especulativa usa la cabeza MTP reentrenada (`nord-mtp-h4s300.gguf`, `mtp2-exp-q2r.gguf`, `nord-draft-vocab.bin`) para proponer hasta 10 tokens candidatos, que el modelo principal verifica en una sola pasada, produciendo aproximadamente 3 a 4 tokens aceptados por pasada en código. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre la composición del dataset, más allá de que el pack fue validado con "temperatura guard" en una competición de velocidad de dos rondas.

## Capacidades

- Generación de texto y conversación multi-turno, con rendimiento reportado de 9 a 12 tokens por segundo en chat.
- Generación de código, con 11,9 tokens por segundo en el dispositivo de referencia y una tasa de coincidencia del 87,4% en el token superior respecto al modelo completo sobre texto no visto.
- Razonamiento y respuestas de tipo asistente, heredadas del modelo base Qwen4-35B-A3B.
- Decodificación especulativa integrada mediante cabeza MTP reentrenada, que acelera la generación en código.
- Ejecución totalmente local en Android, sin conexión a red ni servicios en la nube.
- Servidor de chat accesible desde otros dispositivos de la red local (el kit arranca un servidor de chat).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en el propio teléfono: el modelo escribe código a ~12 tokens/s en un Snapdragon 765G, suficiente para autocompletar funciones, explicar fragmentos o generar tests en un editor móvil sin enviar código a la nube. Es adecuado por su velocidad en código y su privacidad total.
- Chat privado sin conexión: con 9-12 tokens/s y 7,9 GB de RAM, puede sostener conversaciones multi-turno en un dispositivo de gama media sin tráfico de red, útil en entornos con conectividad restringida o para usuarios con requisitos de confidencialidad.
- Servidor de inferencia doméstico: el kit arranca un servidor de chat accesible desde otros dispositivos de la red local, de modo que el teléfono actúa como backend de IA para portátiles y tablets del hogar.
- Prototipado y evaluación de MoE en el borde: investigadores pueden usar el pack para medir latencia, throughput y calidad de un MoE de 35B con cuantización a 2 bits en hardware móvil real, sin infraestructura de GPU.
- Educación y demostraciones: permite mostrar en un aula o taller cómo funciona un modelo de lenguaje de gran escala ejecutándose íntegramente en un dispositivo de consumo, con métricas reproducibles.
- Reutilización de hardware antiguo: convierte un teléfono Android de 2019 en adelante (con soporte ARMv8.2 dot-product y ~30 GB libres) en un nodo de inferencia, evitando el descarte de dispositivos y el coste de GPU dedicada.
- Procesamiento de datos sensibles en el dispositivo: al no salir los datos del teléfono, encaja en flujos donde la normativa impide el envío a servicios externos (sanidad, legal, finanzas personales).

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son mediciones en dispositivo, no benchmarks estándar de la comunidad:

| Metrica | Valor | Entorno |
|---|---|---|
| Velocidad en código | 11,9 tok/s | OnePlus Nord AC2001, Snapdragon 765G, 12 GB RAM |
| Velocidad en chat | 9-12 tok/s | Mismo dispositivo |
| Coincidencia de token superior con el modelo completo | 87,4% | Texto no visto en ajuste |
| RAM utilizada | 7,9 GB | Mismo dispositivo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- RAM: 12 GB permite los números reportados (7,9 GB en uso). Con menos RAM el motor mantiene menos expertos en memoria y lee el resto desde almacenamiento, con la consiguiente pérdida de velocidad.
- Almacenamiento: aproximadamente 30 GB libres necesarios para el pack de 23 GB más el espacio de trabajo del motor.
- CPU: Android rooteado desde ~2019 en adelante, con soporte ARMv8.2 dot-product.
- GPU dedicada: no aplica; la inferencia es en CPU del teléfono. No se dispone de datos para A100, H100 o RTX 4090, ya que el pack está diseñado para ARM móvil.
- Cabe en GPU de consumo: no disponible; el formato (NVQ + GGUF con motor específico) no está pensado para CUDA.
- Opciones de despliegue: el motor propietario del kit `qwen4-phone` (GitHub de off-grid-ai) sobre Android; no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 11,9 tok/s en código y 9-12 tok/s en chat en el dispositivo de referencia; con decodificación especulativa se aceptan ~3-4 tokens por pasada en código.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Despliegue movil |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-phone (este) | 35B | ~3B | no disponible | Apache 2.0 | Si, Android rooteado, ~23 GB |
| Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Apache 2.0 | No en formato original; requiere GPU |
| Cuantizaciones GGUF convencionales de MoE 30B+ | 30-35B | variable | variable | segun base | Parcial; Q4 típico no cabe en 12 GB de RAM movil |

La comparativa con alternativas concretas de la misma categoría (modelos MoE de ~30-35B cuantizados para borde) no está disponible en la información proporcionada. La diferencia clave frente al modelo base es el empaquetado: cuantización selectiva a 2 bits de expertos, ranking de expertos calientes y decodificación especulativa con MTP reentrenada.

## Limitaciones y advertencias

- Requiere Android rooteado; no funciona en dispositivos sin root ni en iOS.
- Necesita soporte ARMv8.2 dot-product y unos 30 GB libres; por debajo de 12 GB de RAM la velocidad cae al leer expertos desde flash.
- La cuantización a ~2 bits de los expertos introduce degradación: solo el 87,4% de coincidencia en el token superior con el modelo completo sobre texto no visto, lo que implica divergencias acumulativas en generaciones largas.
- El enrutamiento a 4 expertos por token (frente a 8) es una decisión de compromiso velocidad/calidad; puede afectar a tareas que dependan de la capacidad completa del MoE.
- Sesgos conocidos: no disponible en la información proporcionada; hereda los del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación: no cuantificado en la información disponible; previsible en un modelo de 35B con expertos a 2 bits.
- Idiomas soportados: no disponible; la model card está en inglés y no detalla cobertura lingüística.
- Longitud de contexto: no disponible; el pack no documenta la ventana efectiva tras la cuantización.
- Restricciones comerciales: la licencia Apache 2.0 del modelo base se mantiene, pero el motor y los scripts del kit pueden tener licencia propia no especificada en la información disponible; conviene revisar el repositorio `qwen4-phone` antes de un uso comercial.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; es un artefacto reciente (diciembre de 2026) sin validación independiente de la comunidad.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/off-grid-ai/qwen4-35b-a3b-phone
- Repositorio del kit y motor: https://github.com/off-grid-ai/qwen4-phone
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
