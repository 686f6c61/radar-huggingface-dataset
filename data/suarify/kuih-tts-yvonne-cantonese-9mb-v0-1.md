# Suarify/kuih-tts-yvonne-cantonese-9mb-v0.1

## Resumen

`kuih-tts-yvonne-cantonese-9mb-v0.1` es un modelo de síntesis de voz (text-to-speech) en formato ONNX de apenas 9 MB, especializado exclusivamente en cantonés (`yue`) y con una única voz femenina denominada Yvonne. Lo publica el usuario Suarify bajo licencia CC-BY-4.0 y está pensado para entornos con recursos muy limitados: al ser un grafo ONNX cuantizado en int8, puede ejecutarse con `onnxruntime` en CPU sin necesitar GPU.

El modelo resuelve un nicho concreto: disponer de TTS en cantonés de bajo coste computacional. La entrada es texto en hanzi (tradicional o simplificado) que se convierte a jyutping mediante `ToJyutping`, después a IPA con un vocabulario compatible con Kokoro v1.1, y finalmente se sintetiza audio mono a 24 kHz. La arquitectura subyacente corresponde al pipeline de Kokoro (voice Yvonne) destilado en dos etapas a partir de un profesor OmniVoice y filtrado con SenseVoice.

Su relevancia radica en el tamaño y la naturaleza compacta del artefacto (9 MB, int8, ONNX), que permite integrar TTS cantonés en aplicaciones embebidas, dispositivos móviles o servicios de bajo presupuesto. La calidad se documenta con una tasa de error de caracteres mediana de 0,14 sobre 125 frases de validación, medida con un ASR automático (no con pruebas de escucha humana).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basada en Kokoro (voz Yvonne), exportada a ONNX cuantizado int8; las especificaciones internas del transformer/sintetizador no se detallan en la model card |
| Parametros totales | No disponible (el artefacto pesa 9 MB en int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS; no expone ventana de contexto de texto autogenerado) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Cantonés (`yue`) únicamente; explícitamente no habla inglés, malayo ni mandarín |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`library_name: onnx`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema de Kokoro v1.1: un frontend de texto que convierte hanzi en jyutping (`ToJyutping`), después en IPA, y mapea los tonos al vocabulario del modelo. Los tonos cantoneses 1, 2 y 4 reutilizan las marcas tonales de mandarín con una forma de pitch similar (55, 25 y 21), mientras que los tonos 3, 5 y 6 emplean tres marcas nuevas (`₃`, `₅`, `₆`, ids 26-28). El backbone se distribuye como un único grafo ONNX int8 de aproximadamente 9 MB, con entradas `input_ids` (int64 [1,T]), `speed`, `pitch` y `range` (float32 [1]), y salida mono a 24 kHz con un boost de volumen del 25 % aplicado dentro del propio modelo.

El entrenamiento se aborda mediante destilación en dos pasos. Primero, un modelo profesor OmniVoice (`k2-fsa/OmniVoice`, idioma `yue`) clona la voz de referencia de Yvonne sobre 2.000 frases de cantonés cotidiano extraídas del corpus `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0). A continuación, SenseVoiceSmall (`iic/SenseVoiceSmall`) transcribe cada clip y se conservan 1.837 con una tasa de error de caracteres igual o inferior a 0,35 (mediana 0,10). Finalmente, la etapa de texto y la etapa de sonido de la voz Yvonne se ajustan sobre ese conjunto limpio. No se reporta uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz femenina en cantonés con entrada en hanzi, tanto tradicional como simplificado.
- Conversión de script simplificado a tradicional con OpenCC y generación de jyutping/ IPA en el frontend (`frontend/cantonese_layer.py`).
- Control de velocidad (`speed`), tono en semitonos (`pitch`) y rango melódico (`range`) mediante parámetros float32.
- Salida de audio mono a 24 kHz con normalización de volumen interna del 25 %.
- Ejecución en CPU mediante `onnxruntime` sin dependencia de GPU.
- No soporta otros idiomas (ni inglés, ni malayo, ni mandarín) ni voces múltiples: la voz está fijada a Yvonne.
- No es un modelo de lenguaje: no genera, razona, hace tool calling ni mantiene estado conversacional.

## Casos de uso

- Anuncios de megafonía y quioscos locales en bares, tiendas o transporte en Hong Kong y Guangdong: el modelo sintetiza frases cortas en cantonés y cabe en dispositivos embebidos por su tamaño (9 MB), sin esperar a un modelo en la nube.
- Lectura de notificaciones y alertas en apps móviles con soporte de cantonés: la salida a 24 kHz y la ejecución en CPU permiten integrar el TTS en el propio dispositivo sin requerir conexión.
- Accesibilidad y lectura en voz alta de contenidos web en cantonés: el frontend acepta hanzi simplificado y tradicional, lo que cubre la mayoría de fuentes escritas en cantonés sin preprocesar el texto manualmente.
- Generación de avisos en ascensores, estaciones o autobuses: el control de `speed` permite alargar o acortar la locución según la duración disponible de cada aviso pregrabado dinámicamente.
- Prototipado de productos de voz para el mercado de Hong Kong: el bajo coste de despliegue y la licencia CC-BY-4.0 permiten experimentar con integración en apps antes de escalar a un TTS comercial.
- Doblaje y producción de material didáctico de bajo presupuesto: útil para locuciones cortas de frases modelo (idiomas, situaciones cotidianas) cuando el presupuesto no justifica un TTS comercial, aceptando la variabilidad documentada en la tasa de error.
- Pruebas de integración y benchmarking de pipelines de audio: al ser un grafo ONNX pequeño es útil como referencia rápida para validar pipelines de TTS en un entorno de CI sin GPU.

## Benchmarks y rendimiento

La model card solo reporta una métrica de calidad sobre 125 frases de validación no vistas en entrenamiento, medida mediante transcripción automática con `SenseVoiceSmall`. La tasa de error de caracteres (CER, menor es mejor) se midió antes del boost de volumen interno.

| Metrica | Valor |
|---|---|
| Tasa de error de caracteres (CER) mediana | 0,14 |
| CER media | 0,19 |
| Frases con CER ≤ 0,35 | 110 / 125 |

Advertencias del propio autor: la puntuación proviene de transcripción automática, no de pruebas de escucha humana; las frases cortas con modismos y algunas palabras menos frecuentes pueden quedar poco claras. No se publican resultados de MMLU, HumanEval, GSM8K ni ninguna otra métrica de benchmark, al no ser aplicables a un modelo TTS.

## Requisitos de hardware

- Inferencia en CPU: es el modo natural; el artefacto ONNX int8 pesa 9 MB y funciona con `onnxruntime` sin GPU.
- VRAM estimada: no disponible; al ser ejecutable en CPU, el consumo de memoria es mínimo y no hay necesidad de GPU dedicada.
- GPU recomendadas: no se especifican; al ser un modelo de 9 MB, cualquier GPU consumer actual (por ejemplo RTX 4090, RTX 3080 o portátiles con RTX 3000) sería sobrada, pero el caso de uso típico es CPU.
- Cabe en cualquier hardware consumer, incluidos dispositivos Android/iOS con soporte ONNX y Raspberry Pi con suficiente CPU.
- Opciones de despliegue: `onnxruntime` (Python u otras APIs), uso directo del grafo ONNX; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un TTS.
- Latencia y throughput: no disponibles en la información proporcionada. El ajuste de `speed` permite controlar la duración percibida de la salida.

## Comparativa con modelos similares

No se dispone de comparativas oficiales con otros modelos en la información proporcionada. Los modelos mencionados en la model card como componentes del proceso (OmniVoice, SenseVoice) no son alternativas directas al TTS final: OmniVoice actúa como profesor para clonación y SenseVoice como evaluador ASR. No se dispone, por tanto, de una comparativa cifrada con otros TTS en cantonés.

| Modelo | Tipo | Tamano | Licencia | Estado |
|---|---|---|---|---|
| kuih-tts-yvonne-cantonese-9mb-v0.1 | TTS cantonés, 1 voz | 9 MB (ONNX int8) | CC-BY-4.0 | Disponible |
| Alternativas comparables de TTS cantonés | No disponible | No disponible | No disponible | No disponible en la información |

## Limitaciones y advertencias

- Un único idioma y una única voz: no respeta instrucciones de estilo ni permite seleccionar hablantes; la voz está fijada a Yvonne.
- No habla inglés, malayo ni mandarín; introducir texto en esos idiomas no produce salida válida.
- La calidad medida (CER mediana 0,14) proviene de transcripción automática con SenseVoice; no se ha validado con pruebas de escucha humana, por lo que la calidad percibida puede ser inferior a la esperada.
- Los modismos cortos y palabras poco frecuentes pueden sintetizarse de forma poco clara.
- La salida tiene un boost de volumen del 25 % aplicado dentro del modelo; los sistemas posteriores de balanceo deben tenerlo en cuenta.
- La conversión de hanzi pasa por `OpenCC` (s2hk) y `ToJyutping`; caracteres raros, homógrafos o texto mixto con otros idiomas pueden generar una transcripción incorrecta.
- Licencia CC-BY-4.0: permite uso comercial y modificación, pero exige atribución al autor y mantener la licencia en obras derivadas.
- El modelo se apoya en datos de entrenamiento derivados de un profesor OmniVoice y del corpus `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0); revisar la procedencia y las condiciones de la voz Yvonne si se usa comercialmente es responsabilidad del usuario.
- El modelo se ha publicado recientemente (2026-12-29) y no tiene descargas ni likes registrados; el ecosistema y las pruebas de terceros son mínimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonne-cantonese-9mb-v0.1
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yvonne-cantonese-9mb-v0.1/resolve/main/samples/01.wav (y sucesivas, 01 a 10)
- JSON de resultados por línea: `samples/bench_qc.json` en el repositorio
- Profesor OmniVoice: `k2-fsa/OmniVoice`
- Evaluador ASR: `iic/SenseVoiceSmall`
- Corpus de texto de entrenamiento: `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0)
- Herramientas de frontend: ToJyutping, OpenCC (`opencc-python-reimplemented`)
