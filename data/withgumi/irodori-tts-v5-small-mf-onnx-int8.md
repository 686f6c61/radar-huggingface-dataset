# withgumi/Irodori-TTS-v5-Small-MF-ONNX-int8

## Resumen

Irodori-TTS-v5-Small-MF-ONNX-int8 es una versión cuantizada y exportada a ONNX del modelo de síntesis de voz japonés Irodori-TTS v5-Small-MF, desarrollado originalmente por Aratako (Chihiro Arata) y convertido por el usuario withgumi. El objetivo es la inferencia en dispositivo (on-device), especialmente en Android, mediante ONNX Runtime. El modelo base es un TTS japonés destilado con MeanFlow en 4 pasos, lo que reduce el número de iteraciones necesarias para generar audio.

La conversión exporta ocho componentes a ONNX (opset 17) y aplica cuantización dinámica INT8 por tensor a todos ellos salvo el decodificador DACVAE, que se mantiene en fp32 porque la versión INT8 elevaba el ruido de fondo entre 5 y 14 dB. El resultado ocupa aproximadamente 1,78 GB y permite inferencia más rápida que el tiempo real en un SoC móvil de gama alta (Snapdragon 8 Gen 3, 6 hilos). Es relevante ahora porque demuestra que un TTS neuronal de calidad puede ejecutarse localmente en teléfonos sin depender de la nube, con latencias de 1,3 a 5,5 segundos según la longitud del enunciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal con DiT (diffusion transformer) destilado con MeanFlow (4 pasos), condicionado por texto, estilo y voz; decodificador DACVAE |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (secuencia del DiT dinámica; enunciados de más de 256 frames, 10,24 s, deben dividirse) |
| Tipos de cuantizacion | INT8 dinámica por tensor (7 componentes) y fp32 (decodificador DACVAE) |
| Idiomas soportados | japonés (ja) |
| Licencia | MIT (pesos y códec); tokenizer bajo Apache 2.0 |
| Formato de pesos | ONNX (opset 17), con tokenizer.json y tokenizer_config.json |
| Tamano del repositorio | 1,9 GB (pesos ONNX aproximadamente 1,78 GB) |
| Runtime objetivo | ONNX Runtime (probado con 1.31) |

## Arquitectura y entrenamiento

El modelo base Irodori-TTS v5-Small-MF es un sistema de síntesis de voz japonés cuya generación de audio se realiza mediante un DiT destilado con MeanFlow en 4 pasos, lo que reduce el coste de muestreo frente a modelos de difusión convencionales. La inferencia se organiza en varios módulos encadenados: frontends de texto, estilo y voz; un codificador de hablante que transforma un latente de referencia en condición de voz; un codificador de prefijo para continuaciones; un predictor de duración; el DiT propiamente dicho; y un decodificador DACVAE que convierte el latente en forma de onda.

La conversión a ONNX mantiene ejes dinámicos en la longitud de secuencia del DiT y en el número de frames del decodificador, de modo que cada enunciado se genera exactamente con la longitud predicha, sin relleno fijo de 256 frames. La cuantización INT8 dinámica se aplicó a los siete componentes restantes; el decodificador DACVAE se dejó en fp32 tras comprobar que la versión INT8 aumentaba el suelo de ruido entre 5 y 14 dB, con siseo audible y finales de palabra ásperos. El diseño y el entrenamiento del modelo original corresponden íntegramente a Aratako; esta ficha describe la conversión de withgumi.

## Capacidades

- Síntesis de voz en japonés a partir de texto, con control de estilo y de voz mediante leyendas (captions) y un latente de referencia de hablante.
- Predicción de duración por enunciado, con generación a la longitud exacta predicha gracias a los ejes dinámicos.
- Continuación con prefijo para enunciados largos: los textos de más de 256 frames (10,24 s) deben dividirse y generarse con prefix continuation, usando el texto original unido como condición del DiT y prediciendo la duración solo a partir del texto nuevo.
- Inferencia en dispositivo con ONNX Runtime, orientada a Android y otros entornos móviles.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura de notificaciones y mensajes en Android: el modelo cabe en un repositorio de 1,78 GB y se ejecuta con ONNX Runtime en el propio teléfono, por lo que puede leer en voz alta notificaciones sin enviar texto a la nube y sin coste de red.
- Asistentes de voz locales en japonés: con latencias de 1,3 s para interjecciones cortas y 3,4 s para frases de 5,36 s en un Snapdragon 8 Gen 3, es adecuado para respuestas conversacionales breves generadas en el dispositivo.
- Accesibilidad para personas con discapacidad visual: la generación más rápida que el tiempo real permite narrar menús, avisos y contenido de pantalla en japonés con una voz consistente mediante el latente de referencia del hablante.
- Aplicaciones de navegación y avisos por voz: la predicción de duración y la generación a longitud exacta evitan silencios de relleno, lo que encaja con avisos cortos y repetitivos.
- Prototipado de voces y estilos: los frontends de estilo y voz permiten experimentar con variaciones de entonación y timbre usando captions, útil para equipos que diseñan interfaces de voz en japonés.
- Integración en pipelines de CI o pruebas automatizadas de audio: al ser ONNX con ejes dinámicos, se puede ejecutar en entornos sin GPU para validar regresiones de pronunciación y duración de forma reproducible.
- Educación y aprendizaje de japonés: la síntesis local permite generar frases de práctica con una voz de referencia fija sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta mediciones de latencia en un Sony XQ-EC44 (Snapdragon 8 Gen 3) con 6 hilos y ONNX Runtime 1.31:

| Enunciado | Duracion del audio | Tiempo de generacion | Relacion con tiempo real |
|---|---|---|---|
| Interjeccion (acknowledgement) | 1,52 s | aproximadamente 1,3 s | mas rapido que tiempo real |
| Frase normal | 5,36 s | aproximadamente 3,4 s | mas rapido que tiempo real |
| Frase con numeros | 9,04 s | aproximadamente 5,5 s | mas rapido que tiempo real |

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; el conjunto de pesos ONNX ocupa aproximadamente 1,78 GB, por lo que se necesita al menos esa cantidad de memoria más el espacio de trabajo del runtime.
- GPU recomendadas: no se especifican; el objetivo declarado es la inferencia en CPU móvil con ONNX Runtime.
- Cabe en GPU de consumo: no se documenta; el modelo está pensado para SoC móviles como Snapdragon 8 Gen 3 (Sony Xperia 1 VI / XQ-EC44).
- Opciones de despliegue: ONNX Runtime (versión probada 1.31) en Android u otros entornos; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: en el dispositivo de referencia con 6 hilos, aproximadamente 1,3 s para 1,52 s de audio, 3,4 s para 5,36 s y 5,5 s para 9,04 s; todos por debajo del tiempo real.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / limite | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Irodori-TTS-v5-Small-MF-ONNX-int8 (este) | TTS japones ONNX INT8, DiT MeanFlow 4 pasos | aproximadamente 1,78 GB | enunciados de hasta 256 frames (10,24 s) sin dividir | MIT (tokenizer Apache 2.0) | Hugging Face, inferencia on-device |
| Aratako/Irodori-TTS-v5-Small-MF | TTS japones original, sin cuantizar | no disponible | no disponible | MIT | Hugging Face |
| Otros TTS japoneses (p. ej. estilos VITS o modelos de difusion) | TTS neuronal | no disponible | no disponible | variable | no disponible |

No se dispone de datos de benchmarks ni de parámetros de los modelos comparables en la información proporcionada, por lo que la comparación se limita a formato, tamaño y licencia.

## Limitaciones y advertencias

- Solo soporta japonés; no hay evidencia de capacidades multilingües.
- Los enunciados de más de 256 frames (10,24 s) deben dividirse y generarse con prefix continuation; no se garantiza coherencia prosódica perfecta en las uniones.
- La cuantización INT8 del decodificador DACVAE se descartó por elevar el suelo de ruido entre 5 y 14 dB; el archivo `dacvae_decoder.int8_dyn.onnx` sigue en el repositorio pero está superseded y es más ruidoso.
- Riesgo de alucinación y errores de pronunciación en texto no visto, especialmente números y nombres propios; la model card menciona una prueba con frase de números pero no publica métricas de precisión.
- Restricciones éticas heredadas del modelo original: no clonar ni suplantar la voz de locutores, celebridades, figuras públicas o particulares sin consentimiento explícito, ni crear deepfakes engañosos o desinformación.
- Licencia MIT para pesos y códec, Apache 2.0 para el tokenizer; conviene revisar ambas al redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la conversión es un trabajo derivado de terceros; no hay garantía de mantenimiento.
- No se documentan métricas objetivas de calidad (MOS, WER) ni comparativas con otros TTS.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/withgumi/Irodori-TTS-v5-Small-MF-ONNX-int8
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
- Repositorio y archivos ONNX: incluidos en la misma página de Hugging Face del modelo
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
