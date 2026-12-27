# Smit-TV/tiny-voca-kazakh

## Resumen

Tiny Voca Kazakh es un modelo de síntesis de voz (text-to-speech) en kazajo desarrollado por Smit-TV, con dos voces neuronales: Raya (femenina) e Iseke (masculina), ambas a 24 kHz. Deriva del modelo ruso tiny-voca-ru mediante ajuste fino sobre el corpus KazakhTTS2 de ISSAI (Universidad de Nazarbayev), y está diseñado para funcionar en CPU sin GPU y sin conexión a internet, con velocidad suficiente para un lector de pantalla.

Se publica en dos variantes: HD (38 MB, con un segundo modelo neural Vocos para la síntesis) y Standard (21 MB, un único fichero más pequeño y rápido). En un núcleo de CPU de portátil, la variante HD genera voz unas 40 veces más rápido que el tiempo real y la Standard unas 59 veces. La distribución incluye exportaciones ONNX y pesos safetensors, con licencia CC BY 4.0 para modelos y muestras.

Su relevancia actual radica en cubrir la síntesis de voz en kazajo de forma local y ligera para aplicaciones de accesibilidad (lectores de pantalla en Android, mediante Tiny Voca Fast), donde no hay GPU ni conectividad, y en ofrecer una base entrenable para otras lenguas túrquicas a partir del esqueleto ruso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de TTS (base tiny-voca-ru, con etapa adversarial GAN); la variante HD añade vocoder Vocos (vocos-mel-24khz) |
| Parámetros totales | No disponible (tamaño de repo 0,1 GB en total; ficheros de modelo de 38 MB y 21 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (texto a voz, no modelo de contexto) |
| Tipos de cuantización | No disponible (exportaciones ONNX y checkpoint en precisión completa; no se documentan cuantizaciones) |
| Idiomas soportados | Kazajo (kk) únicamente |
| Licencia | CC BY 4.0 para modelos y muestras; Apache 2.0 para el código; Vocos incluido bajo MIT |
| Formato de pesos | ONNX y safetensors (checkpoint de precisión completa) |

## Arquitectura y entrenamiento

El modelo se construye sobre tiny-voca-ru (de yilbegan, derivado a su vez de tiny-voca de Muhammed Nazeem), al que se reutilizan los 61 sonidos del inventario ruso para poder transferir el modelo ya entrenado al kazajo. La correspondencia fonética se resuelve en `tiny_voca_kk/text.py`: la armonía vocálica se transmite mediante consonantes blandas y duras, y los fonemas kazajos ә, ө, ң, ғ y қ usan símbolos que el kazajo no necesita por lo demás. El módulo de texto también verbaliza números, signos de porcentaje y letras sueltas.

El entrenamiento partió de tiny-voca-ru y consistió en 32 500 pasos sobre una única NVIDIA T4, incluyendo la etapa adversarial (GAN). Los datos provienen de KazakhTTS2 (ISSAI, Universidad de Nazarbayev): 4 225 grabaciones (7,8 horas) de la hablante F1, usada para Raya, y 4 160 grabaciones (7,5 horas) del hablante M1, usada para Iseke. La variante HD reutiliza la parte de síntesis del mismo modelo y genera el audio final con vocos-mel-24khz, no entrenado en kazajo. Se incluye un checkpoint de precisión completa para continuar el entrenamiento con `--init-from` de tiny-voca-ru.

## Capacidades

- Síntesis de voz en kazajo con dos voces: Raya (femenina) e Iseke (masculina), a 24 kHz.
- Generación offline en CPU, sin GPU ni conexión, con velocidad de hasta 59 veces tiempo real (variante Standard) en un núcleo.
- Control de parámetros expresivos básicos: velocidad (`--speed`), tono en semitonos (`--pitch`) y `--liveliness`.
- Verbalización de números, signos de porcentaje y letras sueltas en el texto de entrada.
- Inferencia ONNX en Python (3.10 o superior) y en navegador mediante ONNX Runtime Web (el texto permanece en el dispositivo del visitante).
- Integración con la aplicación Android Tiny Voca Fast para lectores de pantalla.
- Sin tool calling, sin modo agente, sin comprensión de imagen ni audio de entrada: es exclusivamente un modelo de texto a voz.

## Casos de uso

- Lectores de pantalla en Android: el modelo permite narrar interfaces y notificaciones en kazajo dentro de Tiny Voca Fast, sin depender del servidor, gracias a su inferencia local a velocidades de 40-59 veces tiempo real en CPU.
- Audiolibros y lectura de artículos en kazajo: el control de velocidad y tono permite ajustar la locución a contenidos largos, generando audio a 24 kHz de forma offline en un portátil convencional.
- Webs y aplicaciones accesibles en navegador: la exportación ONNX Web permite incrustar la voz en una página (como la demo del espacio de Hugging Face) sin enviar el texto a ningún servidor, útil por privacidad.
- Sistemas de avisos y megafonía en entornos sin internet: dispositivos embebidos o de bajo consumo pueden verbalizar mensajes sobre alertas, turnos o transporte con el modelo Standard de 21 MB.
- Generación de datos sintéticos de voz en kazajo: el checkpoint de precisión completa permite continuar el entrenamiento y producir grabaciones controladas para aumentar corpus de ASR o sistemas de diálogo.
- Evaluación y prototipado de TTS túrquico: investigadores pueden partir de tiny-voca-ru y adaptar el modelo a otras lenguas o hablantes con un corpus pequeño, reutilizando el inventario fonético de 61 sonidos.
- Accesibilidad en kioscos o cajeros: la combinación de dos voces y control de tono y velocidad permite configurar la guía hablada según preferencias del usuario en entornos sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato objetivo de rendimiento es la velocidad de inferencia documentada por el autor: aproximadamente 40 veces tiempo real para la variante HD y 59 veces para la Standard en un núcleo de CPU de portátil. No se realizó una prueba formal de escucha.

## Requisitos de hardware

- VRAM estimada: 0 (ejecuta íntegramente en CPU).
- GPU recomendadas: no requiere GPU; el autor entrenó con una única NVIDIA T4, pero la inferencia está optimizada para procesador.
- Compatibilidad con GPU de consumo: irrelevante, el modelo cabe y funciona en cualquier CPU sin aceleración gráfica.
- Opciones de despliegue: Python 3.10+ con la librería `tiny_voca_kk` sobre ONNX Runtime; ONNX Runtime Web en navegador; integración Android mediante Tiny Voca Fast; checkpoint en precisión completa para reentrenamiento con tiny-voca-ru.
- Latencia y throughput estimados: 24 kHz de salida; velocidad de generación de hasta 40x (HD) y 59x (Standard) tiempo real en un núcleo de CPU.

## Comparativa con modelos similares

| Modelo | Idioma | Tamaño | Contexto / salida | Licencia | Despliegue |
|---|---|---|---|---|---|
| Tiny Voca Kazakh (este) | Kazajo | 38 MB (HD) / 21 MB (Standard) | No aplica; audio 24 kHz | CC BY 4.0 (modelos), Apache 2.0 (código) | CPU con ONNX, Android, navegador |
| tiny-voca-ru (modelo base) | Ruso | No disponible | No aplica; audio | Apache 2.0 (según código) | CPU con ONNX |
| tiny-voca (original de Muhammed Nazeem) | No disponible | No disponible | No aplica | Apache 2.0 | CPU con ONNX |
| KazakhTTS2 (ISSAI) | Kazajo | No disponible | No aplica | No disponible | No disponible en la información consultada |

La comparativa se limita a estos modelos porque no hay datos en la documentación sobre alternativas de otros autores para TTS en kazajo. El elemento diferenciador de Tiny Voca Kazakh es su tamaño (decenas de megas) y su ejecución en CPU, frente a sistemas TTS neuronales llevados a GPU.

## Limitaciones y advertencias

- Las palabras de origen ruso o inglés se leen con reglas kazajas, por lo que algunas suenan incorrectas.
- Las abreviaturas, fechas y terminaciones de caso tras números no se expanden adecuadamente.
- Ү y ұ comparten un mismo sonido vocálico y se diferencian solo por las consonantes que las rodean.
- El entrenamiento usa exclusivamente habla leída; las voces no expresan emociones.
- No se realizó una prueba formal de escucha que valide la calidad subjetiva.
- El vocoder de la variante HD (Vocos) no fue entrenado en kazajo, lo que puede limitar la naturalidad en ese idioma.
- Es obligatorio usar `tiny_voca_kk/text.py` como módulo de texto: el lector de tiny-voca-ru interpreta el texto como ruso y genera sonidos erróneos.
- Riesgo de alucinación en el sentido de fonemas mal pronunciados o lecturas incorrectas en nombres propios y extranjerismos; no hay un mecanismo de verificación.
- Licencia CC BY 4.0 con obligación de atribución a Smit-TV, ISSAI (KazakhTTS2), yilbegan (tiny-voca-ru), Muhammed Nazeem (tiny-voca) y Vocos (MIT).
- Restricción ética solicitada por ISSAI y el autor: uso solo para fines beneficiosos, sin contenido obsceno, ofensivo o discriminatorio, y sin crear audio que suplante indebidamente lo dicho por los hablantes.
- El proyecto es independiente y no está avalado por ISSAI.
- La demo en navegador adopta ONNX Runtime Web desde internet, de modo que la primera visita requiere conexión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Smit-TV/tiny-voca-kazakh
- Demo en navegador: https://huggingface.co/spaces/Smit-TV/tiny-voca-kazakh
- Repositorio en GitHub: https://github.com/Smit-TV/TinyVocaKazakh
- Aplicación Android Tiny Voca Fast: https://github.com/Smit-TV/TinyVocaAndroid
- Modelo base tiny-voca-ru: https://huggingface.co/egnch/tiny-voca-ru
- tiny-voca-ru en GitHub: https://github.com/yilbegan/tiny-voca-ru
- Vocoder Vocos: https://huggingface.co/charactr/vocos-mel-24khz
- Corpus KazakhTTS2: https://github.com/IS2AI/Kazakh_TTS
- Artículo KazakhTTS2 (LREC 2022): https://aclanthology.org/2022.lrec-1.578/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
