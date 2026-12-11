# Phoonnx/vocoders-tr-common-voice-hifigan

## Resumen

Vocoder HiFi-GAN empaquetado en formato ONNX por Phoonnx a partir de los pesos originales de Coqui TTS (release v0.6.1). No es un modelo de lenguaje ni un TTS completo: es la etapa final de sintesis que convierte espectrogramas mel en formas de onda de audio. Su funcion es, por tanto, reconstruir la senal acustica a partir de la representacion espectral generada por un modelo acustico previo, en este caso el modelo GlowTTS de Coqui entrenado sobre Common Voice en turco.

El modelo esta pensado para integrarse en la libreria phoonnx, que lo descarga automaticamente cuando se usa la voz `coqui-tr-common-voice-glow-tts`. El repositorio es pequeno (0,1 GB), lo que refleja el tamano tipico de un generador HiFi-GAN frente a los modelos acusticos o los TTS neuronales completos. La relevancia practica esta en que permite ejecutar un pipeline TTS turco de extremo a extremo en ONNX sin depender del framework original de Coqui.

La licencia es MIT segun la lista de modelos de Coqui TTS, lo que facilita su uso comercial, aunque conviene verificar la procedencia de los datos de Common Voice (CC0 en su mayoria) si se redistribuye el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HiFi-GAN (vocoder generativo adversario) empaquetado en ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio) |
| Tipos de cuantizacion | ONNX (pesos del repo en formato ONNX; no se detallan variantes) |
| Idiomas soportados | turco (tr-TR) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

HiFi-GAN es un vocoder neuronal que emplea un generador convolucional con upsampling progresivo y discriminadores multiperiodo y multiescala durante el entrenamiento adversario. Convierte espectrogramas mel en audio a 22,05 kHz (configuracion habitual de los vocoders de Coqui TTS v0.6.1), aunque la model card no explicita la frecuencia de muestreo exacta. El entrenamiento original lo realizo Coqui sobre el corpus Common Voice en turco, y los pesos se distribuyen en el paquete `vocoder_models--tr--common-voice--hifigan.zip`.

Phoonnx no reentrena ni modifica la arquitectura: solo exporta y empaqueta los pesos para su ejecucion con ONNX Runtime. No hay informacion en la model card sobre numero de tokens de audio, composicion exacta del dataset, ni sobre tecnicas de refinamiento adicionales (fine-tuning perceptual, RLHF, etc.). Tampoco se documentan innovaciones especificas mas alla de las propias de HiFi-GAN (generador con bloques residuales y discriminadores multiperiodo).

## Capacidades

- Sintesis de forma de onda a partir de espectrogramas mel (vocoder).
- Integracion nativa con el pipeline TTS de phoonnx para la voz turca `coqui-tr-common-voice-glow-tts`.
- Ejecucion en ONNX Runtime, lo que permite despliegue en Python y en el ecosistema OVOS.
- No realiza sintesis de texto a voz por si mismo: requiere un modelo acustico (GlowTTS) que produzca el espectrograma.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso.
- Capacidad multilingue limitada: solo turco (tr-TR) segun la model card.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Sintesis de voz en turco dentro de asistentes de voz OVOS: el vocoder se descarga automaticamente junto con la voz GlowTTS y convierte el espectrograma en audio reproducible en tiempo real en CPU.
- Lectura de contenido en aplicaciones de accesibilidad para turco: al ser un modelo ONNX ligero (0,1 GB), puede ejecutarse en dispositivos de bajos recursos para leer texto de pantalla o documentos.
- Generacion de audiolibros o podcasts en turco: se puede encadenar con GlowTTS para producir narraciones por lotes, aprovechando la inferencia ONNX en servidores sin GPU dedicada.
- Prototipado de pipelines TTS en investigacion: sirve como bloque de referencia para comparar vocoders (HiFi-GAN frente a otros) manteniendo el mismo modelo acustico.
- Integracion en aplicaciones de escritorio o moviles con ONNX Runtime: el formato ONNX y el tamano reducido permiten embeberlo en apps nativas que necesiten TTS turco sin conexion.
- Educacion y demos de sintesis de voz: util para talleres o cursos sobre TTS donde se quiera mostrar el papel del vocoder en la cadena acustica sin entrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repo (0,1 GB) se estima un consumo bajo, apto para CPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en ONNX Runtime, por lo que cualquier GPU compatible con ONNX Runtime (por ejemplo, RTX 3060 o superior) es suficiente, aunque no es necesario.
- Cabe en GPU de consumo: si, con amplio margen, e incluso en CPU.
- Opciones de despliegue: ONNX Runtime a traves de phoonnx; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un vocoder).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vocoders-tr-common-voice-hifigan | Vocoder HiFi-GAN | Turco | ONNX | MIT | Hugging Face (Phoonnx) |
| Coqui TTS vocoder tr common-voice hifigan (original) | Vocoder HiFi-GAN | Turco | PyTorch (checkpoint) | MIT | GitHub Coqui TTS v0.6.1 |
| Phoonnx vocoders (otros idiomas) | Vocoder HiFi-GAN | Multiples | ONNX | MIT | Coleccion Vocoders en Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo de texto a voz completo: sin un modelo acustico (GlowTTS) no genera audio a partir de texto.
- Solo cubre turco (tr-TR); no se ha validado para otros idiomas.
- La calidad del audio depende del espectrograma de entrada y del modelo acustico emparejado.
- No se documentan sesgos especificos, pero al derivar de Common Voice puede heredar sesgos de acento y de representacion del corpus.
- Riesgo de artefactos acusticos en espectrogramas fuera de distribucion (texto con ruido, simbolos no normalizados).
- La licencia MIT declarada por Coqui facilita el uso comercial, pero conviene revisar los terminos de Common Voice y de los pesos originales antes de redistribuir.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay evidencia de uso en produccion ni validacion externa.
- La fecha de creacion indicada (2026) es anomalia respecto a la fecha actual; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vocoders-tr-common-voice-hifigan
- Pesos originales de Coqui TTS: https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/vocoder_models--tr--common-voice--hifigan.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Vocoders de Phoonnx: https://huggingface.co/collections/Phoonnx/vocoders-6af8eab202014765d7fce3c9
- Modelo acustico emparejado: https://huggingface.co/Phoonnx/glowtts-tr_tr-common-graphemes
