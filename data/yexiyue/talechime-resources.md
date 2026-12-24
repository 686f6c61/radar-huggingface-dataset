# yexiyue/talechime-resources

## Resumen

`yexiyue/talechime-resources` no es un modelo único, sino el repositorio de recursos de ejecución (runtime) que las aplicaciones TaleChime y CastGlean descargan por revisiones inmutables. Reúne los ficheros necesarios para ejecutar tres backends de síntesis de voz en chino (Kokoro 1.1 Chinese, CosyVoice3 e IndexTTS 2.5), junto con componentes compartidos de normalización de texto (WeText) y modelos de pronunciación (g2pW).

El repositorio está orientado a un despliegue reproducible: cada aplicación descarga ficheros concretos indicando commit, nombre de fichero, tamaño y SHA-256, sin necesidad de autenticación. Los pesos se distribuyen en formatos ONNX y safetensors, y el runtime de Kokoro reparte la carga entre ONNX Runtime (modelo de pronunciación en CPU) y Candle (modelo acústico).

Su relevancia es acotada pero práctica: es la fuente de verdad de pesos y grafos para pipelines TTS en mandarín que quieran fijar versiones exactas. El repositorio ocupa 5,8 GB, no tiene descargas ni likes registrados y la licencia es específica por componente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo único: incluye modelo acústico Kokoro (runtime Candle, pesos F32), CosyVoice3 (HiFT con tensores F0 en F64), IndexTTS 2.5 (pesos F32) y grafos ONNX de normalización de texto |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es un MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantización | No se documenta cuantización; se publican pesos en F32, F64 (tensores F0 de CosyVoice3) y grafos ONNX |
| Idiomas soportados | Chino (zh); IndexTTS incluye diccionario japonés en el frontend de texto y WeText cubre normalización de texto en chino e inglés |
| Licencia | Específica por componente (`component-specific-licenses`): licencia de uso de modelo de bilibili para IndexTTS, avisos de runtime para Kokoro, avisos de CosyVoice3 con textos Apache y PyTorch, y licencia propia de WeText |
| Formato de pesos | safetensors, ONNX y ficheros de configuración/grafos |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: empaqueta artefactos de inferencia de terceros. Para Kokoro 1.1 Chinese se incluyen el modelo acústico en Candle (F32), el modelo de pronunciación g2pW en ONNX, el frontend de mandarín Misaki-zh-v1 y tablas de contexto g2pW; el modelo de pronunciación se ejecuta en CPU con ONNX Runtime y el acústico con Candle. Para CosyVoice3 se publica el vocoder HiFT con tensores F0 en F64, tokenizer y configuración. Para IndexTTS 2.5 se publican pesos y tensores de características en F32 junto con grafos ONNX de normalización de texto y un diccionario japonés. Los grafos compartidos de WeText normalizan texto en chino e inglés para CosyVoice3 e IndexTTS.

Cada backend resuelve sus propias entradas sin descargar el repositorio completo, y el manifiesto de la aplicación indica también ficheros alojados en otros repositorios (por ejemplo, los presets de locutor originales de Kokoro). No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO: esos detalles pertenecen a los proyectos upstream y no se documentan aquí.

## Capacidades

- Síntesis de voz (text-to-speech) en mandarín mediante tres backends: Kokoro 1.1 Chinese, CosyVoice3 e IndexTTS 2.5.
- Normalización de texto en chino e inglés con grafos ONNX compartidos (WeText), empleada por CosyVoice3 e IndexTTS.
- Modelo de pronunciación g2pW para resolver polifonía y contexto en mandarín, ejecutado en CPU con ONNX Runtime.
- Conversión de grafema a fonema con diccionario japonés en el frontend de texto de IndexTTS 2.5.
- Tensores F0 en F64 en el vocoder HiFT de CosyVoice3 para el modelado de prosodia grave.
- Gestión de voces: las voces existentes, proyectos y grabaciones de referencia personalizadas se administran localmente en la aplicación, no en el repositorio.
- Inclusión de corpus de pruebas en mandarín y casos de referencia de g2pW para validar el frontend; no miden calidad percibida por escucha.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.

## Casos de uso

- Integración reproducible de TTS en una aplicación de escritorio: fijar commit, nombre de fichero, tamaño y SHA-256 del manifiesto de TaleChime permite una instalación determinista y verificable en cada release.
- Validación de frontend de pronunciación en mandarín: ejecutar los casos de referencia de g2pW y el corpus de prueba de Misaki-zh-v1 para detectar regresiones en grafema a fonema antes de desplegar.
- Servicio TTS multibackend: usar Kokoro para síntesis rápida en CPU/GPU ligera, CosyVoice3 para prosodia más elaborada e IndexTTS 2.5 cuando se necesite el frontend con normalización compartida.
- Normalización de texto previa a la síntesis: reutilizar los grafos ONNX de WeText en cualquier pipeline que necesite normalizar números, fechas o abreviaturas en chino e inglés.
- Clonación de voz con grabaciones de referencia: las muestras personalizadas se gestionan en la aplicación y se alimentan a los backends que las admitan, sin salir del equipo del usuario.
- Auditoría de licencias en producto comercial: el desglose por componente permite revisar la licencia de bilibili para IndexTTS y los términos de Kokoro, CosyVoice3 y WeText antes de distribuir la aplicación.
- Reproducción de entornos de I+D: un investigador puede descargar únicamente las ramas de Kokoro, CosyVoice3 o IndexTTS que necesite sin el repositorio completo, lo que reduce el consumo de disco frente a los 5,8 GB totales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye un corpus de prueba en mandarín y casos de referencia de g2pW que documentan comprobaciones del frontend, pero el propio autor indica que no miden la calidad percibida de audio.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repositorio pesa 5,8 GB y contiene pesos F32 y F64, pero no se indica el tamaño por backend ni requisitos de memoria.
- El modelo de pronunciación g2pW de Kokoro está diseñado para ejecutarse en CPU mediante ONNX Runtime; el modelo acústico se ejecuta con Candle.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al existir ruta CPU para el modelo de pronunciación, la viabilidad en GPU de consumo depende del backend y de la cuantización, dato no publicado.
- Opciones de despliegue: el repositorio está pensado para las aplicaciones TaleChime y CastGlean, que descargan ficheros por revisión fijada. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | yexiyue/talechime-resources | Repositorios upstream de Kokoro | Repositorios upstream de IndexTTS / CosyVoice3 |
|---|---|---|---|
| Naturaleza | Paquete de recursos de runtime para tres backends | Modelo TTS completo con presets de locutor | Modelos TTS con sus propios pesos y frontend |
| Idiomas | zh (con normalización compartida zh/en) | no disponible en esta ficha | no disponible en esta ficha |
| Formato | safetensors, ONNX, configuraciones | no disponible | no disponible |
| Licencia | Específica por componente | Términos upstream | Licencia de bilibili para IndexTTS; avisos Apache y PyTorch en CosyVoice3 |
| Disponibilidad | Pública, descarga por fichero y revisión fijada | Referenciados en el manifiesto de la aplicación | Referenciados en el manifiesto de la aplicación |

No se dispone de datos de parámetros, contexto ni rendimiento de los proyectos comparados en la información proporcionada, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: el mantenimiento real depende de los proyectos upstream y de sus términos de licencia.
- Las licencias son específicas por componente y deben conservarse junto con los avisos; la licencia de uso de modelo de bilibili afecta a los pesos de IndexTTS y restringe su uso comercial según sus términos.
- Los ficheros del frontend de IndexTTS incluyen licencias separadas del resto de pesos.
- El soporte de idiomas es limitado: chino como idioma principal; la normalización cubre chino e inglés y hay un diccionario japonés, pero no se documenta síntesis en otros idiomas.
- El corpus de prueba y los casos de referencia de g2pW validan el frontend, no la calidad de audio: no sirven como métrica de calidad en producción.
- No hay métricas de rendimiento, latencia ni requisitos de memoria publicados, lo que dificulta dimensionar despliegues.
- El repositorio no registra descargas ni likes, y no hay evidencia de uso en producción fuera de las aplicaciones TaleChime y CastGlean.
- Los enlaces a directorios son para navegación; para instalación reproducible hay que usar commit, fichero, tamaño y SHA-256 del manifiesto de la release.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yexiyue/talechime-resources
- Licencias por componente: https://huggingface.co/yexiyue/talechime-resources/blob/main/README.md#component-licenses
- Kokoro 1.1 Chinese: https://huggingface.co/yexiyue/talechime-resources/tree/main/kokoro
- Kokoro, modelo acústico Candle y g2pW: https://huggingface.co/yexiyue/talechime-resources/tree/main/kokoro/runtime-v3
- Kokoro, procedencia del runtime: https://huggingface.co/yexiyue/talechime-resources/blob/main/kokoro/runtime-v3/PROVENANCE.json
- Kokoro, frontend de mandarín Misaki-zh-v1: https://huggingface.co/yexiyue/talechime-resources/tree/main/kokoro/misaki-zh-v1
- Kokoro, corpus de prueba en mandarín: https://huggingface.co/yexiyue/talechime-resources/blob/main/kokoro/misaki-zh-v1/fixtures.json
- Kokoro, avisos de Misaki y diccionarios: https://huggingface.co/yexiyue/talechime-resources/blob/main/kokoro/misaki-zh-v1/NOTICE.md
- Kokoro, tablas de contexto g2pW: https://huggingface.co/yexiyue/talechime-resources/tree/main/kokoro/g2pw-context-v1
- Kokoro, casos de referencia g2pW: https://huggingface.co/yexiyue/talechime-resources/blob/main/kokoro/g2pw-context-v1/reference.json
- Kokoro, aviso de g2pW: https://huggingface.co/yexiyue/talechime-resources/blob/main/kokoro/g2pw-context-v1/NOTICE.md
- Kokoro, avisos del runtime: https://huggingface.co/yexiyue/talechime-resources/blob/main/kokoro/runtime-v3/README.md
- CosyVoice3: https://huggingface.co/yexiyue/talechime-resources/tree/main/cosyvoice3/runtime-v3
- CosyVoice3, procedencia del runtime: https://huggingface.co/yexiyue/talechime-resources/blob/main/cosyvoice3/runtime-v3/PROVENANCE.json
- CosyVoice3, avisos del runtime: https://huggingface.co/yexiyue/talechime-resources/blob/main/cosyvoice3/runtime-v3/README.md
- IndexTTS 2.5: https://huggingface.co/yexiyue/talechime-resources/tree/main/indextts
- IndexTTS, pesos y tensores F32: https://huggingface.co/yexiyue/talechime-resources/tree/main/indextts/runtime-v3
- IndexTTS, procedencia del runtime: https://huggingface.co/yexiyue/talechime-resources/blob/main/indextts/runtime-v3/PROVENANCE.json
- IndexTTS, licencia de uso de modelo de bilibili: https://huggingface.co/yexiyue/talechime-resources/blob/main/indextts/runtime-v3/LICENSE-INDEXTTS
- IndexTTS, avisos de obra derivada, CAMPPlus y BigVGAN: https://huggingface.co/yexiyue/talechime-resources/blob/main/indextts/runtime-v3/README.md
- IndexTTS, frontend de texto con grafos y diccionario japonés: https://huggingface.co/yexiyue/talechime-resources/tree/main/indextts/frontend-v6
- WeText compartido: https://huggingface.co/yexiyue/talechime-resources/tree/main/shared/wetext-0.1.0
- Licencia de WeText: https://huggingface.co/yexiyue/talechime-resources/blob/main/shared/wetext-0.1.0/LICENSE
