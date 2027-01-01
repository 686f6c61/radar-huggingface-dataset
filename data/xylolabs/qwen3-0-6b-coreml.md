# Xylolabs/Qwen3-0.6B-CoreML

## Resumen

Qwen3-0.6B-CoreML es una conversión a Core ML del modelo Qwen/Qwen3-0.6B, publicada por Xylolabs para ejecutar inferencia de generación de texto sobre la Apple Neural Engine (ANE) en chips de Apple Silicon. El paquete incluye pesos cuantizados a 8 bits (947 MB) y una caché de contexto dividida en cuatro bloques de 512 tokens, con una ventana máxima de 2.048 tokens entre prompt y respuesta.

El objetivo del proyecto es ofrecer una ruta de despliegue local en macOS 15 o superior sin GPU discreta, usando la Neural Engine como acelerador. En un Mac mini con chip M4, el autor reporta 27 ms hasta el primer token y hasta 56 tokens/s de generación, con un consumo de aproximadamente 0,09-0,11 J por token.

Resulta relevante para desarrolladores que quieran integrar un modelo conversacional pequeño en aplicaciones de escritorio, agentes locales o prototipos sin depender de servicios en la nube, siempre que el entorno sea Apple Silicon y se acepte una ventana de contexto limitada a 2.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-0.6B); empaquetado Core ML para Neural Engine |
| Parametros totales | 0,6 mil millones (modelo base Qwen/Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (prompt y respuesta combinados) |
| Tipos de cuantizacion | Pesos a 8 bits (947 MB); no se detallan otras variantes |
| Idiomas soportados | No disponible en la model card (el modelo base Qwen3-0.6B es multilingüe; validación reportada en inglés y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`.mlmodel` / paquetes Core ML con ficheros de pesos en `part-00` y `part-01`) |

Otros datos de la ficha: librería `coreml`, pipeline `text-generation`, tamaño del repositorio 1,0 GB, 446 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo es una conversión del transformer Qwen3-0.6B publicado por Qwen. Xylolabs ha convertido los pesos a Core ML y los ha cuantizado a 8 bits para su ejecución en la Apple Neural Engine mediante su runtime xyloNPU (versión 0.4.0 o superior). La model card no describe innovaciones propias del entrenamiento: el entrenamiento, los datos y la composición del dataset corresponden al modelo base Qwen3-0.6B, y no se detallan en la información proporcionada.

La peculiaridad técnica del paquete es la gestión de la caché de contexto: el espacio para tokens pasados se divide en cuatro bloques de 512 tokens y, en cada paso de decodificación, solo se leen los bloques en uso. Según el changelog del 27 de diciembre de 2026, esta segmentación multiplicó por 1,5-1,9 la velocidad de respuesta respecto a la versión anterior. También se documenta que el runtime responde sin el paso de razonamiento del modelo (etiquetas think desactivadas) y siempre selecciona el token más probable.

## Capacidades

- Generación de texto y conversación multi-turno con hasta 2.048 tokens de contexto combinado.
- Respuestas en formato chat (la API de `xylo-npu serve` expone un endpoint compatible con OpenAI en `http://127.0.0.1:8000/v1`).
- Capacidad multilingüe heredada del modelo base; la model card valida la fidelidad de la cuantización en WikiText-2 (inglés) y Wikipedia en coreano, sin especificar la lista completa de idiomas.
- Inferencia local en Neural Engine con latencia de primer token de 27 ms en un Mac mini M4.
- Decodificación greedy (selección del token más probable) y modo sin razonamiento explícito.
- No se documentan capacidades de tool calling, visión, audio ni agentes multi-paso en la información proporcionada.

## Casos de uso

- Asistente conversacional de escritorio en macOS: integrado mediante `xylo-npu serve` en una aplicación local que hable el protocolo OpenAI, con respuestas a 45-56 tokens/s y contexto de hasta 2.048 tokens, suficiente para diálogos cortos y consultas puntuales sin conexión a la nube.
- Clasificación y etiquetado de texto en pipelines locales: con 0,6B de parámetros y 947 MB de pesos, cabe en cualquier Mac con Apple Silicon y permite procesar lotes de documentos con lectura de prompt a 1.557-2.849 tokens/s.
- Generación de resúmenes breves en herramientas ofimáticas: la ventana de 2.048 tokens limita a textos cortos, pero la velocidad de lectura permite resumir correos, notas o descripciones de producto de forma interactiva.
- Prototipado de agentes locales con el endpoint OpenAI: útil para desarrollar y depurar cadenas de prompts antes de migrar a un modelo mayor, gracias a la compatibilidad del servidor embebido y la ausencia de coste por token.
- Bots de preguntas frecuentes en aplicaciones internas: con respuestas deterministas (decodificación greedy) y consumo de 0,09-0,11 J por token, encaja en entornos con batería o en dispositivos siempre encendidos como un Mac mini.
- Evaluación de cuantización y despliegue en ANE: el paquete sirve como referencia para medir fidelidad frente al modelo original en FP32 (KL 0,0008 en WikiText-2 y 0,0011 en Wikipedia en coreano) en proyectos que quieran validar cuantizaciones a 8 bits.
- Automatización de pruebas de generación de texto en CI sobre runners macOS con Apple Silicon, aprovechando la preparación del modelo en aproximadamente un segundo tras el primer arranque.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval o GSM8K; en su lugar documenta velocidad, consumo y fidelidad de cuantización.

| Métrica | Valor | Condiciones |
|---|---|---|
| Primer token | 27 ms | Mac mini con M4, pregunta corta |
| Generación (≤512 tokens) | 56 tokens/s | Mac mini con M4 |
| Generación (513-1.024) | 52 tokens/s | Mac mini con M4 |
| Generación (1.025-1.536) | 49 tokens/s | Mac mini con M4 |
| Generación (1.537-2.048) | 45 tokens/s | Mac mini con M4 |
| Lectura de prompt (≤512) | 2.849 tokens/s | Mac mini con M4 |
| Lectura de prompt (513-1.024) | 2.146 tokens/s | Mac mini con M4 |
| Lectura de prompt (1.025-1.536) | 1.792 tokens/s | Mac mini con M4 |
| Lectura de prompt (1.537-2.048) | 1.557 tokens/s | Mac mini con M4 |
| Consumo energético | 0,09 J/token (384 tokens de contexto); 0,11 J/token (1.664 tokens) | Mac mini con M4 |
| Divergencia KL en WikiText-2 | 0,0008 | Neural Engine frente a FP32 |
| Coincidencia de token más probable (WikiText-2) | 98,2% | Neural Engine frente a FP32 |
| Divergencia KL en Wikipedia coreana | 0,0011 | Neural Engine frente a FP32 |
| Coincidencia de token más probable (Wikipedia coreana) | 98,5% | Neural Engine frente a FP32 |

Según el autor, esta fidelidad es superior a la de otras conversiones de 8 bits o menos comparadas en `BENCHMARKS.md`.

## Requisitos de hardware

- Apple Silicon (M1 o posterior) con macOS 15 o superior; la ejecución depende de la Apple Neural Engine.
- Almacenamiento: aproximadamente 8,5 GB libres, la mayor parte para las copias compiladas por macOS.
- Software: Rust 1.100 o superior, `uv`, Python 3.14 y xyloNPU v0.4.0 o superior.
- VRAM: no aplica en el sentido convencional; el modelo de 947 MB en 8 bits reside en memoria unificada y se ejecuta en la Neural Engine. No se especifica el consumo de memoria unificada total.
- GPU recomendadas: no se listan GPU discretas (A100, H100, RTX 4090); el paquete Core ML está orientado exclusivamente a Apple Silicon.
- Opciones de despliegue: runtime xyloNPU (`xylo-npu fetch`, `xylo-npu run`, `xylo-npu serve`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 27 ms hasta el primer token y 45-56 tokens/s de generación en Mac mini M4; el primer arranque tarda unos 30 segundos por la preparación del modelo, y los siguientes alrededor de un segundo. `serve` completa la preparación restante en torno a minuto y medio tras el primer arranque, y una respuesta que supere los 512 tokens durante ese periodo puede pausarse unos segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-0.6B-CoreML | 0,6B | 2.048 tokens | Core ML / xyloNPU (ANE) | 56 tokens/s, 27 ms primer token en M4 | Apache-2.0 |
| Qwen/Qwen3-0.6B (original) | 0,6B | No disponible en la información | Safetensors / transformers, FP32 o BF16 | No disponible en la información | Apache-2.0 |
| Otras conversiones de 8 bits o menos | 0,6B | No disponible | No disponible | KL mayor que 0,0008 en WikiText-2 según la card | No disponible |

La comparativa se limita a lo documentado por el autor: no se dispone de datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) ni de otros paquetes Core ML comparables en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto de 2.048 tokens combinando prompt y respuesta: inadecuada para documentos largos o conversaciones extensas.
- El runtime no ejecuta el paso de razonamiento del modelo (etiquetas think desactivadas) y siempre decodifica de forma greedy, lo que reduce la diversidad y puede empeorar el rendimiento en tareas que requieren cadena de pensamiento.
- La model card no lista los idiomas soportados; solo se validó la fidelidad en inglés y coreano, por lo que el rendimiento en castellano no está verificado.
- Dependencia estricta del ecosistema: macOS 15+, Apple Silicon, Rust 1.100+, xyloNPU v0.4.0+ y unos 8,5 GB de disco libre. No funciona en Linux, Windows ni GPU discretas.
- Durante el primer arranque (unos 30 segundos) y el periodo de preparación en segundo plano (hasta minuto y medio), las respuestas que superen 512 tokens pueden sufrir pausas de varios segundos.
- Si el disco está casi lleno, macOS elimina las copias compiladas y el siguiente arranque vuelve a tardar más.
- Riesgo de alucinación inherente a un modelo de 0,6B parámetros; no hay datos publicados de evaluación en tareas de razonamiento o código.
- Licencia Apache-2.0: uso comercial permitido con las obligaciones habituales de atribución y aviso; debe revisarse el fichero NOTICE incluido.
- La cuantización a 8 bits introduce divergencias menores (KL 0,0008-0,0011), por lo que no es una réplica exacta del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-CoreML
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-0.6b-coreml/
- Runtime xyloNPU: https://github.com/XylolabsInc/xyloNPU
- Detalles de benchmarks: `BENCHMARKS.md` (incluido en el repositorio del modelo)
- Aviso de licencia: `NOTICE` (incluido en el repositorio del modelo)
- Repositorio de referencia de la cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
