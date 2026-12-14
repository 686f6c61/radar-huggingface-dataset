# Retro99/parrot-tts-models

## Resumen

Parrot tts models es un repositorio espejo (mirror) publicado por Retro99 que aloja el paquete de voces Kokoro que utilizan las aplicaciones de lectura de Parrot. No se trata de un modelo entrenado por el autor, sino de una redistribucion de los ficheros de un release de GitHub (pack `kokoro-misaki`, version v1_0-kokoro-misaki-v1_0-20261016) para que el navegador pueda descargarlos sin toparse con las restricciones de CORS que aplican a los assets de GitHub.

El contenido son pesos en formato ONNX de un sistema de sintesis de voz (TTS) basado en Kokoro, junto con sus ficheros de licencia y dependencias auxiliares (cmudict y g2p en ingles). El repositorio ocupa aproximadamente 0,4 GB y no expone pipeline, idiomas ni parametros declarados en la informacion disponible.

Su relevancia es practica y acotada: sirve como CDN alternativo para la aplicacion web de Parrot, no como un modelo de proposito general para evaluacion comparativa. Cualquier uso fuera de ese contexto requiere revisar las licencias individuales incluidas en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro (TTS); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de sintesis de voz) |
| Tipos de cuantizacion | no disponible; pesos distribuidos en ONNX |
| Idiomas soportados | no disponibles (el pack incluye g2p_en, lo que sugiere soporte de ingles) |
| Licencia | other (multiples: kokoro-LICENSE, kokoro-misaki-LICENSE, kokoro-cmudict-LICENSE, kokoro-g2p_en-LICENSE) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el numero de parametros ni el proceso de entrenamiento en la documentacion proporcionada. El repositorio es un espejo de un voice pack de Kokoro, un sistema TTS, y no incluye model card tecnica con detalles de diseno, dataset o regimen de entrenamiento.

Los unicos elementos tecnicos verificables son el formato de distribucion (ONNX), la presencia de ficheros auxiliares de conversion grafema-fonema (`g2p_en`) y de diccionario de pronunciacion (`cmudict`), y la integridad garantizada mediante sumas sha256 identicas a las del `manifest.json` del release original.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, usando el voice pack `kokoro-misaki`.
- Conversion grafema-fonema para ingles mediante `g2p_en` y `cmudict`.
- Distribucion pensada para consumo desde navegador (servido como mirror compatible con CORS).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.
- No se documenta soporte multilingue mas alla de los indicios de ingles en los ficheros g2p incluidos.

## Casos de uso

- Lectura en voz alta en la web app de Parrot: el repositorio actua como origen de descarga de las voces que la aplicacion carga en el navegador, evitando el bloqueo por CORS de los assets de GitHub.
- Despliegue de un TTS en cliente: al estar en ONNX, los pesos pueden ejecutarse en el navegador o en runtime ONNX (onnxruntime-web, onnxruntime) sin depender de un backend Python.
- Integracion en aplicaciones de accesibilidad: sintesis de voz para lectores de pantalla o conversion de articulos a audio, reutilizando el voice pack tal cual.
- Verificacion de integridad en pipelines de distribucion: las sumas sha256 coinciden con el manifiesto del release, lo que permite validar la descarga en un proceso de build o CI.
- Espejo de respaldo (fallback) ante caidas o restricciones del release original de GitHub.
- Prototipado de interfaces de voz en entornos web sin infraestructura de inferencia propia, usando ONNX en el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo TTS en ONNX y de tamano reducido (repo de 0,4 GB), es plausible su ejecucion en CPU, pero no hay datos oficiales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion; el formato ONNX permite ejecucion en CPU y, potencialmente, en GPU via onnxruntime.
- Opciones de despliegue: onnxruntime y onnxruntime-web son las opciones coherentes con el formato; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones que permitan una comparacion rigurosa con otros sistemas TTS.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: es un mirror de un release de GitHub; la responsabilidad tecnica recae en el proyecto Kokoro original.
- Licencia `other` con cuatro ficheros de licencia distintos; es imprescindible revisar cada uno antes de cualquier uso comercial o redistribucion.
- Idiomas soportados no declarados; los indicios apuntan a ingles, pero no hay confirmacion oficial.
- Sin pipeline declarado, sin benchmarks y sin model card tecnica: no es adecuado como referencia para evaluaciones comparativas.
- Riesgo de desactualizacion respecto al release original; conviene verificar las sumas sha256 contra el `manifest.json` de origen.
- Uso previsto limitado a la web app de Parrot; otros usos no estan documentados ni soportados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Retro99/parrot-tts-models
- Releases del proyecto de origen: https://github.com/RetRo99/tts-models (pack `kokoro-misaki`, v1_0-kokoro-misaki-v1_0-20261016)
