# Phoonnx/outetts-0.6B

## Resumen

outetts-0.6B es un modelo de síntesis de voz (text-to-speech) empaquetado en formato ONNX por Phoonnx a partir del modelo original OuteTTS-1.0-0.6B de OuteAI. El modelo resuelve el problema de la conversión de texto a audio en 14 idiomas mediante una arquitectura OuteTTS de 0,6 mil millones de parámetros, distribuida como pesos ONNX optimizados para inferencia en producción. Su relevancia actual radica en que ofrece una alternativa ligera y con licencia Apache-2.0 para integrar TTS multilingüe en aplicaciones Python y en el ecosistema OVOS (Open Voice OS).

El paquete incluye la conversión ONNX oficial de OuteAI y una integración con la librería phoonnx, que gestiona la carga del modelo, la normalización del texto mediante scriptconv y la síntesis a WAV. El modelo está pensado para despliegues locales y en dispositivos con recursos limitados, gracias a su tamaño compacto y al formato ONNX, que permite ejecución en CPU y GPU sin depender de frameworks de deep learning pesados.

La ficha se centra en el paquete publicado por Phoonnx, que hereda las capacidades del modelo upstream de OuteAI. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada, por lo que varios apartados se marcan explícitamente como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | OuteTTS (upstream OuteAI/OuteTTS-1.0-0.6B) |
| Parámetros totales | 0,6 mil millones (0.6B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos ONNX; el repositorio incluye model.onnx y model.onnx_data) |
| Idiomas soportados | de-DE, en-US, es-ES, fr-FR, hu-HU, it-IT, ja-JP, ka-GE, ko-KR, lv-LV, nl-NL, pl-PL, ru-RU, zh-CN (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model.onnx + model.onnx_data), tokenizer.json |
| Tamaño del repositorio | 2,6 GB |
| Entrada de texto | puntos de código Unicode del texto (UnicodeCodepointPhonemizer) |
| Pipeline | text-to-speech |
| Librería | phoonnx |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura OuteTTS definida por OuteAI en OuteTTS-1.0-0.6B, con 0,6 mil millones de parámetros. La información proporcionada no detalla la composición interna de la arquitectura (número de capas, dimensión de atención, mecanismo de decodificación de audio), por lo que estos datos se consideran no disponibles. El paquete de Phoonnx es una conversión a ONNX del checkpoint original, sin reentrenamiento ni modificación de los pesos.

El front-end de texto es una innovación destacable del paquete: phoonnx delega la normalización y conversión en la librería scriptconv, que utiliza el `UnicodeCodepointPhonemizer` para transformar el texto en la secuencia de puntos de código Unicode que espera el modelo. Este enfoque evita depender de un fonemizador específico por idioma y unifica el tratamiento de los 14 idiomas soportados. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo upstream.

## Capacidades

- Síntesis de voz multilingüe en 14 idiomas: alemán, inglés, español, francés, húngaro, italiano, japonés, georgiano, coreano, letón, neerlandés, polaco, ruso y chino.
- Generación de audio WAV a partir de texto mediante la API `synthesize_wav` de phoonnx.
- Integración con el ecosistema OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Normalización y conversión de texto mediante scriptconv con el fonemizador `UnicodeCodepointPhonemizer`.
- Gestión de voces por idioma mediante `TTSModelManager` y `merge_default_voices`.
- Ejecución en formato ONNX, compatible con runtimes ONNX en CPU y GPU.
- No se dispone de información sobre tool calling, agentes, razonamiento multi-paso ni modos de pensamiento, ya que es un modelo TTS y no un modelo de lenguaje generativo.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra como plugin TTS (`ovos-tts-plugin-phoonnx`) y permite seleccionar la voz por idioma en `mycroft.conf`, lo que lo hace adecuado para asistentes domésticos que requieren síntesis de voz sin conexión.
- Síntesis de voz en aplicaciones Python: mediante `TTSModelManager` y `synthesize_wav`, se puede generar audio WAV en tiempo de ejecución para lectores de pantalla, narración de contenido o respuestas habladas en aplicaciones de escritorio.
- Localización de contenido multilingüe: con 14 idiomas entrenados, el modelo sirve para generar versiones de audio de un mismo texto en varios idiomas, útil en plataformas de aprendizaje de idiomas o en publicaciones multilingües.
- Despliegue en dispositivos con recursos limitados: el tamaño de 0,6B y el formato ONNX permiten ejecutar la síntesis en CPU o en GPUs de gama baja, lo que encaja en sistemas embebidos, Raspberry Pi o contenedores sin GPU.
- Generación de audio para accesibilidad: conversión de texto a voz para personas con discapacidad visual o para la lectura de documentos largos en aplicaciones de accesibilidad.
- Prototipado rápido de interfaces de voz: la instalación con `pip install --pre phoonnx` y la API sencilla permiten integrar TTS en prototipos de chatbots, IVR o sistemas de atención al cliente sin infraestructura compleja.
- Automatización de contenidos de audio: generación de locuciones para vídeos, pódcast o audiolibros en los idiomas soportados, con control de la voz por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,6 GB, por lo que se requiere al menos ese espacio en disco y una cantidad de memoria proporcional al tamaño del modelo ONNX cargado.
- GPU recomendadas: no disponibles en la información proporcionada. El formato ONNX permite ejecución en CPU y en GPU compatibles con ONNX Runtime.
- ¿Cabe en GPU de consumo? No se especifica, pero por el tamaño de 0,6B es plausible que quepa en GPUs de consumo; no se confirma en la información disponible.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y runtimes ONNX compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparables de modelos alternativos en la información proporcionada. La siguiente tabla recoge únicamente los datos conocidos del modelo y marca el resto como no disponible.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| outetts-0.6B (Phoonnx) | 0,6B | no disponible | 14 | Apache-2.0 | ONNX |
| OuteAI/OuteTTS-1.0-0.6B (upstream) | 0,6B | no disponible | 14 | Apache-2.0 | safetensors (no confirmado) |
| Alternativas TTS de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La información sobre sesgos conocidos no está disponible en la model card; al ser un modelo TTS entrenado con datos no especificados, puede reproducir sesgos de pronunciación o entonación según el idioma y el acento.
- Riesgo de alucinación en TTS: el modelo puede generar pronunciaciones incorrectas o artefactos de audio en textos con caracteres poco frecuentes, nombres propios o mezclas de idiomas.
- Limitaciones de idioma: aunque soporta 14 idiomas, no se detalla la calidad por idioma ni el volumen de datos de entrenamiento de cada uno; los idiomas con menos recursos (por ejemplo, georgiano o letón) podrían tener peor calidad.
- Restricciones de licencia: la licencia Apache-2.0 permite uso comercial, pero la model card advierte que las dos variantes de tamaño de OuteTTS tienen licencias diferentes; el 0.6B es Apache-2.0, pero debe verificarse la licencia del modelo upstream y de los datos de entrenamiento antes de un uso comercial a gran escala.
- El paquete es una conversión ONNX de terceros (Phoonnx); la responsabilidad sobre la calidad del modelo recae en el upstream OuteAI.
- El número de descargas (82) y de likes (0) es bajo, lo que sugiere poca validación comunitaria; conviene probar el modelo en el caso de uso concreto antes de desplegarlo en producción.
- No se dispone de información sobre el contexto máximo de texto de entrada ni sobre el límite de duración del audio generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/outetts-0.6B
- Modelo upstream: https://huggingface.co/OuteAI/OuteTTS-1.0-0.6B
- Conversión ONNX upstream: https://huggingface.co/OuteAI/OuteTTS-1.0-0.6B-ONNX
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección OuteTTS para phoonnx: https://huggingface.co/collections/Phoonnx/outetts-6af8ecbd9994d1dfbb97f9fa
