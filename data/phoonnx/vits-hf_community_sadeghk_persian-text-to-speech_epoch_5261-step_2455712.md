# Phoonnx/vits-hf_community_SadeghK_persian-text-to-speech_epoch_5261-step_2455712

## Resumen

Este repositorio contiene un modelo de síntesis de voz (text-to-speech) de arquitectura VITS, empaquetado en formato ONNX para la librería phoonnx por el proyecto Phoonnx (TigreGotico). El modelo original fue entrenado por SadeghK como parte de su proyecto persian-text-to-speech, concretamente la voz denominada "amir" para farsi (fa-IR). Phoonnx se limita a reempaquetar los pesos originales para que puedan ejecutarse con su librería de inferencia TTS basada en ONNX, tanto en Python como en el ecosistema OVOS.

Se trata de un modelo especializado y de alcance muy limitado: sintetiza voz en persa a partir de texto convertido previamente a fonemas espeak (alfabeto IPA). No es un modelo de lenguaje ni un sistema multimodal; es un sintetizador acústico VITS de tamaño reducido (el repositorio completo ocupa 0,1 GB), pensado para integrarse en asistentes de voz y pipelines TTS de baja latencia.

Es relevante únicamente para desarrolladores que necesiten TTS en persa dentro del ecosistema phoonnx/OVOS. La propia model card advierte de que este repositorio está reemplazado por una versión posterior (`Phoonnx/vits-fa_ir-amir-espeak-v2`), retrenada sobre los modelos base de Piper 1.5, por lo que para nuevos desarrollos conviene usar la v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (síntesis de voz extremo a extremo, ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX empaquetados) |
| Idiomas soportados | farsi (fa-IR) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (repo de 0,1 GB) |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz condicional de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo adversarial y un discriminador de múltiples periodos, con alineamiento monotónico aprendido (MAS). El modelo consume fonemas espeak en alfabeto IPA y produce波形 de audio directamente, sin necesidad de un vocoder externo separado.

El entrenamiento original corresponde a SadeghK, dentro de su proyecto persian-text-to-speech (voz "amir" en la carpeta farsi/amir). La model card no detalla el número de horas de audio, la composición del dataset ni si se aplicaron técnicas de fine-tuning adicionales. Phoonnx no ha reentrenado el modelo: solo lo ha convertido a ONNX y lo ha integrado en su pipeline de inferencia. La model card indica que esta voz fue reentrenada posteriormente sobre los modelos base de Piper 1.5, dando lugar a la versión v2 que sustituye a este repositorio.

## Capacidades

- Síntesis de voz en farsi (fa-IR) a partir de texto, con salida en fichero WAV.
- Conversión texto a fonemas mediante espeak-ng (o el port espyak) y la librería scriptconv.
- Integración con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en Python (phoonnx) y en navegador (phoonnx.js) con entrada espeak o unicode.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje.
- No soporta visión, audio de entrada ni modos de pensamiento.
- Capacidad multilingüe: únicamente persa; no se declaran otros idiomas.

## Casos de uso

- Asistentes de voz en persa sobre OVOS: el plugin `ovos-tts-plugin-phoonnx` permite seleccionar esta voz en `mycroft.conf` y generar respuestas habladas en farsi dentro de un asistente doméstico o de escritorio.
- Lectura de notificaciones y alertas en farsi: dado su tamaño reducido (0,1 GB) y su inferencia ONNX, puede ejecutarse en dispositivos de bajos recursos para leer mensajes del sistema en voz alta.
- Accesibilidad para usuarios persohablantes: convertir texto de interfaces, documentos o correos a audio para personas con discapacidad visual, usando la normalización de scriptconv antes de la fonemización.
- Síntesis en pipelines de preproducción de audio: generar borradores de locución en persa para vídeos, pódcasts o audiolibros antes de recurrir a una locución humana.
- Pruebas de integración TTS en aplicaciones web: mediante phoonnx.js y el demo de TigreGotico, se puede validar la voz en el navegador sin backend.
- Prototipado de sistemas de diálogo en persa: usar el modelo como componente TTS de un pipeline de voz completo (ASR + LLM + TTS) para demostraciones o investigación.
- Generación de avisos automatizados en persa: integración en sistemas de megafonía o centralitas que necesiten anuncios sintetizados a partir de plantillas de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (0,1 GB) es un modelo muy ligero que cabe holgadamente en cualquier GPU consumer e incluso puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente. Para producción de baja latencia, una RTX 3060 o superior es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en hardware integrado.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS VITS).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (vits-fa_ir-amir-espeak) | VITS ONNX | fa-IR | fonemas espeak | apache-2.0 | Hugging Face (Phoonnx) |
| Phoonnx/vits-fa_ir-amir-espeak-v2 | VITS ONNX (Piper 1.5) | fa-IR | fonemas espeak | no disponible en la información | Hugging Face (Phoonnx); sustituye a este |
| SadeghK/persian-text-to-speech (amir) | VITS original | fa-IR | fonemas espeak | apache-2.0 | Hugging Face (SadeghK) |

No se dispone de datos de benchmarks ni de otros modelos TTS persas comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo obsoleto: la model card indica que este repositorio está reemplazado por `Phoonnx/vits-fa_ir-amir-espeak-v2`; para nuevos desarrollos debe usarse la v2.
- Dependencia de espeak-ng: sin espeak-ng instalado, la fonemización puede ser incorrecta; con el port espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Cobertura lingüística limitada a farsi (fa-IR); no se declaran otros idiomas.
- No es un modelo de lenguaje: no razona, no genera código ni mantiene conversaciones; cualquier expectativa en ese sentido es inadecuada.
- Riesgo de alucinación en el sentido de pronunciación incorrecta o entonación artificial en textos complejos, siglas o números no normalizados correctamente.
- Sesgos: no se documentan sesgos específicos, pero al ser un modelo entrenado con una voz concreta ("amir"), la variedad de hablantes y registros es limitada.
- Licencia apache-2.0 declarada por el upstream; conviene verificar los términos del proyecto original antes de uso comercial.
- Sin métricas de calidad (MOS, WER de fonemas) publicadas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_SadeghK_persian-text-to-speech_epoch_5261-step_2455712
- Versión que sustituye a este repositorio: https://huggingface.co/Phoonnx/vits-fa_ir-amir-espeak-v2
- Upstream original: https://huggingface.co/SadeghK/persian-text-to-speech/tree/main/farsi/amir
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
