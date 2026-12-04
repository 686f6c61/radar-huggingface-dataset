# ruisv/rcdl-kokoro

## Resumen

rcdl-kokoro es un paquete de modelos compilados para síntesis de voz (text-to-speech) que ejecuta Kokoro-82M v1.1-zh sobre la NPU del SoC Rockchip RK3588 y RK3588S. Lo publica el autor ruisv como parte de RCDL, una biblioteca en C++17 y Python para visión y voz en estas placas, y deriva del modelo original hexgrad/Kokoro-82M-v1.1-zh de hexgrad. El problema que resuelve es la ausencia de una ruta de despliegue lista para producción de un TTS compacto en la NPU de estas placas: no requiere PyTorch, ni exportación a ONNX, ni compilación por parte del usuario, ni librknnrt o rknn-toolkit2.

El modelo entrega cinco grafos en fp16 con formato propio `.rnpu`, que la pila de RCDL compiló desde ONNX y ejecuta accediendo directamente al driver rknpu del kernel. La entrada es texto en mandarín o en inglés y la salida es voz a 24 kHz, en una sola pasada por frase, sin bucle de muestreo, sin vocoder separado y sin espeak-ng. Incluye tres voces (dos en mandarín, `zf_001` y `zm_010`, y una en inglés, `af_maple`) y léxicos propios para ambos idiomas.

Su relevancia es doble: por un lado, demuestra que un TTS de 82 M de parámetros puede correr en tiempo real (factor de tiempo real de 0,44 en una frase inglesa medida sobre RK3588S) en hardware de borde de bajo consumo; por otro, la licencia Apache-2.0 del modelo base y de los pesos permite redistribución, incluido uso comercial. El paquete ocupa 0,4 GB en el repositorio y requiere RCDL 0.3.1 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (TTS neuronal estilo StyleTTS2 con decoder y generador para STFT inversa); grafos compilados para NPU Rockchip |
| Parametros totales | 82 M (modelo base Kokoro-82M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; límite de 128 símbolos de texto por pasada y 256 o 512 frames de 25 ms (6,4 s o 12,8 s de audio) según el par de grafos |
| Tipos de cuantizacion | fp16 en los cinco grafos `.rnpu`; pesos auxiliares en `.npy` |
| Idiomas soportados | chino mandarín (zh) e inglés (en) |
| Licencia | Apache-2.0 (código y pesos); léxicos de fuentes MIT, Apache-2.0 y BSD-2-Clause, con avisos en THIRD_PARTY_NOTICES.md |
| Formato de pesos | `.rnpu` (grafos compilados para NPU RK3588), `.npy` (fuente armónica, voces), `.json` (tabla de símbolos), `.txt` (léxicos) |
| Frecuencia de muestreo de salida | 24 kHz |
| Hardware objetivo | Rockchip RK3588 y RK3588S (NPU) |
| Dependencia de runtime | RCDL 0.3.1 o superior (runtime propio, sin librknnrt ni rknn-toolkit2) |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Kokoro-82M v1.1-zh, un TTS neuronal de 82 M de parámetros derivado de la familia StyleTTS2, que combina un codificador de texto, un predictor de duración, un módulo de prosodia (pitch y energía) y un decoder con generador que produce magnitudes y fases para la STFT inversa. La versión 1.1-zh incorpora soporte de mandarín además del inglés, con un front-end G2P basado en misaki: segmentación de palabras con el diccionario de jieba, aplicación de tone sandhi y erhua en mandarín, y lectura del inglés según el G2P inglés de misaki sin su etiquetador spaCy.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La innovación técnica de este paquete no reside en el entrenamiento, sino en el despliegue: RCDL compila los grafos desde ONNX a `.rnpu` y los ejecuta sobre la NPU del RK3588 mediante acceso directo al driver rknpu, eliminando PyTorch, ONNX Runtime y las herramientas oficiales de Rockchip. La inferencia se divide en cinco grafos (texto, pitch y energía para 256 y 512 frames, decoder y generador para 256 y 512 frames), con el CPU encargado de redondear duraciones a frames, construir la fuente armónica y ejecutar la STFT inversa entre grafos. Cada frase usa el par de pitch y decoder más corto que la contiene.

## Capacidades

- Síntesis de voz a partir de texto en mandarín y en inglés, con salida a 24 kHz.
- Generación en una sola pasada por frase, sin bucle autorregresivo de muestreo ni vocoder separado.
- Tres voces incluidas: `zf_001` y `zm_010` en mandarín, `af_maple` en inglés.
- Front-end G2P propio que reconstruye misaki 1.1: segmentación con jieba, tone sandhi y erhua en mandarín; lectura del inglés con léxico misaki y CMUdict para nombres.
- Ejecución íntegra en la NPU del RK3588/RK3588S, con el CPU solo para tareas auxiliares entre grafos.
- Sin dependencia de PyTorch, ONNX, espeak-ng, librknnrt ni rknn-toolkit2.
- No dispone de tool calling, función de agentes, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un modelo de texto a voz.

## Casos de uso

- Asistentes de voz en dispositivos de borde: integración en altavoces, paneles o electrodomésticos con RK3588 para leer respuestas en mandarín o inglés sin conexión a la nube, gracias al factor de tiempo real de 0,44 medido en RK3588S.
- Lectura de notificaciones y alertas en sistemas embebidos: el modelo sintetiza frases cortas en una sola pasada y con latencia de 1,3 s para una frase de 4,3 s en un núcleo NPU del RK3588, adecuado para avisos en tiempo casi real.
- Accesibilidad para personas con discapacidad visual: conversión de texto de interfaces, documentos o mensajes a voz en placas de bajo coste, con voces en dos idiomas y licencia que permite redistribución comercial.
- Kioscos interactivos y señalización digital: generación dinámica de locuciones en mandarín e inglés sin depender de servicios TTS en la nube, con coste marginal nulo por petición.
- Pruebas de bucle cerrado de voz: combinación con los modelos de reconocimiento del mismo autor (rcdl-moonshine para inglés y rcdl-sensevoice para mandarín) para validar pipelines de voz completos en la propia placa, como demuestran las mediciones de transcripción incluidas en la model card.
- Prototipado de investigación en TTS de borde: evaluación de la calidad de Kokoro frente a la implementación en PyTorch sobre los mismos fonemas, con desviaciones del 0,23 en log-mel tras alineamiento y coincidencia del 99,1% en número de frames por token.
- Sistemas de navegación o guiado por voz en robótica y vehículos autónomos ligeros: locuciones bajo demanda en hardware embebido con requisitos estrictos de consumo y sin conectividad.

## Benchmarks y rendimiento

| Metrica | RK3588S | RK3588 |
|---|---|---|
| Frase inglesa a 5,6 s de voz (voz `af_maple`) | 2,50 s (factor de tiempo real 0,44) | 2,48 s |
| Transcripción de esa voz con Moonshine en la placa | 0 de 12 palabras erróneas | igual |
| Frase en mandarín (voz `zf_001`) transcrita con SenseVoice | 0 de 14 caracteres erróneos | igual |
| Frase de 4,3 s en un núcleo NPU | no disponible | 1,3 s |
| Frase de 4,3 s en los tres núcleos NPU | no disponible | 0,94 s |

Comparación con la implementación de referencia en PyTorch sobre los mismos fonemas: el 99,1% de los tokens obtiene el mismo número de frames (ninguno se desvía más de uno) y los espectros log-mel difieren en 0,23 tras alineamiento. El reconocimiento de voz percibe ambas salidas de forma similar: 0,93% de caracteres erróneos con SenseVoice y 1,04% de palabras con Moonshine en cualquiera de las dos. Frente a misaki, el front-end difiere en el 1,6% de los símbolos en 230 frases en mandarín y en el 4,6% en 120 frases en inglés (ninguna en las 20 frases cotidianas; las diferencias se concentran en las 100 de Wikipedia). Leídas por Moonshine, el 8,0% de esas palabras salen mal frente al 6,9% con los símbolos de misaki, diferencia atribuida a nombres propios.

Condiciones de medición: RCDL 0.3.0, runtime NPU propio de RCDL, un núcleo NPU, driver NPU 0.9.8, kernel BSP 6.1.118 en RK3588S y 6.1.141 en RK3588, gobernador de CPU en `performance` y proceso fijado a los cuatro núcleos A76. Bajo el gobernador `schedutil` por defecto, las tareas que alternan NPU y CPU midieron hasta cuatro veces más lentas con los mismos resultados.

## Requisitos de hardware

- SoC objetivo: Rockchip RK3588 o RK3588S con NPU integrada; no funciona en GPU ni CPU de propósito general.
- VRAM: no aplica; el modelo usa la memoria compartida del SoC. Los grafos suman aproximadamente 320 MB (67,7 MB de texto, 2 × 19,9 MB de pitch y energía, 2 × 106,5-106,7 MB de decoder y generador) más los léxicos (11,1 MB en mandarín y 12,4 MB en inglés) y las voces (0,5 MB cada una).
- GPU recomendadas: no aplica; el despliegue es exclusivamente sobre NPU Rockchip.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: paquete conda de RCDL desde el canal mirrors.ruis.ai (Linux aarch64), con API Python `rcdl.KokoroTts.from_files`; requiere RCDL 0.3.1 o superior.
- Latencia y throughput: factor de tiempo real de 0,44 en RK3588S con una frase inglesa de 5,6 s; 1,3 s para una frase de 4,3 s en un núcleo NPU del RK3588 y 0,94 s usando los tres núcleos.
- Almacenamiento: alrededor de 0,4 GB para el conjunto completo de archivos.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto / limite | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|---|
| rcdl-kokoro (este) | 82 M | zh, en | 128 símbolos; 256/512 frames (6,4/12,8 s) | Apache-2.0 | NPU RK3588/RK3588S | Hugging Face, RCDL |
| hexgrad/Kokoro-82M-v1.1-zh | 82 M | zh, en | no disponible | Apache-2.0 | GPU/CPU con PyTorch | Hugging Face |
| rcdl-moonshine | no disponible | en | no disponible | no disponible | NPU RK3588 | Hugging Face (ruisv) |
| rcdl-sensevoice | no disponible | zh (y otros) | no disponible | no disponible | NPU RK3588 | Hugging Face (ruisv) |

La comparación más directa es con el modelo base sin compilar: misma arquitectura y pesos, pero este paquete elimina la dependencia de PyTorch y ONNX y añade el front-end G2P propio, a cambio de quedar atado al hardware Rockchip. rcdl-moonshine y rcdl-sensevoice son modelos de reconocimiento de voz del mismo autor, no alternativas de TTS, y se incluyen por su uso conjunto en los pipelines de validación.

## Limitaciones y advertencias

- Solo funciona en Rockchip RK3588 y RK3588S; no hay ruta de despliegue en GPU, CPU x86 ni otras NPU.
- Depende de RCDL 0.3.1 o superior y del runtime NPU propio del autor; no es compatible con librknnrt ni rknn-toolkit2.
- Cobertura lingüística limitada a mandarín e inglés; no hay soporte de otras lenguas ni de code-switching más allá de lo que permita el front-end.
- Límite de 128 símbolos por pasada y de 256 o 512 frames de audio (6,4 s o 12,8 s), lo que obliga a trocear frases largas.
- El front-end difiere de misaki en el 1,6% de los símbolos en mandarín y en el 4,6% en inglés, con un 8,0% de palabras mal transcritas frente al 6,9% de misaki, concentrado en nombres propios.
- Bajo el gobernador `schedutil` por defecto, el rendimiento puede degradarse hasta cuatro veces; se recomienda fijar `performance` y el proceso a los núcleos A76.
- Riesgo de alucinación y sesgos: no se han documentado en la información proporcionada; al ser un TTS, el riesgo se traduce en prosodia o pronunciación incorrectas más que en contenido inventado.
- Licencia Apache-2.0 en código y pesos, con redistribución comercial permitida; los léxicos proceden de fuentes MIT, Apache-2.0 y BSD-2-Clause y de libros de dominio público, cuyos avisos deben conservarse según THIRD_PARTY_NOTICES.md.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria aún inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruisv/rcdl-kokoro
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Documentación de la pila NPU de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Avisos de terceros: https://huggingface.co/ruisv/rcdl-kokoro/blob/main/THIRD_PARTY_NOTICES.md
- Modelo de reconocimiento en inglés del mismo autor: https://huggingface.co/ruisv/rcdl-moonshine
- Modelo de reconocimiento en mandarín del mismo autor: https://huggingface.co/ruisv/rcdl-sensevoice
