# Suarify/kuih-tts-yiklung-cantonese-1mb-fast-0.1

## Resumen
Kuih TTS Yiklung Cantonese 1MB Fast 0.1 es un modelo de sintesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify, especializado exclusivamente en cantonés (codigo de idioma `yue`). El modelo genera audio mono a 24 kHz a partir de texto en chino, ya sea en caracteres simplificados o tradicionales, y esta disenado para ser extremadamente compacto: el grafo ONNX ocupa 987.449 bytes (aproximadamente 1 MB), lo que lo hace apto para despliegues con restricciones severas de almacenamiento o memoria.

El modelo deriva de Yiklung Cantonese 1 MB v0.1 (paso de decodificador 1.200), que a su vez se adapto del modelo original de 9 MB de Suarify. La variante Fast 0.1 mantiene los pesos del hablante pero sustituye el banco armonico explicito por una suma en forma cerrada, precalcula la normalizacion de solapamiento (overlap normalization) y simplifica la interpolacion del limitador. Se trata de una optimizacion de inferencia, no de un reentrenamiento: el numero de version de Fast es independiente de la version de entrenamiento.

Su relevancia radica en que demuestra que es posible producir voz sintetica en cantonés con un peso de inferencia de menos de 1 MB, lo que abre la puerta a TTS embebido en navegadores, dispositivos de bajo coste o entornos sin GPU. El repositorio no incluye runtime ni recursos de pronunciacion, que deben descargarse aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal de sintesis de voz en formato ONNX; no se especifica la topologia interna (no disponible) |
| Parametros totales | no disponible (grafo ONNX de 987.449 bytes) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (sintesis text-to-speech, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | cantonés (`yue`), con entrada en chino tradicional o simplificado |
| Licencia | no disponible |
| Formato de pesos | ONNX (`kuih-tts-yiklung-cantonese-1mb-fast-0.1.onnx`) |
| Frecuencia de muestreo | 24 kHz, mono |
| Libreria | ONNX |

## Arquitectura y entrenamiento
La informacion disponible indica que el modelo es un grafo ONNX de 987.449 bytes que toma texto en chino y produce audio mono a 24 kHz. La model card no describe la topologia interna (si es un modelo acustico seguido de vocoder, un modelo end-to-end o una arquitectura concreta tipo loro o similar), por lo que la arquitectura interna debe considerarse no disponible. Lo que si se documenta es que la variante Fast 0.1 parte de Yiklung Cantonese 1 MB v0.1 (decoder step 1.200), adaptado del modelo de 9 MB de Suarify, y aplica tres optimizaciones: reemplazo del banco armonico explicito por una suma de forma cerrada, precalculo de la normalizacion de solapamiento y simplificacion de la interpolacion del limitador.

El proceso de entrenamiento documentado incluye audio del profesor generado con OmniVoice (`k2-fsa/OmniVoice`), un modelo de verificacion SenseVoiceSmall (FunAudioLLM) para control de calidad, y texto de entrenamiento procedente del corpus `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0). La conversion de pronunciacion a jyutping se realizo con ToJyutping y la conversion de escritura con OpenCC. No se informa sobre el numero de tokens, horas de audio, uso de RLHF o DPO, ni sobre la tecnica de destilacion concreta (aunque la mencion al "teacher audio" sugiere destilacion desde un modelo profesor).

La validacion publicada consiste en 60 comprobaciones de sintesis que produjeron salidas finitas, no silenciosas y por debajo de escala completa, con longitudes de demo coincidentes con la fuente compacta. La propia model card aclara que estas comprobaciones no establecen precision de pronunciacion, equivalencia perceptiva ni velocidad especifica por dispositivo.

## Capacidades
- Sintesis de voz (text-to-speech) en cantonés a partir de texto en chino tradicional o simplificado.
- Salida de audio mono a 24 kHz.
- Control de tono (pitch) en semitonos, rango de variacion de tono (pitch range) y velocidad de lectura mediante parametros de sintesis (`--pitch`, `--range`, `--speed`).
- Conversion automatica de texto a jyutping para guiar la pronunciacion (ToJyutping) y de sistema de escritura (OpenCC).
- Inferencia en local mediante script Python propio (`synth.py`) una vez descargado el repositorio completo.
- Demo de navegador con manejo de streaming separado (mencionado en la model card, sin detalle de implementacion).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio de entrada ni generacion de texto.

## Casos de uso
- Sintesis de voz embebida en navegador: el grafo de menos de 1 MB permite cargar el modelo en cliente web sin depender de un servicio remoto, util para lectura de contenidos en cantonés en paginas web o aplicaciones hibridas.
- Dispositivos de bajo coste: sistemas embebidos con almacenamiento y memoria limitados (IoT, altavoces inteligentes economicos o kioscos) pueden alojar el modelo y sintetizar avisos en cantonés sin GPU.
- Aplicaciones de accesibilidad: lectura en voz alta de textos en chino (tradicional o simplificado) para personas con discapacidad visual u otras necesidades, aprovechando la conversion automatica de sistema de escritura.
- Aprendizaje de idiomas: generacion de locuciones en cantonés con control de velocidad y tono para practicar pronunciacion o crear materiales de escucha.
- Prototipado rapido de asistentes conversacionales en cantonés: su tamano minimo facilita integrar una capa de voz en demos y pruebas de concepto sin infraestructura dedicada.
- Generacion de avisos o locuciones dinamicas en locales y servicios de atencion presencial en Hong Kong y Guangdong: sintesis a demanda de mensajes como colas, turnos o indicaciones con un coste de almacenamiento minimo.
- Integracion en pipelines de datos: generacion masiva de muestras de audio sintetico en cantonés para aumentar corpus de entrenamiento o validar sistemas de reconocimiento de voz.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas documentadas son de validacion tecnica: 60 comprobaciones de sintesis con salidas finitas, no silenciosas y por debajo de escala completa, y coincidencia de duracion entre las demos y la fuente compacta. No se han publicado MOS, WER de intelligibilidad, ni comparativas perceptuales.

## Requisitos de hardware
- VRAM estimada: no disponible. El grafo ONNX pesa 987.449 bytes, pero el runtime y los recursos de pronunciacion requieren almacenamiento adicional no cuantificado en la informacion disponible.
- GPU recomendadas: no disponible; el modelo no documenta requisitos de GPU.
- Compatibilidad con GPU de consumo: presumiblemente si, dado el tamano diminuto del grafo, pero no se especifica un modelo concreto de GPU verificado.
- Opciones de despliegue: ONNX Runtime (libreria declarada `onnx`), inferencia local con `synth.py` y demo de navegador mencionada en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicable a TTS de este tipo en la informacion disponible).
- Latencia y throughput: no disponible. La model card advierte que no se establece la velocidad especifica por dispositivo.

## Comparativa con modelos similares
| Modelo | Parametros | Formato | Idioma | Licencia | Observaciones |
|---|---|---|---|---|---|
| Kuih TTS Yiklung Cantonese 1MB Fast 0.1 | no disponible (grafo ONNX de 987.449 bytes) | ONNX | cantonés (yue) | no disponible | Variante optimizada del modelo de 1 MB v0.1 |
| Kuih TTS Yiklung Cantonese 1 MB v0.1 | no disponible | no disponible | cantonés (yue) | no disponible | Modelo base declarado en la ficha |
| Kuih TTS Yiklung Cantonese 9 MB v0.1 | no disponible | no disponible | cantonés (yue) | no disponible | Fuente original de la que se adapto el de 1 MB |

No se dispone de datos comparativos de terceros (por ejemplo, otros sistemas TTS en cantonés) en la informacion proporcionada. La comparativa detallada con modelos de otros autores queda como no disponible.

## Limitaciones y advertencias
- El modelo esta restringido a cantonés (`yue`); no se ha documentado soporte para mandarin, ingles u otros idiomas.
- La model card advierte explicitamente de que las comprobaciones de validacion no establecen precision de pronunciacion, equivalencia perceptiva ni velocidad especifica por dispositivo; la calidad de la sintesis no esta cuantificada.
- La licencia no esta declarada en la informacion disponible, lo que impide confirmar las condiciones de uso comercial; debe verificarse antes de cualquier despliegue en produccion.
- El repositorio tiene un tamano registrado de 0.0 GB y no incluye runtime ni recursos de pronunciacion, que requieren almacenamiento adicional; sin esos recursos el modelo no funciona.
- El modelo se deriva de audio generado por un modelo profesor (OmniVoice) y texto de un corpus externo (CC-BY-4.0); las obligaciones derivadas de esas fuentes deben revisarse.
- No se han publicado benchmarks objetivos (MOS, WER); el riesgo de artefactos acusticos o errores de prosodia en frases no vistas es desconocido.
- Riesgo de alucinacion no aplicable en sentido textual, pero si puede haber errores de pronunciacion o de conversion de sistema de escritura derivados de ToJyutping y OpenCC.
- El modelo apenas tiene traccion en la plataforma (0 descargas, 0 likes en el momento de la consulta) y cuenta con poca documentacion tecnica, lo que dificulta evaluar su robustez.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-1mb-fast-0.1
- Modelo fuente de 9 MB: https://huggingface.co/Suarify/kuih-tts-yiklung-cantonese-9mb-v0.1
- Corpus de texto de entrenamiento: `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0)
- Profesor de audio: `k2-fsa/OmniVoice`
- Verificador: SenseVoiceSmall (FunAudioLLM)
- Herramientas de pronunciacion y conversion: ToJyutping, OpenCC
- Archivos del repositorio: `kuih-tts-yiklung-cantonese-1mb-fast-0.1.onnx`, `samples/preview.wav`, `samples/comparison.wav`, `validation.json`, `synth.py`, `requirements.txt`
