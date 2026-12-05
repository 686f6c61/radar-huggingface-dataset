# Phoonnx/vits-ig-openbible-graphemes

## Resumen

vits-ig-openbible-graphemes es un modelo de síntesis de voz (text-to-speech) para el idioma igbo (ig), desarrollado originalmente por multilingual-tts y convertido a formato ONNX por Phoonnx (TigreGotico Lda) para su uso con la librería phoonnx. Se trata de una conversión del modelo VITS-OpenBible-Igbo, que emplea la arquitectura VITS de Coqui y fue entrenado sobre el dataset open-bible-resources. El modelo resuelve la generación de audio hablado en igbo a partir de texto en caracteres (grafemas), sin necesidad de fonemizador intermedio.

La relevancia de esta ficha radica en que se trata de un modelo de voz de bajo recursos para una lengua africana de bajos recursos digitales, empaquetado en ONNX (114,3 MB en fp32 y 39,9 MB en int8) y con un factor de tiempo real (RTF) de 0,137 en fp32 sobre CPU de escritorio, lo que lo hace desplegable en hardware modesto. El modelo es monoaltavoz, opera a 22050 Hz y está pensado para integrarse en el ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx.

La conversión no altera los pesos originales; las copias int8 los cuantizan dinámicamente. La licencia es CC BY-SA 4.0, lo que condiciona el uso comercial y obliga a atribuir a multilingual-tts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Coqui) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | fp32 e int8 (cuantizacion dinamica con onnxruntime.quantization.quantize_dynamic, pesos QInt8) |
| Idiomas soportados | igbo (ig) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (grafos `<graph>.onnx` en fp32 y `<graph>_int8.onnx` en int8) |

Otros datos tecnicos: frecuencia de muestreo 22050 Hz; monoaltavoz; entrada de texto por grafemas (sin fonemizador); puntuación de entrenamiento `! " ' ( ) , - . : ; ?`; tamaño del repositorio 0,2 GB; tamaño del grafo 114,3 MB (fp32) y 39,9 MB (int8); pico de RSS 414,8 MB (fp32) y 398,7 MB (int8); RTF mediana de 3 ejecuciones con 4 hilos: 0,137 (fp32) y 0,477 (int8), medido en AMD Ryzen 5 7600.

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS de Coqui, un modelo generativo de extremo a extremo que combina un codificador de texto, un predictor de duración, un normalizing flow y un decodificador basado en HiFi-GAN para producir waveform directamente a 22050 Hz. La entrada es puramente a nivel de grafema: el modelo lee los caracteres del texto y no requiere fonemizador, lo que simplifica el pipeline pero limita la generalización a la ortografía vista en entrenamiento. Es un modelo monoaltavoz.

Los datos de entrenamiento provienen del dataset davidguzmanr/open-bible-resources, orientado a recursos bíblicos multilingües. El modelo base declarado es multilingual-tts/VITS-OpenBible-Igbo, del que esta ficha es una conversión cuantizada (base_model_relation: quantized). No se dispone de información sobre número de tokens de audio, composición exacta del dataset, ni sobre si se aplicaron técnicas de RLHF/DPO (no aplicables habitualmente en TTS). La conversión a ONNX no modifica los pesos; las copias int8 se generaron con onnxruntime 1.32.0 y mantienen los nodos bajo `/duration_predictor/` en fp32.

## Capacidades

- Síntesis de voz en igbo a partir de texto en grafemas, con salida WAV a 22050 Hz.
- Manejo de puntuación: phoonnx 1.96.1a1 y posteriores conservan `, . ! ? : ;` en la síntesis; descarta `"`, `(` y `)`, interpreta un guion dentro de palabra como espacio, elimina apóstrofos al inicio de palabra y descarta puntos suspensivos finales.
- Ejecución en CPU sin GPU, con RTF inferior a 1 en fp32 (0,137) e int8 (0,477) sobre Ryzen 5 7600.
- Integración con el ecosistema OVOS mediante `ovos-tts-plugin-phoonnx`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- Capacidad multilingüe: únicamente igbo; no hay soporte de otros idiomas.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Lectura de textos bíblicos en igbo: el modelo se entrenó sobre open-bible-resources y puede narrar pasajes y versículos con la puntuación adecuada, integrándose en aplicaciones de lectura devocional o estudio bíblico para comunidades igbohablantes.
- Accesibilidad para personas con discapacidad visual: conversión de contenido textual en igbo (noticias, artículos, documentación) a audio en un dispositivo de bajo coste, dado que el modelo corre en CPU con menos de 500 MB de RSS.
- Asistentes de voz locales en OVOS: despliegue como plugin TTS en un asistente doméstico autoalojado para responder en igbo, seleccionando la voz `hf_community/multilingual-tts/VITS-OpenBible-Igbo` en `mycroft.conf`.
- Preservación lingüística y educación: generación de material audio para aprendizaje del igbo, con pronunciación consistente a partir de texto escrito, útil en escuelas y plataformas de idiomas de bajos recursos.
- Sistemas de anuncios y megafonía en entornos con conectividad limitada: síntesis en tiempo real (RTF 0,137 en fp32) sobre hardware de escritorio o embebido con CPU, sin dependencia de servicios en la nube.
- Prototipado e investigación en TTS de bajos recursos: base cuantizada int8 (39,9 MB) para experimentos de despliegue en edge, evaluación de cuantización dinámica y comparación fp32 frente a int8 en calidad y latencia.
- Integración en pipelines de accesibilidad web: conversión de contenido dinámico en igbo a audio bajo demanda mediante la API de phoonnx, con control de la puntuación conservada.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), que no aplican a un modelo TTS. Sí incluye una verificación de calidad (QA) con comprobación de longitud y silencio, sin ASR, sobre 3 frases de FLORES-200 devtest:

| Metrica | fp32 | int8 |
|---|---|---|
| Resultado QA | pass | pass |
| Caracteres por segundo | 5,6 a 12,8 | no disponible |
| Longitud int8 / fp32 | no aplica | 0,88 a 1,22 |
| Tamano del grafo | 114,3 MB | 39,9 MB |
| Pico de RSS | 414,8 MB | 398,7 MB |
| RTF (mediana de 3, 4 hilos) | 0,137 | 0,477 |

Medido en AMD Ryzen 5 7600 de 6 núcleos. El RTF es el tiempo de síntesis dividido por la duración del audio. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU. Pico de RSS de aproximadamente 415 MB en fp32 y 399 MB en int8.
- GPU recomendadas: no necesarias; el modelo está optimizado para CPU mediante ONNX Runtime.
- Cabe en cualquier equipo de consumo: se midió en un AMD Ryzen 5 7600; el tamaño del grafo (114,3 MB fp32, 39,9 MB int8) permite ejecución en sistemas embebidos y Raspberry Pi de gama alta, aunque no se han publicado mediciones en esas plataformas.
- Opciones de despliegue: phoonnx (`pip install --pre phoonnx`) con ONNX Runtime; plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: RTF 0,137 en fp32 y 0,477 en int8 con 4 hilos, es decir, síntesis más rápida que tiempo real en ambos casos; la cuantización int8 reduce el tamaño a un tercio pero multiplica por aproximadamente 3,5 el RTF.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Phoonnx/vits-ig-openbible-graphemes | VITS (Coqui) | igbo | no disponible | no aplica | CC BY-SA 4.0 | ONNX fp32/int8 | Hugging Face, 108 descargas |
| multilingual-tts/VITS-OpenBible-Igbo | VITS (Coqui) | igbo | no disponible | no aplica | CC BY-SA 4.0 | no disponible (upstream) | Hugging Face |
| Otros modelos VITS-OpenBible de multilingual-tts | VITS (Coqui) | otras lenguas de la Biblia abierta | no disponible | no aplica | CC BY-SA 4.0 | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada. La comparativa se limita a arquitectura, idioma, licencia y formato, ya que no hay cifras de calidad objetiva publicadas.

## Limitaciones y advertencias

- Modelo monoaltavoz y monoidioma (igbo); no admite cambio de voz ni otros idiomas.
- Sin fonemizador: la pronunciación depende de la correspondencia grafema-fonema aprendida; palabras fuera de la distribución de entrenamiento (nombres propios, préstamos, siglas) pueden pronunciarse de forma incorrecta.
- La puntuación se filtra: phoonnx descarta `"`, `(` y `)`, convierte guiones internos en espacio y elimina apóstrofos iniciales y puntos suspensivos finales, lo que puede alterar la prosodia esperada.
- Riesgo de alucinación acústica: como todo modelo generativo de audio, puede producir artefactos, silencios o audio no finito en entradas anómalas; la QA solo verificó 3 frases de FLORES-200, una muestra muy reducida.
- Sesgos: al entrenarse sobre recursos bíblicos, el dominio y el estilo prosódico están sesgados hacia ese registro; el rendimiento en lenguaje coloquial, técnico o conversacional no está evaluado.
- Licencia CC BY-SA 4.0: permite uso comercial pero obliga a atribuir a multilingual-tts y a compartir las obras derivadas bajo la misma licencia; conviene revisar las implicaciones para productos propietarios.
- La cuantización int8 mantiene los nodos del predictor de duración en fp32; la calidad int8 se validó solo por longitud y ausencia de silencio, no por evaluación perceptual ni ASR.
- No hay checkpoint de entrenamiento en el repositorio ni datos sobre el número de horas de audio o composición del dataset, lo que dificulta evaluar la cobertura lingüística.
- No se han publicado mediciones en GPU ni en hardware embebido; los datos de latencia corresponden únicamente a un Ryzen 5 7600.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-ig-openbible-graphemes
- Modelo upstream: https://huggingface.co/multilingual-tts/VITS-OpenBible-Igbo
- Dataset de entrenamiento: https://huggingface.co/datasets/davidguzmanr/open-bible-resources
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- TigreGotico: https://tigregotico.pt
