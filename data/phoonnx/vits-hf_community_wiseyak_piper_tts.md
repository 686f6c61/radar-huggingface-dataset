# Phoonnx/vits-hf_community_Wiseyak_piper_tts

## Resumen

`Phoonnx/vits-hf_community_Wiseyak_piper_tts` es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Wiseyak a partir de su proyecto `Wiseyak/piper_tts` y empaquetado por Phoonnx para su librería de inferencia ONNX homónima. El modelo sintetiza voz en nepalí (código `ne-NP`) a partir de fonemas espeak en alfabeto IPA, y se distribuye como pesos ONNX de aproximadamente 0,1 GB, lo que lo hace ligero y apto para despliegue en entornos con recursos limitados.

La relevancia de este modelo reside en su formato de empaquetado: Phoonnx adapta voces Piper/VITS a un pipeline ONNX estandarizado que puede ejecutarse tanto en Python como en el navegador mediante `phoonnx.js`, además de integrarse en el ecosistema de asistentes de voz OVOS a través del plugin `ovos-tts-plugin-phoonnx`. Esto convierte un modelo de TTS de un idioma de bajos recursos como el nepalí en un componente desplegable en aplicaciones de asistente vocal, lectura de textos o accesibilidad.

Se trata de un modelo especializado y de alcance acotado: un único idioma, una única voz (identificada como `piper_community/Wiseyak/ne-NP_seto_bagh`) y una licencia OpenRAIL heredada del proyecto upstream. No es un modelo de propósito general ni compite con sistemas TTS multilingües de gran escala, sino que cubre una necesidad concreta de síntesis vocal en nepalí con un consumo de recursos mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; el repo ocupa 0,1 GB) |
| Idiomas soportados | nepalí (`ne-NP`) |
| Licencia | openrail |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Autor upstream | Wiseyak (`Wiseyak/piper_tts`) |
| Empaquetador | Phoonnx |
| Libreria de inferencia | phoonnx (Python), phoonnx.js (navegador), OVOS (`ovos-tts-plugin-phoonnx`) |
| Tamano del repositorio | 0,1 GB |
| Descargas | 86 |
| Fecha de creacion | 2026-11-14 |
| Ultima actualizacion | 2026-11-25 |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un encoder de texto, un prior variacional condicionado por texto, un decoder generativo basado en flujos normalizadores y un discriminador adversarial entrenado con pérdidas de reconstrucción y adversariales. El resultado es un modelo que genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado, lo que simplifica el despliegue y reduce la latencia.

En este caso concreto, el modelo procede del proyecto `Wiseyak/piper_tts`, que a su vez se enmarca en el ecosistema Piper de voces VITS. La información disponible no detalla el volumen de datos de entrenamiento, la composición del corpus en nepalí ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables habitualmente a TTS). La innovación destacable no está en el entrenamiento sino en el empaquetado: Phoonnx exporta los pesos a ONNX y estandariza el front-end de texto mediante `scriptconv`, que normaliza el texto y lo convierte a fonemas espeak-ng (o a su port `espyak` cuando no se dispone de espeak-ng nativo).

El front-end es un punto crítico del pipeline: el modelo consume fonemas espeak en IPA, no texto crudo. Por tanto, la calidad de la síntesis depende de la instalación de espeak-ng y de la fidelidad de la fonemización del nepalí. La model card advierte que `espyak` puede diferir de espeak-ng en algunos fonemas y producir pronunciaciones incorrectas en ciertas palabras.

## Capacidades

- Síntesis de voz en nepalí (`ne-NP`) a partir de texto, con salida en formato WAV.
- Generación end-to-end de forma de onda sin vocoder externo, gracias a la arquitectura VITS.
- Entrada basada en fonemas espeak en alfabeto IPA, lo que permite control fino de la pronunciación si se proporcionan fonemas directamente.
- Integración con la librería `phoonnx` en Python mediante `TTSModelManager` y el objeto de voz `piper_community/Wiseyak/ne-NP_seto_bagh`.
- Integración con asistentes de voz OVOS a través del plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Ejecución en navegador mediante `phoonnx.js`, con demo en vivo en `tigregotico.pt/demo`.
- Normalización y conversión de texto a fonemas mediante `scriptconv` (`EspeakPhonemizer` de `scriptconv_copyleft.phonemizers.mul`).
- No dispone de tool calling, razonamiento multi-paso, visión, audio de entrada ni modo thinking: es exclusivamente un modelo de síntesis de voz.

## Casos de uso

- Asistentes de voz en nepalí: el modelo puede integrarse en OVOS como módulo TTS para que un asistente doméstico responda en nepalí, aprovechando el plugin `ovos-tts-plugin-phoonnx` y la configuración de voz en `mycroft.conf`.
- Lectura de textos y accesibilidad: conversión de documentos, artículos o interfaces de usuario a audio en nepalí para personas con discapacidad visual o para consumo en formato audio, con un coste computacional bajo gracias a los pesos ONNX de 0,1 GB.
- Aplicaciones web de síntesis vocal: mediante `phoonnx.js`, el modelo puede ejecutarse en el navegador con entrada espeak o unicode, sin enviar el texto a un servidor, lo que resulta adecuado para aplicaciones de privacidad sensible.
- Localización de contenidos: generación de pistas de audio en nepalí para vídeos, cursos o materiales educativos, sustituyendo la grabación manual de narraciones.
- Sistemas de anuncios y avisos automatizados: integración en servicios de megafonía, transporte público o alertas que requieran locución en nepalí con latencia baja y sin dependencia de servicios en la nube.
- Prototipado de interfaces conversacionales: uso del modelo como componente TTS en pipelines de investigación sobre interacción voz-texto en nepalí, dado su reducido tamaño y su licencia OpenRAIL.
- Generación de datos sintéticos de voz: creación de corpus de audio en nepalí para entrenamiento o evaluación de sistemas de reconocimiento automático del habla, siempre que la licencia lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos ONNX de aproximadamente 0,1 GB, la huella de memoria es muy reducida y cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; no se requiere una A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en consumer GPU: sí, con amplio margen; también es viable en CPU y en el navegador mediante `phoonnx.js`.
- Opciones de despliegue: `phoonnx` (Python), `phoonnx.js` (navegador), `ovos-tts-plugin-phoonnx` (OVOS), y en general cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia baja, pero no se aportan cifras.
- Dependencia de software: es necesario instalar `espeak-ng` (por ejemplo, `apt install espeak-ng`) o el extra `phoonnx[espeak]` con `espyak`.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/vits-hf_community_Wiseyak_piper_tts | VITS | nepalí (`ne-NP`) | 0,1 GB | openrail | ONNX | Hugging Face, phoonnx, OVOS, navegador |
| Wiseyak/piper_tts (upstream) | VITS (Piper) | nepalí | no disponible | openrail | no disponible | Hugging Face |
| Otras voces de la colección VITS de Phoonnx | VITS | varios idiomas | variable | variable | ONNX | Hugging Face, phoonnx |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros estructurales y de disponibilidad.

## Limitaciones y advertencias

- Modelo monolingüe: solo sintetiza nepalí (`ne-NP`); no admite otros idiomas ni cambio de voz dentro del mismo modelo.
- Dependencia del front-end espeak: la calidad de la síntesis depende de la fonemización con espeak-ng; el uso de `espyak` puede producir pronunciaciones incorrectas en algunas palabras, según advierte la model card.
- Entrada esperada en fonemas IPA: no acepta texto crudo de forma directa sin el pipeline de normalización de `scriptconv`.
- Licencia OpenRAIL: aunque permite uso comercial, incorpora restricciones de uso responsable que deben revisarse antes de desplegar en producción; la licencia se hereda del proyecto upstream `Wiseyak/piper_tts`.
- Riesgo de alucinación no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de pronunciación defectuosa o entonación antinatural en textos con números, siglas o préstamos léxicos.
- Una única voz disponible (`piper_community/Wiseyak/ne-NP_seto_bagh`), sin variantes de género, edad o estilo.
- Información de entrenamiento no documentada: no se especifican el corpus, el número de horas de audio ni las condiciones de grabación, lo que dificulta evaluar sesgos de voz o cobertura dialectal.
- Popularidad muy baja (86 descargas, 0 likes) y fecha de creación reciente: menor probabilidad de validación comunitaria y de soporte a largo plazo.
- No se han publicado benchmarks objetivos (MOS, WER de ASR inverso, etc.) que permitan cuantificar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_Wiseyak_piper_tts
- Modelo upstream: https://huggingface.co/Wiseyak/piper_tts
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
