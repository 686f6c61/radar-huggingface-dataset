# opticsWolf/supertonic-3

## Resumen

Supertonic 3 es un sistema de síntesis de voz (text-to-speech) ligero diseñado para inferencia local, desarrollado por Supertone Inc. El modelo se distribuye en formato ONNX y se ejecuta íntegramente en el dispositivo mediante ONNX Runtime, sin necesidad de llamadas a la nube para la síntesis. Esta ficha describe el repositorio `opticsWolf/supertonic-3`, un espejo no modificado del original `Supertone/supertonic-3`, mantenido para que el software downstream pueda seguir descargando los pesos tras el archivado del proyecto upstream.

La versión 3 amplía la cobertura lingüística de 5 a 31 idiomas respecto a Supertonic 2, mejora la estabilidad de lectura (reduce fallos de repetición y omisión, especialmente en enunciados cortos y largos) y aumenta la similitud del hablante en el conjunto de idiomas compartidos. Incorpora además etiquetas de expresión simples como `<laugh>`, `<breath>` y `<sigh>`.

El modelo está pensado para despliegue on-device: el repositorio ocupa 0,4 GB, lo que sugiere un tamaño compacto adecuado para entornos con recursos limitados. La licencia es BigScience Open RAIL-M, con restricciones de uso basadas en el uso (sección 4 y anexo A).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (sistema TTS basado en ONNX Runtime) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 31: en, ko, ja, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi |
| Licencia | BigScience Open RAIL-M (openrail) |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,4 GB |
| Libreria | supertonic |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de atención o componentes de vocoder). Se sabe que el sistema se ejecuta con ONNX Runtime y que el paquete incluye estilos de voz predefinidos fijos para inferencia local inmediata, además de soporte para estilos de voz personalizados zero-shot mediante JSON construidos a partir de audio de referencia (herramienta Supertonic Voice Builder).

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF/DPO. Las mejoras declaradas en la versión 3 son: ampliación a 31 idiomas, mayor estabilidad de lectura con menos fallos de repetición y omisión, mayor similitud del hablante y soporte de etiquetas de expresión.

## Capacidades

- Síntesis de voz multilingüe en 31 idiomas, incluyendo español, inglés, coreano, japonés, árabe, hindi y la mayoría de lenguas europeas.
- Inferencia local on-device mediante ONNX Runtime, sin dependencia de la nube.
- Estilos de voz predefinidos incluidos en el paquete de pesos abiertos.
- Soporte de estilos de voz personalizados zero-shot a partir de audio de referencia (mediante Voice Builder).
- Etiquetas de expresión simples: `<laugh>`, `<breath>`, `<sigh>`.
- Mejora de estabilidad en enunciados cortos y largos (menos repeticiones y omisiones).
- SDK de Python (`pip install supertonic`) con descarga automática de assets.
- Salida de audio WAV con duración reportada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede generar respuestas de voz en múltiples idiomas para sistemas IVR o asistentes telefónicos, ejecutándose localmente para reducir latencia y costes de API de terceros.
- Audiolibros y narración: con estilos de voz personalizados zero-shot y etiquetas de expresión, permite narrar textos largos con voces consistentes y matices expresivos.
- Accesibilidad: lectura en voz alta de contenido web o documentos para usuarios con discapacidad visual, en 31 idiomas y sin conexión a internet.
- Doblaje y localización de contenido: síntesis en varios idiomas con estilos de voz adaptables para vídeos, pódcasts o material formativo.
- Asistentes de voz embebidos: integración en dispositivos con recursos limitados (el repo pesa 0,4 GB y usa ONNX) para interfaces de voz en kioscos, electrodomésticos o automoción.
- Prototipado de personajes y videojuegos: generación de voces de personaje (incluidos registros como personajes ancianos o de carácter) con estilos personalizados a partir de audio de referencia.
- Generación de avisos y notificaciones: síntesis rápida de mensajes cortos en aplicaciones móviles o sistemas de megafonía, aprovechando la estabilidad mejorada en enunciados cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (0,4 GB) sugiere un modelo compacto que podría ejecutarse en CPU, pero no se confirma en la información.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el diseño on-device y el uso de ONNX Runtime apuntan a que puede ejecutarse en hardware de consumo, pero no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime; SDK de Python `supertonic` (`pip install supertonic`).
- Latencia y throughput: no disponible (la model card describe el sistema como "lightning fast" pero no aporta cifras).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la información proporcionada para establecer una comparativa rigurosa con otros sistemas TTS. Se indica "no disponible".

## Limitaciones y advertencias

- Licencia BigScience Open RAIL-M con restricciones de uso basadas en el uso (sección 4 y anexo A): entre otras, no usar el modelo para suplantar a una persona sin consentimiento y divulgar que el audio generado es sintético.
- Riesgo de suplantación de identidad y deepfakes: el soporte de estilos de voz zero-shot a partir de audio de referencia exige controles de consentimiento y divulgación en producción.
- No se especifican sesgos conocidos ni limitaciones de idioma más allá de la cobertura declarada de 31 idiomas.
- No se detallan limitaciones de calidad por idioma ni tasas de error de pronunciación.
- El repositorio es un espejo no modificado; el proyecto upstream está archivado, lo que puede afectar al mantenimiento y soporte a largo plazo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que no aporta señal de validación comunitaria.
- No se dispone de información sobre latencia, throughput ni requisitos de hardware, lo que dificulta planificar despliegues en producción.

## Enlaces

- Repositorio espejo: https://huggingface.co/opticsWolf/supertonic-3
- Repositorio original (upstream): https://huggingface.co/Supertone/supertonic-3
- Commit del espejo: https://huggingface.co/Supertone/supertonic-3/tree/3cadd1ee6394adea1bd021217a0e650ede09a323
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Supertone/supertonic-3
- Código en GitHub: https://github.com/supertone-inc/supertonic
- SDK de Python en PyPI: https://pypi.org/project/supertonic/
- Demo de muestras de audio: https://supertonic3.github.io/
- Supertonic Voice Builder: https://supertonic.supertone.ai/voice-builder
