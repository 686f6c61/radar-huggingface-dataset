# Suarify/kuih-tts-yiklung-cantonese-1mb-fast-0.1

## Resumen

Kuih TTS Yiklung Cantonese 1MB Fast 0.1 es un modelo de síntesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify, especializado exclusivamente en cantonés (código de idioma `yue`). Se trata de una versión optimizada del modelo Yiklung Cantonese 1 MB v0.1 (paso de decodificador 1.200), que a su vez deriva del modelo fuente de 9 MB de la misma familia. El grafo "Fast" conserva los pesos del hablante pero sustituye el banco armónico explícito por una suma en forma cerrada, precalcula la normalización de solapamiento y simplifica la interpolación del limitador.

El archivo ONNX ocupa 987.449 bytes (aproximadamente 1 MB) y genera audio mono a 24 kHz. El modelo acepta entrada en chino tradicional o simplificado y está pensado para despliegues ligeros donde el tamaño del artefacto y la portabilidad del runtime son prioritarios. Su relevancia radica en ser un TTS de cantonés extremadamente compacto con licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales sobre los pesos y el código del runtime (salvo las licencias de fuentes declaradas).

La validación publicada por el autor comprende 60 comprobaciones de síntesis que verifican salida finita, no silenciosa y por debajo de escala completa, pero no establecen precisión de pronunciación ni equivalencia perceptiva con el modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (grafo ONNX de TTS con banco armónico sustituido por suma en forma cerrada) |
| Parametros totales | No disponible (artefacto ONNX de 987.449 bytes; el modelo base declara "1 MB") |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS; sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | No disponible (distribucion unicamente en ONNX) |
| Idiomas soportados | Cantonés (`yue`), con entrada en chino tradicional o simplificado |
| Licencia | Apache-2.0 (con licencias upstream declaradas: CC-BY-4.0 para el corpus de entrenamiento) |
| Formato de pesos | ONNX (`kuih-tts-yiklung-cantonese-1mb-fast-0.1.onnx`) |

## Arquitectura y entrenamiento

El modelo es un TTS en formato ONNX derivado de Yiklung Cantonese 1 MB v0.1 (paso de decodificador 1.200), adaptado del modelo fuente de 9 MB (`Suarify/kuih-tts-yiklung-cantonese-9mb-v0.1`). La variante Fast introduce tres cambios respecto al grafo compacto original: reemplaza el banco armónico explícito por una suma en forma cerrada, precalcula la normalización de solapamiento y simplifica la interpolación del limitador. El número de versión Fast es independiente de la versión de entrenamiento del modelo base. La arquitectura interna concreta (tipo de red, número de capas, dimensión de embeddings) no se detalla en la información disponible.

El entrenamiento empleó audio del profesor OmniVoice (`k2-fsa/OmniVoice`), con `SenseVoiceSmall` de FunAudioLLM como comprobador, y texto procedente del corpus Multi-purpose Cantonese life-scenarios (`leeduckgo/cantonese-life-scenarios-corpus`, licencia CC-BY-4.0). El procesamiento fonético se realizó con ToJyutping y la conversión de escritura con OpenCC. No se indica si hubo fases de RLHF o DPO.

## Capacidades

- Síntesis de voz en cantonés a 24 kHz, mono, con entrada en chino tradicional o simplificado.
- Control de prosodia mediante parámetros de tono (`--pitch`, en semitonos), rango de movimiento tonal (`--range`) y velocidad (`--speed`).
- Exportación en formato ONNX, lo que permite ejecución en runtimes compatibles con ONNX sin dependencias de frameworks de entrenamiento.
- Reproducción local mediante el script `synth.py` incluido en el repositorio.
- Demo en navegador con gestión de streaming independiente (según indica la model card).
- No se declaran capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Síntesis de voz para aplicaciones en cantonés en dispositivos con recursos limitados: el artefacto ONNX de menos de 1 MB permite integrar el TTS en móviles, navegadores o sistemas embebidos sin ocupar espacio significativo de almacenamiento.
- Generación de avisos y locuciones cortas en chino tradicional o simplificado: el modelo acepta ambos sistemas de escritura, lo que cubre audiencias de Hong Kong, Macao y comunidades cantonoparlantes de China continental.
- Pruebas de concepto de asistentes de voz en cantonés: el runtime `synth.py` y los parámetros de tono, rango y velocidad permiten ajustar la locución sin reentrenar el modelo.
- Integración en el pipeline `kuih-tts` de Suarify: el repositorio GitHub incluye las dependencias y el código de ejecución necesarios para desplegar el modelo junto con el resto de voces de la familia.
- Prototipado de interfaces de accesibilidad para personas con discapacidad visual en entornos cantoneses, donde un TTS ligero reduce la huella de la aplicación.
- Evaluación comparativa frente al modelo fuente de 9 MB: los archivos `samples/preview.wav` y `samples/comparison.wav` (con pares que reproducen primero el compacto y luego el Fast) y `validation.json` permiten verificar longitud y hashes antes de adoptarlo en producción.
- Fines de investigación en TTS de bajo consumo: la variante Fast documenta una optimización concreta (suma en forma cerrada del banco armónico, normalización precalculada, limitador simplificado) que puede servir como referencia para reducir el coste computacional de decodificadores armónicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica que las 60 comprobaciones de síntesis produjeron salida finita, no silenciosa y por debajo de escala completa, y que las longitudes de demo coincidían con el modelo compacto fuente. El autor advierte explícitamente de que estas comprobaciones no establecen precisión de pronunciación, equivalencia perceptiva ni velocidad específica por dispositivo.

## Requisitos de hardware

- El artefacto ONNX ocupa 987.449 bytes; los requisitos exactos de VRAM/RAM para inferencia no se especifican en la información disponible.
- Al ser un modelo de aproximadamente 1 MB, es previsible que quepa en GPU de consumo (la VRAM real depende del runtime ONNX y de la carga del grafo, no solo del tamaño del archivo). No se indican GPUs concretas recomendadas.
- Opciones de despliegue: ONNX Runtime (implícito por el formato de pesos) y el script `synth.py` del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (son entornos para LLM, no para TTS).
- El runtime y los recursos de pronunciación requieren almacenamiento adicional más allá del archivo ONNX.
- Latencia y throughput: no disponibles. La model card advierte de que la validación no establece velocidad específica por dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yiklung Cantonese 1MB Fast 0.1 (este) | No disponible (~1 MB ONNX) | No aplica (TTS) | ONNX | Apache-2.0 | Público en Hugging Face |
| Kuih TTS Yiklung Cantonese 1 MB v0.1 | No disponible | No aplica (TTS) | No disponible | No disponible | No disponible |
| Kuih TTS Yiklung Cantonese 9 MB v0.1 (`Suarify/kuih-tts-yiklung-cantonese-9mb-v0.1`) | No disponible (9 MB) | No aplica (TTS) | No disponible | No disponible en la información | Público en Hugging Face (referenciado) |

No se dispone en la información proporcionada de resultados comparativos de rendimiento, calidad de pronunciación ni latencia entre estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. El modelo está entrenado sobre un corpus específico de escenarios vitales en cantonés (CC-BY-4.0), por lo que su cobertura puede sesgarse hacia ese dominio.
- Riesgo de alucinación: no aplica al ser un modelo TTS, pero la precisión de pronunciación no está verificada: la validación de 60 pruebas no cubre la corrección fonética.
- Limitaciones de idioma: únicamente cantonés (`yue`), con entrada en chino tradicional o simplificado. No se declara soporte para mandarín ni otros dialectos.
- Restricciones de licencia: los pesos y el código del runtime se publican bajo Apache-2.0 (uso comercial y no comercial permitido), pero la model card advierte de que existen licencias upstream declaradas, como CC BY-SA 4.0 (Wiktionary o léxicos de hokkien) o CC BY 4.0 (fuentes en cantonés). Los términos completos están en `LICENSE` y `NOTICE` del repositorio `suarify/kuih-tts`.
- Caveats para producción: el tamaño del archivo ONNX no incluye el runtime ni los recursos de pronunciación; la equivalencia perceptiva con el modelo fuente no está establecida; la velocidad depende del dispositivo y no está medida. El repositorio reporta 0 descargas y 0 likes en la información proporcionada, y es de creación reciente (24 de diciembre de 2026).
- El número de versión Fast (0.1) es independiente de la versión de entrenamiento del modelo base; conviene no confundirlos al gestionar dependencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-1mb-fast-0.1
- Modelo fuente de 9 MB: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-9mb-v0.1
- Repositorio GitHub `suarify/kuih-tts`: https://github.com/suarify/kuih-tts
- Audio del profesor OmniVoice: https://huggingface.co/k2-fsa/OmniVoice
- Corpus de entrenamiento: https://huggingface.co/datasets/leeduckgo/cantonese-life-scenarios-corpus
- Proyecto SenseVoiceSmall (FunAudioLLM): no se proporciona URL directa en la información disponible.
- Archivo de pesos ONNX: `kuih-tts-yiklung-cantonese-1mb-fast-0.1.onnx` (en el repositorio del modelo)
- Muestras de audio: `samples/preview.wav` y `samples/comparison.wav` (en el repositorio del modelo)
- Validación: `validation.json` (en el repositorio del modelo)
