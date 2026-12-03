# Suarify/kucing-tts-elena-expression-0.2

## Resumen

Kucing TTS Elena Expression 0.2 es un modelo de sintesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify, orientado exclusivamente al idioma malayo (código `ms`). El modelo parte de la voz "Elena" del proyecto Kucing TTS y anade una capa de etiquetas de expresion en malayo que modifican parametros prosodicos (F0, velocidad y energia) antes del vocoder, ademas de insertar clips cortos con la propia voz de Elena para eventos no verbales como risas o suspiros.

La relevancia del modelo es acotada pero concreta: se distribuye como un unico grafo ONNX de 8,46 MB bajo licencia Apache-2.0, lo que permite ejecutarlo en entornos ligeros (navegador via WebGPU, dispositivos de borde) sin infraestructura de GPU dedicada. La version 0.2 no modifica los pesos respecto a 0.1; solo adapta el grafo para que sea compatible con WebGPU, eliminando operaciones en float64 y acotando los limites de los slices int64.

No se dispone de informacion publica sobre arquitectura interna, numero de parametros, datos de entrenamiento ni resultados de benchmarks. La model card se limita a documentar la API de uso, el conjunto de etiquetas de estilo y evento, y las notas de version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS con grafo ONNX; probablemente StyleTTS 2 segun el tag `style_text_to_speech_2`, sin confirmar) |
| Parametros totales | no disponible (pesos ONNX de 8,46 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye un fichero `onnx/model_quantized.onnx`) |
| Idiomas soportados | malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafo cuantizado) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo mas alla del tag `style_text_to_speech_2`, que sugiere una base compatible con StyleTTS 2, y de la referencia a un vocoder en la descripcion de las etiquetas de estilo. El pipeline declarado aplica las etiquetas de estilo (F0, velocidad, energia) antes de la etapa de vocoder, y las etiquetas de evento insertan clips pregrabados con la voz de Elena.

Tampoco se documentan el volumen de datos de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. La version 0.2 se describe como un cambio exclusivamente de compatibilidad: "WebGPU-safe graph: no float64 ops, clamped int64 slice bounds. Weights unchanged from 0.1", es decir, mismos pesos que 0.1 con un grafo reescrito para evitar operaciones no soportadas por WebGPU.

## Capacidades

- Sintesis de voz en malayo a partir de texto, con salida de audio.
- Control de expresion mediante etiquetas de estilo en malayo: `[sedih]` (triste), `[gembira]` (alegre), `[marah]` (enfadado), `[takut]` (miedo), `[terkejut]` (sorpresa), `[tenang]` (calma), `[keliru]`/`[bingung]` (confusion), `[kecewa]` (decepcion), `[penat]` (cansancio).
- Insercion de eventos no verbales con voz de Elena: `[ketawa]` (risa), `[hela]` (respiracion), `[nangis]` (llanto), `[tercungap]` (jadeo).
- Ejecucion en navegador mediante WebGPU (grafo adaptado en 0.2).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Narracion de contenido en malayo con matices emocionales: el modelo permite intercalar etiquetas como `[sedih]` o `[gembira]` para ajustar la prosodia de cada frase, util en audiolibros, podcasts o resumenes de noticias.
- Asistentes de voz embebidos en aplicaciones web: al ser un ONNX de 8,46 MB compatible con WebGPU, puede integrarse en el navegador sin backend de inferencia dedicado, reduciendo coste y latencia de red.
- Prototipado rapido de interfaces conversacionales en malayo: la API `Kucing('onnx/model_quantized.onnx')` permite generar audio desde una sola linea de Python, lo que facilita pruebas de concepto.
- Generacion de dialogos expresivos para videojuegos o animaciones: las etiquetas de evento (`[ketawa]`, `[nangis]`, `[tercungap]`) permiten insertar reacciones no verbales sin grabar clips adicionales.
- Accesibilidad y lectura de textos en malayo: conversion de articulos o mensajes a voz con un tono neutro (`[tenang]`) o enfatico segun el contexto.
- Contenido educativo o de marketing localizado: ajuste de emocion por seccion (por ejemplo, `[terkejut]` para un gancho inicial y `[tenang]` para la explicacion) manteniendo una unica voz consistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto ONNX pesa 8,46 MB, por lo que la huella de memoria es muy reducida en comparacion con modelos TTS de gran tamano.
- GPU recomendadas: no se especifican; el diseno WebGPU-safe sugiere ejecucion en GPU integradas y navegadores modernos con soporte WebGPU.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del grafo, aunque no se publican requisitos oficiales.
- Opciones de despliegue: ONNX Runtime (incluido el backend WebGPU) y el paquete Python `kucing` referenciado en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kucing TTS Elena Expression 0.2 | no disponible (ONNX 8,46 MB) | no disponible | malayo | Apache-2.0 | ONNX |
| Alternativas TTS multilingues (p. ej. Piper, Coqui XTTS) | no disponible en la informacion proporcionada | no disponible | varios | varian | ONNX / PyTorch |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a formato, licencia e idioma.

## Limitaciones y advertencias

- Cobertura linguistica restringida al malayo; no se documenta soporte de otros idiomas.
- No se publican datos sobre sesgos, calidad de la voz, naturalidad ni robustez ante entradas fuera de dominio.
- Riesgo de alucinacion acustica o artefactos en la sintesis no cuantificado por el autor.
- Las etiquetas de estilo y evento estan definidas en malayo; su uso incorrecto o combinaciones no documentadas pueden degradar la prosodia.
- El modelo se declara "independent Suarify model"; no se especifica la procedencia de la voz Elena ni si existen restricciones adicionales mas alla de Apache-2.0.
- La version 0.2 no cambia los pesos respecto a 0.1, por lo que los caveats de calidad de 0.1 se mantienen.
- No hay informacion sobre latencia, throughput ni consumo energetico, lo que impide garantizar acuerdos de nivel de servicio en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-elena-expression-0.2
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
