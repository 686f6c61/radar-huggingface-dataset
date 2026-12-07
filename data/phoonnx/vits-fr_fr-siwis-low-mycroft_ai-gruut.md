# Phoonnx/vits-fr_fr-siwis-low-mycroft_ai-gruut

## Resumen

El modelo `vits-fr_fr-siwis-low-mycroft_ai-gruut` es un sistema de síntesis de voz (text-to-speech) en francés de Francia basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su suite de voces de Mimic 3. Phoonnx lo ha reempaquetado en formato ONNX para su propia librería de TTS, de modo que pueda ejecutarse de forma ligera tanto en Python como en el ecosistema de asistentes OVOS.

El modelo toma texto en francés, lo normaliza y lo convierte a fonemas IPA mediante el fonemizador gruut, y genera audio de voz. Se trata de una variante de calidad "low" del voice `siwis`, lo que implica un modelo compacto y rápido, apto para despliegue en dispositivos con recursos limitados. El repositorio ocupa aproximadamente 0,1 GB, lo que confirma su naturaleza ligera.

Es relevante para proyectos de asistentes de voz de código abierto que necesiten una voz francesa funcional sin depender de servicios en la nube, especialmente en el contexto de OVOS/Mycroft. No es un modelo de propósito general ni compite con sistemas TTS neuronales de gran escala: es una pieza de infraestructura de voz para pipelines de asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica contexto de texto largo) |
| Tipos de cuantizacion | no disponible (pesos ONNX empaquetados; no se documentan variantes) |
| Idiomas soportados | fr-FR (francés de Francia) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut, alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado con pérdidas de reconstrucción y adversariales. Genera waveform directamente a partir de fonemas, sin necesidad de un vocoder externo separado.

El modelo concreto procede del repositorio `mimic3-voices` de Mycroft AI, en la ruta `voices/fr_FR/siwis_low`. No se dispone de información sobre el número de horas de audio de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino posteriores. La variante "low" indica una configuración de menor capacidad que la versión estándar, orientada a eficiencia. El front-end de texto usa el fonemizador gruut de la librería scriptconv, que normaliza el texto y lo convierte a fonemas IPA antes de la inferencia.

## Capacidades

- Síntesis de voz en francés de Francia (fr-FR) a partir de texto plano.
- Conversión de texto a fonemas IPA mediante gruut, con normalización previa del texto.
- Generación de audio en formato WAV a través de la API de phoonnx (`synthesize_wav`).
- Integración como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Ejecución local mediante pesos ONNX, sin dependencia de servicios externos.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- No dispone de modo thinking ni capacidades multimodales.

## Casos de uso

- Asistentes de voz locales en francés: el modelo se integra en OVOS como módulo TTS y permite que un asistente doméstico responda en francés sin enviar texto a la nube, gracias a su ejecución ONNX local y su tamaño reducido.
- Lectura de notificaciones y alertas: en sistemas embebidos o de escritorio, se puede sintetizar texto corto (avisos, recordatorios) con baja latencia y sin conexión.
- Accesibilidad para personas con discapacidad visual: convertir contenido textual en francés a audio en aplicaciones de lectura, aprovechando la licencia abierta para integrarlo en herramientas de código abierto.
- Prototipado rápido de interfaces de voz: al instalarse con `pip install --pre phoonnx "scriptconv[gruut]"`, permite validar flujos de TTS en francés en pocos minutos dentro de un pipeline Python.
- Automatización de locuciones para contenidos internos: generación de avisos o mensajes pregrabados en francés para sistemas de megafonía o telefonía interna, donde la calidad "low" es suficiente.
- Pruebas de regresión en pipelines de voz: servir como voz de referencia ligera en tests automatizados de sistemas de diálogo en francés, verificando que el front-end de fonemas y la síntesis funcionan de extremo a extremo.
- Integración en dispositivos de recursos limitados: su repositorio de ~0,1 GB y formato ONNX lo hacen adecuado para Raspberry Pi u otros equipos sin GPU dedicada, siempre que se acepte la calidad reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (~0,1 GB) se espera un consumo de memoria muy bajo, apto para CPU.
- GPU recomendadas: no se documentan; el modelo está pensado para ejecución en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: sí, con enorme margen, aunque no es necesario GPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS VITS).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-fr_fr-siwis-low-mycroft_ai-gruut (este) | VITS | fr-FR | CC-BY-SA-4.0 | ONNX | Hugging Face, phoonnx |
| Otras voces VITS de la colección Phoonnx | VITS | varios | según voz | ONNX | Hugging Face |
| Voces Mimic 3 originales (Mycroft AI) | VITS | varios | según voz | varios | GitHub MycroftAI/mimic3-voices |
| Piper TTS (voces fr) | VITS | varios | según voz | ONNX | GitHub, Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Calidad "low": al ser una variante de baja capacidad, la naturalidad y fidelidad de la voz serán inferiores a las de modelos TTS de mayor tamaño.
- Idioma único: solo soporta francés de Francia (fr-FR); no se debe esperar un comportamiento correcto en otros idiomas o variantes regionales.
- Dependencia del front-end: requiere el fonemizador gruut y la librería scriptconv; un fallo en la normalización del texto afectará directamente a la pronunciación.
- Licencia CC-BY-SA-4.0: permite uso comercial pero exige atribución y compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- Sin datos de entrenamiento publicados: no se puede evaluar el sesgo de la voz ni la cobertura del dataset; posibles sesgos de género, acento o registro no documentados.
- Riesgo de alucinación acústica: como todo TTS, puede producir artefactos o pronunciaciones erróneas ante texto no visto, siglas o números.
- Sin benchmarks publicados: no hay métricas objetivas de calidad (MOS) ni de latencia que permitan garantizar un SLA en producción.
- Ecosistema limitado: la librería phoonnx está en estado pre-release (`pip install --pre`), lo que implica posible inestabilidad de API.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-fr_fr-siwis-low-mycroft_ai-gruut
- Repositorio upstream (MycroftAI/mimic3-voices, voz fr_FR/siwis_low): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/fr_FR/siwis_low
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
