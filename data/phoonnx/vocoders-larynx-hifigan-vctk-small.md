# Phoonnx/vocoders-larynx-hifigan-vctk-small

## Resumen

El modelo `vocoders-larynx-hifigan-vctk-small` es un vocoder neuronal de tipo HiFi-GAN, empaquetado en formato ONNX por Phoonnx a partir del trabajo original de Rhasspy dentro del proyecto Larynx. Su funcion es convertir espectrogramas mel generados por modelos acusticos (concretamente los Glow-TTS de Larynx) en formas de onda de audio. No es un modelo de lenguaje ni un TTS completo: es la ultima etapa de un pipeline de sintesis de voz.

El modelo se distribuye como dependencia interna de la libreria phoonnx, que lo descarga automaticamente junto con cada voz, de modo que el usuario final no necesita invocarlo de forma explicita. Esto lo convierte en una pieza de infraestructura mas que en un modelo de uso directo, relevante para quienes construyen sistemas de TTS ligeros, offline y multilingues sobre ONNX Runtime.

La relevancia actual radica en su caracter compacto y su licencia MIT, que permiten desplegar sintesis de voz en entornos con recursos limitados (Raspberry Pi, navegador, movil) sin dependencias de servicios en la nube. El repo declarado ocupa 0.0 GB, lo que sugiere un artefacto de muy pocos megabytes, coherente con la variante "small" de HiFi-GAN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HiFi-GAN (vocoder neuronal generativo adversarial), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: espectrograma mel; no procesa texto) |
| Tipos de cuantizacion | no disponible (formato ONNX; se desconoce si existe version cuantizada) |
| Idiomas soportados | de, en, es, fr, it, nl, ru, sv, sw (idiomas de las voces que lo utilizan, no del vocoder en si) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Se trata de un vocoder HiFi-GAN en su variante "small", una red generativa adversarial compuesta por un generador que upsampla el espectrograma mel hasta la forma de onda y discriminadores multiescala y multiperiodo durante el entrenamiento. La arquitectura HiFi-GAN es conocida por producir audio de calidad cercana a la humana con un coste computacional bajo en inferencia, lo que explica su uso extendido en pipelines de TTS en tiempo real.

El modelo procede del proyecto Larynx de Rhasspy, concretamente del paquete `de-de_eva_k-glow_tts.tar.gz` de la release v1.0, y ha sido reempaquetado por Phoonnx en ONNX para su libreria. No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un vocoder). El nombre "vctk" sugiere entrenamiento o ajuste sobre el corpus VCTK, pero este dato no se confirma en la model card.

## Capacidades

- Conversion de espectrogramas mel a formas de onda de audio (vocoder).
- Soporte de multiples idiomas a traves de las voces que lo utilizan: aleman, ingles, espanol, frances, italiano, neerlandes, ruso, sueco y suajili.
- Integracion automatica en el pipeline de phoonnx: se descarga con cada voz y no requiere invocacion manual.
- Ejecucion via ONNX Runtime, lo que permite despliegue en CPU, GPU y entornos embebidos.
- No realiza sintesis de texto a voz por si mismo; depende de un modelo acustico Glow-TTS aguas arriba.
- No soporta tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Sintesis de voz offline en dispositivos embebidos: al ser un vocoder "small" en ONNX, puede ejecutarse en Raspberry Pi o moviles dentro de un pipeline Larynx completo, generando audio sin conexion a internet.
- Asistentes de voz locales: integrado con los Glow-TTS de Larynx, permite construir asistentes tipo Rhasspy que responden con voz sintetica en el propio dispositivo, preservando la privacidad.
- Lectura de texto en aplicaciones de accesibilidad: conversion de espectrogramas a audio para lectores de pantalla en multiples idiomas europeos y africanos (incluido suajili).
- Generacion de audiolibros o contenido narrado por lotes: el bajo coste de inferencia del vocoder small permite procesar grandes volumenes de texto con un modelo acustico adecuado.
- Prototipado rapido de pipelines TTS: al estar empaquetado en ONNX y con licencia MIT, sirve para validar arquitecturas de sintesis antes de invertir en modelos mayores.
- Educacion e investigacion: como ejemplo didactico de vocoder HiFi-GAN exportado a ONNX, util para estudiar la etapa final de un sistema TTS.
- Integracion en navegador o edge computing: ONNX Runtime Web o WASM permite ejecutar el vocoder en cliente, reduciendo latencia y coste de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; por el tamano declarado del repo (0.0 GB) y la variante "small" de HiFi-GAN, se espera un consumo de memoria muy bajo (del orden de decenas o pocos cientos de MB).
- GPU recomendadas: cualquier GPU moderna es sobredimensionada para este modelo; es habitual ejecutarlo en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (principal), phoonnx como capa de integracion; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI (no aplicables a un vocoder).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| vocoders-larynx-hifigan-vctk-small (este) | Vocoder HiFi-GAN small | no disponible | no aplica | MIT | ONNX |
| HiFi-GAN original (jik876) | Vocoder HiFi-GAN | ~13.9 M (V1) | no aplica | MIT | PyTorch |
| Parallel WaveGAN | Vocoder GAN | ~1.4 M | no aplica | MIT | PyTorch |
| MelGAN | Vocoder GAN | ~4.3 M | no aplica | MIT | PyTorch |

Los datos de los modelos comparables corresponden a sus variantes publicas mas conocidas; no se dispone de cifras de rendimiento comparativo para este empaquetado concreto.

## Limitaciones y advertencias

- No es un modelo de texto a voz autonomo: requiere un modelo acustico Glow-TTS que genere el espectrograma mel de entrada.
- La calidad del audio depende enteramente del espectrograma recibido y de la voz asociada; no se documentan metricas objetivas (MOS, PESQ) en la model card.
- Los idiomas listados corresponden a las voces que lo utilizan, no a una capacidad linguistica propia del vocoder.
- No se dispone de informacion sobre sesgos, calidad por idioma ni comportamiento en voces no vistas durante el entrenamiento.
- Riesgo de artefactos acusticos propio de los vocoders GAN small, especialmente en espectrogramas fuera de distribucion.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero conviene verificar la procedencia de los datos de entrenamiento originales de Larynx.
- El modelo se actualizo por ultima vez en noviembre de 2026 y no registra descargas ni likes, por lo que su mantenimiento y soporte comunitario son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vocoders-larynx-hifigan-vctk-small
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Origen upstream (Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/de-de_eva_k-glow_tts.tar.gz
- Coleccion de vocoders de Phoonnx: https://huggingface.co/collections/Phoonnx/vocoders-6af8eab202014765d7fce3c9
- Proyecto Larynx (Rhasspy): https://github.com/rhasspy/larynx
