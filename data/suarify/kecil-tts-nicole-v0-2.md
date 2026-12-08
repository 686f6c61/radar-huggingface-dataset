# Suarify/kecil-tts-nicole-v0.2

## Resumen

Kecil-TTS Nicole v0.2 es un modelo de sintesis de voz (text-to-speech) en bahasa melayu (malayo de Malasia) con voz femenina, desarrollado por Suarify. Se trata de un modelo extremadamente pequeno: 7,9 millones de parametros y un unico archivo ONNX cuantizado en int8 de 8,47 MB. Su proposito es ofrecer sintesis de voz offline de coste cero, ejecutable tanto en una pestana de navegador mediante transformers.js (WebGPU o WASM) como en un solo hilo de CPU en Python.

El modelo es un estudiante destilado a partir de habla sintetica: se construyo desde Yati v0.5, convirtiendo 1.281 clips limpios con ChatterboxVC a la voz `af_nicole`, normalizando el volumen y reentrenando el lado de texto, el decodificador y una etapa adversaria corta. La version v0.2 incorpora una ganancia de volumen del +25 % integrada para corregir la suavidad de la v0.1.

Es relevante para desarrolladores que necesitan TTS multilingue de bolsillo sin dependencias de servidor ni costes de API, aunque con una calidad objetiva modesta (UTMOS 1,939) y limitada al idioma malayo. La licencia CC BY 4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS neuronal pequeno derivado de Paradee-8M, exportado a ONNX (transformers.js) |
| Parametros totales | 7,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada `input_ids` int64 `[1,T]`, longitud T no especificada) |
| Tipos de cuantizacion | int8 (pesos cuantizados en `onnx/model_quantized.onnx`) |
| Idiomas soportados | Bahasa Melayu (Malasia), codigo `ms` |
| Licencia | CC BY 4.0 (lexicon derivado de Wiktionary bajo CC BY-SA 4.0) |
| Formato de pesos | ONNX (8,47 MB, int8); paquete Python `kecil_tts` 0.2.0 |
| Frecuencia de salida | 24 kHz mono, ganancia +25 % integrada |
| Entradas | `input_ids` (int64 `[1,T]`) y `speed` (float32 `[1]`) |
| Modelo base | sahilmahendrakar/Paradee-8M-v1.3 (via Yati v0.5) |

## Arquitectura y entrenamiento

El modelo es un TTS neuronal compacto construido sobre Paradee-8M-v1.3 y destilado desde habla sintetica. El proceso parte de Yati v0.5: se tomaron 1.281 clips limpios, se convirtieron una sola vez con ChatterboxVC a la voz `af_nicole`, se normalizo el volumen y se reentrenaron el lado de texto, el decodificador y una etapa adversaria corta partiendo de los pesos de Yati v0.5. No se usaron grabaciones de personas reales: las frases en malayo (Tatoeba, Wikipedia en malayo y plantillas propias) se leyeron con Chatterbox Multilingual en una voz de referencia sintetica de Kokoro, y algunas voces se convirtieron con voice conversion de Chatterbox.

El resultado se exporta a un unico archivo ONNX cuantizado en int8 con cero operaciones en float64 y parcheado para WebGPU. La innovacion principal es la eficiencia extrema: 8,47 MB, inferencia offline en navegador o en un hilo de CPU, sin coste de servidor. La v0.2 anade una ganancia de volumen del +25 % en la salida (RMS de ~0,052-0,072 frente a ~0,02-0,035 de la v0.1) y mejora el dropout de F0 vocal a 28 % (desde 33 % en la variante masculina hermana).

## Capacidades

- Sintesis de voz (text-to-speech) en bahasa melayu con voz femenina (`af_nicole`).
- Salida de audio a 24 kHz mono con ganancia de volumen integrada.
- Control de velocidad mediante la entrada `speed` (float32).
- Ejecucion offline en navegador via transformers.js con WebGPU o WASM.
- Ejecucion en Python con onnxruntime en un solo hilo de CPU.
- Paquete Python `kecil_tts` con API `KecilTTS.from_pretrained`; compatibilidad con el antiguo `from suaradee import Suaradee` mediante shim.
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Lectura de contenido web en malayo: integracion en el navegador con transformers.js para leer articulos o avisos en voz alta sin enviar texto a ningun servidor, gracias a sus 8,47 MB y soporte WebGPU/WASM.
- Asistentes de voz embebidos en dispositivos de bajos recursos: el modelo corre en un solo hilo de CPU, lo que permite sintesis en Raspberry Pi o moviles sin GPU dedicada.
- Accesibilidad para hablantes de malayo: conversion de texto a voz para lectores de pantalla o interfaces de accesibilidad en aplicaciones locales.
- Prototipado rapido de interfaces conversacionales: al no requerir API ni coste (RM 0), sirve para validar flujos de voz en demos y pruebas de concepto.
- Generacion de avisos y anuncios automatizados: sintesis de mensajes cortos (por ejemplo, "Selamat pagi, boleh saya bantu encik hari ini?") en sistemas de megafonia o notificaciones.
- Educacion y aprendizaje de idiomas: reproduccion de frases en malayo para practicar pronunciacion, con control de velocidad mediante la entrada `speed`.
- Aplicaciones de privacidad estricta: al no salir nada del dispositivo, encaja en entornos donde el texto no puede enviarse a servicios en la nube.

## Benchmarks y rendimiento

Resultados de UTMOS22-strong medidos a 16 kHz sobre un conjunto fijo de evaluacion de 80 frases (media / percentil 10):

| Modelo | UTMOS media / p10 |
|---|---|
| Chatterbox teacher (techo) | 3,553 / 3,162 |
| Yati v0.5 | 2,275 / 1,793 |
| Nicole v0.1 (anterior) | 2,180 / 1,765 |
| Nicole v0.2 (este modelo) | 1,939 / 1,514 |
| Firdaus v0.1 | 1,843 / 1,465 |

Nota del autor: el UTMOS objetivo es inferior al de la v0.1. Lo que corrige esta version es el volumen (RMS de ~0,052-0,072 frente a ~0,02-0,035 de la v0.1) y el dropout de F0 vocal (28 %). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo int8 de 8,47 MB cabe en cualquier GPU integrada o incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona con WebGPU en navegadores modernos y en CPU con onnxruntime.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo e incluso en iGPU; el requisito es minimo.
- Opciones de despliegue: transformers.js (WebGPU o WASM) en navegador, onnxruntime en Python via el paquete `kecil_tts`, y el archivo ONNX directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor indica inferencia en un solo hilo de CPU sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (UTMOS media/p10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kecil-TTS Nicole v0.2 | 7,9 M | no disponible | 1,939 / 1,514 | CC BY 4.0 | ONNX, transformers.js |
| Kecil-TTS Yati v0.5 | no disponible | no disponible | 2,275 / 1,793 | CC BY 4.0 (segun repo) | ONNX |
| Kecil-TTS Firdaus v0.1 | no disponible | no disponible | 1,843 / 1,465 | no disponible | ONNX |
| Chatterbox Multilingual (teacher) | no disponible | no disponible | 3,553 / 3,162 | MIT | servidor/API |

## Limitaciones y advertencias

- Calidad objetiva modesta: UTMOS 1,939 (p10 1,514), inferior a la v0.1 anterior; el autor reconoce que la mejora es de volumen, no necesariamente de calidad percibida.
- Solo soporta bahasa melayu (codigo `ms`); no es multilingue.
- Es habla sintetica: el autor pide divulgar a los oyentes que la voz es generada.
- El audio de entrenamiento se genero con el modulo de marca de agua de Resemble AI Perth desactivado, por lo que la salida puede no llevar marca de agua.
- Sin grabaciones de personas reales, pero la voz `af_nicole` es una voz sintetica de referencia; posibles sesgos de prosodia limitados al dominio de entrenamiento.
- Riesgo de artefactos y dropout de F0 vocal (28 %); calidad variable segun la frase.
- El lexicon derivado de Wiktionary esta bajo CC BY-SA 4.0, lo que impone obligaciones adicionales de atribucion y compartir igual para ese componente.
- Licencia CC BY 4.0 para codigo y pesos: permite uso comercial con atribucion.
- No apto para clonacion de voz ni para otros idiomas; entradas limitadas a `input_ids` y `speed`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kecil-tts-nicole-v0.2
- Modelo base Paradee-8M-v1.3: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Modelo de origen Yati v0.5: https://huggingface.co/Suarify/kecil-tts-yati-v0.5.0
- Paquete Python (wheel): https://huggingface.co/Suarify/kecil-tts-nicole-v0.2/resolve/main/dist/kecil_tts-0.2.0-py3-none-any.whl
- Kokoro-82M (hexgrad): https://huggingface.co/hexgrad/Kokoro-82M
- Chatterbox Multilingual (Resemble AI): https://huggingface.co/ResembleAI/chatterbox
