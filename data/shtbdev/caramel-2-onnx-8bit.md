# shtbdev/caramel-2-ONNX-8bit

## Resumen

Caramel-2 es un modelo de síntesis de voz (text-to-speech) en inglés de 1.100 millones de parámetros desarrollado por Cloudy, publicado en el repositorio `naklecha/caramel-2`. Esta ficha describe la conversión a ONNX con cuantización de 8 bits realizada por shtbdev, que permite ejecutar el modelo íntegramente en CPU mediante ONNX Runtime y emitir audio mono a 48 kHz en modo streaming. La conversión conserva dos voces prefijadas y un tokenizador propio, y se distribuye bajo licencia Apache-2.0.

El motivo de esta reorganización es práctico: la inferencia sobre CPU con grafos separados (embedding, modelo de lenguaje, un paso de flujo de Euler guiado, codificador de parches y vocoder) y pesos cuantizados con `MatMulNBits` de 8 bits reduce el consumo a aproximadamente 1,3 GB en disco y unos 2 GB de memoria residente. No se publica una versión int4 porque una evaluación preliminar con Whisper small.en mostró un aumento notable de errores de transcripción.

La relevancia actual radica en que permite desplegar un TTS neuronal de calidad sin GPU dedicada, con un plan de paso explícito (seis pasos de flujo por parche y parada anticipada a partir del cuarto parche) y licencia permisiva para integración en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje autorregresivo (base + residual) acoplado a un flujo generativo guiado con pasos de Euler y vocoder neuronal; grafos ONNX con estado (`past_key_values`) |
| Parametros totales | 1.1 B (según la model card del autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un LLM de contexto textual; opera sobre tokens de texto y parches de audio con caché KV de 18 capas) |
| Tipos de cuantizacion | 8 bits (`MatMulNBits`, bloque 32, simétrico) en las matmuls; el vocoder conserva pesos en float16 y se ejecuta en float32 |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx.data`), cachés de voces en `.npz`, tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

La model card describe un modelo de lenguaje compuesto por «base and residual language models with their projections», con una caché de atención de forma `[18, 2, longitud, 128]`, lo que indica 18 capas con 2 cabezas o grupos de valores/llaves de dimensión 128. El modelo produce dos salidas: `mu` (`[1, 2, 1024]`) y `stop_logits` (`[1, 1, 2]`). El audio se genera por parches de 4×64 elementos latentes; cada parche se obtiene partiendo de ruido gaussiano y aplicando seis pasos de Euler guiado (`flow_step` con `step` de 0 a 5) condicionados por `mu` y por el parche anterior. Un `patch_encoder` realimenta el parche terminado al modelo de lenguaje para la siguiente posición, y el vocoder convierte latentes en muestras a 48 kHz (1920 muestras por parche, es decir, 40 ms por parche).

La parada se decide con `stop_logits` a partir del cuarto parche. El vocoder mantiene estado (`state_in`/`state_out`) y puede ejecutarse en ventanas de dos parches (320 ms). No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineamiento como RLHF o DPO; tampoco se detalla la arquitectura del vocoder ni el tipo de encoder de texto.

## Capacidades

- Generación de voz en inglés con dos voces prefijadas (cachés KV almacenadas en `voices/*.npz`).
- Síntesis en streaming con audio mono a 48 kHz, procesable por parches de 40 ms.
- Control de parada dinámico mediante `stop_logits` para finalizar la generación sin longitud predefinida.
- Ejecución exclusivamente en CPU mediante ONNX Runtime (los grafos son compatibles con el estándar ONNX).
- Tokenización incluida (`tokenizer.json`) y token especial de fin de texto (101 en la secuencia `[1, *tokens, 101]`).
- No dispone de soporte de tool calling, function calling, razonamiento multi-paso ni capacidades de visión o audio de entrada.
- Capacidades multilingües no disponibles: únicamente inglés.

## Casos de uso

- Locución de artículos y boletines en inglés: el modelo permite generar narración a 48 kHz por lotes, con dos voces alternativas, en un servidor sin GPU gracias a su ejecución en ONNX Runtime de CPU con unos 2 GB de memoria. Es adecuado porque el coste por hora de audio es bajo y la parada automática ajusta la duración al texto.
- Respuestas de voz en asistentes telefónicos para mercados anglófonos: la salida en streaming por parches de 40 ms y la posibilidad de procesar dos parches (320 ms) a la vez permiten reducir el tiempo hasta el primer audio en flujos interactivos.
- Generación de audiolibros y contenido accesible: la ventana de estado del vocoder y la caché del modelo de lenguaje facilitan la síntesis de textos largos por fragmentos sin reiniciar la voz; la licencia Apache-2.0 permite redistribución del audio generado.
- Sistemas de lectura de notificaciones en aplicaciones de escritorio: los grafos `embed`, `lm`, `flow_step`, `patch_encoder` y `vocoder` se integran con el runtime estándar de ONNX y no requieren bibliotecas de aceleración propietarias; encaja en equipos con 2-4 GB de RAM libre.
- Pruebas de extremo a extremo en pipelines de CI: la conversión incluye scripts en `export/` y comparaciones numéricas con el modelo original, lo que permite verificar regresiones de conversión (error relativo de 5e-6 en la mayoría de grafos y 2e-3 en el vocoder) sin hardware especializado.
- Prototipado de investigación en modelos de voz: al ser una cuantización de 8 bits verificada frente a `caramel.py`, sirve como punto de partida reproducible para experimentar con variantes de pasos de flujo o de cuantización en un framework abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente comprobaciones de fidelidad y un test cualitativo:

| Prueba | Resultado |
|---|---|
| Error relativo de los grafos frente a `caramel.py` (float32) | ≤ 5e-6 (vocoder: 2e-3, por pesos en float16) |
| Palabras discrepantes según Whisper small.en (11 frases, 127 palabras), ONNX int8 | 3 |
| Palabras discrepantes, versión int4 (no publicada) | 18 |
| Velocidad, Apple M4, 4 hilos, int8 | ~0,7 s de cómputo por segundo de audio |
| Velocidad, Apple M4, 4 hilos, grafos sin cuantizar | ~0,9 s de cómputo por segundo de audio |

## Requisitos de hardware

- Memoria en disco: 1,3 GB para todos los grafos `.onnx` y sus `.onnx.data` asociados; las cachés de voces en `.npz` son adicionales.
- Memoria residente estimada: aproximadamente 2 GB por proceso que cargue el modelo completo.
- GPU: no requerida para el diseño publicado; la model card indica ejecución en CPU con ONNX Runtime. No se documentan requisitos de GPU ni rendimiento con aceleración.
- GPU de consumo: el modelo está pensado para CPU; no se especifica compatibilidad con CUDA/TensorRT ni VRAM necesaria en ese escenario (no disponible).
- Despliegue: ONNX Runtime (CPU). No se menciona soporte de vLLM, TGI, `llama.cpp` ni Ollama, que no son aplicables a este formato de TTS.
- Latencia y throughput: con 4 hilos en Apple M4, aproximadamente 0,7 s de cómputo por cada segundo de habla sintetizada; el vocoder puede ejecutarse en ventanas de dos parches (320 ms) para amortizar estado.

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos de síntesis de voz en la información disponible; a continuación se comparan variantes derivadas del mismo modelo base, para las que sí hay información en la model card.

| Modelo | Parámetros | Contexto/ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caramel-2 ONNX 8-bit (este) | 1,1 B (pesos int8 en matmuls) | 18 capas, 2 grupos KV, dim. 128 | ~0,7 s/s de audio en M4; 3 palabras discrepantes de 127 | Apache-2.0 | Hugging Face (ONNX) |
| Caramel-2 ONNX sin cuantizar (`shtbdev/caramel-2-ONNX`) | 1,1 B (float16/float32) | Igual | ~0,9 s/s de audio en M4; fidelidad máxima frente al original | Apache-2.0 | Hugging Face (ONNX) |
| Caramel-2 original (`naklecha/caramel-2`, Cloudy) | 1,1 B | Igual | Modelo de referencia de la conversión | Apache-2.0 | Hugging Face (revisión `c9d3330b16626cbbf49339387c67386326aed792`) |
| Otras alternativas TTS | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe declarado.
- Los pesos están cuantizados a 8 bits, de modo que la salida «está cerca de la original, no es idéntica»; existe una deriva numérica medible incluso en float32 (2e-3 en el vocoder debido a sus pesos float16).
- La evaluación auditiva es muy reducida: 11 frases y 127 palabras transcritas con Whisper small.en, que puede introducir sus propios errores de reconocimiento; no sustituye a una evaluación MOS o de inteligibilidad a gran escala.
- No hay versión int4 por la degradación observada (18 palabras discrepantes de 127), lo que limita la reducción de memoria si se busca un empaquetado menor.
- Son necesarias las cachés de voz (`voices/*.npz`) con 18 capas y 2 grupos KV; las voces no son parámetros entrenables por el usuario en este paquete.
- Riesgo de artefactos vocales y mala pronunciación o entonación ante texto fuera de distribución; conviene probar con textos propios antes de producción.
- Sesgos de género, acento o estilo asociados a las dos voces no documentados en la información disponible.
- El modelo está diseñado para inferencia en CPU; no se documentan pruebas de precisión con aceleración (CUDA/ROCm/TensorRT) ni de estabilidad en entornos multi-hilo de alto rendimiento.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar los archivos `LICENSE` y `NOTICE` del repositorio para las atribuciones al autor original (Cloudy) y los requisitos de redistribución de los ficheros modificados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shtbdev/caramel-2-ONNX-8bit
- Variante sin cuantizar: https://huggingface.co/shtbdev/caramel-2-ONNX
- Modelo base: https://huggingface.co/naklecha/caramel-2
- Autor original (Cloudy): https://cloudy.so
- Tokenizador del modelo: fichero `tokenizer.json` en el repositorio
- Scripts de exportación y verificación: directorio `export/` del repositorio
