# Phoonnx/vits-it_it-paola

## Resumen

vits-it_it-paola es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado en formato ONNX para su uso con la librería phoonnx. El modelo original fue entrenado por paolapersico1 como parte del proyecto Piper-TTS-Italian, y Phoonnx lo ha reempaquetado para integrarlo en su ecosistema de TTS. Está especializado exclusivamente en italiano (it-IT) y utiliza fonemas espeak en alfabeto IPA como entrada de texto.

El modelo resuelve la necesidad de generar voz sintética en italiano de forma local y ligera: el repositorio completo ocupa aproximadamente 0,1 GB, lo que lo hace adecuado para despliegues en dispositivos con recursos limitados. Su licencia CC0-1.0 permite uso sin restricciones, incluido el comercial, lo que lo convierte en una opción atractiva para integraciones en asistentes de voz y aplicaciones de accesibilidad.

Es relevante señalar que este repositorio ha sido sustituido por una versión posterior, Phoannx/vits-it_it-paola-espeak-v2, que reentrena la voz sobre los modelos base de Piper 1.5. Por tanto, para nuevos proyectos se recomienda evaluar la versión v2, aunque esta ficha documenta el modelo original por su disponibilidad pública y su licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo ocupa 0,1 GB, lo que sugiere un modelo compacto) |
| Idiomas soportados | italiano (it-IT) |
| Licencia | CC0-1.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Autor original | paolapersico1 |
| Empaquetado | Phoonnx |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador variacional (VAE), un discriminador adversarial y un decodificador basado en normalizing flows para generar waveforms directamente a partir de fonemas. Este enfoque permite entrenar el modelo de forma conjunta sin necesidad de alineamientos explícitos entre texto y audio, lo que simplifica el pipeline y mejora la naturalidad del habla generada. El modelo original fue entrenado por paolapersico1 dentro del proyecto Piper-TTS-Italian, utilizando la voz "paola" en calidad medium.

El empaquetado de Phoonnx convierte los pesos a formato ONNX para su ejecución con su librería Python y con el plugin OVOS (ovos-tts-plugin-phoonnx). La entrada de texto pasa por la librería scriptconv, que normaliza el texto y lo convierte a fonemas espeak mediante el fonemizador EspeakPhonemizer. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card no proporciona estos detalles. La versión v2 de este modelo reentrena la voz sobre los modelos base de Piper 1.5, lo que sugiere mejoras en la calidad respecto a esta versión original.

## Capacidades

- Síntesis de voz en italiano (it-IT) a partir de texto escrito.
- Generación de audio en formato WAV mediante la API de phoonnx (voice.synthesize_wav).
- Conversión de texto a fonemas IPA mediante espeak-ng o espyak (port de espeak-ng incluido en phoonnx).
- Integración con el ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecución local en Python sin dependencia de servicios en la nube.
- Ejecución en navegador mediante phoonnx.js (según la documentación de proyectos relacionados).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (es un modelo TTS, no un LLM).
- No soporta visión, audio de entrada ni modo thinking.
- Capacidad multilingüe limitada exclusivamente al italiano.

## Casos de uso

- Asistentes de voz locales en italiano: el modelo puede integrarse en OVOS o en aplicaciones Python para generar respuestas habladas en italiano sin conexión a internet, gracias a su reducido tamaño (0,1 GB) y a su licencia CC0 que no impone restricciones de uso.
- Lectura de textos y accesibilidad: conversión de artículos, documentos o notificaciones a voz para usuarios con discapacidad visual, ejecutándose en hardware modesto por su formato ONNX compacto.
- Sistemas de megafonía y anuncios automatizados: generación de avisos pregrabados o dinámicos en italiano para aeropuertos, estaciones o comercios, donde la latencia de un modelo VITS es adecuada para síntesis en tiempo real.
- Integración en aplicaciones web mediante phoonnx.js: el modelo puede ejecutarse en el navegador para dar voz a interfaces web en italiano sin enviar texto a servidores externos, lo que protege la privacidad del usuario.
- Prototipado de productos de voz: gracias a su licencia CC0-1.0 y a su instalación sencilla (pip install --pre phoonnx), es útil para validar ideas de productos TTS en italiano antes de invertir en modelos comerciales o de mayor calidad.
- Educación y aprendizaje de idiomas: generación de pronunciaciones de ejemplo en italiano para aplicaciones de aprendizaje, aunque con la advertencia de que espyak puede producir errores en algunos fonemas respecto a espeak-ng.
- Automatización de contenidos audiovisuales: narración de vídeos o pódcast en italiano de forma batch, donde la calidad medium del modelo es suficiente para contenido no crítico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB, por lo que el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer e incluso podría ejecutarse en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre es suficiente; no se requiere A100 ni H100. Una RTX 4090 o una GTX 1650 serían igualmente válidas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en Raspberry Pi o dispositivos embebidos (dado el tamaño del repo).
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS VITS.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Tamano repo | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| vits-it_it-paola (este) | VITS | it-IT | 0,1 GB | CC0-1.0 | ONNX | Sustituido por v2 |
| Phoannx/vits-it_it-paola-espeak-v2 | VITS | it-IT | no disponible | no disponible | ONNX | Reentrenado sobre Piper 1.5; reemplaza a este |
| paolapersico1/Piper-TTS-Italian (paola/medium) | VITS (Piper) | it-IT | no disponible | CC0-1.0 (según upstream) | no disponible | Modelo original upstream |
| Otros modelos Piper en italiano | VITS (Piper) | it-IT | variable | variable | ONNX | Alternativas de la comunidad Piper |

No se dispone de datos de benchmarks que permitan comparar el rendimiento objetivo (MOS, latencia, inteligibilidad) con estas alternativas.

## Limitaciones y advertencias

- Modelo sustituido: la model card indica explícitamente que la versión v2 (Phoannx/vits-it_it-paola-espeak-v2) reemplaza a este repositorio, por lo que su uso en producción nueva no está recomendado.
- Idioma único: solo soporta italiano (it-IT); no es multilingüe.
- Dependencia de espeak-ng: los fonemas provienen de espeak-ng; si se usa el port espyak incluido en phoonnx, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Calidad "medium": la voz original es de calidad medium, no de alta fidelidad; puede no ser adecuada para aplicaciones que requieran naturalidad máxima.
- Sin datos de sesgos: no se ha publicado información sobre sesgos de género, acento o prosodia en la model card.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero el modelo puede generar pronunciaciones incorrectas ante texto no normalizado o fonemas fuera de su distribución de entrenamiento.
- Licencia CC0-1.0: permite uso comercial sin restricciones, pero se recomienda verificar la licencia del upstream original (paolapersico1/Piper-TTS-Italian) por si hubiera condiciones adicionales no reflejadas.
- Sin benchmarks publicados: no hay métricas objetivas de calidad (MOS, WER) disponibles en la información proporcionada.
- Fecha de creación futura: el repositorio figura creado en 2026-11-14, lo que puede indicar un error de metadatos o una fecha de planificación; conviene verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-it_it-paola
- Versión v2 (reemplazo): https://huggingface.co/Phoonnx/vits-it_it-paola-espeak-v2
- Upstream original: https://huggingface.co/paolapersico1/Piper-TTS-Italian/tree/main/paola/medium
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
