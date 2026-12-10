# Suarify/kucing-tts-gary-0.2

## Resumen

Kucing TTS: Gary es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify, un proyecto independiente. Se trata de una voz concreta dentro de la serie Kucing TTS, descrita por el autor como andrógina y con una frecuencia fundamental (F0) natural más alta que la media de la serie. El modelo resuelve el problema de generar habla en malayo de forma extremadamente ligera: todo el sistema cabe en un único archivo ONNX de 8,46 MB y puede ejecutarse en un navegador mediante WebGPU o WASM, o en un solo hilo de CPU en Node.js y Python.

La arquitectura es un decodificador estilo source-filter (denominado Paradee-style por el autor) con pesos int8 y constantes fp16, entrenado sobre audio profesor en malayo clonado con Chatterbox. El front-end de texto es un sistema G2P basado en reglas específico para malayo. Con aproximadamente 7,9 millones de pesos, está muy lejos de los grandes modelos TTS neuronales, lo que lo sitúa en la categoría de TTS ultraligero orientado a despliegue en el borde.

Su relevancia actual radica en la combinación de tamaño mínimo, licencia Apache-2.0 y capacidad de ejecución en el navegador sin infraestructura GPU dedicada. No obstante, el propio autor advierte que no es calidad de estudio y publica métricas de CER con Whisper que reflejan un rendimiento moderado (CER medio del 24,97 % en frases retenidas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador source-filter estilo Paradee (TTS), front-end G2P basado en reglas para malayo |
| Parametros totales | Aproximadamente 7,9 M (7.795.388 pesos int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el texto largo se fragmenta en trozos) |
| Tipos de cuantizacion | int8 en pesos, fp16 en constantes; archivo `onnx/model_quantized.onnx` |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (un archivo por voz); repo completo de unos 8,7 MB con G2P, configuración y código de inferencia |

## Arquitectura y entrenamiento

El modelo es un decodificador TTS de tipo source-filter, descrito por el autor como "Paradee-style source-filter head", entrenado sobre audio profesor en malayo clonado mediante Chatterbox. La parte de texto utiliza el G2P basado en reglas del propio proyecto Suarify, sin modelo neuronal de normalización textual. Los pesos se almacenan en int8 con constantes en fp16 y las bases DFT se generan en tiempo de ejecución, lo que contribuye al tamaño reducido del artefacto.

La versión 0.2 introduce un grafo seguro para WebGPU: elimina operaciones en float64 y limita los límites de slice a int64. Los pesos no cambiaron respecto a la versión 0.1. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (en TTS no serían el mecanismo habitual, pero no se confirma). El autor indica que del proyecto Kitten TTS solo se tomó audio de referencia sintetizado a partir de su vector de voz pico-en (Apache-2.0), sin incluir pesos, código ni vectores de voz de Kitten.

## Capacidades

- Síntesis de voz en malayo a partir de texto, con salida float32 a 24 kHz.
- Ejecución en navegador mediante WebGPU o WASM, y en Node.js o Python sobre un solo hilo de CPU con ONNX Runtime.
- Voz concreta "Gary": timbre andrógino con F0 natural más alta.
- Integración mediante API Python (`Kucing.from_pretrained`) y paquete JavaScript (`@suarify/kucing-tts` con función `speak`).
- Fragmentación automática de texto largo (con posible cambio de ritmo, según el autor).
- No se documentan tool calling, function calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de contenido web en malayo dentro del navegador: al ejecutarse en WebGPU o WASM y pesar 8,46 MB, puede integrarse en una página para leer artículos o avisos sin enviar texto a un servidor.
- Asistentes de voz locales en malayo para aplicaciones de escritorio o móviles: el modelo corre en un solo hilo de CPU a unas 24 veces tiempo real con ONNX Runtime, lo que permite respuestas habladas en tiempo real sin GPU.
- Accesibilidad para personas con discapacidad visual: lectura de interfaces y documentos en malayo en dispositivos de gama baja, dado el reducido consumo de recursos.
- Prototipado rápido de productos de voz: la licencia Apache-2.0 y el tamaño del repo (unos 8,7 MB) facilitan incluirlo en contenedores ligeros, funciones serverless o entornos de CI para pruebas de regresión de audio.
- Generación de avisos y anuncios pregrabados en malayo: para sistemas de megafonía, paneles informativos o mensajes automatizados donde la calidad de estudio no es requisito y prima la latencia y el coste.
- Educación y aprendizaje de malayo: reproducción de frases de ejemplo con una voz sintética clara, útil en aplicaciones de vocabulario o pronunciación, advirtiendo siempre que el habla es sintética.

## Benchmarks y rendimiento

Medido con Whisper large-v3 sobre 40 frases en malayo retenidas (no usadas en entrenamiento), solo para la voz Gary:

| Metrica | Gary (alumno) | Profesor (referencia) |
|---|---|---|
| CER medio | 24,97 % | 12,01 % |
| CER mediana | 19,55 % | 4,13 % |

El autor señala que se trata de CER, no WER, y que la transcripción de Whisper es un proxy imperfecto de la escucha humana; además, el tono agudo andrógino resulta más difícil para Whisper, por lo que recomienda la escucha como criterio principal de calidad. En velocidad, medido sobre la voz Elena y no por voz: aproximadamente 24 veces tiempo real en un hilo de CPU (ONNX Runtime) y unas 4,4 veces en el navegador con WASM. No se midieron UTMOS ni pruebas de escucha humana.

## Requisitos de hardware

- VRAM estimada: no aplica en la práctica; el modelo pesa 8,46 MB y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte WebGPU puede acelerar la inferencia en navegador. No se documentan requisitos para A100, H100 o RTX 4090 porque el modelo no está pensado para ellas.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU; el modo de referencia es CPU de un solo hilo.
- Opciones de despliegue: ONNX Runtime (Python y Node.js), navegador con WebGPU o WASM, paquete `@suarify/kucing-tts`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 24x tiempo real en un hilo de CPU y 4,4x en navegador con WASM (medido sobre otra voz de la serie).

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables de otros modelos TTS ligeros en malayo en la información proporcionada. A continuación se comparan características estructurales con alternativas genéricas de la categoría, marcando los datos no disponibles:

| Modelo | Parametros | Contexto | Licencia | Ejecucion en navegador | Idiomas |
|---|---|---|---|---|---|
| Kucing TTS: Gary 0.2 | ~7,9 M | no disponible | Apache-2.0 | Si (WebGPU/WASM) | Malayo |
| Kitten TTS (pico-en) | no disponible | no disponible | Apache-2.0 | no disponible | Ingles |
| Piper TTS | no disponible | no disponible | MIT (segun version) | Parcial | Multiples |
| Coqui TTS | no disponible | no disponible | MPL-2.0 (segun modelo) | No | Multiples |

Los datos de rendimiento de los modelos alternativos no están disponibles en la información consultada, por lo que no se ofrece comparación cuantitativa.

## Limitaciones y advertencias

- Calidad no de estudio: el propio autor lo indica; el CER medio del 24,97 % con Whisper refleja errores de pronunciación notables.
- Nombres propios, acrónimos y préstamos del inglés pueden pronunciarse mal debido al G2P basado en reglas.
- No hay puntuación publicada de code-switching (mezcla de malayo e inglés).
- El texto largo se fragmenta, lo que puede alterar el ritmo de la locución.
- El tono agudo andrógino penaliza la transcripción automática; la evaluación con Whisper puede infravalorar la inteligibilidad percibida.
- Riesgo de alucinación no aplica en el sentido de texto generado, pero sí puede producirse una pronunciación incorrecta o una entonación inadecuada en frases ambiguas.
- Licencia Apache-2.0 permite uso comercial, pero se debe indicar que el habla es sintética al utilizarlo, según pide el autor.
- El modelo es un producto independiente de Suarify, no afiliado ni respaldado por los autores de Kitten TTS; conviene revisar el archivo `NOTICE` para créditos de modelo base y datos.
- Solo soporta malayo; no se documentan otros idiomas.
- No se han publicado resultados de UTMOS ni pruebas de escucha humana, lo que limita la evaluación objetiva de la calidad perceptual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-gary-0.2
- Demo en navegador: https://huggingface.co/spaces/Suarify/kucing-tts-web
- Paquete JavaScript: `@suarify/kucing-tts` (referenciado en la model card, sin URL directa disponible)
- No se han encontrado en la información proporcionada papers, blogs ni repositorios adicionales.
