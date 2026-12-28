# ttsfree/mirror-suarify-kuih-tts-yiklung-cantonese-9mb-v0.1

## Resumen

`ttsfree/mirror-suarify-kuih-tts-yiklung-cantonese-9mb-v0.1` es un espejo sin modificar del modelo de síntesis de voz (TTS) `Suarify/kuih-tts-yiklung-cantonese-9mb-v0.1`, un modelo neuronal de solo 9,27 MB en formato ONNX int8 que genera voz masculina en cantonés (yue) a partir de texto en hanzi, tradicional o simplificado. El autor original (Suarify) lo entrenó por destilación de un modelo profesor (`k2-fsa/OmniVoice`, idioma `yue`) sobre 2.000 frases cotidianas en cantonés, verificadas con SenseVoice y filtradas a 1.842 clips.

El espejo lo mantiene TTSFree4U para garantizar que las voces sigan funcionando si el repositorio de origen cambia de ubicación o desaparece; los archivos están verificados por SHA-256 contra la revisión fijada del origen (`60f303d08c4f3bad59fcc278a458241844e89ffb`). Su relevancia radica en el tamaño extremadamente reducido (permite inferencia en CPU y en dispositivos con recursos muy limitados) y en que cubre una lengua con poca oferta de TTS abierta de calidad, el cantonés, con control explícito de tono y velocidad.

Es importante señalar que el modelo está etiquetado como licencia CC BY 4.0 en la model card, pero el audio del profesor (`k2-fsa/OmniVoice`) tiene pesos CC BY-NC, por lo que el uso comercial es dudoso y la propia web TTSFree4U clasifica estas voces como no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de sintesis de voz en dos etapas (etapa de texto y etapa de sonido); arquitectura interna exacta no disponible |
| Parametros totales | No disponible (peso del artefacto ONNX int8: 9.271.074 bytes, ~9,27 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (TTS por frase; no se documenta ventana de contexto) |
| Tipos de cuantizacion | int8 (ONNX int8) |
| Idiomas soportados | Cantonés (yue), solo cantonés; entrada en hanzi tradicional o simplificado. No habla ingles, malayo, mandarin ni hokkien |
| Licencia | cc-by-4.0 en la model card del origen; nota de derechos: audio del profesor OmniVoice con pesos CC BY-NC, clasificado como no comercial en TTSFree4U |
| Formato de pesos | ONNX (`yiklung-hk_v1_int8.onnx`) |
| Frecuencia de salida | 24 kHz mono |

## Arquitectura y entrenamiento

El modelo se construye mediante destilación desde un modelo profesor (`k2-fsa/OmniVoice`, idioma `yue`) que clonó la voz de referencia de Yiklun sobre 2.000 frases cotidianas en cantonés del corpus `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0). Cada clip generado se transcribió con SenseVoice (`iic/SenseVoiceSmall`, idioma yue) y se conservaron 1.842 clips con tasa de error de caracteres ≤ 0,35 (mediana 0,10). El estudiante parte de la etapa de texto de Yiklun más una etapa de sonido ajustada con esos clips: la etapa de texto se detuvo temprano (mejor paso 2.500) y la etapa de sonido se entrenó 60 minutos (held_spec_loss de 3.62 a 2.38).

El frontend de cantonés (`frontend/cantonese_layer.py`) convierte hanzi a jyutping con herramientas de fonemas de cantonés (tras conversión con OpenCC s2hk) y luego a IPA según el vocabulario del modelo. Los tonos se colocan después de cada sílaba: los tonos 1, 2 y 4 reutilizan marcas de tono del mandarín (55, 25, 21) y los tonos 3, 5 y 6 usan tres marcas nuevas (ids 26–28). El modelo acepta como entradas `input_ids` (int64 [1,T]), `speed` (float32), `pitch` en semitonos (por defecto 0) y `range` (movimiento de tono, 1 normal).

## Capacidades

- Sintesis de voz (text-to-speech) en cantonés a partir de texto en hanzi tradicional o simplificado.
- Voz masculina concreta: Yiklung (voz de Yiklun), puro cantonés.
- Control de velocidad mediante el parametro `speed` (>1 mas rapido).
- Control de tono mediante `pitch` (semitonos arriba/abajo) y `range` (movimiento de tono: 0,5 mas plano, 1,5 mas animado).
- Inferencia en runtime ONNX (`onnxruntime`), con salida WAV a 24 kHz mono.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.
- No soporta otros idiomas: el modelo rechaza ingles, malayo, mandarin y hokkien.

## Casos de uso

- Audiolibros y narracion en cantonés: el modelo convierte texto hanzi en discurso natural de voz masculina con velocidad y tono ajustables, adecuado para lectura de articulos o relatos en dialecto.
- Avisos y locuciones para comercios y transporte en Hong Kong: frases cortas del dia a dia (por ejemplo, avisos de horario o indicaciones) generan audio ligero (9 MB) que puede embeberse en aplicaciones o sistemas de megafonia.
- Accesibilidad y lectura de textos para personas con discapacidad visual: permite convertir articulos en cantonés a audio de forma local, sin depender de servicios en la nube.
- Aplicaciones de aprendizaje de idioma: con control de tono (`pitch`, `range`) y de velocidad, se pueden generar ejemplos para practicar tonos y pronunciacion.
- Prototipos y demos offline de TTS: al ser un ONNX int8 de 9 MB, se puede ejecutar en CPU o en dispositivos embebidos para pruebas de concepto de voz en cantonés.
- Juguetes o dispositivos interactivos con frases predefinidas: el bajo consumo de memoria permite integrar la sintesis en hardware con poca RAM, siempre que las frases sean cortas y en cantonés.
- Investigacion y desarrollo de TTS para lenguas de bajos recursos: sirve como referencia reproducible de destilacion de voz con un modelo profesor y filtrado automatico con ASR.

## Benchmarks y rendimiento

El autor publica evaluacion de calidad en el archivo `samples/bench_qc.json`, con 125 frases en cantonés mantenidas fuera del entrenamiento (never trained on), puntuadas por SenseVoice (idioma yue), con tasa de error de caracteres normalizada a chino simplificado:

| Metrica | Resultado |
|---|---|
| Error de caracteres mediano (125 frases held-out) | 0,15 |
| Frases con error ≤ 0,35 | 102 de 125 |
| Frases de 5 caracteres o menos (6 frases) | mediana 0,50 |
| Clips del profesor (referencia) | mediana 0,10 |

El autor advierte que parte del error se debe a variantes de homofonos escritas de forma distinta por el ASR (por ejemplo, 返/翻, 嘅/噶) y no a una mala pronunciacion. No se han publicado resultados de benchmarks estandar (como MMLU o HumanEval) porque el modelo es de sintesis de voz y no de generacion de texto.

## Requisitos de hardware

- VRAM o RAM estimada para inferencia: muy baja; el artefacto ONNX ocupa 9,27 MB en int8, por lo que cabe holgadamente en CPU, en Raspberry Pi y en cualquier dispositivo con pocos cientos de MB de memoria.
- GPU recomendadas: innecesaria; puede ejecutarse en CPU con `onnxruntime`. Cualquier GPU consumer (por ejemplo, RTX 3090 o 4090) es sobrada, aunque no aporta ventaja significativa dada la carga.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual.
- Opciones de despliegue: `onnxruntime` en Python; el script `synth.py` documentado permite generar audio desde linea de comandos. No se mencionan vLLM, TGI ni llama.cpp (no aplican a un modelo ONNX de TTS); la ejecucion es local con ONNX Runtime.
- Latencia y throughput estimados: no disponibles; no se publican mediciones de tiempo de inferencia ni de RTF (real-time factor).

## Comparativa con modelos similares

| Modelo | Tamano | Idioma | Licencia | Notas |
|---|---|---|---|---|
| kuih-tts-yiklung-cantonese-9mb-v0.1 (este) | ~9,27 MB int8 ONNX | Cantonés | cc-by-4.0 (card), derechos de audio del profesor CC BY-NC | Voz masculina concreta, control de tono y velocidad |
| Yiklun (rojak) | No disponible | Mezcla de idiomas (cantonés, ingles, malayo) | No disponible | Mencionado por el autor para frases mixtas |
| Yiklung (hokkien) | No disponible | Hokkien | No disponible | Voz alternativa del mismo autor |
| Voz Koeling / Yeeling HK (Suarify) | No disponible | Cantonés | cc-by-4.0 (card) | Otra voz del mismo proyecto, no comparable en detalle |

No se dispone de datos comparativos de rendimiento (métricas de error, latencia o MOS) con alternativas de otros autores. Se indica "no disponible" para el resto de la comparativa.

## Limitaciones y advertencias

- Solo habla cantonés: no genera ingles, malayo, mandarin ni hokkien; usar otras voces de la familia Yiklun para esos idiomas.
- Frases de 5 caracteres o menos son notablemente mas debiles (mediana de error 0,50 frente a 0,15 general), por lo que no es fiable para ordenes muy cortas.
- Parte del error de caracteres se debe a variantes homofonas escritas de manera diferente por el ASR; la calidad percibida por oido no fue verificada por el autor ("Not yet ear-checked by the owner").
- Riesgo de derechos: la model card declara CC BY 4.0, pero el audio del profesor `k2-fsa/OmniVoice` tiene pesos CC BY-NC y la plataforma TTSFree4U clasifica esta voz como no comercial; conviene verificar antes de cualquier uso comercial o publicitario.
- El diccionario jyutping deriva de ToJyutping con un mapa OpenCC s2hk y su licencia aguas arriba no esta declarada, lo que anade incertidumbre legal.
- El repositorio es un espejo de terceros: el autor no es el creador del modelo y los derechos quedan en Suarify; no se añaden mejoras ni correcciones.
- No hay garantia de soporte ni mantenimiento; las descargas y likes son 0 y la fecha de creacion es reciente (2026-12-28).
- Al ser un modelo TTS puro, no cuenta con ventana de contexto por conversacion, tool calling ni capacidades de razonamiento; integrarlo en un chatbot exigira orquestacion externa.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/ttsfree/mirror-suarify-kuih-tts-yiklung-cantonese-9mb-v0.1
- Repositorio de origen: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-9mb-v0.1
- Plataforma TTSFree4U: https://ttsfree4u.vercel.app
- Corpus de entrenamiento: https://huggingface.co/datasets/leeduckgo/cantonese-life-scenarios-corpus
- Modelo profesor: https://huggingface.co/k2-fsa/OmniVoice
- Modelo de verificacion ASR: https://huggingface.co/iic/SenseVoiceSmall
- Proyecto frontend Kuih TTS (Apache-2.0): https://www.npmjs.com/package/@suarify/kuih-tts
