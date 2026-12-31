# Thorsten-Voice/Piper-Hessisch-CC0

## Resumen

Piper-Hessisch-CC0 es un modelo de síntesis de voz (text-to-speech) en formato Piper/ONNX desarrollado por Thorsten-Voice. Genera audio en hessisch, el dialecto alemán del estado de Hesse, con una voz masculina identificada como Thorsten Müller. La particularidad es que se escribe texto en alemán estándar y el modelo lo pronuncia con rasgos hessisch, de modo que el dialecto está integrado en la fonética y no en la ortografía de entrada.

El modelo es el resultado de un fine-tuning sobre Piper-Thorsten-CC0 (alemán estándar), un checkpoint entrenado desde cero sin la habitual inicialización a partir de lessac. Toda la cadena de entrenamiento utiliza exclusivamente grabaciones propias del autor, lo que permite liberar el modelo bajo CC0-1.0 sin atribución y con uso comercial sin restricciones.

Se publica como un repo de 0,9 GB con pesos ONNX y su fichero de configuración JSON, orientado a despliegue ligero en CPU mediante la biblioteca Piper (paquete `piper-tts`) y a integraciones como Home Assistant. Es relevante por el caso de uso poco común de TTS dialectal alemán con licencia permisiva y por la trazabilidad completa de los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Piper, text-to-speech end-to-end) |
| Parametros totales | no disponible (el tag indica talla "medium"; el recuento numérico no se publica) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de modelos de lenguaje; es un TTS) |
| Tipos de cuantizacion | no disponible; se distribuye un único artefacto ONNX etiquetado como "medium" |
| Idiomas soportados | alemán (`de`), variante dialectal hessisch |
| Licencia | CC0-1.0 |
| Formato de pesos | ONNX + JSON de configuración (`onnx/de_DE-thorsten_hessisch-medium.onnx` y `.onnx.json`) |

## Arquitectura y entrenamiento

La arquitectura es VITS, la familia empleada por el motor Piper (implementación `piper1-gpl`): síntesis end-to-end con encoder de texto, módulo de duración y decoder neuronal generativo, exportada a ONNX para inferencia ligera. El modelo se etiqueta como talla "medium" y es una voz masculina.

El entrenamiento parte de un checkpoint propio, Piper-Thorsten-CC0, que a su vez fue entrenado desde cero con inicialización aleatoria, sin utilizar el checkpoint lessac ni ningún otro modelo de terceros. El dataset es `Thorsten-Voice/TV-44kHz-Full`, compuesto por grabaciones del propio autor, y el fine-tuning hacia hessisch se realizó sobre grabaciones dialectales del mismo origen. No se documentan en la información disponible el número de tokens, las horas de audio, las épocas, ni si hubo etapas de RLHF o DPO; en un sistema VITS de este tipo el entrenamiento es supervisado sobre pares texto-audio.

Detalles técnicos destacables: la fonetización se delega en espeak-ng, por lo que la escritura debe ser en alemán estándar y se recomienda evitar formas dialectales escritas (por ejemplo, "nicht" en lugar de "net", o "Gude" en lugar de "Guude"), ya que espeak-ng las leería de forma incorrecta. El repo incluye también trazas de TensorBoard entre sus tags.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en alemán estándar, con pronunciación hessisch.
- Voz masculina única, de talla "medium", entrenada sobre el corpus Thorsten-Voice.
- Salida de audio en fichero WAV mediante la CLI de Piper (`python3 -m piper`) o mediante integraciones que consuman el ONNX y su JSON.
- Compatible con Home Assistant y otras integraciones Piper como voz personalizada, copiando ambos ficheros al directorio de voces.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio de entrada ni modo thinking: es un modelo exclusivamente de texto a voz.
- Sin multilingüismo: únicamente alemán con acento dialectal hessisch.

## Casos de uso

- Asistentes de voz domésticos en Home Assistant: se instala como voz personalizada copiando el `.onnx` y el `.onnx.json` en el directorio de voces, y se selecciona para anuncios y respuestas del asistente con acento local hessisch.
- Atención al cliente regional en Hesse: centralitas o IVR que leen avisos y confirmaciones en alemán estándar con pronunciación local, lo que mejora la cercanía percibida sin necesidad de grabar locuciones específicas.
- Audiolibros y narración de contenido divulgativo regional: conversión por lotes de textos en alemán a WAV con la CLI de Piper, aprovechando la licencia CC0 para publicar y monetizar el audio sin obligaciones de atribución.
- Señalización y megafonía en comercio y transporte: generación de avisos pregrabados (andén, tienda, evento) en dialecto local, con despliegue en CPU y sin dependencia de servicios en la nube.
- Accesibilidad y lectura de contenidos: lectura en voz alta de páginas, documentos o noticias para usuarios con discapacidad visual en la región, integrándose en pipelines que llamen a Piper localmente.
- Preservación y divulgación lingüística: materiales educativos o archivo sonoro que ilustran la pronunciación hessisch a partir de texto estándar, con la ventaja de que la procedencia de los datos es completamente trazable y CC0.
- Prototipado de videojuegos y mods de ambientación alemana: voces NPC con acento regional generadas bajo demanda, sin coste de licencia ni restricciones de atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: Piper está diseñado para ejecutarse en CPU; el repo ocupa 0,9 GB e incluye el artefacto ONNX "medium". No se publica el consumo exacto de RAM ni el tamaño del ONNX individual en la información disponible.
- GPU: no requiere GPU. No se documentan GPU recomendadas (A100, H100, RTX 4090, etc.) porque el caso de uso es inferencia ligera en CPU.
- Cabe en cualquier equipo convencional, incluidos dispositivos de bajo consumo tipo Raspberry Pi, siempre que se ejecute Piper; no se dispone de mediciones específicas por dispositivo.
- Opciones de despliegue: Piper (`pip install piper-tts`) mediante `python3 -m piper`, integraciones Piper en Home Assistant y cualquier runtime capaz de ejecutar ONNX con el JSON de configuración asociado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma / variante | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Piper-Hessisch-CC0 | VITS / Piper, talla medium, voz masculina | Alemán, hessisch | CC0-1.0 | Hugging Face (Thorsten-Voice) | Fine-tune dialectal de Piper-Thorsten-CC0 |
| Piper-Thorsten-CC0 | VITS / Piper, voz masculina | Alemán estándar | CC0 (según el autor del modelo base) | Hugging Face (Thorsten-Voice) | Modelo base del anterior; misma procedencia de datos |
| Otras voces Piper en alemán (p. ej. thorsten de Piper) | VITS / Piper | Alemán estándar | no disponible | Repositorio Piper / Hugging Face | Alternativas de voz estándar; sin variante dialectal hessisch documentada aquí |

No se dispone de datos comparativos de calidad (MOS, WER) ni de parámetros numéricos para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Una sola voz (masculina) y una sola variante dialectal: no hay control de hablante ni de estilo emocional.
- El texto de entrada debe escribirse en alemán estándar; las formas dialectales escritas se pronuncian mal al pasar por espeak-ng (el propio autor advierte de "net" y "Guude").
- El alcance del dialecto está limitado a lo presente en las grabaciones de fine-tuning; el resto de frases se generan por generalización y pueden sonar menos marcadamente hessisch.
- Riesgo de alucinación en el sentido de pronunciación o entonación atípica en textos fuera de dominio (números, siglas, extranjerismos), no de contenido inventado.
- No hay métricas publicadas de calidad ni de inteligibilidad en la información disponible, por lo que conviene evaluar con escucha propia antes de producción.
- Licencia CC0-1.0: uso comercial y no comercial permitido sin atribución; el autor declara que toda la cadena de entrenamiento usa grabaciones propias CC0, sin checkpoints de terceros. Aun así, conviene conservar la trazabilidad de la versión descargada.
- Dependencia de la versión de Piper y de espeak-ng: cambios en el fonemizador pueden alterar la pronunciación.
- El repo no presenta métricas de descargas ni likes (0 en el momento de la ficha) y se publicó el 2026-12-31, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thorsten-Voice/Piper-Hessisch-CC0
- Modelo base: https://huggingface.co/Thorsten-Voice/Piper-Thorsten-CC0
- Dataset de entrenamiento: https://huggingface.co/datasets/Thorsten-Voice/TV-44kHz-Full
- Repositorio Piper: https://github.com/OHF-Voice/piper1-gpl
- Muestras de audio: https://huggingface.co/Thorsten-Voice/Piper-Hessisch-CC0/resolve/main/samples/hessisch/absatz.wav (y equivalentes en `samples/hochdeutsch/`)
- Ficheros del modelo: https://huggingface.co/Thorsten-Voice/Piper-Hessisch-CC0/resolve/main/onnx/de_DE-thorsten_hessisch-medium.onnx y `.../de_DE-thorsten_hessisch-medium.onnx.json`
