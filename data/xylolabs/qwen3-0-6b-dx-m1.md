# Xylolabs/Qwen3-0.6B-DX-M1

## Resumen

Qwen3-0.6B-DX-M1 es una conversión del modelo Qwen3-0.6B de Alibaba a grafos DXNN optimizados para la NPU de borde DEEPX DX-M1. El paquete lo publica Xylolabs bajo el identificador Xylolabs/Qwen3-0.6B-DX-M1 y está pensado para ejecutar inferencia en hardware de borde con cuantización INT8, no para servir en GPU de centro de datos. El repositorio ocupa 1,4 GB e incluye los grafos de prefill (con variantes de 128 filas de prompt) y de decodificación, más un paquete de tokenizador y pesos cuantizados.

El modelo resuelve un problema muy concreto: llevar un LLM de 0,6B parámetros a una NPU de bajo consumo con latencias de decodificación de ~24 ms por token, según las mediciones del autor con dx-open-runtime v0.7.2. Es relevante ahora porque muestra el patrón habitual en el ecosistema de IA abierta: modelos pequeños de propósito general (Qwen3-0.6B, Apache 2.0) reempaquetados para aceleradores específicos mediante grafos estáticos y cuantización INT8.

No se trata de un modelo nuevo entrenado desde cero, sino de una conversión cuantizada del base Qwen3-0.6B, conservando la licencia Apache 2.0 del original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B); empaquetado como grafos DXNN para la NPU DEEPX DX-M1 |
| Parámetros totales | ~0,6B (según el modelo base Qwen3-0.6B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | No especificada en la ficha; los ejemplos usan `--ctx 512` y el modelo base Qwen3-0.6B soporta hasta 32K (no verificado en este paquete) |
| Tipos de cuantización | INT8 (tag `int8`) |
| Idiomas soportados | No disponibles en la ficha; hereda los del base Qwen3-0.6B (multilingüe, más de 100 idiomas según el autor original), no verificado aquí |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (`graphs/`) y pack (`pack/`) para dx-open-runtime; no se distribuye en safetensors/GGUF |
| Librería | dxrt |
| Tamaño del repo | 1,4 GB |
| Modelo base | Qwen/Qwen3-0.6B |
| Relación con el base | Quantized |
| Fecha de creación | 2026-12-14 |
| Última actualización | 2026-12-29 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-0.6B: un transformer decoder-only denso con mecanismo de atención estándar y modo de razonamiento opcional mediante etiquetas think. El aporte de Xylolabs no es de entrenamiento, sino de compilación y cuantización: el modelo se convierte a grafos DXNN ejecutables en la NPU DEEPX DX-M1 con pesos en INT8 y grafos separados para prefill (con variantes de 128 filas de prompt) y para decodificación. El pack principal incluye además un tokenizador (`pack/tokenizer.json`) que se debe emplear para preparar las entradas.

No hay información sobre datos de entrenamiento, RLHF, DPO ni innovaciones de entrenamiento en esta conversión: el modelo base Qwen3-0.6B ya fue entrenado por Alibaba, y esta release solo redistribuye sus pesos cuantizados. Los datos de precisión publicados por el autor comparan la ruta "token a token" con la de "prompt graphs" en KL y top-1 sobre WikiText-2 y un conjunto de chat, indicando que la cuantización a INT8 mantiene una calidad cercana a la del modelo base en BF16 (con una verificación greedily de respuestas: 22/33 frente a 21/33 del BF16 en la serie más antigua).

## Capacidades

- Generación de texto en modo decoder-only con prefill y decodificación por tokens.
- Modo de razonamiento con etiquetas think, heredado de Qwen3; el prompt de ejemplo del autor incluye la etiqueta de apertura y cierre de think dentro del turno de asistente.
- Conversación multi-turno mediante formato de chat tipo ChatML (`<|im_start|>user ... <|im_end|>`), según el ejemplo de la ficha.
- Capacidades multilingües del base Qwen3-0.6B (no verificadas específicamente en esta conversión).
- Ejecución en NPU de borde DEEPX DX-M1 vía dx-open-runtime v0.7.4.
- No hay mención a tool calling, function calling, visión, audio ni capacidades de agente en la información proporcionada; al ser una conversión del base Qwen3-0.6B, las capacidades de agente dependen del modelo base y del runtime, no de esta ficha.

## Casos de uso

- Asistente conversacional en dispositivo de borde: usando el formato de chat del ejemplo (prompt en `prompt.ids`, contexto de 512 tokens, hasta 128 tokens nuevos), el modelo cabe en una NPU DX-M1 con 0,57 GiB de memoria y decodifica a ~24 ms por token, adecuado para asistentes locales sin conexión.
- Clasificación y etiquetado de texto en tiempo real en cámara o gateway: el prefill de 128 filas tarda 175,67 ms para 128 tokens de prompt, lo que permite procesar lotes de prompts cortos con baja latencia.
- Resumen o extracción de entidades en flujos de documentos en el borde: con contexto de 512 tokens en configuración de ejemplo y cuantización INT8, se puede ejecutar localmente para reducir el envío de datos a la nube.
- Razonamiento ligero con modo think en aplicaciones de automatización: el modelo puede generar una cadena de razonamiento breve antes de responder, útil para preguntas cortas de clasificación o decisión en dispositivos con recursos limitados.
- Prototipado y pruebas de pipelines de LLM en NPU: el paquete sirve como referencia para evaluar el rendimiento de dx-open-runtime (prefill + decode) antes de integrar modelos mayores o flujos propios en DX-M1.
- Despliegue en producción con licencia permisiva: al ser Apache 2.0, el paquete se puede integrar en productos comerciales de borde sin restricciones de uso comercial más allá de las del original Qwen3-0.6B.

## Benchmarks y rendimiento

Rendimiento medido por el autor con dx-open-runtime v0.7.2 (27 de diciembre de 2026), 128 tokens de prompt y 128 tokens de salida greedy:

| Filas de prompt | Primer token (ms) | Decode (ms/token) | Memoria NPU |
|---:|---:|---:|---:|
| 16 | 303,98 | 23,99 | 0,57 GiB |
| 128 | 175,67 | 24,03 | 0,57 GiB |

Datos de precisión publicados (ruta de precisión frente al modelo base):

| Ruta de precisión | WikiText-2 KL / top-1 | Chat KL / top-1 |
|---|---:|---:|
| Token a token | 0,015 / 93,32% | 0,036 / 92,95% |
| Prompt graphs (continuación) | 0,0145 / 92,94% | 0,0173 / 96,33% |

Verificación de respuestas greedy: 22/33 aciertos frente a 21/33 con BF16 en la serie anterior. DEEPX v0.4.3 alpha reporta 260 ms hasta el primer token en un PC con Intel Core Ultra 7 265K (enlace en la ficha).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria NPU: 0,57 GiB para las variantes de prefill de 16 y 128 filas de prompt, según las mediciones del autor.
- GPU: no aplica; este paquete está pensado para la NPU DEEPX DX-M1, no para GPU NVIDIA/AMD. No hay datos sobre ejecución en GPU ni sobre conversión a formatos GGUF/safetensors.
- Dispositivo de referencia: PC con Intel Core Ultra 7 265K (DEEPX reporta 260 ms hasta el primer token con su v0.4.3 alpha). El quickstart del autor requiere Ubuntu 26.04 x86-64, AVX2/FMA y curl.
- Opciones de despliegue: dx-open-runtime v0.7.4 con el comando del ejemplo (`dx_open_llm --pack model/pack --graphs model/graphs --prefill ...`), que usa 6 hilos y opciones `--fast` y `--fast-math`.
- Latencia y throughput aproximados: prefill de 128 tokens en 175,67 ms (175,67 ms primeros token con 128 filas), 24,03 ms/token en decodificación; para 128 tokens de salida esto supone aproximadamente 3 s de decodificación más el prefill.
- No cabe en una GPU de consumo mediante este paquete; la ruta sería usar el modelo base Qwen3-0.6B con otro runtime (vLLM, llama.cpp, Ollama) previa conversión, no disponible en esta release.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / acelerador |
|---|---|---|---|---|
| Qwen3-0.6B-DX-M1 (este) | ~0,6B | No especificado (ejemplo 512; base hasta 32K) | Apache 2.0 | Grafos DXNN INT8, NPU DX-M1 |
| Qwen/Qwen3-0.6B | ~0,6B | 32K (según modelo base) | Apache 2.0 | safetensors (BF16), GPU/CPU |
| Otros paquetes cuantizados de Qwen3-0.6B (GGUF, etc.) | ~0,6B | Depende del runtime | Apache 2.0 | GGUF / otros, CPU/GPU |

Comparativa de rendimiento frente a otros paquetes de borde: no disponible en la información proporcionada. La ventaja de esta conversión es la ejecución en NPU DEEPX DX-M1 con 0,57 GiB de memoria y ~24 ms/token de decodificación; la desventaja es que no es portable a GPU/CPU sin otra conversión.

## Limitaciones y advertencias

- Al ser un modelo de 0,6B parámetros, su capacidad de razonamiento, conocimiento factual y seguimiento de instrucciones es mucho más limitada que la de modelos de decenas de miles de millones; el riesgo de alucinación es relevante en consultas abiertas.
- Precisión INT8 con cuantización: aunque los datos publicados muestran una degradación pequeña (KL ~0,014–0,036, top-1 ~93–96%), pueden existir divergencias en casos límite frente al base BF16.
- La ficha no documenta sesgos concretos, idiomas soportados ni evaluación de seguridad; se hereda lo del base Qwen3-0.6B, no verificado en esta conversión.
- Solo funciona con dx-open-runtime y la NPU DEEPX DX-M1; no es un modelo portable en GPU o CPU sin reconversión.
- El ejemplo de ejecución limita el contexto a 512 tokens y la salida a 128 tokens; el contexto real posible depende de los grafos compilados (no se detalla en la ficha).
- Requiere Ubuntu 26.04 x86-64 con AVX2/FMA para el quickstart del host; no se documentan otras plataformas.
- Licencia Apache 2.0: uso comercial permitido, respetando el NOTICE y los avisos de trademarks de DEEPX Co., Ltd.; el proyecto es comunitario y no está afiliado a DEEPX.
- La ficha tiene 0 descargas y 0 likes en el momento de la consulta, y el autor indica que el 27 de diciembre de 2026 hubo un cambio en los grafos de 128 filas: si el paquete es anterior a esa fecha, hay que volver a descargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-DX-M1
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Guía del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-0.6b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Script de instalación de dx-open-runtime: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Benchmark de DEEPX: https://community.deepx.ai/t/88
- Licencia Apache 2.0: https://huggingface.co/Xylolabs/Qwen3-0.6B-DX-M1/blob/main/LICENSE
- NOTICE del paquete: https://huggingface.co/Xylolabs/Qwen3-0.6B-DX-M1/blob/main/NOTICE
- Benchmarks detallados del autor: https://huggingface.co/Xylolabs/Qwen3-0.6B-DX-M1/blob/main/BENCHMARKS.md
