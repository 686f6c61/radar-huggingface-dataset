# ttsfree/mirror-ryanjelly-gua-hang-taigi-tts

## Resumen

`ttsfree/mirror-ryanjelly-gua-hang-taigi-tts` es un espejo no modificado de los ficheros de ejecución del modelo de síntesis de voz **Guā-hâng TTS 外行**, un sistema text-to-speech para taiwanés hokkien (taigi, 台語) desarrollado por Ryan Jelinek. El espejo lo mantiene el proyecto TTSFree4U para garantizar que las voces sigan funcionando si el repositorio original se mueve o desaparece. No añade licencia nueva: todos los derechos permanecen en los autores originales.

El modelo convierte texto en caracteres han de taigi en audio mediante un front-end basado en reglas que transcribe números, fechas, horas y cantidades a tâi-lô, seguido de un modelo acústico Matcha-TTS de 18,3 M de parámetros y un vocoder Vocos de 13,5 M, ambos entrenados desde cero sobre una única locutora de estudio (Ông Siù-iông 王秀容, Suí-siann). Está pensado para ejecutarse en CPU convencional a aproximadamente 14 veces la velocidad real.

Su relevancia radica en la escasez de recursos abiertos de síntesis de voz en taigi: se publica como una primera versión individual, con código y datos de evaluación abiertos, y con la conversión a ONNX a cargo de wcamon. El repositorio espejo ocupa 0,0 GB e incluye únicamente dos ficheros verificados por SHA-256 frente al origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (modelo acústico) + vocoder Vocos; front-end basado en reglas para lectura de han a tâi-lô |
| Parametros totales | 18,3 M (modelo acústico) + 13,5 M (vocoder) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Taiwán hokkien / taigi (etiqueta de idioma `nan` en el modelo original) |
| Licencia | cc-by-sa-4.0 (pesos); el código original es MIT; el diccionario `kautian.ods` es CC BY-ND 3.0 TW |
| Formato de pesos | ONNX (conversión de wcamon); el modelo original es PyTorch |

## Arquitectura y entrenamiento

El sistema combina un front-end determinista y un pipeline neuronal de dos etapas. El front-end basado en reglas convierte los caracteres han, números, fechas, horas y cantidades monetarias a transcripción tâi-lô, que es la entrada fonética del modelo acústico. El modelo acústico sigue la arquitectura Matcha-TTS (18,3 M de parámetros) y el vocoder es Vocos (13,5 M), entrenados ambos desde cero sobre una única locutora de estudio.

El proyecto nació como un derivado de un intento de crear una voz en mandarín de Taiwán, que necesitaba cubrir los préstamos de taigi presentes en el habla cotidiana. Según la model card, la mayor parte del código fue escrita con Claude (Anthropic) y supervisada por hablantes nativos de taigi. El repositorio espejo fija la revisión `c436620d4d06566b3d2cbef76ea152906dc3f34c` del origen e incluye `data/moe_kautian/kautian.ods` (4.473.823 bytes) y `models/acoustic.json` (459 bytes). Parte de los datos de segmentación se ajustaron con transcripciones de Suí-siann licenciadas únicamente para síntesis de voz.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en caracteres han de taigi.
- Normalización de números, fechas, horas y cantidades monetarias a tâi-lô mediante reglas.
- Dos modos de lectura del front-end: "learned" (por defecto) y "rules".
- Ejecución en CPU a aproximadamente 14 veces la velocidad real.
- Conversión a ONNX para despliegue ligero.
- No dispone de tool calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Accesibilidad y lectura en voz alta: convertir documentos, avisos o mensajes escritos en han de taigi a audio para personas con discapacidad visual o para quien prefiera escuchar en lugar de leer.
- Aprendizaje de taigi: generar pronunciaciones de referencia de frases, números y fechas para estudiantes que necesitan oír la lectura correcta en tâi-lô.
- Señalización sonora de comercios y transporte público: anunciar avisos breves (horarios, precios, cambios de andén) en taigi mediante un modelo que cabe en cualquier CPU.
- Doblaje de contenido breve: añadir voces en taigi a vídeos cortos o material educativo, siempre que no se use para suplantar a la locutora original.
- Aplicaciones web y móviles sin GPU: integrar la inferencia ONNX en el navegador o en un dispositivo de bajo consumo gracias a su tamaño reducido y su velocidad en CPU.
- Pruebas y desarrollo de pipelines TTS para lenguas minoritarias: usar el modelo como línea base reproducible y sustituir después el vocoder o el front-end.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona únicamente métricas propias sobre pruebas pequeñas y la velocidad de ejecución (unas 14 veces el tiempo real en CPU); no se incluyen cifras de MOS u otras evaluaciones en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: el modelo completo suma unos 31,8 M de parámetros, por lo que la inferencia cabe holgadamente en una GPU consumer de gama baja (p. ej. GTX 1650 o superior).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Con GPU, cualquier tarjeta con 2 GB de VRAM o más sería suficiente.
- Caber en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: ONNX Runtime (formato del espejo), PyTorch (modelo original), integración en el SDK `taigi-tts-web` (MIT); soporte de vLLM, llama.cpp, Ollama o TGI no está contemplado porque no es un modelo de lenguaje.
- Latencia y throughput: aproximadamente 14 veces la velocidad real en CPU según la model card; no se han publicado cifras de latencia ni de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Guā-hâng TTS (este espejo) | 18,3 M + 13,5 M | No aplica | ~14× tiempo real en CPU (sin MOS publicado) | CC BY-SA 4.0 (pesos), MIT (código) | Hugging Face, ONNX, ejecución en CPU |
| Otros sistemas TTS abiertos de taigi | no disponible | no disponible | no disponible | no disponible | no disponible |
| TTSFree4U (frontend que consume este espejo) | no aplica (cliente) | no aplica | no disponible | MIT en el SDK | https://ttsfree4u.vercel.app |

No se han identificado en la búsqueda web otros modelos abiertos comparables de síntesis de voz en taigi con parametría publicada. Las páginas de TTSFree.com, TTSFree.net, TTSFree.in y TTSFree.ai son servicios comerciales de text-to-speech en otras lenguas y no ofrecen fichas técnicas comparables.

## Limitaciones y advertencias

- Es un espejo, no un desarrollo propio: el mantenimiento, las actualizaciones y los derechos pertenecen a Ryan Jelinek y colaboradores.
- La locutora única (Suí-siann) limita la variabilidad de voz y las características acústicas del audio generado.
- Parte de los datos de segmentación se ajustaron con transcripciones licenciadas solo para síntesis de voz: **no se debe usar la voz para impersonar a la locutora**.
- El front-end de lectura usa reglas: casos morfológicos complejos de taigi (variación de tonos, ligaduras, préstamos modernos) pueden leerse incorrectamente.
- La model card reconoce errores y pide leer las limitaciones antes de usar el modelo en producción.
- El diccionario `kautian.ods` procede del Ministerio de Educación de Taiwán y tiene licencia CC BY-ND 3.0 TW (sin obra derivada); el espejo lo redistribuye sin modificar.
- La licencia CC BY-SA 4.0 exige atribución y compartir bajo la misma licencia: cualquier modelo derivado debe mantenerse en CC BY-SA 4.0.
- No hay evaluación formal de calidad (MOS, WER fonético) en la información disponible.
- El repositorio del espejo pesa 0,0 GB, pero el modelo original incluye pesos en ONNX y PyTorch que no aparecen en la lista de ficheros del espejo.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/ttsfree/mirror-ryanjelly-gua-hang-taigi-tts
- Repositorio original: https://huggingface.co/Ryanjelly/gua-hang-taigi-tts
- README en chino de Taiwán (del origen): https://huggingface.co/Ryanjelly/gua-hang-taigi-tts/blob/main/README.zh-TW.md
- Frontend TTSFree4U: https://ttsfree4u.vercel.app
