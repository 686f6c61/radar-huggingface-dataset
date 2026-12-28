# Suarify/kecil-tts-nicole-v0.1

## Resumen

Kecil-TTS Nicole v0.1 es un modelo de síntesis de voz (text-to-speech) en bahasa melayu (Malasia) con voz femenina, desarrollado por Suarify. Se trata de un modelo estudiante muy pequeño, de 7,9 millones de parámetros y un único fichero ONNX cuantizado de 8,47 MB, destilado a partir de habla sintética generada con Chatterbox Multilingual y entrenado sobre 948 clips producidos mediante conversión de voz desde el modelo Yati v0.4.1 del mismo autor. Su relevancia radica en que cabe en el navegador: se ejecuta con transformers.js sobre WebGPU o WASM, o en un único hilo de CPU en Python, sin enviar datos a ningún servidor.

El modelo deriva de la arquitectura Paradee-8M de Sahil Mahendrakar y está orientado a despliegues ligeros y offline para aplicaciones en malayo, incluyendo palabras inglesas de uso común en el habla malasia. Es una versión temprana (v0.1), publicada en noviembre de 2026, con calidad aún por mejorar según el propio autor. La licencia CC BY 4.0 permite uso comercial con atribución, y el conjunto de datos léxicos asociado se distribuye bajo CC BY-SA 4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo estudiante derivado de Paradee-8M, orientado a TTS con codificador de texto y decodificador) |
| Parámetros totales | 7,9 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (pesos cuantizados en `onnx/model_quantized.onnx`, 8,47 MB) |
| Idiomas soportados | ms (bahasa melayu, Malasia), con palabras inglesas de uso común |
| Licencia | CC BY 4.0 (el léxico `lexicon_e.json` es CC BY-SA 4.0) |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`); ejecución vía transformers.js y onnxruntime |
| Frecuencia de salida | 24 kHz mono |
| Entradas | `input_ids` (int64 `[1,T]`) y `speed` (float32 `[1]`) |

## Arquitectura y entrenamiento

El modelo sigue el linaje de Paradee-8M (Sahil Mahendrakar) y comparte arquitectura con la familia Kecil-TTS de Suarify. El autor no detalla la arquitectura interna en la model card más allá de señalar que el lado de texto y el decodificador se entrenaron durante 12.000 pasos sobre 948 clips. Los clips se generaron mediante conversión de voz desde el modelo Yati v0.4.1 hacia la referencia `af_nicole` (lo que el autor denomina "Path B"), y a su vez los datos de origen provienen de habla sintética producida por Chatterbox Multilingual (Resemble AI, MIT) leyendo frases en malayo de Tatoeba, Wikipedia en malayo y plantillas propias. No se usaron grabaciones de personas reales.

El fichero exportado aplica correcciones concretas de calidad: colocación de ruido "FIX H", suavizado de ganancia y un realce de agudos de +6 dB (air shelf). El entrenamiento no menciona RLHF ni DPO; el proceso es de destilación de un modelo docente hacia un estudiante pequeño. El autor describe como pendientes un plan de mejora con predicción de log-F0 y de sonoridad (voiced/unvoiced), entrenamiento del decodificador guiado por el docente y una etapa adversarial, además de la puntuación CER con ASR large-v3, aún no publicada para esta versión.

## Capacidades

- Síntesis de voz femenina en bahasa melayu a 24 kHz mono, con una única voz (`af_nicole`).
- Ejecución en navegador mediante transformers.js (WebGPU o WASM) y en Python con onnxruntime.
- Inferencia completamente offline: un solo fichero ONNX de 8,47 MB, sin servidor ni API.
- Control de velocidad de habla mediante la entrada `speed`.
- Manejo de palabras inglesas de uso común en el habla malasia (léxico derivado de Wiktionary).
- Inferencia en CPU muy rápida: aproximadamente 19× tiempo real con un hilo de onnxruntime.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multimodo.

## Casos de uso

- Asistentes de voz en navegador: un chatbot web puede leer respuestas en malayo directamente en la pestaña del usuario sin enviar texto a un servidor, gracias al despliegue WebGPU/WASM con un único fichero de 8,47 MB.
- Aplicaciones móviles o PWA offline: lectores de noticias o notas en bahasa melayu que funcionan sin conexión y sin coste de API (RM 0 por inferencia).
- Accesibilidad web: lectura en voz alta de contenido y avisos para usuarios con discapacidad visual en sitios orientados al mercado malasio, ejecutándose en el propio dispositivo y preservando la privacidad.
- Integración en herramientas de escritorio o CLI en Python: generación de avisos, tutoriales o prompts de audio mediante el paquete `kecil_tts` y onnxruntime en un único hilo de CPU.
- Prototipado de interfaces conversacionales: desarrollo de demos y pruebas de concepto de voz en malayo con coste de infraestructura cero antes de escalar a modelos mayores.
- Educación y e-learning: narración de contenidos breves o ejercicios en malayo en dispositivos de recursos limitados, con la salvedad de declarar que se trata de voz sintética.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos en la información disponible. El autor indica explícitamente que aún no existe una cifra de CER para esta versión y que la evaluación con ASR large-v3 está pendiente. Los únicos datos de rendimiento publicados son de velocidad y tamaño:

| Métrica | Nicole v0.1 | Yati v0.4.1 |
|---|---|---|
| Tamaño del fichero | 8,47 MB | 8,46 MB |
| Parámetros | 7,9 M | 7,9 M |
| Velocidad en CPU (1 hilo onnxruntime) | ~19× tiempo real | ~21× tiempo real |
| Navegador (WebGPU / WASM) | soportado | soportado |
| Coste de inferencia | RM 0 | RM 0 |
| Offline | sí (un fichero) | sí |

## Requisitos de hardware

- VRAM estimada: al ser un modelo de 7,9 M de parámetros cuantizado a int8 en 8,47 MB, no requiere VRAM dedicada; puede ejecutarse en CPU o GPU integrada.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la ejecución en navegador; en servidor, no es necesario acelerador dedicado.
- GPU de consumo: cabe sobradamente en cualquier GPU de consumo y también en un único hilo de CPU (~19× tiempo real).
- Opciones de despliegue: transformers.js (WebGPU o WASM), onnxruntime en Python con el paquete `kecil_tts`, y `huggingface_hub` para descarga. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo TTS ONNX de este tamaño).
- Latencia y throughput: ~19× tiempo real con un hilo de onnxruntime en CPU; no se publican latencias en GPU ni en navegador.
- Salida: audio mono a 24 kHz, escrito típicamente con `soundfile`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / salida | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Kecil-TTS Nicole v0.1 | 7,9 M | no disponible; salida 24 kHz mono | ms (con palabras en inglés) | CC BY 4.0 (léxico CC BY-SA 4.0) | transformers.js (WebGPU/WASM), onnxruntime |
| Kecil-TTS Yati v0.4.1 | 7,9 M | no disponible; salida 24 kHz mono | ms | no disponible en la información dada | idem |
| Kokoro-82M (hexgrad) | 82 M | no disponible | multilingüe (no detallado aquí) | no disponible en la información dada | varias (citado como crédito) |
| Chatterbox Multilingual (Resemble AI) | no disponible | no disponible | multilingüe, incluido malayo | MIT | servidor/GPU |

La única comparativa con datos concretos es con Yati v0.4.1 del mismo autor: mismo tamaño (7,9 M) y fichero de 8,47 frente a 8,46 MB, con velocidades de ~19× y ~21× tiempo real respectivamente. Kokoro-82M y Chatterbox Multilingual aparecen en los créditos del proyecto, pero no se dispone de sus especificaciones completas en la información proporcionada, por lo que la comparación cuantitativa con ellos queda como no disponible.

## Limitaciones y advertencias

- Versión temprana: el propio autor señala que la voz es inteligible y con el volumen adecuado, pero todavía no tan cercana al audio docente como se desea, con una textura "acuosa" o con efecto de fase en algunas palabras.
- Sin métrica objetiva de calidad (CER) publicada para esta versión; no debe extrapolarse la tabla de CER de Yati v0.4.1.
- Riesgo de alucinación y errores de pronunciación en palabras fuera del léxico cubierto (el léxico inglés proviene de Wiktionary y el modelo está pensado para malayo).
- Sesgos: al ser habla totalmente sintética generada a partir de un modelo docente y de una referencia `af_nicole`, hereda las características y sesgos de esas fuentes; no procede de grabaciones de personas reales.
- Licencia CC BY 4.0 para código y pesos: el uso comercial está permitido con atribución, pero `kecil_tts/lexicon_e.json` y `js/g2p/lexicon_e.json` son CC BY-SA 4.0, con obligaciones adicionales de compartir igual.
- El módulo de marca de agua de Resemble AI (Perth) se deshabilitó en el entorno de generación, por lo que el audio de entrenamiento podría no llevar la marca de agua; la salida es voz sintética y el autor pide declararlo a los oyentes.
- Sin garantía de ningún tipo: el modelo y sus salidas se proporcionan "AS IS" y Suarify no ofrece responsabilidad sobre su uso.
- Soporte idiomático limitado a malayo y palabras inglesas de uso común; sin cobertura documentada de otros idiomas.

## Enlaces

- [Hugging Face: Suarify/kecil-tts-nicole-v0.1](https://huggingface.co/Suarify/kecil-tts-nicole-v0.1)
- [Modelo base: sahilmahendrakar/Paradee-8M-v1.3](https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3)
- [Modelo relacionado: Suarify/kecil-tts-yati-v0.4.1](https://huggingface.co/Suarify/kecil-tts-yati-v0.4.1)
- Paquete Python: `https://huggingface.co/Suarify/kecil-tts-nicole-v0.1/resolve/main/dist/kecil_tts-0.1.0-py3-none-any.whl`
- Créditos y avisos (fichero `NOTICE` del repositorio): Paradee-8M (Sahil Mahendrakar), Kokoro-82M (hexgrad), Chatterbox Multilingual (Resemble AI), misaki, WikiPron, g2p-id, Tatoeba y Wikipedia en malayo.
