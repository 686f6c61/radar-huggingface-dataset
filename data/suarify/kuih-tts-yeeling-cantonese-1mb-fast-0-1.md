# Suarify/kuih-tts-yeeling-cantonese-1mb-fast-0.1

## Resumen
Yeeling Cantonese Kuih TTS 1MB Fast 0.1 es un modelo de sintesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify, especializado exclusivamente en el cantonés (codigo de idioma `yue`). Su grafo ONNX ocupa 987.449 bytes (aproximadamente 1 MB) y genera audio mono a 24 kHz a partir de texto en chino tradicional o simplificado. Se trata de una adaptacion optimizada del modelo Yeeling Cantonese 1 MB v0.2 (paso de decodificador 1.500), que a su vez deriva de una fuente de 9 MB.

La relevancia de este modelo radica en su huella extremadamente reducida: el fichero de pesos ONNX cabe en menos de 1 MB, lo que lo hace apto para entornos con restricciones severas de almacenamiento o memoria, como dispositivos embebidos o aplicaciones web en el navegador. La version "Fast" sustituye el banco armonico explicito por una suma en forma cerrada, precalcula la normalizacion de solapamiento y simplifica la interpolacion del limitador. No obstante, el runtime y los recursos de pronunciacion requieren almacenamiento adicional.

El modelo fue entrenado durante 1.500 pasos de decodificador sobre el corpus `leeduckgo/cantonese-life-scenarios-corpus` (licencia CC-BY-4.0), usando audio del profesor OmniVoice (`k2-fsa/OmniVoice`) y SenseVoiceSmall (FunAudioLLM) como modelo de comprobacion. No se especifica la arquitectura interna completa, los parametros totales ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX; sintesis de voz neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX de 987.449 bytes) |
| Idiomas soportados | `yue` (cantonés), entrada en chino tradicional o simplificado |
| Licencia | no disponible |
| Formato de pesos | ONNX (`kuih-tts-yeeling-cantonese-1mb-fast-0.1.onnx`) |
| Frecuencia de salida | 24 kHz, mono |
| Libreria | ONNX |

## Arquitectura y entrenamiento
La model card indica que el modelo esta construido sobre Yeeling Cantonese 1 MB v0.2, paso de decodificador 1.500, adaptado de una fuente de 9 MB. La variante "Fast 0.1" mantiene los pesos del hablante y aplica optimizaciones concretas: sustituye el banco armonico explicito por una suma en forma cerrada, precalcula la normalizacion de solapamiento y simplifica la interpolacion del limitador. El numero de version "Fast" es independiente de la version de entrenamiento. No se detalla el tipo de arquitectura base (transformer, VITS, difusion, etc.) ni el numero de parametros.

El entrenamiento empleo el corpus `leeduckgo/cantonese-life-scenarios-corpus` (licencia CC-BY-4.0), con audio del profesor OmniVoice (`k2-fsa/OmniVoice`) y verificacion mediante SenseVoiceSmall (FunAudioLLM). Para la conversion a jyutping se uso ToJyutping y para la conversion de escritura, OpenCC. Se completaron 1.500 pasos de decodificador; la perdida de validacion corresponde al error cuadratico medio normalizado de caracteristicas del decodificador sobre ventanas retenidas seleccionadas. La model card advierte que el proxy de tono (diferencias medianas absolutas de tono en semitonos en tramos sonoros tras normalizacion temporal lineal) no puede establecer la correccion tonal del cantonés ni la naturalidad percibida. No se documenta uso de RLHF ni DPO.

## Capacidades
- Sintesis de voz en cantonés (`yue`) a partir de texto en chino tradicional o simplificado.
- Salida de audio mono a 24 kHz.
- Control de tono (pitch en semitonos), rango de movimiento tonal (`range`) y velocidad (`speed`).
- Inferencia mediante ONNX, con script `synth.py` en el repositorio.
- Capacidades de streaming gestionadas por la demo de navegador (segun la model card).
- No se declaran capacidades de vision, audio de entrada, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso
- Sintesis de voz en dispositivos embebidos: el fichero ONNX de menos de 1 MB permite integrar TTS en dispositivos con almacenamiento muy limitado, siempre que se sumen los recursos de runtime y pronunciacion.
- Aplicaciones web offline en navegador: el modelo puede cargarse como ONNX y usarse para leer texto en cantonés sin depender de servicios en la nube, util en interfaces de accesibilidad.
- Lectura de mensajes en cantonés: convertir contenido en chino tradicional o simplificado a audio en cantonés para aplicaciones de mensajeria o asistentes.
- Locuciones de bajo coste en sistemas de informacion: anuncios y prompts cortos con control de velocidad y tono.
- Prototipado de estudios de voz: el control de `pitch` y `range` facilita experimentos comparativos sobre prosodia en entornos de investigacion.
- Generacion de audios de demostracion y validacion: el repositorio incluye muestras (`samples/preview.wav`, `samples/comparison.wav`) y 60 comprobaciones de sintesis con salida finita y no silenciosa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye alguna validacion cualitativa y tecnica (60 comprobaciones de sintesis con salida finita, no silenciosa y por debajo del fondo de escala; longitudes de demo similares a la fuente compacta), pero no cifras de MMLU, MOS ni otros estandares de TTS. Se advierte explicitamente que estas comprobaciones no establecen precision de pronunciacion, equivalencia perceptiva ni velocidad especifica por dispositivo.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el peso ONNX ocupa 987.449 bytes, pero el runtime y los recursos de pronunciacion requieren almacenamiento adicional.
- GPU recomendadas: no disponibles; el uso de ONNX sugiere compatibilidad con ejecucion en CPU, GPU o entorno de navegador, pero no se especifica hardware.
- Cabe en GPU de consumo: no confirmado por la documentacion; por tamano de pesos es plausible, pero no hay datos oficiales.
- Opciones de despliegue: ejecucion local via `python synth.py` con `requirements.txt` (ONNX); demo de navegador con streaming; no se mencionan vLLM, llama.cpp, Ollama ni TGI (son incompatible con este tipo de modelo TTS).
- Latencia y throughput: no disponibles; la model card indica que la demo de navegador gestiona el streaming por separado.

## Comparativa con modelos similares

| Modelo | Idioma | Formato | Tamano de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yeeling Cantonese Kuih TTS 1MB Fast 0.1 | `yue` | ONNX | 987.449 bytes | no disponible | Hugging Face (Suarify) |
| Kuih TTS Yeeling Cantonese 9MB v0.1 | `yue` | no disponible | 9 MB (segun nombre) | no disponible | Hugging Face (Suarify) |
| OmniVoice (`k2-fsa/OmniVoice`, usado como profesor) | no disponible | no disponible | no disponible | no disponible | Hugging Face / k2-fsa |

No se dispone de datos de rendimiento comparativo. La comparativa se limita a tamano de artefacto y fuente; el modelo Fast deriva del 9 MB y de la version 1 MB v0.2.

## Limitaciones y advertencias
- Exclusivo de cantonés: no soporta otros idiomas; la entrada debe ser chino tradicional o simplificado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de produccion.
- El fichero ONNX no es suficiente por si solo: se necesitan runtime y recursos de pronunciacion, con almacenamiento adicional.
- Validacion limitada: las 60 comprobaciones de sintesis no garantizan precision de pronunciacion, equivalencia perceptiva ni velocidad por dispositivo.
- Tono y naturalidad: la model card advierte que el proxy de tono no establece la correccion tonal del cantonés ni la naturalidad percibida.
- Repositorio recien creado (0 descargas y 0 likes en el momento de la consulta) y con documentacion parcial (sin parametros, arquitectura ni licencia), lo que incrementa el riesgo de uso en produccion sin evaluacion adicional.
- Riesgo de alucinacion en la transcripcion a jyutping: la model card no documenta tasas de error de pronunciacion.

## Enlaces
- [Hugging Face: Suarify/kuih-tts-yeeling-cantonese-1mb-fast-0.1](https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-1mb-fast-0.1)
- [Fuente 9 MB: Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1](https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1)
- Corpus de entrenamiento: `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0)
- Profesor de audio: `k2-fsa/OmniVoice`
- Modelo de comprobacion: SenseVoiceSmall (FunAudioLLM)
- Fichero de pesos: `kuih-tts-yeeling-cantonese-1mb-fast-0.1.onnx`
- Muestras: `samples/preview.wav`, `samples/comparison.wav`
- Validacion: `validation.json`
