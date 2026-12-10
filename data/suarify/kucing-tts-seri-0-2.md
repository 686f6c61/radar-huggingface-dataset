# Suarify/kucing-tts-seri-0.2

## Resumen

Kucing TTS: Seri es un modelo de sintesis de voz (text-to-speech) en malayo, desarrollado por Suarify como parte de la serie Kucing TTS. Se trata de un modelo compacto de una sola voz femenina, descrito por el autor como "suave, clara y brillante", que se distribuye como un unico fichero ONNX cuantizado de 8,46 MB (8,07 MiB). Su proposito es ofrecer TTS en malayo ejecutable tanto en navegador (WebGPU o WASM) como en Node.js y Python sobre un solo hilo de CPU, lo que lo hace adecuado para despliegues ligeros y en el borde.

El modelo emplea una arquitectura de decodificador compacto de tipo fuente-filtro (source-filter) entrenada sobre habla en malayo, con un front-end textual basado en G2P (grafema a fonema) de reglas desarrollado por el propio proyecto. No es un transformer de gran escala ni un modelo de difusion: el peso total ronda los 7,9 millones de parametros en int8, lo que explica su tamano y su velocidad de inferencia (unas 24 veces tiempo real en un hilo de CPU).

Es relevante por su enfoque de eficiencia extrema y por ocupar un nicho poco cubierto: TTS de calidad aceptable para malayo con licencia Apache 2.0 y despliegue sin GPU. No obstante, el propio autor advierte de que la calidad no esta verificada (no hay CER publicado) y de que no es calidad de estudio. El modelo es independiente y no esta afiliado a Kitten TTS, pese a la similitud de nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador compacto fuente-filtro (source-filter) |
| Parametros totales | Aproximadamente 7,9 M (7.795.388 pesos int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (pesos), constantes fp16, bases DFT generadas |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`) |
| Frecuencia de muestreo de salida | 24 kHz, float32 |
| Tamano del fichero de pesos | 8.461.859 bytes (8,46 MB / 8,07 MiB) |
| Tamano total del repo | Aproximadamente 8,7 MB (incluye G2P, config y codigo) |

## Arquitectura y entrenamiento

El modelo es un decodificador compacto de tipo fuente-filtro entrenado sobre habla en malayo. La voz objetivo o "profesor" de esta hablante no esta documentada en la model card. El front-end textual es el G2P basado en reglas del proyecto, lo que implica que la conversion de texto a fonemas depende de reglas manuales y no de un modelo aprendido. El tono se elevo para coincidir con el objetivo de entrenamiento, y se indica un detalle de pronunciacion: "setengah" se pronuncia sin /h/ final.

No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un TTS de este tipo). La version 0.2 introduce un grafo seguro para WebGPU: elimina operaciones en float64 y limita los limites de slice int64; los pesos no cambian respecto a 0.1. El modelo se posiciona como independiente de Kitten TTS y remite a un fichero `NOTICE` para creditos de modelo base y datos.

## Capacidades

- Sintesis de voz en malayo a partir de texto, con salida a 24 kHz en float32.
- Una unica voz femenina ("Seri"), descrita como suave, clara y brillante.
- Ejecucion en navegador mediante WebGPU o WASM.
- Ejecucion en Node.js y Python sobre un solo hilo de CPU con ONNX Runtime.
- Front-end G2P basado en reglas para el malayo.
- Troceado (chunking) automatico de textos largos.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento.
- No es multilingue: solo malayo, con posible manejo deficiente de prestamos del ingles.

## Casos de uso

- Lectura por voz en aplicaciones web: el modelo puede integrarse en el navegador via WebGPU o WASM para leer contenido dinamico en malayo sin enviar texto a un servidor, gracias a su unico fichero ONNX de 8,46 MB.
- Asistentes de voz embebidos en dispositivos de bajos recursos: al ejecutarse en un solo hilo de CPU a unas 24 veces tiempo real, es viable en Raspberry Pi, routers o moviles sin GPU dedicada.
- Accesibilidad para hablantes de malayo: conversion de texto a voz para lectores de pantalla o interfaces de accesibilidad donde no hay conectividad.
- Generacion de audiolibros o podcasts ligeros: el chunking de textos largos permite procesar parrafos extensos, aunque el ritmo puede variar entre fragmentos.
- Pruebas de concepto y prototipado rapido de productos de voz: la licencia Apache 2.0 y el tamano reducido permiten iterar sin costes de infraestructura.
- Sistemas de anuncios o notificaciones habladas en malayo: mensajes cortos y predecibles donde la pronunciacion de nombres propios no es critica.
- Investigacion en TTS de bajos recursos: sirve como referencia de arquitectura fuente-filtro compacta y de pipeline G2P basado en reglas para malayo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (CER, UTMOS ni pruebas de escucha humana) en la informacion disponible. El autor indica explicitamente que la calidad debe considerarse no verificada. Solo se publican metricas de velocidad:

| Metrica | Valor |
|---|---|
| Velocidad en CPU (1 hilo, ONNX Runtime) | Aproximadamente 24x tiempo real |
| Velocidad en navegador (WASM) | Aproximadamente 4,4x tiempo real |
| CER | No medido |
| UTMOS | No medido |
| Prueba de escucha humana | No realizada |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta pensado para CPU y navegador. En GPU, el consumo seria minimo (menos de 1 GB) dado el tamano de 8,46 MB.
- GPU recomendadas: no se especifican; el modelo funciona en cualquier GPU compatible con WebGPU en navegador. No requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo e incluso en CPU de un solo nucleo.
- Opciones de despliegue: ONNX Runtime (Python y Node.js), navegador via WebGPU o WASM, y el paquete `@suarify/kucing-tts` para JavaScript.
- Latencia y throughput: aproximadamente 24x tiempo real en un hilo de CPU y 4,4x en WASM en navegador (medido sobre la voz Elena, no cronometrado por voz).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia cualitativa, se puede situar frente a soluciones TTS genericas, pero sin cifras verificables:

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Kucing TTS: Seri | ~7,9 M | No disponible | Apache 2.0 | ONNX, CPU, navegador | Solo malayo, calidad no verificada |
| Kitten TTS (referencia nominal) | No disponible | No disponible | No disponible | No disponible | El autor declara no estar afiliado |
| Alternativas TTS multilingues | No disponible | No disponible | No disponible | No disponible | No se aportan datos en la informacion |

## Limitaciones y advertencias

- Calidad no verificada: no hay CER, UTMOS ni prueba de escucha humana publicados; el autor recomienda escuchar antes de desplegar.
- No es calidad de estudio: la propia model card lo califica como no apto para produccion de alta fidelidad.
- Pronunciacion deficiente de nombres propios, acronimos y prestamos del ingles debido al G2P basado en reglas.
- No hay puntuacion publicada de code-switching (mezcla de idiomas).
- El troceado de textos largos puede alterar el ritmo y la prosodia.
- Solo soporta malayo; no es multilingue.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si puede producir pronunciaciones incorrectas.
- Licencia Apache 2.0: permite uso comercial, pero se debe indicar que la voz es sintetica al utilizarla.
- Modelo independiente: no es un producto oficial de Kitten TTS ni esta respaldado por sus autores; consultar el fichero `NOTICE` para creditos.
- Repositorio de 0,0 GB segun metadatos de Hugging Face, aunque la model card indica aproximadamente 8,7 MB; posible inconsistencia en los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-seri-0.2
- Demo en navegador: https://huggingface.co/spaces/Suarify/kucing-tts-web
- Paquete JavaScript: `@suarify/kucing-tts` (referenciado en la model card)
- Repositorio del proyecto: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
