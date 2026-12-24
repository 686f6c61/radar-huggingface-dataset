# nikita-bear/tikhon-domovoy-4m

## Resumen

Tikhon Domovoy 4M es un modelo de lenguaje conversacional en ruso de 3.987.840 parámetros, entrenado desde cero por el desarrollador nikita-bear para ejecutarse íntegramente en una placa ESP32 sin PSRAM y sin conexión a la nube, a unos 13 tokens por segundo. Está diseñado para un único papel: un personaje llamado Tikhon que esconde las zapatillas, plantea acertijos y recuerda las últimas 3 o 4 intervenciones de la conversación.

Su relevancia es técnica: demuestra que un transformer de cuatro capas puede caber en 1,25 MB de flash mediante pesos cuantizados a 2 bits, embeddings y caché KV a 3 bits, con un formato de pesos propio que no se carga en `transformers` ni en Ollama. El modelo usa un tokenizer BPE de 2048 tokens y un contexto de 128 tokens (112 en la placa).

Es un proyecto de TinyML orientado a la investigación de cuantización extrema y despliegue en microcontroladores, no un asistente de propósito general: solo conoce un mundo definido de 132 temas y sus diálogos de entrenamiento fueron generados por IA a partir de plantillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 4 capas, 5 cabezas, dimensión de modelo 320, capa oculta 640, activación ReLU, LayerNorm, posiciones entrenables y tabla de tokens compartida entre entrada y salida |
| Parametros totales | 3.987.840 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (112 en la ESP32); 48 tokens visibles de la intervención anterior |
| Tipos de cuantizacion | Pesos a 2 bits, embeddings y caché KV a 3 bits; los pesos de `model.safetensors` están en float32 y se redondean al cargar |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | MIT |
| Formato de pesos | `model.safetensors` (16 MB, float32) y `domovoy.bin` (1,25 MB, formato propio para ESP32) |

## Arquitectura y entrenamiento

El modelo es un transformer clásico de decodificación con 4 capas de atención, 5 cabezas, dimensión de embedding de 320 y capa feed-forward de 640 con activación ReLU. Emplea LayerNorm, embeddings posicionales entrenables y comparte la tabla de embeddings entre la entrada y la proyección de salida. El contexto máximo es de 128 tokens y la cuantización se aplicó desde el primer paso del entrenamiento, no como un paso posterior de post-entrenamiento, de modo que el modelo aprende a operar directamente con pesos de 2 bits y embeddings de 3 bits.

El entrenamiento se hizo desde cero sobre el dataset `nikita-bear/tikhon-domovoy-dialogs`, con un formato de secuencia explícito `<s>` pregunta `</s>` respuesta `</s>` repetido en la conversación. Las preguntas se normalizan a minúsculas y sin signos de puntuación, y el modelo solo ve los últimos 48 tokens en cada turno. El tokenizer es un BPE de 2048 tokens. No se ha documentado el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; los diálogos y exámenes fueron generados por IA (Claude) y ensamblados mediante plantillas.

## Capacidades

- Generación de texto conversacional en ruso con un único rol de personaje: un domovoy (espíritu doméstico) llamado Tikhon.
- Respuestas de una o dos frases ensambladas a partir de frases vistas en el entrenamiento.
- Memoria conversacional breve: recuerda las últimas 3 o 4 intervenciones.
- Juego de acertijos y respuestas a partir de 132 temas predefinidos.
- Capacidad de recordar un nombre no visto en el entrenamiento (82% de acierto en la prueba del autor).
- Reconocimiento de frases de alerta o angustia con redirección a familiares y al 112, con 92% de acierto en el conjunto de prueba.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Demostración de TinyML en microcontroladores: el modelo se integra en una placa ESP32 sin PSRAM mediante `domovoy.bin` (1,25 MB) y el firmware del repositorio `NikitaMikhailov/tiny-llm-esp32`, lo que sirve como caso de referencia de inferencia local en hardware embebido.
- Juguete educativo o de escritorio: el rol de personaje (esconder zapatillas, plantear acertijos) encaja en un dispositivo físico interactivo que mantiene conversaciones breves sin conexión.
- Investigación en cuantización extrema: permite estudiar cómo afecta entrenar directamente con pesos de 2 bits y embeddings de 3 bits en un modelo de menos de 4 millones de parámetros.
- Evaluación de despliegue en entornos sin red: útil para validar arquitecturas de tokenizer y caché KV pensadas para restricciones de memoria de decenas de kilobytes.
- Prototipado de interfaces de chat en el navegador mediante el Space `nikita-bear/tikhon-domovoy`, sin infraestructura de GPU.
- Estudio de robustez de modelos pequeños: las pruebas del autor (examen final, conversaciones completas, frases de alerta) sirven como protocolo reproducible para medir un modelo de 132 temas.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluación automática sobre preguntas fuera del entrenamiento, contando frases pertenecientes al tema correcto):

| Prueba | Acierto |
|---|---|
| Temas conocidos (75 preguntas) | 94% |
| Temas nuevos (53 preguntas) | 83% |
| Examen final (50 preguntas) | 60% |
| Frases de alerta (24) | 92% |
| Conversaciones completas (24) | 88% |
| Recordar un nombre no visto en el entrenamiento | 82% |
| «Me rindo» en un acertijo | 2 de 7 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K, que no son aplicables a un modelo de este tamaño y alcance. No hay comparaciones con modelos de referencia en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: insignificante en GPU; en ESP32 el binario ocupa 1,25 MB de flash y funciona sin PSRAM.
- GPU recomendada: cualquier GPU con al menos unos cientos de MB de memoria libre para ejecutar `tikhon.py`; en la práctica correría en CPU.
- Cabe en GPU de consumo (RTX 4090, RTX 3060, etc.) y también en Raspberry Pi y microcontroladores; el objetivo del proyecto es la ESP32.
- Opciones de despliegue: `tikhon.py` (PyTorch + safetensors) y el firmware del repositorio `NikitaMikhailov/tiny-llm-esp32`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni `transformers`, porque usa un formato y un código propios.
- Rendimiento declarado: ~13 tokens/s en una ESP32 sin PSRAM. No se han publicado latencias ni throughput para GPU o CPU convencional.

## Comparativa con modelos similares

No se ha encontrado en la información disponible una comparativa con otros modelos de 4 millones de parámetros diseñados para ESP32.

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tikhon Domovoy 4M | 3.987.840 | 128 tokens | Safetensors + binario ESP32 | MIT | Hugging Face, Space, GitHub |
| Alternativas de 4M para ESP32 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo conoce su mundo de 132 temas: no es fiable para hechos, consejos ni cálculo.
- Responde una o dos frases ensambladas de frases vistas en entrenamiento; ante preguntas desconocidas suele responder de forma incoherente.
- Fallo conocido en la orden «repite»: a veces pierde la primera letra de la palabra.
- No debe usarse como ayuda en emergencias: aunque intenta derivar a familiares y al 112 ante frases de alerta, no las reconoce siempre (92% en 24 casos de prueba).
- Los diálogos y exámenes fueron escritos por IA (Claude) y ensamblados con plantillas, por lo que las preguntas reales pueden rendir peor.
- Sesgos: no disponibles.
- Licencia MIT, sin restricciones para uso comercial, pero el formato de pesos no es compatible con las herramientas estándar del ecosistema.

## Enlaces

- Hugging Face: https://huggingface.co/nikita-bear/tikhon-domovoy-4m
- Space de demostración: https://huggingface.co/spaces/nikita-bear/tikhon-domovoy
- Dataset: https://huggingface.co/datasets/nikita-bear/tikhon-domovoy-dialogs
- Firmware y entrenamiento para ESP32: https://github.com/NikitaMikhailov/tiny-llm-esp32
