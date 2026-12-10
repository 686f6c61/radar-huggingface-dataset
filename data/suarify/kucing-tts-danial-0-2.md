# Suarify/kucing-tts-danial-0.2

## Resumen

Kucing TTS: Danial es una voz masculina sintetica del proyecto Kucing TTS, una serie de modelos compactos de conversion texto a voz (TTS) para malayo desarrollada por Suarify. Se distribuye como un unico fichero ONNX cuantizado a int8 de 8,46 MB, lo que permite ejecutarlo tanto en navegador (WebGPU o WASM) como en una sola hebra de CPU en Node.js o Python. La arquitectura es un decodificador compacto de tipo source-filter entrenado sobre habla en malayo, con un front-end de texto basado en reglas (G2P) especifico del proyecto.

El modelo resuelve el problema de sintesis de voz en malayo con un coste computacional minimo: con unos 7,9 millones de pesos int8 y una salida de audio a 24 kHz en float32, esta pensado para integracion ligera en aplicaciones web y entornos sin GPU. No es un modelo de calidad de estudio, sino una pieza de infraestructura para prototipos, lectura de texto y asistentes basicos en malayo.

Es relevante ahora porque demuestra que el TTS multilingue de calidad aceptable puede empaquetarse en menos de 10 MB y ejecutarse en el navegador sin servidor. La version 0.2 mantiene los pesos de 0.1 e introduce un grafo seguro para WebGPU (sin operaciones float64 y con limites int64 de slice acotados). El modelo es independiente de Kitten TTS y no esta afiliado a sus autores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador source-filter compacto (serie Kucing TTS) |
| Parametros totales | ~7,9 M (7.795.388 pesos int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos), fp16 (constantes) |
| Idiomas soportados | malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`) |
| Frecuencia de muestreo de salida | 24 kHz, float32 |
| Tamano del fichero de pesos | 8.461.467 bytes (8,46 MB) |
| Tamano total del repo | ~8,7 MB (incluye G2P, config y codigo de inferencia) |
| Pasos de entrenamiento del decodificador | 6.000 |

## Arquitectura y entrenamiento

El modelo es un decodificador compacto de tipo source-filter entrenado sobre habla en malayo. La voz objetivo o profesor para este hablante no esta documentada en la model card. El front-end de texto es el G2P basado en reglas del proyecto, que convierte texto malayo en fonemas antes de la sintesis. El decodificador se entreno durante 6.000 pasos; como la F0 del profesor ya se situa en el rango masculino, la exportacion utiliza F0 del lado del texto sin escalado.

La innovacion tecnica principal es el empaquetado: un unico fichero ONNX por voz, con pesos int8 y constantes fp16, bases DFT generadas y un grafo compatible con WebGPU (sin operaciones float64 y con limites int64 de slice acotados en la version 0.2). Esto permite inferencia en navegador y en una sola hebra de CPU. La version 0.2 no modifica los pesos respecto a 0.1, solo el grafo.

## Capacidades

- Sintesis de voz (texto a audio) en malayo, con salida float32 a 24 kHz.
- Voz masculina "Danial" dentro del rango masculino natural.
- Ejecucion en navegador mediante WebGPU o WASM.
- Ejecucion en Node.js y Python en una sola hebra de CPU (ONNX Runtime).
- Front-end G2P basado en reglas para texto malayo.
- Troceado automatico de texto largo (chunking) para entradas extensas.
- API Python (`kucing.Kucing`) y paquete JS (`@suarify/kucing-tts`).
- No soporta tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Lectura de texto en aplicaciones web: el modelo se ejecuta en el navegador via WebGPU o WASM, sin servidor, permitiendo sintesis de frases malayas en cliente con un fichero de 8,46 MB.
- Asistentes de voz ligeros en Node.js: con ~24x tiempo real en una hebra de CPU, puede generar respuestas habladas en un backend modesto sin GPU.
- Prototipos de accesibilidad: conversion de texto a voz para lectores de pantalla o interfaces de voz en malayo con coste de despliegue minimo.
- Pruebas de concepto de TTS en dispositivos de borde: el tamano reducido y la inferencia en CPU permiten desplegarlo en entornos con recursos limitados.
- Generacion de avisos y notificaciones habladas: frases cortas en malayo para sistemas de mensajeria o alertas, aprovechando el troceado de texto.
- Educacion y aprendizaje de malayo: sintesis de frases de ejemplo con una voz masculina, util para materiales didacticos basicos.
- Investigacion en TTS de bajo coste: punto de partida para experimentos con G2P basado en reglas y decodificadores source-filter compactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no se ha medido CER para Danial y que no se han realizado pruebas UTMOS ni test de escucha humano. Solo se publican datos de velocidad, medidos sobre la voz Elena y no cronometrados por voz:

| Metrica | Valor |
|---|---|
| Velocidad en CPU (1 hebra, ONNX Runtime) | ~24x tiempo real |
| Velocidad en navegador (WASM) | ~4,4x tiempo real |
| CER | no medido |
| UTMOS | no medido |
| Test de escucha humano | no realizado |

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para CPU y navegador. En GPU, el fichero ONNX de 8,46 MB ocupa una fraccion minima de memoria.
- GPU recomendadas: cualquier GPU con soporte WebGPU para ejecucion en navegador; no requiere GPU dedicada.
- Cabe en cualquier GPU de consumo y en CPU de un solo nucleo.
- Opciones de despliegue: ONNX Runtime (Python y Node.js), navegador con WebGPU o WASM, paquete `@suarify/kucing-tts`.
- Latencia y throughput: ~24x tiempo real en una hebra de CPU y ~4,4x en navegador con WASM, segun la model card.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de TTS en malayo ni de la misma categoria de tamano, por lo que no es posible establecer una comparativa con parametros, contexto, rendimiento y licencia verificables.

## Limitaciones y advertencias

- Calidad no de estudio: la propia model card advierte que no es calidad de estudio y que la calidad debe considerarse no verificada hasta escucharla.
- Pronunciacion: nombres, acronimos y prestamos del ingles pueden pronunciarse mal debido al G2P basado en reglas.
- Sin puntuacion de code-switching publicada.
- El troceado de texto largo puede alterar el ritmo de la locucion.
- No hay CER, UTMOS ni test de escucha humano publicados.
- La voz objetivo o profesor no esta documentada.
- Es un modelo independiente de Suarify, no afiliado ni respaldado por los autores de Kitten TTS.
- Uso comercial permitido por la licencia Apache 2.0, pero se recomienda indicar que la voz es sintetica al usarla.
- Solo soporta malayo; no hay soporte multilingue documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-danial-0.2
- Demo en navegador: https://huggingface.co/spaces/Suarify/kucing-tts-web
