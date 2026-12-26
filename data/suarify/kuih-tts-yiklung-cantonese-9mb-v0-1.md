# Suarify/kuih-tts-yiklung-cantonese-9mb-v0.1

## Resumen

kuih-tts-yiklung-cantonese-9mb-v0.1 es un modelo de síntesis de voz (text-to-speech) en cantonés desarrollado por Suarify, publicado en Hugging Face bajo el identificador `Suarify/kuih-tts-yiklung-cantonese-9mb-v0.1`. Se distribuye como un modelo ONNX cuantizado en int8 de 9,27 MB, con una voz masculina pura en cantonés (yue) que acepta entrada en hanzi tradicional o simplificado. Forma parte de la familia Kuih TTS del mismo autor y se construye sobre la etapa de texto y la etapa de sonido del modelo Yiklun.

El modelo resuelve un caso concreto y de nicho: generar voz en cantonés sin contaminación de otros idiomas (inglés, malayo, mandarín o hokkien), con controles explícitos de velocidad, tono y rango tonal. La relevancia actual está en su tamaño mínimo: 9,27 MB en int8 lo hace apto para dispositivos de borde, navegadores y entornos con poca VRAM, a diferencia de los modelos TTS neuronales habituales de cientos de megabytes.

La model card reporta una evaluación de calidad mediante ASR (SenseVoice, idioma yue) sobre 125 líneas no vistas: error de carácter mediano 0,15, con 102 de 125 líneas en 0,35 o menos. No se han publicado parámetros totales, longitud de contexto ni resultados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor describe etapas de texto y de sonido del modelo Yiklun; no se detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE según la informacion disponible) |
| Longitud de contexto | no disponible (modelo TTS; procesa texto de entrada, sin planificacion de contexto extenso) |
| Tipos de cuantizacion | int8 (ONNX, 9,27 MB) |
| Idiomas soportados | cantonés (yue) unicamente |
| Licencia | cc-by-4.0 (model card frontmatter); el texto menciona Apache-2.0 para pesos y codigo salvo licencias upstream |
| Formato de pesos | ONNX (int8) |
| Entrada | `input_ids` int64 [1,T] con ids del vocabulario Kokoro v1.1 |
| Controles de sintesis | `speed` (float32 [1]), `pitch` (semitones, por defecto 0), `range` (movimiento tonal, por defecto 1) |
| Frecuencia de salida | 24 kHz mono |
| Librerias requeridas | onnxruntime, soundfile, numpy, opencc-python-reimplemented, ToJyutping |
| Tamano del repositorio | 0,0 GB segun la ficha de Hugging Face |

## Arquitectura y entrenamiento

La model card indica que el modelo se construyó con una "formula habitual" del autor en una cuenta de Kaggle (`suarifymalaysia`): primero se generaron datos con un modelo maestro y luego se destiló ese dataset en un estudiante. El maestro fue OmniVoice base (`k2-fsa/OmniVoice`, idioma `yue`), que clonó la voz de referencia de Yiklun sobre 2.000 líneas cotidianas en cantonés provenientes del corpus `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0). Como filtro de calidad, SenseVoice (`iic/SenseVoiceSmall`, idioma yue) transcribió cada clip y se conservaron 1.842 con error de carácter igual o inferior a 0,35 (mediana 0,10).

El estudante se obtuvo afinando la etapa de texto y la etapa de sonido de Yiklun sobre esos clips: la etapa de texto se entrenó con early stopping y su mejor paso fue 2.500; la etapa de sonido se entrenó durante 60 minutos, con una reducción de `held_spec_loss` de 3,62 a 2,38. La card menciona tambien un parametro "K 96" y el uso de vocabulario Kokoro v1.1. El frontend de cantonés (`frontend/cantonese_layer.py`) convierte hanzi a jyutping con ToJyutping (tras OpenCC s2hk) y luego a IPA dentro del vocabulario del modelo; los tonos cantoneses 1, 2 y 4 reutilizan marcas tonales del mandarín con forma de pitch comparable (55, 25, 21), mientras que los tonos 3, 5 y 6 usan tres nuevas marcas (`₃ ₅ ₆`, ids 26-28). No se detalla la arquitectura interna del transformer/decodificador ni el número de tokens de entrenamiento.

## Capacidades

- Síntesis de voz en cantonés (yue) a 24 kHz mono, con voz masculina identificada como Yiklung-Cantonese.
- Acepta texto en hanzi tradicional o simplificado; el frontend se encarga de la conversión a jyutping y a IPA.
- Controles de prosodia: `speed` para velocidad, `pitch` en semitonos y `range` para el movimiento tonal (0,5 más plano, 1,5 más animado).
- Inferencia ligera vía ONNX Runtime, sin GPU necesaria en la práctica por el tamaño del modelo.
- Uso en dispositivo y en entornos embebidos o de borde.
- No soporta inglés, malayo, mandarín ni hokkien: la card indica explícitamente que para esos idiomas hay otros modelos de la familia (Yiklun rojak y Yiklung Hokkien).
- No se describen capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento; no es un modelo de lenguaje general.

## Casos de uso

- Avisos de transporte público en Hong Kong: el modelo puede locutar anuncios cortos en cantonés generados dinámicamente desde texto (paradas, retrasos, cambios de andén). Su salida de 24 kHz mono y 9,27 MB encaja en sistemas de megafonía con presupuesto de cómputo muy limitado.
- Interfaces de voz en aplicaciones móviles o navegador para usuarios cantoneses: al compilarse como ONNX int8, puede ejecutarse con `onnxruntime` en el dispositivo sin depender de un servidor de TTS, reduciendo latencia y coste de infraestructura.
- Sistemas de mensajería automatizada para comercios locales: respuestas habladas sobre horarios, precios o disponibilidad en cantonés, con control de `speed` para mensajes de espera o confirmaciones.
- Accesibilidad para contenido escrito en hanzi: lectura en voz alta de avisos, fichas o correos en cantonés para usuarios con discapacidad visual o baja alfabetización, aceptando tanto caracteres tradicionales como simplificados.
- Prototipado de asistentes conversacionales en cantonés: combinando un LLM de texto con este TTS para la capa de salida hablada, aprovechando los tres parámetros de control para ajustar el estilo entre voz neutra (rango 1,0) y voz más expresiva (rango 1,5).
- Generación de locuciones para vídeo educativo o de entretenimiento en cantonés: el autor informa de un error de carácter mediano de 0,15 sobre líneas de prueba, lo que lo hace viable para borradores y contenido interno, aunque la card aclara que aún no ha sido revisado de oído por el propietario.
- Integración en pipelines de datos sintéticos de voz: al ser un modelo de 9 MB con licencia abierta, puede ejecutarse en lotes para generar corpus en cantonés a bajo coste (con la advertencia de que la calidad todavía no ha sido validada auditivamente).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no es un modelo de lenguaje ni de razonamiento. La única métrica reportada es una evaluación de calidad de síntesis mediante ASR:

| Metrica | Valor |
|---|---|
| Conjunto de evaluación | 125 líneas de cantonés no vistas |
| Error de carácter mediano | 0,15 (clips del maestro: 0,10) |
| Líneas con error <= 0,35 | 102 / 125 |
| Líneas de 5 caracteres o menos | mediana 0,50 (6 líneas) |
| Metrica de entrenamiento (stage de sonido) | `held_spec_loss` 3,62 -> 2,38 |
| Resultados por línea | `samples/bench_qc.json` |

La card advierte de que parte del error proviene de variantes de homófonos que el ASR escribe de forma distinta (por ejemplo, 返/翻 o 嘅/噶), y no de una pronunciación incorrecta.

## Requisitos de hardware

- VRAM estimada: insignificante en comparación con un modelo de lenguaje; el fichero pesa 9,27 MB en int8 y el checkpoints completo (etapas de texto y de sonido) es también muy pequeño (la ficha indica 0,0 GB de repo). No se publica una cifra exacta de consumo de memoria en ejecución.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 y superiores) o incluso CPU; el autor no especifica GPU recomendada.
- Caben en GPU consumer y en dispositivos sin GPU, ejecutando ONNX Runtime en CPU; el caso de uso natural es inferencia en el dispositivo o en servidor muy modesto.
- Opciones de despliegue: ONNX Runtime (dependencia declarada), biblioteca `onnx`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo TTS.
- Latencia y throughput: no disponible. La card no incluye tiempos de inferencia ni métricas de RTF.

## Comparativa con modelos similares

| Modelo | Parametros / tamaño | Libre de cuantizar | Licencia | Idiomas | Relacion |
|---|---|---|---|---|---|
| kuih-tts-yiklung-cantonese-9mb-v0.1 | no disponible; ONNX int8 de 9,27 MB | no aplica | cc-by-4.0 (card) / Apache-2.0 (texto) | cantonés (yue) | Modelo de referencia |
| OmniVoice (`k2-fsa/OmniVoice`) | no disponible | no aplica | no disponible | multilingue, incluye yue | Usado como maestro en este modelo; no se tienen specs comparables en la informacion disponible |
| Yiklun (familia Kuih TTS) | no disponible | no aplica | cc-by-4.0 segun el autor | cantonés, rojak y hokkien | Modelo base del que se derivan las etapas de texto y sonido; la card lo menciona como alternativa para multilingue |
| SenseVoice (`iic/SenseVoiceSmall`) | no disponible | no aplica | no disponible | multilingue, incluye yue | No es TTS, sino ASR; se usa como evaluador |

No se dispone en la información proporcionada de comparativas cuantitativas con otros modelos TTS en cantonés (por ejemplo, familias VITS o XTTS); los datos de parámetros, contexto y rendimiento de esos modelos no están disponibles en la card.

## Limitaciones y advertencias

- Solo habla cantonés puro: no está diseñado para inglés, malayo, mandarín ni hokkien; la card remite a otros modelos de la familia para esos idiomas.
- La propia model card indica que el modelo "aun no ha sido revisado de oido por el propietario", por lo que la calidad percibida no está confirmada auditivamente.
- Las líneas cortas (5 caracteres o menos) rinden peor: mediana de error de carácter 0,50 frente a 0,15 del conjunto global.
- Parte del error medido es de normalización ASR por variantes de homófonos (返/翻, 嘅/噶), no necesariamente de mala pronunciación, pero puede afectar a la naturalidad percibida.
- No se publican datos sobre sesgos de voz, rango de entonación real ni robustez ante texto fuera de dominio; el dataset de entrenamiento (2.000 líneas de "escenarios cotidianos") es limitado y podría sesgar el vocabulario cubierto.
- Riesgo de alucinación no aplica como en un LLM, pero sí existe riesgo de pronunciación incorrecta en hanzi poco frecuentes; la conversión ToJyutping/OpenCC es el único camino y sus errores se propagan a la salida.
- Licencia: la card declara cc-by-4.0 en el frontmatter y en el texto menciona Apache-2.0 para pesos y código excepto donde aplique licencia upstream (CC BY 4.0 del corpus de cantonés, CC BY-SA 4.0 de fuentes como Wiktionary). Conviene revisar `LICENSE` y `NOTICE` en `github.com/suarify/kuih-tts` antes de uso comercial.
- El repo aparece con 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay verificación comunitaria ni historial de uso.
- La ficha indica "tamano del repo: 0,0 GB" en Hugging Face, lo que puede reflejar un problema de metadatos y obligar a comprobar los ficheros reales antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-9mb-v0.1
- Repositorio del proyecto Kuih TTS: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-9mb-v0.1/resolve/main/samples/01_HK.wav (y hasta 10_HK.wav)
- Resultados de control de calidad por línea: `samples/bench_qc.json` (en el repositorio del modelo en Hugging Face)
- Maestro: `k2-fsa/OmniVoice` (https://huggingface.co/k2-fsa/OmniVoice)
- Evaluador ASR: `iic/SenseVoiceSmall` (https://huggingface.co/iic/SenseVoiceSmall)
- Corpus de entrenamiento: `leeduckgo/cantonese-life-scenarios-corpus` (https://huggingface.co/datasets/leeduckgo/cantonese-life-scenarios-corpus)
