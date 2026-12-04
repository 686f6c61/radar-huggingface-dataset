# Unt1l1f1nd/maxwell-esp32

## Resumen

Maxwell ESP32 es un modelo de lenguaje minúsculo (aproximadamente 3 millones de parámetros) entrenado desde cero por el autor independiente Unt1l1f1nd sobre los libros de James Clerk Maxwell en inglés y las lecciones de Ludwig Boltzmann en alemán. Su propósito no es competir con modelos de propósito general, sino servir como demostración didáctica de generación de texto en un microcontrolador ESP32-S3, con un runtime propio que ocupa alrededor de 1,6 MB en cuantización int4. Forma parte de la lección 2 del proyecto "AI in your hand", un entorno de experimentación con modelos de lenguaje pequeños sobre hardware de bajo coste.

La particularidad del modelo es que la temperatura de muestreo (`softmax(logits / T)`) no se fija por software, sino que se toma de un termómetro real (SHT40) conectado junto al chip. En habitaciones frías el modelo tiende a reproducir sus fuentes de entrenamiento y a quedarse bloqueado; al calentar el sensor con la mano, la generación se vuelve más divagante y deriva hacia el alemán. El botón BOOT activa una suerte de "demonio de Maxwell" que restringe la salida a las palabras más probables.

Por su escala y su naturaleza, no es un modelo apto para producción ni para tareas de razonamiento, código o matemáticas. Su interés es educativo y de investigación sobre inferencia en el borde (edge), cuantización extrema y comportamiento de la decodificación en función de la temperatura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguaje transformer de escala minúscula, segun la model card) |
| Parametros totales | aproximadamente 3 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (pesos empaquetados en `model.bin`, aproximadamente 1,6 MB) |
| Idiomas soportados | ingles y aleman |
| Licencia | MIT |
| Formato de pesos | binario propietario para el runtime `esp32-ai` (`model.bin`) y `tokenizer.json` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de tratarse de un modelo de lenguaje entrenado desde cero. El corpus de entrenamiento son los libros de James Clerk Maxwell en ingles y las lecciones de Ludwig Boltzmann en aleman, lo que explica el sesgo tematico hacia la fisica estadistica y la termodinamica, y la mezcla de idiomas en la generacion. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable no esta en el entrenamiento sino en el modo de inferencia: la temperatura de muestreo se obtiene de un sensor de temperatura fisico (SHT40) colocado junto al ESP32-S3, de modo que el comportamiento estocastico del modelo depende del entorno real. Ademas, el boton BOOT permite activar una restriccion de decodificacion que filtra las palabras menos probables, analogo al demonio de Maxwell. El runtime utilizado es `slvDev/esp32-ai` (MIT).

## Capacidades

- Generacion de texto autoregresiva a nivel de palabra o subpalabra, con un vocabulario muy limitado.
- Muestreo con temperatura controlada por un sensor fisico externo.
- Decodificacion restringida a las palabras mas probables mediante el boton BOOT.
- Generacion bilingue ingles-aleman, con deriva hacia el aleman al aumentar la temperatura.
- Reproduccion de fragmentos de las obras de Maxwell y Boltzmann en regimen de baja temperatura.
- Ejecucion completamente en dispositivo (on-device) en un ESP32-S3, sin conexion a red.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Demostracion educativa de inferencia de modelos de lenguaje en microcontroladores: permite mostrar en clase o en un taller como un modelo de 3 millones de parametros cabe en 1,6 MB y se ejecuta en un chip de 10 dolares.
- Exhibicion interactiva de fisica estadistica: el modelo ilustra de forma tangible el efecto de la temperatura en la distribucion softmax, conectando el concepto matematico con un sensor real.
- Prototipo de arte generativo reactivo al entorno: la deriva del texto segun la temperatura de la sala puede usarse en instalaciones o piezas de arte fisico-digital.
- Prueba de concepto de decodificacion restringida en hardware limitado: el boton BOOT como control de un filtro de palabras mas probables sirve para estudiar tecnicas de constrained decoding en el borde.
- Banco de pruebas para runtimes de IA en el borde: util para comparar el rendimiento de `esp32-ai` frente a otras implementaciones en ESP32-S3.
- Recurso didactico de formacion bilingue: la mezcla ingles-aleman permite ejemplificar el comportamiento multilingue de modelos entrenados con corpus pequenos y desbalanceados.
- Experimentacion con cuantizacion int4 en dispositivos de memoria restringida: caso de referencia para estudiar limites de compresion de pesos en microcontroladores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo reside en memoria del microcontrolador, aproximadamente 1,6 MB en int4.
- Hardware objetivo: placa ESP32-S3 (N16R8), pantalla pequena y sensor de temperatura SHT40.
- No requiere GPU; no esta pensado para A100, H100 ni RTX 4090.
- No cabe en el sentido convencional en GPUs de consumo porque el formato de pesos (`model.bin`) es especifico del runtime `esp32-ai`; no hay versiones GGUF ni safetensors publicadas.
- Opciones de despliegue: runtime `slvDev/esp32-ai` sobre ESP32-S3, con el script `./flash.sh` del repositorio `maxwell-on-a-chip`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada. Como referencia cualitativa, modelos de escala similar orientados a microcontroladores (por ejemplo, variantes TinyStories o modelos de menos de 10 millones de parametros para ESP32) comparten el enfoque de cuantizacion extrema, pero no se dispone de cifras verificables para establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Maxwell ESP32 | aprox. 3 M | no disponible | MIT | Hugging Face y GitHub |
| Alternativas de escala similar en ESP32 | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de aproximadamente 3 millones de parametros: no es adecuado para tareas de razonamiento, codigo, matematicas ni dialogo general.
- Corpus de entrenamiento muy reducido y tematicamente restringido (obras de Maxwell y Boltzmann), lo que provoca repeticion literal de las fuentes y bloqueo en regimen de baja temperatura.
- Deriva idiomatica hacia el aleman al aumentar la temperatura, lo que limita su uso como generador controlado.
- Riesgo elevado de alucinacion y de texto incoherente fuera de los dominios de entrenamiento.
- Formato de pesos propietario (`model.bin`) ligado al runtime `esp32-ai`; no es portable a otros motores de inferencia sin conversion.
- No se documentan la longitud de contexto, el vocabulario ni el esquema de tokenizacion mas alla del archivo `tokenizer.json`.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo no ofrece garantias de calidad para produccion.
- Sin datos de benchmarks, evaluaciones de sesgo ni pruebas de robustez publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Unt1l1f1nd/maxwell-esp32
- Repositorio del proyecto en GitHub: https://github.com/moudrkat/maxwell-on-a-chip
- Proyecto "AI in your hand": https://moudrkat.github.io/ai-in-your-hand/
- Runtime `esp32-ai`: https://github.com/slvDev/esp32-ai
- Imagen de referencia del proyecto: https://moudrkat.github.io/ai-in-your-hand/assets/photos/maxwell.png
