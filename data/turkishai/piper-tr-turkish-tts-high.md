# turkishai/piper-tr-turkish-tts-high

## Resumen

piper-tr-turkish-tts-high es un modelo de síntesis de voz (text-to-speech) para turco, desarrollado por el usuario turkishai como réplica de los pesos originales de dcx514ai/piper-tr-turkish-tts-high. Se construye sobre la arquitectura Piper VITS y ofrece una única voz de hablante, denominada Cem, entrenada con 4490 grabaciones. Su propósito es convertir texto turco en audio de forma completamente local, sin depender de servicios en la nube.

El modelo se distribuye en dos variantes ONNX: una en FP32 de 84,9 MB y otra cuantizada dinámicamente a INT8 de 30,8 MB, recomendada para CPU y Raspberry Pi. La inferencia consume 21,0 millones de parámetros y genera audio a 24000 Hz usando espeak-ng como sistema de fonemas para turco (256 fonemas). Con un RTF medio de 0,4 en un Intel 14600K, es más rápido que el tiempo real en CPU de consumo.

Es relevante ahora porque el repositorio se publicó el 24 de diciembre de 2026 y ofrece una alternativa ligera, con licencia MIT y despliegue offline, para aplicaciones de accesibilidad, lectura de contenidos y asistentes embebidos en turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper VITS, híbrido personalizado (resblock=1, upsample_initial_channel=512) |
| Parametros totales | 21,0 millones (parámetros de inferencia) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, sin ventana de contexto de texto) |
| Tipos de cuantizacion | FP32 (last.onnx) e INT8 dinámica (last.q8.onnx) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | ONNX (last.onnx, last.q8.onnx) con configuración JSON asociada |
| Frecuencia de muestreo | 24000 Hz |
| Fonemas | 256 (espeak-ng/tr) |
| Hablantes | 1 (Cem) |
| Entrenamiento | 437 épocas, ~1,77 millones de pasos, 4490 enunciados |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Piper VITS, una variante híbrida de VITS adaptada para síntesis de voz rápida en CPU. En esta configuración concreta se emplean resblock=1 y upsample_initial_channel=512. El texto turco se convierte a fonemas mediante espeak-ng/tr, con un inventario de 256 fonemas, y se sintetiza voz de un único hablante (Cem) a 24000 Hz.

El entrenamiento se realizó durante 437 épocas, equivalentes a aproximadamente 1,77 millones de pasos, sobre un corpus de 4490 enunciados del hablante Cem. No se dispone de información sobre la composición detallada del dataset, el uso de RLHF/DPO ni innovaciones adicionales como decodificación especulativa o atención lineal. La cuantización INT8 dinámica reduce el tamaño del archivo en torno a un 64 % con una pérdida de calidad mínima según el autor.

## Capacidades

- Síntesis de voz a partir de texto en turco (tr), con una única voz de hablante (Cem).
- Generación de audio a 24000 Hz mediante ONNX, ejecutable completamente en local.
- Inferencia en CPU, orientada a entornos sin GPU y a dispositivos como Raspberry Pi.
- Variante INT8 para reducir el tamaño del modelo y el consumo de recursos.
- Integración con la CLI de Piper (pip install piper-tts).
- No incluye soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento, al tratarse de un modelo TTS puro.

## Casos de uso

- Lectura de contenidos en aplicaciones de accesibilidad para personas con discapacidad visual: el modelo convierte artículos o noticias en turco en audio local sin conexión, con un RTF de 0,4 en CPU.
- Asistentes de voz embebidos en Raspberry Pi: la variante INT8 de 30,8 MB permite generar respuestas habladas en dispositivos con recursos limitados.
- Sistemas de megafonía o avisos automáticos en transporte y comercio: se puede integrar la CLI de Piper en scripts que sinteticen mensajes dinámicos en turco.
- Generación de audiolibros o pódcast automatizados: la inferencia más rápida que el tiempo real facilita procesar lotes de texto en CPU.
- Aplicaciones educativas de idiomas: permite escuchar pronunciaciones de texto turco, con especial utilidad en palabras con la letra "ğ".
- Prototipado de interfaces conversacionales offline: sirve como componente TTS en pipelines locales sin coste de API ni dependencia de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU. La variante FP32 ocupa 84,9 MB y la INT8 30,8 MB en disco y memoria.
- GPU recomendadas: no disponibles ni necesarias; el autor recomienda CPU.
- Cabe en cualquier GPU de consumo y en CPU de consumo; la variante INT8 está recomendada para Raspberry Pi y equipos solo CPU.
- Opciones de despliegue: CLI de Piper (pip install piper-tts), ONNX Runtime; el repositorio indica la librería piper.
- Latencia y throughput: RTF medio de 0,4 en un Intel 14600K (menor que 1 implica más rápido que el tiempo real).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| piper-tr-turkish-tts-high | 21,0M | no aplica (TTS) | RTF 0,4 en Intel 14600K | MIT | Hugging Face (turkishai, réplica de dcx514ai) |
| piper-tr-turkish-tts-xlow | 1,7M | no aplica (TTS) | no disponible | no disponible | Hugging Face (dcx514ai) |
| Otros modelos TTS turcos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se ha documentado información sobre sesgos; el modelo se limita a una única voz (Cem) y a un único idioma (turco).
- Riesgo de alucinación: propio de un sistema TTS, puede producir pronunciaciones incorrectas en palabras poco frecuentes o con la letra "ğ", como señala la propia model card al proponer comparar las variantes FP32 e INT8.
- Limitaciones de contexto o idioma: solo soporta turco (tr); no cubre otros idiomas ni cambio de hablante.
- Restricciones de licencia: MIT, permite uso comercial y modificación con atribución.
- Caveats para producción: la model card indica que esta copia conserva los pesos de dcx514ai/piper-tr-turkish-tts-high y que la atribución debe hacerse al trabajo original; es necesario colocar el archivo JSON de configuración junto al ONNX con el mismo nombre.
- La cuantización INT8 reduce el tamaño un 64 % con pérdida mínima, pero conviene validar la calidad perceptual antes de desplegar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/turkishai/piper-tr-turkish-tts-high
- Modelo original: https://huggingface.co/dcx514ai/piper-tr-turkish-tts-high
- Modelo xlow relacionado: https://huggingface.co/dcx514ai/piper-tr-turkish-tts-xlow
- Repositorio Piper: https://github.com/rhasspy/piper
- Dataset de evaluación: https://huggingface.co/datasets/mihuai/turkish-tts-eval
- Tarjeta de prueba: https://turkishai-blog.static.hf.space/kartlar/piper-tr-turkish-tts-high.html
- Artículo relacionado: https://turkishai-blog.static.hf.space/posts/turkce-ses-verisi.html
- Lista de modelos: https://turkishai-blog.static.hf.space/modeller.html
- Licencia MIT: https://opensource.org/license/mit
