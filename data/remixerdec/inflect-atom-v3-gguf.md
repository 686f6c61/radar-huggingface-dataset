# remixerdec/Inflect-Atom-v3-GGUF

## Resumen

Inflect-Atom-v3-GGUF es la conversión a formato GGUF del modelo de síntesis de voz Inflect-Atom-v3, desarrollado originalmente por Owen Song y empaquetado por el usuario remixerdec para el runtime en C++/GGML denominado NanoVoice.cpp. Se trata de un modelo de texto a voz (TTS) extremadamente pequeño: el núcleo de síntesis tiene 157.190 parámetros, lo que lo sitúa en la categoría de modelos diseñados para ejecutarse en microcontroladores y dispositivos edge, concretamente optimizado para el ESP32-S3.

La particularidad técnica del modelo es que no emplea un vocoder neuronal aprendido. En su lugar, la red predice el tono (pitch) y las envolventes armónicas y de ruido, y una etapa DSP determinista renderiza audio a 24 kHz. Esto permite inferencia en tiempo real sin Python, PyTorch, spaCy ni eSpeak, y con requisitos de memoria mínimos. El repositorio incluye tres variantes de cuantización (F32, Q4_0 y Q2_K) con tamaños que van de 0,64 MB a 0,09 MB, además de un léxico de pronunciación ALX2 de 8,25 MB que se lee bajo demanda y no se carga en RAM.

El modelo soporta seis voces en inglés y está publicado bajo licencia Apache-2.0, lo que facilita su integración en productos comerciales y proyectos de código abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña (encoder, GRU, predictor de duración, predictor de pitch y cabezas de salida) con etapa DSP determinista para renderizado de audio |
| Parametros totales | 157.190 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | F32 (sin pérdida), Q4_0 calibrado, Q2_K calibrado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería ggml) |
| Frecuencia de muestreo | 24 kHz |
| Voces | 6 (cassidy, mark, hope, james y dos adicionales no listadas en la información disponible) |
| Léxico | ALX2 (lexicon.alx, 8,25 MB, lectura bajo demanda) |
| Runtime | NanoVoice.cpp (C++/GGML) |

## Arquitectura y entrenamiento

Inflect-Atom-v3 es un modelo de síntesis de voz de arquitectura compacta que combina un encoder de fonemas, un módulo GRU, un predictor de duración y un predictor de pitch, junto con cabezas de salida que producen envolventes armónicas y de ruido. La generación de la forma de onda final no la realiza una red neuronal, sino una etapa DSP determinista que sintetiza audio a 24 kHz a partir de esas envolventes. Esta decisión de diseño elimina la necesidad de un vocoder neuronal y reduce drásticamente el coste computacional y de memoria.

El repositorio GGUF incluye tres variantes derivadas del modelo original en PyTorch. La versión F32 preserva los tensores originales byte a byte y, con los mismos tokens de fonemas y ruido, reproduce las características y el audio de PyTorch. Las versiones cuantizadas se generan con `quantize_atom.py` y están calibradas para minimizar el error de salida por capa. En Q4_0, la ruta de duración (embeddings de fonema y hablante, encoder, GRU y predictor de duración) se mantiene en F16 porque las duraciones se redondean a frames enteros. En Q2_K, el 61% de los pesos (convolución del encoder, decoder, predictor de pitch y cabezas de salida) se almacena en Q2_K y el resto de la ruta de duración en Q4_0. El runtime expande los pesos a F32 al cargarlos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz en inglés a 24 kHz con seis voces distintas.
- Predicción de pitch y envolventes armónicas y de ruido para generar audio natural.
- Renderizado de audio mediante DSP determinista, sin vocoder neuronal.
- Inferencia en tiempo real en streaming, optimizada para ESP32-S3.
- Ejecución sin dependencias de Python, PyTorch, spaCy ni eSpeak.
- Lectura de léxico de pronunciación ALX2 bajo demanda (no ocupa RAM).
- Funcionamiento en CPU y dispositivos edge con huella de memoria mínima.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (es un modelo TTS puro).

## Casos de uso

- Asistentes de voz embebidos en microcontroladores: el modelo cabe en 0,09 MB (Q2_K) o 0,24 MB (Q4_0), lo que permite integrar síntesis de voz en un ESP32-S3 sin conexión a la nube y con latencia de streaming en tiempo real.
- Dispositivos IoT con retroalimentación hablada: sensores, electrodomésticos o wearables que necesitan anunciar estados o alertas en inglés con seis voces configurables, usando la variante Q4_0 para mantener calidad aceptable (MCD 0,93 dB) con solo 0,24 MB.
- Juguetes interactivos y dispositivos educativos: la licencia Apache-2.0 permite uso comercial, y el tamaño reducido facilita la integración en hardware de bajo coste con presupuesto de memoria limitado.
- Sistemas de accesibilidad en dispositivos sin conectividad: lectura de texto en inglés en entornos offline donde no es viable un modelo TTS basado en la nube, gracias a que no requiere Python ni dependencias pesadas.
- Prototipado rápido de interfaces de voz: el runtime C++/GGML y los pesos GGUF permiten desplegar un TTS funcional en cuestión de minutos en CPU, útil para validar productos antes de escalar a modelos mayores.
- Aplicaciones de bajo consumo energético: la ausencia de vocoder neuronal y el tamaño de 0,09-0,24 MB reducen el consumo frente a modelos TTS convencionales, adecuado para dispositivos alimentados por batería.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de la cuantización frente al modelo original, medidas sobre las seis muestras de voz del repositorio:

| Variante | Tamaño | Duraciones cambiadas | MCD | Mel80 L1 | F0 RMSE | F0 Corr |
|---|---:|---:|---:|---:|---:|---:|
| F32 | 0,64 MB | — | 0,82 dB | 0,402 | 5,28 Hz | 0,971 |
| Q4_0 | 0,24 MB | 0% | 0,93 dB | 0,461 | 8,58 Hz | 0,917 |
| Q2_K | 0,09 MB | 26% | 1,67 dB | 0,802 | 10,74 Hz | 0,909 |

Las duraciones se midieron frente a F32 sobre 11.280 fonemas (50 frases por voz). MCD, Mel80 L1 y F0 se midieron contra las muestras del modelo original, por lo que incluyen también diferencias de frontend y ruido. No se han publicado resultados de benchmarks estándar (como MOS o comparativas con otros sistemas TTS) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: entre 0,09 MB (Q2_K) y 0,64 MB (F32) para los pesos; el léxico ALX2 (8,25 MB) se lee bajo demanda y no se carga en RAM.
- GPU recomendadas: no requiere GPU; está optimizado para CPU y microcontroladores.
- Cabe en cualquier GPU consumer (RTX 4090, etc.) y en hardware mucho más limitado, incluido el ESP32-S3.
- Opciones de despliegue: runtime NanoVoice.cpp (C++/GGML); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: optimizado para streaming en tiempo real en ESP32-S3; no se proporcionan cifras concretas de latencia o throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los modelos TTS habituales (por ejemplo, sistemas basados en vocoder neuronal como VITS o Tacotron) tienen órdenes de magnitud más parámetros y no están orientados a microcontroladores, pero no se incluyen datos concretos de comparación en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no hay soporte multilingüe.
- Calidad de audio limitada por el tamaño extremo del modelo (157.190 parámetros) y por el uso de DSP determinista en lugar de vocoder neuronal.
- La cuantización Q2_K altera las duraciones en un 26% de los fonemas y degrada métricas (MCD 1,67 dB, F0 RMSE 10,74 Hz), por lo que puede no ser adecuada para aplicaciones que requieran precisión temporal.
- No se han publicado datos sobre sesgos, riesgo de alucinación (en TTS, artefactos o pronunciaciones incorrectas) ni evaluación con hablantes reales.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es de Owen Song y la conversión GGUF de remixerdec; conviene verificar atribuciones y condiciones de la licencia en ambos repositorios.
- No soporta tool calling, agentes ni razonamiento; es exclusivamente un modelo TTS.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/remixerdec/Inflect-Atom-v3-GGUF
- Modelo base: https://huggingface.co/owensong/Inflect-Atom-v3
- Runtime NanoVoice.cpp: https://github.com/remixer-dec/NanoVoice.cpp
- Script de cuantización: https://github.com/remixer-dec/NanoVoice.cpp/blob/master/tools/quantize_atom.py
- Modelo relacionado (Inflect-Mini-v3): https://huggingface.co/owensong/Inflect-Mini-v3
- Autor original: https://huggingface.co/owensong
- Comunidad (canal de Telegram): https://t.me/genaimon
