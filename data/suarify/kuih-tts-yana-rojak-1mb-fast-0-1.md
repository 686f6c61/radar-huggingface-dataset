# Suarify/kuih-tts-yana-rojak-1mb-fast-0.1

## Resumen

Yana · Rojak · Kuih TTS 1MB Fast 0.1 es un modelo de síntesis de voz (text-to-speech) publicado por Suarify en formato ONNX, pensado para generar audio hablado en contextos multilingües del sudeste asiático: inglés de Singapur (Singlish), inglés malasio (Manglish), malayo, mandarín y texto mezclado entre estos idiomas. El grafo ONNX ocupa 987.449 bytes y produce audio mono a 24 kHz.

El modelo deriva de Suarify/kuih-tts-yana-rojak-1mb-v0.1. La variante Fast 0.1 conserva los pesos del hablante, sustituye el banco armónico explícito por una suma en forma cerrada, precalcula la normalización de solapamiento y simplifica la interpolación del limitador. El número de versión "Fast" es independiente de la versión de entrenamiento.

Su relevancia es acotada: es un modelo muy compacto (menos de 1 MB de pesos) orientado a entornos con recursos muy limitados y a pronunciación de variedades lingüísticas poco cubiertas por los TTS convencionales. No dispone de descargas ni likes en el momento de la consulta, la licencia no está indicada y el tamaño del repositorio figura como 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal en formato ONNX; arquitectura interna no detallada (se menciona banco armónico reemplazado por suma en forma cerrada) |
| Parametros totales | No disponible (pesos del grafo ONNX: 987.449 bytes) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No aplica (modelo text-to-speech, no autoregresivo de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, ms, zh (incluye Singlish y Manglish y texto mezclado) |
| Licencia | No disponible |
| Formato de pesos | ONNX (fichero kuih-tts-yana-rojak-1mb-fast-0.1.onnx) |

## Arquitectura y entrenamiento

El modelo se distribuye como un grafo ONNX de 987.449 bytes que sintetiza audio mono a 24 kHz. La model card indica que la variante Fast parte de la versión compacta v0.1 y aplica cuatro cambios: mantiene los pesos del hablante, reemplaza el banco armónico explícito por una suma en forma cerrada, precalcula la normalización de solapamiento y simplifica la interpolación del limitador. No se especifica el tipo de red (transformer, convolucional, difusión o híbrida), el número de parámetros ni los detalles del entrenamiento.

No hay información sobre tokens o horas de audio de entrenamiento, composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. Los parámetros de síntesis expuestos en el ejemplo de ejecución son pitch (en semitonos), range (escala del movimiento de tono) y speed (acorta la lectura al aumentar). El proceso de tokenización y pronunciación utiliza spaCy (se requiere el modelo en_core_web_sm) junto con recursos adicionales que no están incluidos en el fichero ONNX.

## Capacidades

- Síntesis de voz a partir de texto (text-to-speech) con salida mono a 24 kHz.
- Control de tono mediante pitch en semitonos, rango del movimiento de tono y velocidad de lectura.
- Soporte de Singlish, Manglish, malayo, mandarín y texto mixto entre estos idiomas.
- Ejecución local mediante script Python (synth.py) con dependencias del repositorio.
- Demo de navegador que gestiona el streaming por separado (según la model card).
- No se documentan capacidades de clonación de voz, emociones, visión ni tool calling.

## Casos de uso

- Aplicaciones de lectura en voz alta en Singapur y Malasia: el modelo cubre Singlish, Manglish y mandarín, y acepta texto mixto en una misma frase, lo que encaja con interfaces locales donde los usuarios alternan idiomas.
- Asistentes de voz embebidos con memoria muy limitada: el grafo ONNX de menos de 1 MB permite integrar síntesis en dispositivos o entornos donde no caben modelos TTS de decenas o cientos de megabytes.
- Generación de avisos y notificaciones cortas en dispositivos de consumo (altavoces, paneles, kioscos): el control de speed y pitch permite ajustar la locución sin reentrenar.
- Prototipado rápido de agentes conversacionales multilingües: sirve para validar flujos de voz antes de invertir en un TTS de mayor calidad.
- Herramientas de accesibilidad en contextos escolares o administrativos de habla malaya y china: la generación es determinista y de modelo pequeño, adecuada para hardware modesto.
- Pruebas de comportamiento de pronunciación local: el repositorio incluye validación con transcripciones y hashes, útil para comparar la fuente compacta con la variante Fast en un mismo pipeline.
- Integración en servicios web con inferencia en CPU: el formato ONNX y las dependencias mínimas (Python más spaCy) simplifican el despliegue sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo documenta una validación interna de 60 comprobaciones de síntesis: todas produjeron salida finita, no silenciosa y por debajo de la escala completa, con longitudes de demo coincidentes con la fuente compacta. El autor advierte explícitamente de que estas comprobaciones no establecen precisión de pronunciación, equivalencia perceptual ni velocidad específica por dispositivo.

## Requisitos de hardware

- VRAM estimada: no disponible; el grafo ONNX pesa 987.449 bytes, por lo que el modelo puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no disponible; no se han documentado requisitos de aceleración.
- GPU de consumo: previsiblemente cabe en cualquier GPU moderna, aunque el autor no proporciona mediciones.
- Opciones de despliegue: inferencia local con Python mediante synth.py y requirements.txt, más el modelo de spaCy en_core_web_sm; el formato ONNX permite usar runtimes ONNX (por ejemplo, onnxruntime) aunque no se especifica ninguno en la ficha. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor señala que no se han establecido velocidades específicas por dispositivo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yana · Rojak · Kuih TTS 1MB Fast 0.1 | TTS ONNX | 987.449 bytes (grafo) | en, ms, zh (Singlish, Manglish) | No disponible | Hugging Face (0 descargas) |
| Suarify/kuih-tts-yana-rojak-1mb-v0.1 | TTS ONNX | ~1 MB (fuente compacta) | en, ms, zh | No disponible | Hugging Face |
| Otros TTS multilingües | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento con modelos de la misma categoría. La comparación con la versión v0.1 es la única referencia directa, y la model card indica que Fast 0.1 mantiene los pesos y modifica detalles del grafo.

## Limitaciones y advertencias

- Licencia no indicada: no existe autorización explícita para uso comercial ni condiciones de redistribución.
- La validación publicada no mide precisión de pronunciación ni equivalencia perceptual respecto a la versión compacta; quien la adopte debería evaluar con su propio corpus.
- No se especifica la arquitectura interna ni el tamaño en parámetros, lo que dificulta estimar calidad o sesgos.
- El repositorio figura con tamaño 0.0 GB y 0 descargas; el ecosistema de soporte es mínimo.
- Requiere recursos adicionales (spaCy en_core_web_sm) y ficheros de pronunciación fuera del ONNX; el pie del modelo no es autosuficiente.
- El modelo está orientado a variedades del sudeste asiático; su cobertura fuera de en, ms y zh no está documentada.
- No se documentan controles de seguridad ni riesgos de uso indebido, como síntesis de voz engañosa.
- La demo de navegador gestiona el streaming de forma separada, por lo que el comportamiento en tiempo real depende de la infraestructura externa.
- No hay información sobre latencia o rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yana-rojak-1mb-fast-0.1
- Modelo base (v0.1): https://huggingface.co/Suarify/kuih-tts-yana-rojak-1mb-v0.1
- Revisión del modelo base: https://huggingface.co/Suarify/kuih-tts-yana-rojak-1mb-v0.1/tree/da7dee69b554ce8c8ce858bb26c1da5d50dcf7d4
- Grafo ONNX: kuih-tts-yana-rojak-1mb-fast-0.1.onnx (en la raíz del repositorio)
- Vista previa: samples/preview.wav (en el repositorio)
- Comparativa: samples/comparison.wav (en el repositorio)
- Validación: validation.json (en el repositorio)
