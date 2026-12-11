# Phoonnx/hifigan-multi-vctk-small

## Resumen

hifigan-multi-vctk-small es un vocoder neuronal empaquetado para la libreria ONNX de sintesis de voz phoonnx. No es un modelo de lenguaje ni un sistema TTS completo: su funcion es convertir espectrogramas mel generados por modelos acusticos (concretamente los GlowTTS del proyecto Larynx de Rhasspy) en forma de onda de audio. El autor del empaquetado es Phoonnx, mientras que el modelo original procede de Rhasspy/Larynx v1.0.

El modelo se distribuye en formato ONNX y esta pensado para integrarse de forma transparente en el pipeline de phoonnx: la libreria lo descarga automaticamente junto con cada voz, por lo que el usuario final no necesita ejecutar ningun paso adicional. Su relevancia radica en que da soporte de sintesis a un catalogo amplio de voces en nueve idiomas (aleman, ingles, espanol, frances, italiano, neerlandes, ruso, sueco y suajili) bajo licencia MIT.

Se trata de una variante "small" del vocoder HiFi-GAN, lo que sugiere un compromiso entre calidad de audio y coste computacional, adecuado para despliegue en entornos con recursos limitados. La informacion publicada no detalla el numero de parametros, la frecuencia de muestreo ni los datos exactos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vocoder neuronal (familia HiFi-GAN, variante small) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un vocoder) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | de, en, es, fr, it, nl, ru, sv, sw |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo pertenece a la familia de vocoders HiFi-GAN, que transforma representaciones espectrales mel en audio mediante una red generativa convolucional con discriminadores multiperiodo y multiescala durante el entrenamiento. La variante "small" indica una configuracion reducida de canales y capas respecto a las versiones completas, orientada a menor latencia y menor huella de memoria.

El origen concreto es el paquete `de-de_eva_k-glow_tts.tar.gz` publicado en las releases de Rhasspy Larynx v1.0. No se dispone de informacion sobre el numero de tokens o horas de audio empleadas en el entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de refinamiento posteriores. Tampoco se documentan innovaciones tecnicas adicionales mas alla de su naturaleza como vocoder condicionado por mel-espectrogramas.

## Capacidades

- Conversion de espectrogramas mel a forma de onda de audio (sintesis de voz).
- Soporte de sintesis en nueve idiomas a traves de las voces GlowTTS asociadas: aleman (de-DE), ingles (en-US), espanol (es-ES), frances (fr-FR), italiano (it-IT), neerlandes (nl), ruso (ru-RU), sueco (sv-SE) y suajili (sw).
- Integracion automatica en el pipeline de phoonnx: la libreria descarga el vocoder junto con cada voz sin intervencion del usuario.
- Compatibilidad con el ecosistema Larynx/Rhasspy de voces GlowTTS.
- Ejecucion mediante runtime ONNX, lo que facilita el despliegue en CPU y en entornos embebidos.
- No realiza generacion de texto, razonamiento, codigo, vision ni tool calling: su unica funcion es la sintesis de audio a partir de espectrogramas.

## Casos de uso

- Sintesis de voz embebida en asistentes locales: el vocoder convierte los espectrogramas producidos por GlowTTS en audio en tiempo real sobre CPU mediante ONNX Runtime, adecuado para dispositivos domoticos tipo Rhasspy.
- Lectura de textos en aplicaciones de accesibilidad: integrado en phoonnx, permite generar voz en castellano (es-ES) u otros idiomas del catalogo para lectores de pantalla y sistemas de apoyo.
- Generacion de audiolibros o contenido narrado por lotes: al ser un modelo pequeno, permite procesar grandes volumenes de texto en servidores sin GPU dedicada.
- Interfaces conversacionales de bajo consumo: su variante small reduce la latencia, lo que lo hace apto para respuestas habladas en kioscos o terminales con recursos limitados.
- Prototipado rapido de pipelines TTS: al descargarse automaticamente con cada voz de phoonnx, elimina la necesidad de configurar manualmente el vocoder durante el desarrollo.
- Localizacion multilingue de contenido: un mismo vocoder cubre nueve idiomas, lo que simplifica el mantenimiento de una unica dependencia en productos con audiencias internacionales.
- Sistemas de anuncios automatizados en transporte o comercio: la sintesis en tiempo real sobre CPU permite generar avisos hablados dinamicos sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de variante small, es previsible que opere en CPU sin GPU dedicada, aunque no se confirman cifras.
- GPU recomendadas: no disponible; no se documenta requisito de GPU.
- Compatibilidad con GPU de consumo: no confirmada, pero el formato ONNX y la variante small sugieren viabilidad en hardware modesto.
- Opciones de despliegue: ONNX Runtime a traves de la libreria phoonnx; no se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no a vocoders).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| hifigan-multi-vctk-small (este) | Vocoder HiFi-GAN small | no disponible | 9 | MIT | ONNX |
| HiFi-GAN V1 (original) | Vocoder HiFi-GAN | no disponible en la informacion | no disponible | MIT | PyTorch |
| Vocoders de Larynx (upstream) | Vocoder HiFi-GAN | no disponible | multiidioma | MIT | varios |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Su calidad depende enteramente del modelo acustico que produzca los espectrogramas; no mejora la prosodia ni la naturalidad por si mismo.
- No se documentan sesgos especificos, pero al derivar de voces de Larynx y de corpus como VCTK o CMU Arctic, puede heredar sesgos de acento y de genero presentes en esos datasets.
- No se dispone de informacion sobre la frecuencia de muestreo ni sobre posibles artefactos de audio en la variante small.
- Aunque la licencia es MIT, conviene verificar las condiciones de los datasets de origen de las voces asociadas antes de un uso comercial a gran escala.
- El repo figura con 0 descargas y 0 likes, y el tamano reportado es de 0.0 GB, lo que puede indicar que los pesos no estan publicados o que el empaquetado esta incompleto; conviene comprobarlo antes de integrarlo en produccion.
- La fecha de creacion (2026) es posterior a la de la informacion de referencia habitual, lo que refuerza la necesidad de validar la disponibilidad real de los ficheros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Upstream original (Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/de-de_eva_k-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Coleccion de vocoders Phoonnx: https://huggingface.co/collections/Phoonnx/vocoders-6af8eab202014765d7fce3c9
- Ejemplo de voz asociada (GlowTTS es-ES): https://huggingface.co/Phoonnx/glowtts-es_es-carlfm-gruut
