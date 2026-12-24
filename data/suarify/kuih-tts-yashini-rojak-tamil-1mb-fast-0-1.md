# Suarify/kuih-tts-yashini-rojak-tamil-1mb-fast-0.1

## Resumen

Kuih TTS Yashini Rojak Tamil 1MB Fast 0.1 es un modelo de síntesis de voz (text-to-speech) publicado por Suarify en formato ONNX. Se trata de una variante optimizada de la voz Yashini, derivada del modelo base `Suarify/kuih-tts-yashini-rojak-tamil-1mb-v0.1`, en la que se sustituye el banco armónico explícito por una suma de forma cerrada y se simplifican la normalización de solapamiento y la interpolación del limitador. El resultado es un grafo ONNX de 987.449 bytes que genera audio mono a 24 kHz.

El modelo está orientado a texto mixto de Singapur y Malasia: singlish, manglish, malayo y mandarín, con soporte de tamil experimental basado en romanización con reglas de pronunciación del malayo. Su relevancia radica en el tamaño reducido del grafo (inferior a 1 MB) y en la posibilidad de ejecutarlo localmente con dependencias mínimas, lo que lo hace apto para entornos con restricciones de recursos o despliegues en el navegador.

No se dispone de información sobre arquitectura interna, número de parámetros, datos de entrenamiento ni licencia en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ms, zh, ta (tamil experimental) |
| Licencia | no disponible |
| Formato de pesos | ONNX (grafo de 987.449 bytes) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del modelo (transformer, red neuronal convolucional, vocoder híbrido, etc.) ni los datos de entrenamiento empleados. La model card indica únicamente que la versión Fast 0.1 conserva los pesos del hablante del modelo base, reemplaza el banco armónico explícito por una suma de forma cerrada, precalcula la normalización de solapamiento y simplifica la interpolación del limitador. Se especifica que el número de versión de la variante Fast es independiente del número de versión del entrenamiento.

El acceso a la información de validación se realiza mediante el archivo `validation.json`, que contiene transcripciones y hashes exactos de la fuente y de la salida. La model card señala que las 60 comprobaciones de síntesis produjeron salida finita y no silenciosa por debajo del nivel máximo, y que las longitudes de las demos coincidieron con la fuente compacta, sin que ello establezca precisión de pronunciación, equivalencia perceptiva ni velocidad por dispositivo.

## Capacidades

- Generación de voz en formato de audio a 24 kHz en mono.
- Síntesis de texto mixto en singlish, manglish, malayo y mandarín.
- Soporte experimental de tamil mediante romanización con reglas de pronunciación del malayo.
- Control de tono en semitonos, rango de movimiento de tono y velocidad de lectura mediante parámetros de línea de comandos (`--pitch`, `--range`, `--speed`).
- Ejecución local mediante Python y el runtime ONNX, con dependencias listadas en `requirements.txt`.
- Demo en navegador con gestión de streaming separada (mencionada en la model card, sin detalle de implementación).
- No se documentan capacidades de tool calling, razonamiento multi-paso ni agentes.

## Casos de uso

- Síntesis de voz en aplicaciones locales con recursos limitados: el grafo ONNX ocupa menos de 1 MB, por lo que puede integrarse en entornos con poco espacio en disco o memoria embebida para generar audio de avisos y notificaciones.
- Generación de locuciones para contenido en singlish y manglish: el modelo está orientado a texto mixto de Singapur y Malasia, lo que permite producir audio para vídeos, podcasts o anuncios con expresiones coloquiales de esas variedades.
- Prototipado rápido de sistemas TTS: la inferencia se ejecuta con Python y spaCy (`en_core_web_sm`), lo que facilita pruebas de concepto y evaluación de la voz sin infraestructura de GPU dedicada.
- Ajuste de prosodia en demos interactivas: los parámetros de tono, rango y velocidad permiten adaptar la locución a distintos contextos (avisos breves, lectura pausada) desde la línea de comandos.
- Integración en flujos de accesibilidad: el modelo puede usarse para leer texto en pantalla en aplicaciones que requieran un sintetizador ligero y de código abierto sin depender de servicios en la nube.
- Evaluación comparativa de voces compactas: la model card incluye ficheros de muestra (`samples/preview.wav` y `samples/comparison.wav`) que permiten comparar la fuente compacta con la variante Fast antes de desplegar.
- Pruebas de síntesis en mandarín y malayo para mercados del sudeste asiático: los idiomas soportados cubren texto común en comunicaciones comerciales y de servicios de esos mercados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta 60 comprobaciones de validación cualitativa (salida finita, no silenciosa y por debajo del nivel máximo) y coincidencia de duración con la fuente compacta, sin métricas objetivas de calidad (MOS, WER, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El grafo ONNX ocupa 987.449 bytes, por lo que el modelo cabe en CPU y en GPU de gama baja.
- GPU recomendadas: no disponible. No se especifican requisitos de GPU; el runtime es ONNX.
- Adecuación a GPU de consumo: no disponible. Por el tamaño del grafo, es esperable que se ejecute en CPU y en GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: ONNX Runtime en Python local, con dependencias de `requirements.txt` y `spacy` (`en_core_web_sm`); la model card menciona una demo en navegador con streaming separado.
- Latencia y throughput estimados: no disponible. La model card aclara que las comprobaciones de validación no establecen velocidad por dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Suarify/kuih-tts-yashini-rojak-tamil-1mb-fast-0.1 | no disponible | no disponible | no disponible (solo validación cualitativa) | no disponible | Hugging Face, ONNX |
| Suarify/kuih-tts-yashini-rojak-tamil-1mb-v0.1 (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de TTS ligeras | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos objetivos para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no especificada: no se indica la licencia del modelo, por lo que no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Tamil experimental: el soporte de tamil se basa en romanización con reglas de pronunciación del malayo, por lo que la precisión de pronunciación no está garantizada.
- Validación limitada: las 60 comprobaciones solo verifican que la salida es finita, no silenciosa y está por debajo del nivel máximo; no establecen precisión de pronunciación ni equivalencia perceptiva.
- Sin datos de sesgos ni de alucinaciones en la información proporcionada.
- Sin datos de latencia, throughput ni comportamiento por dispositivo.
- El repositorio figura con tamaño 0,0 GB y 0 descargas, lo que sugiere un modelo recién publicado y sin validación comunitaria.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-1mb-fast-0.1
- Modelo base: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-1mb-v0.1/tree/909ef75b5b3d7df3fe6efbcf781c86d86bdbc6cc
- Fichero ONNX (dentro del repositorio): kuih-tts-yashini-rojak-tamil-1mb-fast-0.1.onnx
- Muestras de audio (dentro del repositorio): samples/preview.wav, samples/comparison.wav
- Validación (dentro del repositorio): validation.json
