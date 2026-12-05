# Suarify/kucing-tts-gary-0.1

## Resumen

Kucing TTS — Gary es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify. Se trata de una voz andrógina construida sobre el decodificador entrenado con la voz Otis del proyecto Kitten TTS, combinando el lado textual con un F0 (frecuencia fundamental) más elevado y natural. El modelo se distribuye en formato ONNX cuantizado y está pensado para inferencia ligera mediante la librería `kucing`.

El modelo es un proyecto independiente de Suarify y no está afiliado ni respaldado por los autores de Kitten TTS. Del proyecto original solo se reutilizó audio de referencia sintetizado a partir del vector de voz pico-en Otis (licencia Apache 2.0); no se incluyen pesos, código ni vectores de voz de Kitten. La licencia del modelo es Apache 2.0 y el repositorio es de tamaño mínimo (0.0 GB), lo que sugiere un artefacto ONNX compacto.

La relevancia de este modelo es acotada: cubre un nicho muy específico (TTS en malayo con una voz concreta) y su calidad medida por reconocimiento automático es limitada, con un CER medio del 24,97 % frente al 12,01 % del modelo profesor. Está orientado a experimentación y a aplicaciones donde el malayo sea el idioma principal y se acepte una calidad de voz media.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS basada en StyleTTS 2 (tag `style_text_to_speech_2`), decodificador entrenado con la voz Otis de Kitten TTS |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ONNX cuantizado (`onnx/model_quantized.onnx`) |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (modelo cuantizado) |

## Arquitectura y entrenamiento

El modelo se basa en la familia StyleTTS 2, según la etiqueta del repositorio, y emplea el decodificador entrenado con la voz Otis del proyecto Kitten TTS. La voz Gary se obtiene combinando ese decodificador con el F0 más alto y natural del lado textual, lo que produce un timbre andrógino. El autor indica explícitamente que no se han incluido pesos, código ni vectores de voz de Kitten TTS: solo se usó audio de referencia sintetizado a partir del vector de voz pico-en Otis, con licencia Apache 2.0.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo etapas de ajuste fino con RLHF o DPO. La model card no detalla innovaciones técnicas adicionales más allá del uso del decodificador de Otis y el ajuste de F0.

## Capacidades

- Síntesis de voz (text-to-speech) en malayo a partir de texto.
- Voz andrógina con F0 elevado, derivada del lado textual del modelo base.
- Inferencia mediante la librería `kucing` cargando el ONNX cuantizado.
- Demo en navegador disponible en un Space de Hugging Face.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- Capacidad multilingüe limitada al malayo (ms).

## Casos de uso

- Lectura de textos en malayo para aplicaciones de accesibilidad: el modelo puede convertir artículos o documentos en audio para usuarios con discapacidad visual, siempre que se acepte una calidad de pronunciación media (CER ~25 %).
- Pruebas de concepto de asistentes de voz en malayo: útil para prototipar interfaces conversacionales donde la voz andrógina encaje con el producto, usando la demo web como referencia rápida.
- Generación de avisos y locuciones cortas: frases como saludos o mensajes de bienvenida en malayo pueden sintetizarse con el ONNX cuantizado en entornos con recursos limitados.
- Investigación en TTS de bajos recursos: sirve como punto de partida para experimentar con ajuste de F0 y decodificadores sobre StyleTTS 2 en malayo.
- Evaluación comparativa de voces: permite comparar la voz Gary con otras voces del ecosistema Kucing TTS en tareas de escucha subjetiva.
- Integración en pipelines de generación de audio bajo licencia Apache 2.0: al ser permisiva, puede incorporarse en productos comerciales que requieran TTS en malayo, verificando antes la calidad con escucha humana.

## Benchmarks y rendimiento

| Métrica | Gary (Kucing TTS) | Profesor (teacher target) |
|---|---|---|
| CER medio (Whisper large-v3, 40 frases reservadas) | 24,97 % | 12,01 % |
| CER mediano | 19,55 % | 4,13 % |

El autor señala que el tono andrógino elevado resulta más difícil de reconocer para Whisper y recomienda la escucha humana como principal criterio de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un ONNX cuantizado y un repo de 0.0 GB, se espera un consumo muy bajo, pero no hay cifras publicadas.
- GPU recomendadas: no disponible; por el tamaño del artefacto, probablemente sea viable en CPU y en GPU de consumo, aunque no se confirma.
- ¿Cabe en GPU de consumo? Muy probablemente sí, dado el formato ONNX cuantizado, pero no hay datos oficiales.
- Opciones de despliegue: librería `kucing` (carga del ONNX), ONNX Runtime; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Contexto | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Kucing TTS — Gary | TTS StyleTTS 2, ONNX | Malayo | Apache 2.0 | no disponible | CER 24,97 % (Whisper large-v3) | Hugging Face |
| Kitten TTS (pico-en Otis) | TTS | Inglés | Apache 2.0 | no disponible | no disponible | Hugging Face |
| Otros modelos TTS multilingües (p. ej. XTTS, Bark) | TTS | Multilingüe | Varía (no verificada aquí) | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Calidad de pronunciación limitada: CER medio del 24,97 % y mediano del 19,55 % con Whisper large-v3, muy por encima del modelo profesor (12,01 % / 4,13 %).
- El tono andrógino elevado dificulta la evaluación automática; se recomienda validación por escucha humana.
- Solo soporta malayo (ms); no hay evidencia de otras lenguas.
- Proyecto independiente sin afiliación con Kitten TTS; no debe presentarse como producto oficial de Kitten TTS.
- No se documentan sesgos específicos, pero al derivar de una voz sintética concreta puede arrastrar características del vector de voz original.
- Riesgo de alucinación o pronunciación incorrecta en textos fuera del dominio de entrenamiento; no hay datos sobre el dataset.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia del audio de referencia y las condiciones del proyecto Kitten TTS.
- No hay información sobre latencia, throughput ni requisitos de hardware, lo que dificulta planificar producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-gary-0.1
- Demo en navegador: https://huggingface.co/spaces/Suarify/kucing-tts-web
