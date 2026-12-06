# Phoonnx/coqui-vits-el-cv-vits

## Resumen

coqui-vits-el-cv-vits es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui a partir de su suite TTS (version 0.8.0) y empaquetado por Phoonnx en formato ONNX para su uso con la librería phoonnx. El modelo genera audio a partir de texto en griego moderno (el-GR) y fue entrenado con el corpus Common Voice, lo que lo orienta a voces de dominio general en ese idioma.

La relevancia de este modelo radica en su formato de despliegue: al estar empaquetado en ONNX y disponible a través de phoonnx, puede ejecutarse tanto en Python como en el ecosistema OVOS (Open Voice OS) para asistentes de voz, y también en el navegador mediante phoonnx.js. Es una opción ligera (0,1 GB de repositorio) para integrar TTS en griego sin depender de infraestructura pesada.

Se trata de un modelo especializado y de nicho: un único idioma, una única voz, sin capacidades de clonación ni control de estilo, pero con una licencia permisiva (BSD-3-Clause) que facilita su uso comercial. Su entrada no es texto crudo, sino fonemas en alfabeto IPA generados por espeak-ng, lo que condiciona su pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | griego moderno (el-GR) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (empaquetado para phoonnx) |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de síntesis de voz que combina un codificador de texto, un prior variacional, un decodificador basado en normalizing flows y un discriminador adversarial entrenado con pérdidas de reconstrucción y adversariales, además de un aligner monotónico para aprender la alineación texto-audio sin supervisión explícita. El modelo genera waveform directamente a partir de fonemas, sin necesidad de un vocoder separado.

El modelo fue entrenado por Coqui sobre el corpus Common Voice en griego (el-GR), según se desprende de la nomenclatura `cv` y de la tabla de licencias de la model card. No se especifican en la información disponible el número de horas de audio, el número de tokens ni si se aplicaron etapas de RLHF o ajuste fino adicional. La entrada del modelo son fonemas en alfabeto IPA producidos por espeak-ng, y el front-end de texto se gestiona mediante la librería scriptconv, que normaliza el texto y lo convierte a fonemas antes de la inferencia.

## Capacidades

- Síntesis de voz en griego moderno (el-GR) a partir de texto, generando audio WAV.
- Entrada basada en fonemas IPA generados por espeak-ng (no acepta texto crudo directamente; phoonnx/scriptconv realiza la conversión).
- Ejecución en Python mediante phoonnx y en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante phoonnx.js, con entrada por espeak o unicode.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio de entrada.
- Una única voz; no se documentan capacidades de clonación, control de estilo, emoción ni prosodia ajustable.

## Casos de uso

- Asistentes de voz en griego para OVOS: el modelo se integra como plugin TTS en `mycroft.conf`, permitiendo que un asistente doméstico responda en griego moderno con síntesis local y sin dependencia de servicios en la nube.
- Lectura de contenido en aplicaciones web: mediante phoonnx.js, se puede sintetizar texto en griego directamente en el navegador para lectores de artículos, noticias o documentación, sin enviar datos a un servidor.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla o aplicaciones de lectura que necesiten una voz en griego con licencia permisiva para distribución comercial.
- Sistemas de anuncios y avisos automatizados: generación de mensajes de voz en griego para transporte público, aeropuertos o comercios, donde el texto es dinámico y el audio se genera bajo demanda.
- Prototipado rápido de interfaces de voz: al ser un modelo ligero (0,1 GB) y en ONNX, permite iterar en el desarrollo de productos de voz en griego sin infraestructura de GPU dedicada.
- Localización de contenido multimedia: generación de pistas de voz en griego para vídeos, tutoriales o cursos, aprovechando la licencia BSD-3-Clause para uso comercial.
- Investigación en TTS de bajos recursos: como punto de partida o línea base para experimentos con VITS en griego y para comparar con otros sistemas en el mismo idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,1 GB) y la naturaleza de VITS, es plausible su ejecución en CPU, aunque no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño reducido del modelo sugiere que sí, pero no se aporta dato oficial.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, phoonnx.js (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de TTS en griego que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo de un solo idioma (el-GR); no soporta otros idiomas.
- Una única voz; sin control de estilo, emoción, velocidad ni prosodia documentado.
- La entrada debe ser fonemas IPA generados por espeak-ng; si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras, según advierte la model card.
- Requiere espeak-ng instalado en el sistema (o el extra `phoonnx[espeak]`), lo que añade una dependencia externa al despliegue.
- Riesgo de alucinación acústica y errores de pronunciación en palabras fuera del dominio de Common Voice (nombres propios, términos técnicos, siglas).
- No se documentan sesgos específicos, pero al entrenarse con Common Voice puede reflejar los sesgos de acento y registro de ese corpus.
- Licencia BSD-3-Clause: permisiva y apta para uso comercial, pero conviene verificar las condiciones del corpus Common Voice subyacente y las notas de licencia del upstream.
- No apta para clonación de voz ni para síntesis expresiva; su uso en producción debe limitarse a lectura neutra.
- Ausencia de benchmarks publicados: no hay métricas objetivas (MOS, WER) que permitan evaluar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-el-cv-vits
- Upstream (Coqui TTS v0.8.0): https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--el--cv--vits.zip
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
