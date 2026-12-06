# Phoonnx/glowtts-de-de-pavoque

## Resumen

Glow-TTS para alemán (variante `de-DE`, voz `pavoque`) empaquetado en formato ONNX para la librería phoonnx. El modelo original procede de Rhasspy Larynx v1.0 y realiza síntesis de voz en dos etapas: un modelo acústico Glow-TTS genera el espectrograma a partir de fonemas gruut (alfabeto IPA) y un vocoder HiFi-GAN multi-VCTK small lo convierte en audio. El repositorio lo publica Phoonnx como parte de su colección de voces Glow-TTS listas para usar en Python y en el ecosistema OVOS.

Su relevancia es práctica: ofrece una voz TTS alemana de código abierto, autocontenida y de pequeño tamaño (0,1 GB), que puede ejecutarse localmente sin dependencias de servicios en la nube. Está pensada para asistentes de voz, sistemas de domótica y aplicaciones de lectura en alemán dentro del ecosistema OpenVoiceOS.

No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling. Es exclusivamente un sintetizador de voz (pipeline `text-to-speech`) que acepta texto en `de-DE` y devuelve audio WAV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acústico) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo indica formato ONNX) |
| Idiomas soportados | alemán (`de-DE`) |
| Licencia | other (sin licencia registrada en el repo; consultar el release original de Rhasspy Larynx) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut (alfabeto IPA) |
| Vocoder | hifigan-multi-vctk-small |
| Tamaño del repo | 0,1 GB |
| Librería | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de síntesis de voz basado en normalizing flows (familia Glow) que aprende una correspondencia alineada entre fonemas y espectrogramas mediante atención monótona, sin necesidad de alineaciones externas. La arquitectura produce un mel-espectrograma que posteriormente se convierte en forma de onda mediante un vocoder neuronal HiFi-GAN. En este empaquetado, el vocoder es `hifigan-multi-vctk-small`, descargado automáticamente por phoonnx junto con la voz.

El modelo original fue entrenado por Rhasspy para el proyecto Larynx v1.0 (voz `de-de_pavoque`). No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento, número de horas de audio, número de tokens ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a TTS). La innovación destacable es el empaquetado ONNX y la integración con la cadena de normalización textual de `scriptconv` y el fonemizador `GruutPhonemizer`, que transforma el texto alemán en la secuencia de fonemas IPA que espera el modelo.

## Capacidades

- Síntesis de voz en alemán (`de-DE`) a partir de texto plano.
- Fonemización automática mediante gruut (`GruutPhonemizer` de `scriptconv.phonemizers.mul`).
- Generación de espectrogramas y conversión a audio WAV con vocoder HiFi-GAN.
- Integración con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Uso programático en Python a través de `TTSModelManager` y el objeto `voice`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta visión, audio de entrada ni modo thinking.
- Capacidad multilingüe: únicamente alemán; no se documentan otras lenguas en este repositorio.

## Casos de uso

- Asistentes de voz en alemán: integración como módulo TTS en OVOS configurando `ovos-tts-plugin-phoonnx` con la voz `larynx/de-de-pavoque-glow_tts`, lo que permite respuestas habladas locales sin enviar texto a servicios externos.
- Lectura de notificaciones y alertas en domótica: el modelo sintetiza frases cortas en `de-DE` con latencia baja, adecuado para anuncios de estado del hogar o avisos de seguridad.
- Accesibilidad para personas con discapacidad visual: conversión de texto a voz en aplicaciones de lectura en alemán, ejecutable en local y sin coste por uso.
- Sistemas de información pública o kioscos: generación de mensajes pregrabados o dinámicos en alemán estándar con una voz consistente.
- Prototipado de interfaces conversacionales: al ser un modelo pequeño (0,1 GB) y ONNX, permite iterar rápidamente en entornos de desarrollo sin GPU dedicada.
- Integración en pipelines de Python: uso de `TTSModelManager` para cargar la voz y `synthesize_wav` para volcar audio a un fichero WAV dentro de un flujo de generación de contenido o pruebas automatizadas.
- Pruebas de regresión de audio y evaluación de fonemizadores: sirve como referencia fija para validar cambios en `scriptconv` o en la normalización textual en alemán.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Por el tamaño del repo (0,1 GB) y la naturaleza ONNX del modelo, es plausible ejecución en CPU, pero no se confirma en la información.
- GPU recomendadas: no disponible. No se documentan requisitos específicos de GPU.
- Compatibilidad con GPU de consumo: no confirmada; el empaquetado ONNX sugiere portabilidad, pero no se aportan datos de rendimiento.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` en OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/glowtts-de-de-pavoque | Glow-TTS + HiFi-GAN | de-DE | ONNX | other | Hugging Face (88 descargas) |
| Otras voces Rhasspy Larynx v1.0 | Glow-TTS + vocoder | varias | tar.gz original | según release | GitHub Rhasspy |
| Otras voces Glow-TTS de la colección Phoonnx | Glow-TTS + HiFi-GAN | varias | ONNX | other | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia sin registrar: el repositorio indica `other` y la model card advierte de que no hay licencia registrada; es imprescindible revisar el release original de Rhasspy Larynx antes de cualquier uso comercial.
- Idioma único: solo alemán (`de-DE`); no se garantiza calidad en otras variantes dialectales o en textos mixtos con otros idiomas.
- Dependencia de fonemización: la calidad depende del fonemizador gruut y de la normalización de `scriptconv`; errores en la conversión texto-fonema afectan directamente al audio.
- Sin datos de sesgos: no se documentan sesgos de voz, género, acento o prosodia; la voz `pavoque` corresponde a un hablante concreto y puede no representar la diversidad del alemán.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede producir prosodia incorrecta o pronunciaciones erróneas en palabras fuera de vocabulario o nombres propios.
- Sin benchmarks publicados: no hay métricas objetivas (MOS, WER) en la información disponible para evaluar calidad.
- Ecosistema limitado: el uso está atado a phoonnx/scriptconv y OVOS; la integración con otros frameworks TTS no está documentada.
- Repositorio con pocas descargas (88) y sin likes: menor validación comunitaria que otras voces TTS más establecidas.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-de-de-pavoque
- Modelo original (Rhasspy Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/de-de_pavoque-glow_tts.tar.gz
- Vocoder: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Colección Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
