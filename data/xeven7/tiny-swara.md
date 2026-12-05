# Xeven7/tiny-swara

## Resumen

tiny-swara es un modelo de síntesis de voz (text-to-speech) para bengalí, desarrollado por el usuario Xeven7 y publicado en Hugging Face bajo licencia Apache-2.0. Su rasgo distintivo es el tamaño extremo: 4.537.483 parámetros y un fichero ONNX cuantizado a INT8 de 8,24 MiB que integra toda la cadena de generación (codificador de fonemas, predictor de duración, bloques de prosodia y generador de forma de onda). Está pensado para inferencia en CPU y en dispositivos sin GPU.

El modelo ofrece dos voces en bengalí, una femenina (BF) y otra masculina (BM), y acepta texto bengalí fonemizado con espeak-ng en la variante `bn`, además de gestionar texto con mezcla de inglés mediante un léxico de mapeo inglés-bengalí. La salida es audio mono a 24 kHz. Según la model card, con solo 2 hilos de CPU renderiza 4,75 segundos de habla en 103 ms, lo que equivale a unas 45,9 veces la velocidad de tiempo real.

La relevancia actual del modelo reside en su perfil de despliegue: cabe en un fichero de menos de 10 MiB, no requiere nube ni acelerador y está orientado a aplicaciones en el propio dispositivo. Se apoya en la arquitectura tiny-voca, de la que sustituye el vocoder neuronal por un generador de forma de onda de tipo source-filter.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Basada en tiny-voca, con generador de forma de onda source-filter en lugar de vocoder neuronal |
| Parámetros totales | 4.537.483 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantización | INT8 (recomendada) y FP32 (referencia) |
| Idiomas soportados | Bengalí (bn) e inglés (en, para texto code-mixed mediante léxico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17); fichero INT8 de 8,24 MiB y fichero FP32 de 20,4 MiB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura tiny-voca, que agrupa en una sola red el codificador de fonemas, el predictor de duración, los bloques de prosodia y la generación de audio. La innovación principal frente a la base es la sustitución del vocoder neuronal por un generador de forma de onda de tipo source-filter, lo que reduce drásticamente el número de parámetros y el coste computacional. La entrada de texto se convierte a fonemas con espeak-ng en la variante `bn`; para texto con palabras en inglés se emplea un léxico de mapeo inglés-bengalí incluido en el repositorio.

El modelo se ha entrenado con el dataset ai4bharat/Rasa, según declara el autor en la model card. No se especifican en la información disponible el número de tokens de audio, la composición exacta del dataset ni si se aplicaron etapas de ajuste fino con RLHF o DPO. Tampoco se detalla la estrategia de cuantización más allá de que existe una versión INT8 recomendada y una FP32 de referencia, ni se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz en bengalí a partir de texto, con salida mono a 24 kHz.
- Dos voces seleccionables: femenina (BF) y masculina (BM).
- Fonemización de texto bengalí mediante espeak-ng (`bn`).
- Manejo de texto code-mixed bengalí-inglés gracias al léxico inglés-bengalí incluido.
- Inferencia en CPU con ONNX Runtime, sin necesidad de GPU.
- Modelo cuantizado a INT8 de 8,24 MiB, apto para dispositivos con recursos limitados.
- API de Python y CLI a través de `inference.py`.
- No dispone de tool calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento; es un modelo estrictamente TTS.

## Casos de uso

- Lectura de notificaciones y mensajes en bengalí en aplicaciones móviles: el modelo cabe en 8,24 MiB y se ejecuta en CPU, por lo que puede embeberse en apps Android o iOS para leer en voz alta notificaciones sin conexión.
- Asistentes de voz en el propio dispositivo: con 45,9 veces la velocidad de tiempo real en 2 hilos, permite respuestas habladas casi instantáneas en asistentes locales sin enviar texto a la nube.
- Accesibilidad para personas con discapacidad visual: conversión de texto de pantalla a voz en bengalí con latencia de milisegundos, adecuada para lectura continua de documentos o interfaces.
- Sistemas de navegación y avisos por voz en vehículos o dispositivos IoT: el bajo consumo de CPU y la ausencia de GPU encajan en hardware empotrado que debe anunciar indicaciones en bengalí.
- Audiolibros y contenido educativo de bajo coste: generación por lotes de narraciones en bengalí con dos voces para alternar narrador y personajes, sin infraestructura de GPU.
- Pruebas y prototipado de productos de voz para el mercado bengalí: al ser Apache-2.0 y ocupar menos de 10 MiB, permite iterar rápidamente en pipelines de CI sin coste de inferencia en nube.
- Traducción y doblaje de contenido code-mixed: el léxico inglés-bengalí permite leer frases que mezclan ambos idiomas, útil en formación técnica o atención al cliente donde el inglés aparece en terminología.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta una métrica de velocidad: 4,75 segundos de habla renderizados en 103 ms con 2 hilos de CPU, es decir, 45,9 veces más rápido que el tiempo real.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo INT8 ocupa 8,24 MiB en memoria y el FP32 20,4 MiB.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU.
- Cabe en cualquier CPU consumer o empotrada; el autor reporta buen rendimiento con solo 2 hilos.
- Opciones de despliegue: ONNX Runtime, con el script `inference.py` incluido (API de Python y CLI). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 103 ms para 4,75 s de audio con 2 hilos de CPU (45,9× tiempo real), según la model card.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni comparaciones con otros modelos TTS de bengalí o de tamaño similar, por lo que no es posible establecer una comparativa rigurosa con alternativas.

## Limitaciones y advertencias

- Cobertura lingüística limitada: solo bengalí e inglés code-mixed; no soporta otros idiomas.
- Dependencia de espeak-ng para la fonemización, lo que puede introducir errores en palabras fuera del léxico o en nombres propios.
- Al ser un modelo de 4,5 millones de parámetros, la naturalidad y expresividad de la prosodia será inferior a la de modelos TTS de mayor tamaño; no se han publicado evaluaciones subjetivas (MOS) en la información disponible.
- Riesgo de pronunciación incorrecta en texto code-mixed si las palabras inglesas no están en `lexicon.json`.
- No se documentan sesgos específicos del dataset ai4bharat/Rasa en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene conservar los avisos de licencia y verificar las condiciones del dataset de entrenamiento si se redistribuye.
- Para producción, validar la calidad de audio en el dominio concreto de uso, ya que no hay benchmarks publicados que respalden el rendimiento en todos los escenarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xeven7/tiny-swara
- Arquitectura base tiny-voca: https://huggingface.co/n4ze3m/tiny-voca
- Dataset de entrenamiento: https://huggingface.co/datasets/ai4bharat/Rasa
- Muestras de audio: https://huggingface.co/Xeven7/tiny-swara/resolve/main/samples/bm-4.mp3
