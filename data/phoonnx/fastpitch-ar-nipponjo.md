# Phoonnx/fastpitch-ar-nipponjo

## Resumen

fastpitch-ar-nipponjo es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura FastPitch, especializado en el idioma arabe. Lo desarrolla originalmente nipponjo y lo empaqueta Phoonnx para su libreria ONNX de TTS llamada phoonnx. El modelo toma texto en arabe, lo convierte a fonemas mediante el fonemizador Mantoq (alfabeto Buckwalter) y genera un espectrograma que posteriormente se transforma en audio con el vocoder HiFi-GAN hifigan-ar-nipponjo.

El modelo resuelve la necesidad de sintesis de voz en arabe dentro del ecosistema phoonnx y OVOS (Open Voice OS), permitiendo integrar una voz arabe en asistentes y aplicaciones de voz de codigo abierto. Su relevancia actual es limitada pero practica: es una pieza de infraestructura para despliegues TTS en arabe sobre ONNX, con un tamano de repositorio de 0,2 GB y 88 descargas registradas.

La informacion publica disponible es escasa: no se detallan el numero de parametros, la longitud de contexto (no aplica en TTS), los datos de entrenamiento ni resultados de benchmarks. La licencia figura como "other" sin especificarse, lo que exige precaucion antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastPitch (TTS acustico basado en transformer no autorregresivo) con vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | arabe (ar) |
| Licencia | other (sin licencia registrada; consultar la release upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas Mantoq, alfabeto Buckwalter |
| Vocoder | hifigan-ar-nipponjo |
| Tamano del repositorio | 0,2 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

FastPitch es una arquitectura de sintesis de voz acustica no autorregresiva que predice duraciones de fonemas de forma explicita y genera un espectrograma mel a partir de una secuencia de fonemas. En este caso, la entrada no es texto crudo sino fonemas Mantoq en alfabeto Buckwalter, producidos por el fonemizador `MantoqPhonemizer` de la libreria scriptconv (extra `scriptconv[ar-phonemizers]`). El espectrograma resultante se convierte en forma de onda mediante el vocoder HiFi-GAN hifigan-ar-nipponjo, que phoonnx descarga automaticamente junto con la voz.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino adicional. El modelo procede del repositorio upstream nipponjo/tts-arabic-onnx y ha sido reempaquetado para phoonnx; no se documentan innovaciones tecnicas propias mas alla del empaquetado ONNX y la integracion con el pipeline de fonemizacion.

## Capacidades

- Sintesis de voz en arabe a partir de texto, mediante conversion previa a fonemas Mantoq.
- Generacion de espectrogramas mel con prediccion explicita de duraciones (propia de FastPitch).
- Conversion de espectrograma a audio mediante el vocoder HiFi-GAN asociado.
- Integracion como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`) y uso programatico en Python via phoonnx.
- Normalizacion y conversion de texto gestionadas por scriptconv.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- Capacidad multilingue limitada al arabe.

## Casos de uso

- Asistentes de voz en arabe sobre OVOS: el modelo se selecciona en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas en arabe en un asistente domestico de codigo abierto.
- Lectura de notificaciones y alertas: integrado en un pipeline de TTS para convertir mensajes de sistema en audio en arabe, con latencia baja al ser un modelo ONNX de 0,2 GB.
- Accesibilidad para personas con discapacidad visual: narracion de contenido textual en arabe en aplicaciones de escritorio o moviles que ejecuten ONNX Runtime.
- Prototipado de interfaces conversacionales en arabe: uso de la API de phoonnx en Python para generar muestras de audio durante el desarrollo de un bot de voz.
- Generacion de audiolibros o contenido narrado en arabe: sintesis por lotes de parrafos de texto, encadenando fragmentos con el vocoder HiFi-GAN.
- Investigacion en TTS arabe: punto de partida reproducible para comparar fonemizadores (Mantoq frente a alternativas) o evaluar la calidad del vocoder HiFi-GAN en arabe.
- Integracion en sistemas embebidos o de bajo consumo: el formato ONNX y el tamano reducido del repositorio facilitan el despliegue en dispositivos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del repositorio (0,2 GB) y el uso de ONNX, es probable que quepa en GPU consumer con pocos GB, pero no se confirma.
- GPU recomendadas: no disponible. Al ser un modelo TTS pequeno en ONNX, deberia funcionar en CPU y en GPU de gama baja, aunque no hay datos oficiales.
- Compatibilidad con GPU consumer: probable en tarjetas con soporte ONNX Runtime (por ejemplo, RTX 3060 o superiores), sin confirmacion del autor.
- Opciones de despliegue: ONNX Runtime a traves de phoonnx; integracion en OVOS mediante `ovos-tts-plugin-phoonnx`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastpitch-ar-nipponjo (este) | FastPitch + HiFi-GAN | arabe | ONNX | other (sin especificar) | Hugging Face, via phoonnx |
| nipponjo/tts-arabic-onnx (upstream) | FastPitch + HiFi-GAN | arabe | ONNX | no disponible | Hugging Face |
| Otros modelos FastPitch de la coleccion Phoonnx | FastPitch + HiFi-GAN | varios | ONNX | variable | Hugging Face (coleccion FastPitch) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other" sin licencia registrada: es imprescindible revisar la release upstream (nipponjo/tts-arabic-onnx) antes de cualquier uso comercial.
- Solo soporta arabe; no es multilingue.
- Depende del fonemizador Mantoq de scriptconv, que se distribuye en el extra `scriptconv[ar-phonemizers]`; sin el, el pipeline de texto no funciona.
- Requiere el vocoder hifigan-ar-nipponjo para producir audio; phoonnx lo descarga automaticamente, pero es una dependencia externa.
- No hay informacion sobre sesgos, calidad de sintesis, robustez ante texto ruidoso ni comportamiento con dialectos arabes.
- No hay benchmarks ni evaluaciones subjetivas (MOS) publicadas.
- Alucinacion en el sentido de TTS: riesgo de pronunciacion incorrecta o prosodia inadecuada en palabras fuera del dominio de entrenamiento, sin datos que lo cuantifiquen.
- Documentacion muy escasa: parametros, entrenamiento y rendimiento no estan publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/fastpitch-ar-nipponjo
- Modelo upstream: https://huggingface.co/nipponjo/tts-arabic-onnx
- Vocoder: https://huggingface.co/Phoonnx/hifigan-ar-nipponjo
- Coleccion FastPitch de Phoonnx: https://huggingface.co/collections/Phoonnx/fastpitch-6af8ea827005c1385348ed60
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
