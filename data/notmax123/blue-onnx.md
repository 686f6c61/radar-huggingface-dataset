# notmax123/blue-onnx

## Resumen

Blue ONNX es el paquete de checkpoints en formato ONNX para BlueTTS, un sistema de síntesis de voz (text-to-speech) desarrollado por maxmelichov y publicado en Hugging Face bajo el usuario notmax123. Su objetivo principal es la síntesis de voz en hebreo nativo con calidad alta, incluyendo soporte de nikud (diacríticos vocálicos) y desambiguación de homógrafos frecuentes, manteniendo una velocidad adecuada para uso en tiempo real y por lotes. El repositorio contiene únicamente los pesos ONNX de inferencia; los pesos en PyTorch/Safetensors para entrenamiento y ajuste fino se distribuyen por separado en `notmax123/blue`.

El modelo está diseñado para ejecutarse con ONNX Runtime y, opcionalmente, con motores NVIDIA TensorRT, lo que permite despliegue tanto en CPU como en GPU. La base de código de referencia admite además inglés, español, italiano, alemán y segmentos con mezcla de idiomas dentro de una misma locución. Con un tamaño de repositorio de 2,2 GB y licencia MIT, es una opción relevante para proyectos que necesitan TTS multilingüe con énfasis en hebreo y despliegue ligero sin depender de frameworks pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de síntesis de voz; se infiere con ONNX Runtime) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | Multilingüe: hebreo (con nikud), inglés, español, italiano, alemán y segmentos mixtos |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de atención o códec vocacional). Se sabe que el paquete está orientado a inferencia mediante ONNX Runtime, con soporte opcional para motores NVIDIA TensorRT según el repositorio GitHub del proyecto. El procesamiento de grafema a fonema (G2P) para hebreo en inferencia utiliza un modelo ONNX independiente llamado `renikud` (`model.onnx`), que debe descargarse por separado desde `thewh1teagle/renikud`.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas concretas más allá del enfoque en calidad de hebreo nativo, la desambiguación de homógrafos y el soporte de segmentos multilingües en una misma locución.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en hebreo con soporte de nikud.
- Desambiguación de homógrafos comunes en hebreo.
- Soporte multilingüe: inglés, español, italiano y alemán, además de hebreo.
- Manejo de segmentos con mezcla de idiomas dentro de una misma locución.
- Inferencia rápida mediante ONNX Runtime, con opción de aceleración con NVIDIA TensorRT.
- Ejecución en CPU, GPU NVIDIA y Apple Silicon (clase M1).
- Uso en tiempo real y en modo por lotes.
- Estilos de voz configurables mediante archivos JSON de estilo (`voices/*.json`).
- No se menciona soporte de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Audiolibros en hebreo: el modelo puede sintetizar texto largo con nikud y desambiguación de homógrafos, produciendo locuciones naturales para narración de libros completos gracias a su velocidad de inferencia en GPU y CPU.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla que necesiten síntesis de voz en hebreo de calidad nativa, ejecutándose en CPU sin requerir GPU dedicada.
- Asistentes de voz multilingües: el soporte de segmentos mixtos (hebreo, inglés, español, italiano, alemán) permite gestionar respuestas que combinan idiomas dentro de una misma interacción.
- Pipelines de radiodifusión: generación por lotes de locuciones para boletines o anuncios, aprovechando el rendimiento en modo batch y la opción de TensorRT para acelerar la producción.
- Aplicaciones web de TTS: despliegue mediante ONNX Runtime en entornos con recursos limitados, como demuestra la demo en navegador disponible en bluetts.com y el Space de Hugging Face.
- Generación de contenido educativo: creación de material audio en hebreo para cursos, con control de estilo de voz mediante archivos JSON y capacidad de procesar textos con diacríticos.
- Sistemas de atención telefónica automatizada: síntesis en tiempo real de respuestas pregrabadas dinámicamente, con latencia reducida gracias al formato ONNX y la aceleración opcional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente datos orientativos de velocidad (RTF) sin cifras concretas:

| Hardware | Velocidad aproximada | ~1 h de audio |
|---|---|---|
| NVIDIA RTX 3090 (GPU) | RTF muy alto | del orden de segundos |
| CPU típica | RTF alto | del orden de minutos |
| Apple M1 (clase) | RTF alto | del orden de pocos minutos |

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 2,2 GB en disco, pero no se especifica el consumo de memoria en inferencia.
- GPU recomendadas: NVIDIA RTX 3090 (referencia reportada); compatible con motores NVIDIA TensorRT para aceleración.
- CPU: funciona en CPU típica con RTF alto según la model card.
- Apple Silicon: soportado en equipos clase M1 con RTF alto.
- Opciones de despliegue: ONNX Runtime (principal), NVIDIA TensorRT (opcional), integración mediante la librería Python `src.blue_onnx.BlueTTS` del repositorio BlueTTS. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras exactas; solo las estimaciones cualitativas de la tabla anterior.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparativas con otros sistemas TTS como XTTS, Bark, Piper o Coqui TTS. No disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no aplica de forma directa en TTS, pero no se detalla el comportamiento ante texto ambiguo o fuera de dominio.
- Limitaciones de contexto o idioma: el foco principal es hebreo; el rendimiento en inglés, español, italiano y alemán no está cuantificado en la model card.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución; consultar el repositorio BlueTTS para condiciones completas.
- Dependencia externa: el G2P de hebreo requiere descargar el modelo `renikud` (`model.onnx`) por separado desde `thewh1teagle/renikud`; sin él, la síntesis en hebreo no funciona correctamente.
- Este repositorio contiene solo pesos ONNX de inferencia; para entrenamiento, ajuste fino o exportación de nuevas voces hay que usar `notmax123/blue` (PyTorch/Safetensors).
- El repo id es sensible a mayúsculas: `notmax123/blue-onnx`.
- No se detallan requisitos de memoria ni latencias exactas, lo que dificulta dimensionar despliegues en producción.
- El modelo tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/notmax123/blue-onnx
- Pesos PyTorch/Safetensors: https://huggingface.co/notmax123/blue
- Repositorio GitHub BlueTTS: https://github.com/maxmelichov/BlueTTS
- Demo en navegador: https://bluetts.com
- Space de Hugging Face: https://huggingface.co/spaces/notmax123/BlueV2
- Sitio web del proyecto: https://lightbluetts.com/
- Modelo renikud (G2P hebreo): https://huggingface.co/thewh1teagle/renikud
- ONNX Runtime: https://onnxruntime.ai/
