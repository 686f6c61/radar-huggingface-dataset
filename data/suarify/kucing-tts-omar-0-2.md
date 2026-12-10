# Suarify/kucing-tts-omar-0.2

## Resumen

Kucing TTS: Omar es un modelo de sintesis de voz (text-to-speech) en malayo, desarrollado por Suarify como parte de la serie Kucing TTS. Se trata de un modelo extremadamente compacto: el archivo ONNX cuantizado ocupa 8,46 MB y contiene aproximadamente 7,9 millones de pesos en int8. Su objetivo es ofrecer TTS de calidad aceptable en entornos con recursos muy limitados, incluyendo navegadores web (WebGPU o WASM) y una sola hebra de CPU en Node.js o Python.

El modelo emplea una arquitectura de tipo source-filter con una cabeza decodificadora estilo Paradee, entrenada sobre audio profesor en malayo clonado con Chatterbox. El front-end de texto es un G2P (grafema a fonema) basado en reglas desarrollado por el propio proyecto. La voz Omar es una voz masculina dentro de la serie, y el modelo se distribuye como un unico archivo ONNX por voz.

Es relevante por su perfil de despliegue: permite sintesis de voz en malayo a unas 24 veces tiempo real en una sola hebra de CPU y unas 4,4 veces en navegador sobre WASM, con licencia Apache 2.0. No es un producto oficial de Kitten TTS ni esta afiliado a sus autores; solo se uso audio de referencia sintetizado a partir del vector de voz pico-en de Kitten TTS (Apache 2.0), sin incluir pesos, codigo ni vectores de voz de Kitten.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Source-filter con cabeza decodificadora estilo Paradee; front-end G2P basado en reglas |
| Parametros totales | Aproximadamente 7,9 M (7.795.388 pesos int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (TTS por fragmentos; el texto largo se divide en trozos) |
| Tipos de cuantizacion | int8 (pesos), fp16 (constantes), bases DFT generadas |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model_quantized.onnx, 8.456.811 bytes) |
| Frecuencia de muestreo | 24 kHz, salida float32 |
| Tamano del repo | Aproximadamente 8,7 MB (incluye G2P, config y codigo de inferencia) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de sintesis source-filter: un decodificador con cabeza estilo Paradee genera la senal a partir de representaciones derivadas del texto, con bases DFT generadas para el modelado frecuencial. El front-end linguistico es un G2P basado en reglas especifico para malayo, desarrollado por el proyecto, que convierte grafemas en fonemas antes de la sintesis. Los pesos se distribuyen cuantizados a int8 con constantes en fp16, lo que explica el reducido tamano de 8,46 MB.

El entrenamiento se realizo sobre audio profesor en malayo clonado con Chatterbox, usando como referencia unicamente audio sintetizado a partir del vector de voz pico-en de Kitten TTS 2 Otis (Apache 2.0). No se incluyen pesos, codigo ni vectores de voz de Kitten TTS. La version 0.2 mantiene los pesos de 0.1 sin cambios y solo modifica el grafo para hacerlo compatible con WebGPU: elimina operaciones en float64 y acota los limites de slice en int64. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Sintesis de voz en malayo a partir de texto, con salida float32 a 24 kHz.
- Voz masculina (Omar) dentro de la serie Kucing TTS; un archivo ONNX por voz.
- Ejecucion en navegador mediante WebGPU o WASM.
- Ejecucion en Node.js y Python sobre una sola hebra de CPU con ONNX Runtime.
- Front-end G2P basado en reglas para malayo, incluido en el repositorio.
- API Python (`kucing`) y JavaScript (`@suarify/kucing-tts`).
- No soporta tool calling, agentes, vision, audio de entrada ni modo de razonamiento; es exclusivamente TTS.

## Casos de uso

- Sintesis de voz en aplicaciones web sin backend: el modelo corre en el navegador via WebGPU o WASM, lo que permite generar audio en malayo en el cliente sin enviar texto a un servidor y sin coste de inferencia en la nube.
- Lectura por voz en dispositivos de bajos recursos: con 8,46 MB y unas 24 veces tiempo real en una hebra de CPU, puede integrarse en Raspberry Pi, routers o sistemas embebidos para anuncios y avisos hablados en malayo.
- Accesibilidad en interfaces: conversion de texto a voz para lectores de pantalla o asistencia a personas con discapacidad visual en aplicaciones de habla malaya, donde el tamano reducido permite incluirlo en el propio paquete de la app.
- Generacion de avisos y notificaciones pregrabadas: sintesis por lotes de mensajes cortos (alertas, recordatorios, confirmaciones) en malayo para sistemas de mensajeria o telefonia, aprovechando el bajo coste computacional.
- Prototipado rapido de asistentes conversacionales en malayo: usar Omar como capa TTS en pipelines de demostracion donde el resto del sistema (ASR, LLM) ya existe, sin necesidad de GPU ni servicios externos.
- Educacion y aprendizaje de idiomas: generacion de audio de pronunciacion para frases en malayo en aplicaciones de aprendizaje, con la advertencia de que nombres, acronimos y prestamos del ingles pueden pronunciarse incorrectamente por el G2P basado en reglas.
- Integracion en herramientas de linea de comandos o scripts en Node.js/Python: conversion de texto a WAV en pipelines de automatizacion (por ejemplo, generar audios de un catalogo de contenidos) sin dependencias pesadas.

## Benchmarks y rendimiento

Evaluacion con Whisper large-v3 sobre 40 frases en malayo no usadas en entrenamiento, solo para la voz Omar:

| Metrica | Omar (estudiante) | Referencia profesor |
|---|---|---|
| CER medio | 16,78 % | 12,01 % |
| CER mediana | 12,60 % | 4,13 % |

Notas: se mide CER, no WER; la transcripcion de Whisper es un proxy imperfecto de la escucha humana y tiende a transcribir con menos fiabilidad tonos masculinos graves, por lo que la escucha se considera la prueba de calidad principal. No se han publicado resultados de UTMOS ni de pruebas de escucha humana.

Rendimiento de velocidad (medido en el modelo Elena, no cronometrado por voz): aproximadamente 24 veces tiempo real en una hebra de CPU con ONNX Runtime y aproximadamente 4,4 veces en navegador sobre WASM.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo pesa 8,46 MB y puede ejecutarse en CPU.
- GPU recomendadas: no necesarias; opcionalmente cualquier GPU compatible con WebGPU para acelerar en navegador.
- Cabe en cualquier GPU de consumo, pero no es su caso de uso principal; el objetivo es CPU y navegador.
- Despliegue: ONNX Runtime (Python y Node.js), navegador via WebGPU o WASM; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo.
- Latencia y throughput: aproximadamente 24x tiempo real en una hebra de CPU y aproximadamente 4,4x en navegador sobre WASM.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| Kucing TTS: Omar 0.2 | Aprox. 7,9 M (int8) | Malayo | No disponible | Apache 2.0 | ONNX, CPU, navegador |
| Kitten TTS 2 (pico-en) | No disponible | Ingles | No disponible | Apache 2.0 | No disponible |
| Piper TTS | No disponible | Multiples | No disponible | MIT (segun variante) | ONNX, CPU, embebido |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, idioma, licencia y opciones de despliegue; no se han publicado metricas cruzadas.

## Limitaciones y advertencias

- Calidad no de estudio: el propio autor indica que no es calidad de estudio.
- Nombres, acronimos y prestamos del ingles pueden pronunciarse mal debido al G2P basado en reglas.
- No hay puntuacion publicada de code-switching (mezcla de idiomas).
- El texto largo se divide en fragmentos, lo que puede alterar el ritmo de la locucion.
- Riesgo de alucinacion acustica: como todo TTS, puede generar pronunciaciones erroneas o artefactos en entradas fuera de distribucion.
- Sesgos: al entrenarse sobre una voz profesor concreta, la prosodia y el timbre pueden no representar la diversidad de hablantes de malayo.
- La evaluacion se basa en CER con Whisper large-v3, un proxy imperfecto; no hay prueba de escucha humana ni UTMOS.
- Licencia Apache 2.0 permite uso comercial, pero se debe indicar que la voz es sintetica al usarla.
- No es un producto oficial de Kitten TTS ni esta afiliado a sus autores; solo se uso audio de referencia sintetizado a partir de su vector de voz pico-en.
- Solo soporta malayo; no es multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-omar-0.2
- Demo en navegador: https://huggingface.co/spaces/Suarify/kucing-tts-web
- Repositorio del proyecto (referenciado en la model card): no disponible como enlace directo
- Paper: no disponible
- Blog: no disponible
