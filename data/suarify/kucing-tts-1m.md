# Suarify/kucing-tts-1m

## Resumen

Kucing TTS 1M es un sistema de síntesis de voz (text-to-speech) en malayo (código `ms`) desarrollado por Suarify. Se distribuye como ocho grafos ONNX independientes, uno por voz, cada uno con un peso en disco inferior a 1.000.000 de bytes, y genera audio mono a 24 kHz. La serie 1M se define por clase de tamaño de fichero, no por un recuento oficial de parámetros: el autor indica unos 0,93 millones de elementos inicializadores contados localmente sobre los grafos ONNX.

El modelo está orientado a inferencia en entornos con recursos muy limitados: el ejemplo oficial funciona en Node.js 22 o superior y el autor reporta velocidades de aproximadamente 27x tiempo real en CPU con un solo hilo. Además del motor acústico, el repositorio incluye un frontend compartido de normalización de texto malayo y generación de fonemas, junto con clips de eventos pregrabados por voz.

Su relevancia radica en la combinación de licencia Apache 2.0, tamaño sub-megabyte por voz y soporte de controles de expresión (estilos y eventos) en un idioma con relativamente pocas alternativas abiertas de TTS. El autor advierte de que la inteligibilidad es inferior a la de la serie 8M del mismo proyecto y recomienda revisar por oído nombres, cifras y avisos dirigidos al cliente.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; predictor compartido de timing y pitch más decodificador específico por voz, con empaquetado de pesos en precisión mixta |
| Parámetros totales | No disponible como cifra oficial; aproximadamente 0,93 millones de elementos inicializadores contados localmente en los grafos ONNX |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; el frontend limita cada fragmento a 402 tokens, incluyendo tokens de frontera |
| Tipos de cuantización | Pesos empaquetados en precisión mixta dentro del grafo ONNX (`model_quantized.onnx`); no se detallan esquemas adicionales |
| Idiomas soportados | Malayo (`ms`); otros idiomas y habla cruzada entre idiomas no validados |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (un grafo por voz) |

Voces disponibles y tamaño del grafo ONNX:

| Voz | Bytes ONNX |
|---|---:|
| Seri | 999.510 |
| Elena | 999.379 |
| Omar | 999.472 |
| Eda | 999.403 |
| Arif | 999.496 |
| Danial | 999.387 |
| Gary | 999.379 |
| Gita | 999.419 |

## Arquitectura y entrenamiento

La información disponible describe un diseño compacto con empaquetado de pesos en precisión mixta, un predictor de timing y pitch compartido entre voces y un decodificador específico para cada una de las ocho voces. Cada voz se exporta como un grafo ONNX autónomo que produce muestras de audio en coma flotante, mono, a 24 kHz.

La interfaz del modelo acepta `input_ids` de tipo int64 con forma `[1,T]` (con tokens de frontera a cero, T <= 402), junto con controles `speed`, `f0_scale` y `energy` en float32 con forma `[1]` o `[T]`, valores 1 para el control neutro escalar. El frontend en `src/frontend.js` realiza la normalización del malayo y la generación de fonemas. No se han publicado detalles sobre volumen de datos de entrenamiento, composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Los estilos de expresión (`[gembira]`, `[sedih]`, `[tenang]`, `[keliru]`, `[terkejut]`, `[kecewa]`, `[marah]`, `[takut]`, `[penat]`, con `[neutral]` y `[reset]` para cerrar el estilo) ajustan pitch, énfasis y timing mediante reglas diseñadas, no mediante un modelo generativo de estilo. La ruta de pregunta limita las excursiones de pitch y, en estilo `[keliru]`, una partícula de confirmación puede recibir un acento ligero. Los eventos `[ketawa]`, `[hela]`, `[nangis]` y `[tercungap]` insertan audio pregrabado.

## Capacidades

- Síntesis de voz en malayo desde texto, con normalización y conversión a fonemas mediante el frontend incluido.
- Ocho voces sintéticas distintas (Seri, Elena, Omar, Eda, Arif, Danial, Gary, Gita).
- Salida de audio mono a 24 kHz en coma flotante.
- Control de velocidad, escala de F0 y energía por token o escalares.
- Diez estilos de expresión controlados por etiquetas entre corchetes y cuatro eventos de audio pregrabados.
- Generación por fragmentos (`speak` y `stream` en la API `kucing1M`), con límite de 402 tokens por fragmento.
- Ejecución local en Node.js 22 o superior y en navegador mediante WebAssembly (demo en Spaces).
- No dispone de tool calling, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente texto a voz.

## Casos de uso

- Avisos y locuciones en aplicaciones móviles sin conexión: el grafo de menos de 1 MB por voz permite empaquetar una o varias voces dentro del binario de la aplicación y sintetizar en el dispositivo sin servicio externo.
- Atención al cliente en malayo con avisos pregrabados dinámicos: nombres de producto, importes o estados de pedido se sintetizan en tiempo de ejecución con la voz seleccionada, usando el estilo `[tenang]` para mensajes informativos.
- Lectura de contenidos en kioscos o paneles informativos: la velocidad de aproximadamente 27x tiempo real en CPU de un hilo permite generar y reproducir avisos en hardware de bajo coste sin GPU.
- Sistemas de megafonía y anuncios en comercios: la API de streaming por fragmentos facilita empezar la reproducción antes de completar la síntesis de textos largos.
- Accesibilidad y lectores de pantalla en malayo: el frontend de normalización cubre la conversión de texto malayo a fonemas, y los controles de velocidad permiten ajustar la cadencia al oyente.
- Prototipado de asistentes conversacionales con matices emocionales: las etiquetas de estilo (`[gembira]`, `[keliru]`, `[sedih]`) permiten experimentar con prosodia expresiva sin entrenar un modelo propio.
- Generación de voces para vídeos y contenido divulgativo en malayo: las ocho voces cubren registros masculinos y femeninos, con inserción de eventos como `[ketawa]` para naturalizar la locución.

## Benchmarks y rendimiento

| Métrica | Kucing 1M (este repo) | Kucing 8M (serie 0.2) |
|---|---|---|
| Tamaño por voz | ~0,999 MB (999.379-999.510 bytes) | ~8,46 MB (8,06 MiB) |
| CER publicado (Elena, ASR large-v3, 40 frases reservadas) | No publicado | 8,43 % media / 4,0 % mediana |
| CER comprobación local (11 frases, Elena+Omar) | 12,6 % media / 10,8 % mediana | 7,8 % media / 7,2 % mediana |
| WER comprobación local (mismo conjunto) | 26,7 % media / 25,0 % mediana | 17,8 % media / 14,3 % mediana |
| Velocidad CPU, 1 hilo (mediana local, Elena/Omar/Seri) | ~27x tiempo real | ~24x tiempo real |
| Navegador WASM | Dependiente del dispositivo (la demo muestra ms de render en vivo) | ~4,4x tiempo real (publicado, Elena) |

Desglose local por voz en 1M: Elena CER 9,7 % media / 9,1 % mediana y WER 20,8 % / 14,3 %; Omar CER 15,5 % / 15,6 % y WER 32,7 % / 28,6 %. CER publicado por voz en 8M (40 frases): Omar 16,78 % / 12,60 %, Gary 24,97 % / 19,55 %.

Método de la comprobación local: 11 frases generales en malayo (se excluyó una frase con formato de moneda porque el ASR transcribe RM12.50 como dígitos), voces Elena y Omar, faster-ASR large-v3 en int8; CER y WER normalizados por mayúsculas y puntuación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) porque no aplican a un modelo de texto a voz.

## Requisitos de hardware

- VRAM: no aplica en el caso base; la inferencia puede ejecutarse en CPU. El autor advierte de que la memoria en inferencia es superior al tamaño del fichero, y que el tamaño indicado excluye ONNX Runtime, el frontend compartido y los clips de eventos.
- GPU: no se especifican GPU recomendadas; el flujo documentado es CPU con Node.js 22 o superior. Cualquier GPU compatible con ONNX Runtime serviría, sin datos publicados de rendimiento.
- GPU de consumo: no es necesario; el modelo cabe en cualquier equipo que ejecute Node.js o un navegador con WebAssembly.
- Despliegue: ONNX Runtime vía Node.js (`speak.mjs`) y navegador (WASM, demo en Hugging Face Spaces). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: aproximadamente 27x tiempo real en CPU con un solo hilo (mediana local en Elena, Omar y Seri); en WASM depende del dispositivo y la demo muestra el tiempo de render en vivo.

## Comparativa con modelos similares

| Modelo | Tamaño por voz | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kucing TTS 1M | ~1 MB | Malayo (`ms`) | Apache 2.0 | ONNX | Ocho voces, estilos por reglas, ~27x tiempo real en CPU |
| Kucing TTS 8M (serie 0.2) | ~8,46 MB | Malayo (`ms`) | No disponible en la información | ONNX | Mismo proyecto; CER local 7,8 % frente a 12,6 % de 1M |
| Otras alternativas TTS abiertas | No disponible | No disponible | No disponible | No disponible | No se han proporcionado datos de modelos comparables de terceros |

La comparación más directa disponible es la serie 8M del mismo autor: sacrifica aproximadamente 8,5 veces el tamaño en disco a cambio de mejor inteligibilidad (CER local 7,8 % frente a 12,6 %), con velocidad en CPU ligeramente inferior (24x frente a 27x tiempo real). Para el resto de alternativas del ecosistema TTS en malayo, no hay datos en la información proporcionada.

## Limitaciones y advertencias

- Inteligibilidad inferior a la serie 8M: CER local del 12,6 % frente al 7,8 % de la versión de 8 MB.
- Los tests de escucha y las comprobaciones automáticas por transcripción detectaron palabras omitidas o cambiadas de forma ocasional, especialmente en preguntas cortas.
- Las expresiones pueden sonar exageradas; se recomienda revisar por oído nombres propios, cifras y avisos dirigidos al cliente antes de publicarlos.
- Otros idiomas y el habla cruzada entre idiomas no han sido validados; solo se declara malayo (`ms`).
- Requiere etiquetas de estilo y eventos pregrabados por voz; el tamaño del modelo no incluye el frontend compartido, los clips de eventos ni ONNX Runtime, de modo que el consumo real de memoria supera el tamaño en disco.
- El límite de 402 tokens por fragmento obliga a trocear textos largos y puede introducir discontinuidades prosódicas entre fragmentos.
- El nombre "1M" es una clase de tamaño de fichero, no una cifra oficial de parámetros; no debe citarse como 1 millón de parámetros sin matiz.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y aviso de cambios; no se especifican restricciones adicionales en la información disponible.
- El autor pide divulgar explícitamente que la voz es sintética cuando los oyentes puedan confundirla con una grabación humana.
- No se han publicado detalles de datos de entrenamiento, por lo que no pueden evaluarse sesgos ni composición del corpus; el riesgo de alucinación se limita a errores de pronunciación y omisión de palabras en la síntesis.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-1m
- Demo en navegador (Space): https://huggingface.co/spaces/Suarify/kucing-tts-1m
- Rutas de voces y sumas de comprobación: https://huggingface.co/Suarify/kucing-tts-1m/blob/main/voices.json
- Voz Elena, ONNX: https://huggingface.co/Suarify/kucing-tts-1m/resolve/main/voices/elena/onnx/model_quantized.onnx
