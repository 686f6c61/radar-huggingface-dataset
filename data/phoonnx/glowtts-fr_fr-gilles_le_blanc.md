# Phoonnx/glowtts-fr_fr-gilles_le_blanc

## Resumen

glowtts-fr_fr-gilles_le_blanc es un modelo de síntesis de voz (text-to-speech) en francés de Francia, empaquetado en formato ONNX por Phoonnx a partir de un modelo original de Rhasspy publicado dentro del proyecto Larynx. El modelo sigue la arquitectura Glow-TTS, un modelo generativo basado en flujos normalizadores que transforma fonemas en espectrogramas mel, que después son convertidos en audio por un vocoder HiFi-GAN. El resultado es un sistema TTS de dos etapas, ligero y apto para ejecución en CPU.

El modelo no acepta texto en bruto directamente: su entrada son fonemas en alfabeto IPA generados por el fonemizador gruut de la librería scriptconv, que normaliza y convierte el texto francés antes de la síntesis. La voz concreta empaquetada es `gilles_le_blanc`, una voz masculina en francés de Francia, y el repositorio ocupa aproximadamente 0,1 GB, lo que lo hace muy manejable para despliegues locales y embebidos.

Su relevancia actual radica en que ofrece una alternativa de código abierto, sin dependencia de servicios en la nube y con requisitos de hardware mínimos, para aplicaciones de asistencia por voz, lectores de pantalla o asistentes domésticos dentro del ecosistema OVOS/Mycroft. No obstante, la licencia no está registrada en el repositorio y el autor remite a la release original de Larynx para verificarla antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Glow-TTS (flujos normalizadores) + vocoder HiFi-GAN |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo) |
| Tipos de cuantización | no disponible (pesos ONNX empaquetados) |
| Idiomas soportados | fr-FR (francés de Francia) |
| Licencia | other (sin licencia registrada; verificar upstream) |
| Formato de pesos | ONNX |
| Vocoder | hifigan-multi-vctk-small |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamaño del repositorio | ~0,1 GB |
| Librería | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de síntesis de voz no autoregresivo basado en flujos normalizadores invertibles. Aprende una correspondencia entre la secuencia de fonemas y el espectrograma mel mediante un alignment monotónico y un prior condicionado por el texto, lo que permite una síntesis paralela y por tanto mucho más rápida que los modelos autoregresivos tipo Tacotron. La salida del modelo es un espectrograma mel que se convierte en forma de onda mediante el vocoder HiFi-GAN `hifigan-multi-vctk-small`, descargado automáticamente por phoonnx junto con la voz.

El modelo original procede del proyecto Larynx de Rhasspy (release v1.0), entrenado para francés de Francia con la voz `gilles_le_blanc`. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino adicional. La innovación práctica del empaquetado de Phoonnx es la conversión a ONNX y la integración del front-end de texto (scriptconv con fonemizador gruut) para que el modelo pueda ejecutarse en Python y en el ecosistema OVOS sin dependencias pesadas.

## Capacidades

- Síntesis de voz en francés de Francia (fr-FR) a partir de texto escrito.
- Conversión de texto a fonemas IPA mediante el fonemizador gruut de scriptconv, con normalización previa del texto.
- Generación de espectrogramas mel con Glow-TTS y conversión a audio WAV con el vocoder HiFi-GAN.
- Ejecución en formato ONNX, apta para inferencia en CPU sin GPU dedicada.
- Integración como plugin de TTS en OVOS/Mycroft (`ovos-tts-plugin-phoonnx`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No es un modelo multilingüe: está limitado al francés de Francia.

## Casos de uso

- Asistentes de voz domésticos en OVOS/Mycroft: el modelo se selecciona como módulo TTS en `mycroft.conf` y sintetiza las respuestas del asistente en francés con latencia baja al ejecutarse en CPU.
- Lectores de pantalla y accesibilidad: conversión de texto a voz para usuarios francófonos con discapacidad visual, ejecutándose localmente sin enviar contenido a servicios externos.
- Sistemas de anuncios y megafonía automatizada: generación de avisos pregrabados o dinámicos en francés para aeropuertos, estaciones o comercios, donde el tamaño reducido del modelo permite desplegarlo en dispositivos de bajo coste.
- Audioguías y aplicaciones turísticas: síntesis de descripciones de monumentos o exposiciones en francés, con la posibilidad de pregenerar los WAV y servirlos desde un CDN.
- Prototipado rápido de interfaces de voz: al instalarse con `pip install --pre phoonnx "scriptconv[gruut]"` y cargarse mediante `TTSModelManager`, permite validar flujos de voz en francés en pocos minutos.
- Sistemas embebidos y edge computing: el repositorio de 0,1 GB y la inferencia ONNX en CPU permiten integrar la síntesis en Raspberry Pi u otros dispositivos con recursos limitados.
- Generación de contenido educativo o de entrenamiento: creación de material de audio en francés para cursos de idiomas o simulaciones, con control total sobre el texto de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma estricta; el modelo está empaquetado en ONNX y está pensado para ejecución en CPU. El repositorio completo ocupa ~0,1 GB, por lo que la memoria RAM necesaria es del orden de cientos de MB.
- GPU recomendadas: no se especifican; el modelo no requiere GPU. Cualquier GPU con soporte ONNX Runtime puede acelerar la inferencia, pero no es un requisito.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso sin GPU, en CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft, y ONNX Runtime de forma directa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Tamaño |
|---|---|---|---|---|---|
| glowtts-fr_fr-gilles_le_blanc (este) | Glow-TTS + HiFi-GAN | fr-FR | ONNX | other (sin registrar) | ~0,1 GB |
| Otras voces Larynx/Glow-TTS de Rhasspy | Glow-TTS + HiFi-GAN | varios | tar.gz / ONNX | según release upstream | similar |
| Piper (rhasspy/piper) | VITS | varios | ONNX | MIT (mayoría de voces) | ~50-100 MB por voz |
| Coqui TTS (voces VITS) | VITS / Tacotron2 | varios | PyTorch / ONNX | MPL-2.0 (código) | variable |

La comparación directa con Piper es la más pertinente: ambos son sistemas TTS ligeros y ejecutables en CPU, aunque Piper usa VITS de forma nativa en ONNX y suele incluir licencias más explícitas por voz. La ventaja de este modelo es su integración con el front-end gruut y el ecosistema OVOS; su desventaja es la ausencia de licencia registrada.

## Limitaciones y advertencias

- La licencia figura como "other" y el autor indica explícitamente que no hay licencia registrada; es imprescindible verificar la release original de Larynx antes de cualquier uso comercial.
- El modelo solo sintetiza francés de Francia; no soporta otros idiomas ni variantes regionales.
- Requiere un front-end de fonemización (gruut) para funcionar; no acepta texto en bruto de forma directa.
- Al ser un modelo TTS, puede producir pronunciaciones incorrectas en nombres propios, siglas, números o palabras fuera del vocabulario de entrenamiento.
- No se dispone de información sobre sesgos de género, acento o calidad de la voz más allá de la identidad `gilles_le_blanc`.
- No hay datos publicados de benchmarks, latencia ni throughput, lo que dificulta comparar su calidad objetiva frente a alternativas.
- El modelo está empaquetado para phoonnx; usarlo fuera de esa librería requiere gestionar manualmente el vocoder y el front-end de texto.
- El repositorio tiene pocas descargas (88) y ningún "like", lo que sugiere una validación comunitaria limitada.

## Enlaces

- [Hugging Face: Phoonnx/glowtts-fr_fr-gilles_le_blanc](https://huggingface.co/Phoonnx/glowtts-fr_fr-gilles_le_blanc)
- [Release original de Larynx v1.0 (Rhasspy)](https://github.com/rhasspy/larynx/releases/download/v1.0/fr-fr_gilles_le_blanc-glow_tts.tar.gz)
- [Vocoder hifigan-multi-vctk-small](https://huggingface.co/Phoonnx/hifigan-multi-vctk-small)
- [Colección Glow-TTS de Phoonnx](https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
