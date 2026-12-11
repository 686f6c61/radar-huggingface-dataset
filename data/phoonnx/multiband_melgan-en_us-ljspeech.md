# Phoonnx/multiband_melgan-en_us-ljspeech

## Resumen

Multiband MelGAN es un vocoder neuronal desarrollado originalmente por Coqui para su libreria TTS, aqui redistribuido por Phoonnx en formato ONNX para su uso dentro de la libreria de sintesis de voz phoonnx. Su funcion no es generar texto ni espectrogramas, sino convertir representaciones acusticas intermedias (mel-espectrogramas) en forma de onda de audio inteligible. Es, por tanto, la etapa final de un pipeline TTS clasico de dos fases: un modelo acustico produce el espectrograma y este vocoder lo transforma en muestras de audio.

El modelo esta entrenado sobre el corpus LJSpeech, un conjunto de audio en ingles estadounidense de dominio publico compuesto por grabaciones de una unica hablante femenina. La variante "multiband" de MelGAN divide el espectro en subbandas y las genera de forma paralela, lo que reduce el coste computacional frente a la sintesis de banda completa y permite inferencia en tiempo real en CPU.

Su relevancia actual es practica: al estar empaquetado en ONNX y distribuido via phoonnx, se integra en entornos donde no se dispone de GPU ni de frameworks de deep learning pesados, como asistentes de voz locales o sistemas embebidos. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta, lo que sugiere un uso interno dentro del ecosistema phoonnx/OVOS mas que un consumo directo por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vocoder neuronal MelGAN multibanda (generador adversario) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | en (ingles, voces en-US) |
| Licencia | other (el upstream declara MPL en la lista de modelos de Coqui TTS) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Multiband MelGAN es una variante de MelGAN en la que el generador sintetiza la forma de onda por subbandas de frecuencia de manera paralela, en lugar de predecir la senal completa de una sola vez. Esta descomposicion reduce la longitud de las secuencias que maneja cada rama del generador y, con ello, el coste de computo, manteniendo la coherencia de fase entre bandas mediante filtros de reconstruccion. El entrenamiento es de tipo adversario (GAN), con un discriminador multiescala que penaliza las diferencias en distintas resoluciones temporales, complementado con perdidas de reconstruccion espectral y de dominio de frecuencia.

El modelo se entrena sobre LJSpeech, un corpus de aproximadamente 24 horas de audio en ingles estadounidense de una sola hablante, leido a partir de textos de dominio publico. No se dispone de informacion sobre el numero exacto de tokens de audio, la composicion detallada del dataset ni sobre tecnicas de ajuste adicionales como RLHF o DPO, que no aplican a un vocoder. La innovacion tecnica destacable es precisamente el esquema multibanda, que abarata la inferencia y hace viable la sintesis en CPU.

## Capacidades

- Conversion de mel-espectrogramas en forma de onda de audio a la frecuencia de muestreo configurada por el modelo acustico asociado.
- Integracion como etapa final del pipeline TTS de phoonnx, emparejado con la voz glowtts-en_us-ljspeech-coqui-gruut.
- Ejecucion en ONNX Runtime, lo que permite despliegue sin dependencias de PyTorch en tiempo de inferencia.
- Soporte de sintesis en ingles estadounidense (en-US) limitado a la voz con la que fue entrenado.
- No soporta tool calling, function calling, razonamiento multi-paso ni generacion de texto: es exclusivamente un componente de audio.
- No dispone de capacidades multilingues, de vision ni de audio de entrada; solo produce audio de salida.

## Casos de uso

- Sintesis de voz local en asistentes tipo OVOS: el vocoder se descarga automaticamente con la voz de phoonnx y convierte los espectrogramas del modelo acustico en audio sin necesidad de GPU, adecuado para dispositivos de bajo consumo.
- Lectura de textos en aplicaciones de accesibilidad: integrado en un pipeline TTS de dos fases, permite convertir articulos o notificaciones en voz en ingles con latencia baja en CPU.
- Generacion de avisos hablados en sistemas embebidos: al ser un modelo ONNX pequeno, cabe en entornos con memoria limitada y se ejecuta con ONNX Runtime en arquitecturas ARM.
- Prototipado de pipelines TTS en Python: sirve como vocoder de referencia para comparar la calidad de otras variantes (HiFi-GAN, Parallel WaveGAN) dentro del mismo framework phoonnx.
- Preprocesado de audio para entrenamiento de modelos de reconocimiento de voz: permite generar muestras sinteticas en ingles a partir de transcripciones para aumentar datos.
- Demostraciones y tests de regresion en CI: al no requerir GPU ni frameworks pesados, se puede incluir en pruebas automatizadas que verifiquen que el pipeline TTS produce audio valido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un vocoder MelGAN multibanda de tamano reducido, se espera que quepa holgadamente en memoria de CPU, pero no se aportan cifras.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime.
- Cabe en GPU de consumo: previsiblemente si, dado el bajo coste tipico de los vocoders MelGAN, aunque no se confirma con datos del repositorio.
- Opciones de despliegue: ONNX Runtime a traves de phoonnx; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Multiband MelGAN (este) | Vocoder MelGAN multibanda, ONNX | no disponible | no aplica | other (upstream MPL) | Hugging Face via Phoonnx |
| HiFi-GAN (Coqui TTS) | Vocoder GAN | no disponible | no aplica | MPL (upstream Coqui) | Coqui TTS / releases |
| Parallel WaveGAN (Coqui TTS) | Vocoder GAN | no disponible | no aplica | MPL (upstream Coqui) | Coqui TTS / releases |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo genera audio en ingles estadounidense y esta ligado a la voz LJSpeech; no es un modelo multilingue ni multi-hablante.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- La licencia figura como "other" en Hugging Face y el upstream declara MPL; conviene verificar los terminos exactos antes de un uso comercial, ya que la model card no detalla condiciones adicionales.
- Al ser un vocoder, la calidad final depende del modelo acustico que produzca los espectrogramas; errores en esa etapa se traducen en artefactos de audio.
- No se documentan sesgos especificos, pero al entrenarse con una unica hablante puede reproducir caracteristicas acusticas de esa voz y no generalizar a otros registros.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia publica de validacion por parte de la comunidad.
- No se dispone de informacion sobre cuantizaciones disponibles ni sobre el tamano exacto de los pesos ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/multiband_melgan-en_us-ljspeech
- Upstream Coqui TTS (release v0.6.1): https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/vocoder_models--en--ljspeech--multiband-melgan.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion de vocoders de Phoonnx: https://huggingface.co/collections/Phoonnx/vocoders-6af8eab202014765d7fce3c9
- Voz asociada glowtts-en_us-ljspeech-coqui-gruut: https://huggingface.co/Phoonnx/glowtts-en_us-ljspeech-coqui-gruut
