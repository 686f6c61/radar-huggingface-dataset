# Phoonnx/vits-pl_pl-darkman-medium-espeak

## Resumen

vits-pl_pl-darkman-medium-espeak es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Rhasspy como parte del proyecto Piper y reempaquetado por Phoonnx para su librería de inferencia ONNX homónima. El modelo convierte texto en polaco (pl-PL) en audio inteligible, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA, y está pensado para integrarse en asistentes de voz y sistemas embebidos.

La relevancia de este modelo es práctica: ofrece TTS neuronal en un paquete ONNX de apenas 0,1 GB, lo que permite despliegue en CPU y dispositivos de recursos limitados sin depender de GPUs. Se trata de una voz de calidad "medium" del catálogo Piper, lo que implica un compromiso entre fidelidad acústica y velocidad de inferencia.

Es importante señalar que este repositorio ha sido reemplazado por una versión posterior (v2) que reentrena la voz sobre los modelos base de Piper 1.5. La ficha describe el modelo original tal y como aparece en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantización | no disponible (pesos ONNX empaquetados) |
| Idiomas soportados | polaco (pl-PL) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamaño del repositorio | 0,1 GB |
| Autor original | Rhasspy (proyecto Piper) |
| Empaquetado | Phoonnx |
| Librería | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional condicionado por texto, un decodificador basado en flujos normalizadores y un discriminador adversarial para el entrenamiento. El modelo genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado, lo que simplifica el pipeline y reduce la latencia.

Según la model card, esta voz procede de la colección Piper (rhasspy/piper-voices, ruta pl/pl_PL/darkman/medium) y fue reentrenada por el proyecto upstream sobre los modelos base de Piper 1.5. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino con preferencias. El texto de entrada se normaliza y convierte a fonemas mediante scriptconv con el fonemizador espeak-ng (EspeakPhonemizer de scriptconv_copyleft.phonemizers.mul).

## Capacidades

- Síntesis de voz a partir de texto en polaco (pl-PL), con salida en formato WAV.
- Conversión de texto a fonemas IPA mediante espeak-ng, con normalización previa del texto a cargo de scriptconv.
- Inferencia sobre ONNX, ejecutable en CPU sin GPU dedicada.
- Integración con OVOS mediante el plugin ovos-tts-plugin-phoonnx, configurable a través de mycroft.conf.
- Ejecución en navegador a través de phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje: es exclusivamente un modelo TTS.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz domésticos en polaco: el modelo se integra en OVOS mediante el plugin ovos-tts-plugin-phoonnx y permite a un asistente local responder verbalmente en polaco sin depender de servicios en la nube, gracias a su reducido tamaño (0,1 GB) y ejecución en CPU.
- Lectura de notificaciones y alertas en sistemas embebidos: al ser un modelo ONNX ligero, puede desplegarse en dispositivos de recursos limitados (Raspberry Pi, routers, altavoces inteligentes) para leer mensajes del sistema o notificaciones en polaco.
- Accesibilidad para personas con discapacidad visual: conversión de texto de pantalla a voz en polaco en aplicaciones de escritorio o móviles, con latencia baja al no requerir GPU.
- Audiolibros y contenido pregrabado: generación por lotes de narraciones en polaco para podcasts, artículos o material educativo, usando la API de phoonnx en Python.
- Pruebas de integración continua de pipelines de voz: al ser un modelo pequeño y determinista, resulta adecuado para validar flujos de TTS en CI/CD sin costes de infraestructura elevados.
- Prototipado de interfaces conversacionales en polaco: desarrolladores que necesiten una voz funcional para demos o pruebas de concepto pueden cargar el modelo con TTSModelManager y sintetizar frases rápidamente.
- Síntesis en el navegador: mediante phoonnx.js, se puede ofrecer TTS en polaco del lado del cliente sin enviar texto a un servidor, útil para aplicaciones web con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está empaquetado en ONNX y está pensado para ejecución en CPU.
- GPU recomendadas: no se especifican; al ser un modelo de 0,1 GB, no requiere GPU dedicada.
- ¿Cabe en GPU consumer? Sí, con holgura; cualquier GPU con más de 1 GB de memoria podría alojarlo, aunque no es necesario.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se mencionan vLLM, llama.cpp ni TGI, que no aplican a modelos TTS.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamaño | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| vits-pl_pl-darkman-medium-espeak (este) | VITS | pl-PL | 0,1 GB | MIT | ONNX | Voz Piper medium reempaquetada por Phoonnx |
| Phoonnx/vits-pl_pl-darkman-medium-espeak-v2 | VITS | pl-PL | no disponible | MIT (según upstream) | ONNX | Reentrenada sobre Piper 1.5; reemplaza a este repositorio |
| Otras voces Piper pl_PL (catálogo rhasspy/piper-voices) | VITS | pl-PL | variable | MIT | ONNX | Catálogo upstream con múltiples voces y calidades |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo reemplazado: el propio autor indica que la versión v2 sustituye a este repositorio, por lo que se recomienda evaluar la v2 para nuevos despliegues.
- Dependencia de espeak-ng: la calidad de la síntesis depende de la instalación de espeak-ng; si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Cobertura lingüística limitada: solo soporta polaco (pl-PL); no es multilingüe.
- Sin datos de entrenamiento publicados: no se puede evaluar el sesgo del dataset ni la cobertura de acentos o registros.
- Riesgo de alucinación acústica: como todo modelo generativo de audio, puede producir pronunciaciones incorrectas o artefactos en textos con números, siglas o nombres propios no vistos en entrenamiento.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del upstream (rhasspy/piper-voices) y de espeak-ng, que puede tener condiciones propias.
- Sin benchmarks publicados: no hay métricas objetivas de calidad (MOS, WER) en la información disponible para este empaquetado concreto.
- Formato ONNX específico de phoonnx: no es directamente compatible con otros runners TTS sin conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-pl_pl-darkman-medium-espeak
- Versión v2 que reemplaza a este modelo: https://huggingface.co/Phoonnx/vits-pl_pl-darkman-medium-espeak-v2
- Upstream Piper voices (pl/pl_PL/darkman/medium): https://huggingface.co/rhasspy/piper-voices/tree/main/pl/pl_PL/darkman/medium
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Documentación de VITS (referencia de arquitectura): no disponible en la información proporcionada.
