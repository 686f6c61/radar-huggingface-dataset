# PharosAIFactory/Phos-M3-14B-sft

## Resumen

Phos-M3-14B-sft es un modelo de 14.000 millones de parámetros con arquitectura Mistral 3 (decoder-only transformer con codificador de visión), desarrollado por Pharos AI Factory. Acepta texto e imagen como entrada y produce texto, y está orientado a griego y a más de una veintena de lenguas europeas. Es la etapa de supervised fine-tuning (SFT) del pipeline de post-entrenamiento de PHAROS, construida sobre Phos-M3-14B-base, un continued pretraining de Ministral-3-14B-Base-2512 con unos 206.000 millones de tokens y énfasis en griego.

El modelo resuelve el problema de cobertura lingüística en griego y lenguas europeas de recursos medios, un terreno donde los modelos generalistas rinden peor que en inglés. Su relevancia radica en que mejora de forma sustancial los resultados de su modelo base en generación de griego y en seguimiento de instrucciones: MMLU-Pro (el) pasa de 48,5 en Ministral-3-14B-Instruct a 61,7, e IFEval (el) de 50,3 a 74,5.

Se publica bajo licencia Apache-2.0, con pesos en safetensors y 13.945.031.680 parámetros según los metadatos del Hub. Es importante señalar que se trata de una etapa SFT sin alineamiento por preferencias ni refuerzo: para tareas de matemáticas, código y seguridad el proyecto remite al modelo con RL (Phos-M3-14B-instruct).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer con codificador de visión (Mistral 3); entrada texto e imagen, salida texto |
| Parametros totales | 13.945.031.680 (~14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita en la model card; la conversación de SFT se entrenó con secuencias de hasta 16K tokens y el ejemplo de vLLM usa `--max-model-len 32768` |
| Tipos de cuantizacion | No disponible (sin variantes GGUF/AWQ/GPTQ publicadas en la información disponible) |
| Idiomas soportados | en, el, grc, bg, cs, da, de, es, et, fi, fr, ga, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, sk, sl, sv, be, ca, eu, gl, hy, hyw, is, la, mk, nb, nn, ru, sq, sr, tr, uk |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers; repositorio de 27,9 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo Mistral 3 con codificador de visión, tokens de entrada que pueden ser texto o imagen y tokenizador original de Ministral 3. Parte de Phos-M3-14B-base, resultado de continuar el preentrenamiento de Ministral-3-14B-Base-2512 sobre aproximadamente 206.000 millones de tokens con énfasis en griego.

El post-entrenamiento tiene dos fases. Primero, un ajuste supervisado sobre la mezcla PHAROS SFT v2: unos 5.100 millones de tokens por época, 1,6 millones de conversaciones de hasta 16K tokens, que cubren chat y diálogo multiturno, seguimiento de instrucciones, STEM y razonamiento, programación, tool calling y tareas agénticas, traducción y QA de conocimiento, en griego (aproximadamente el 8,5 % de los tokens), inglés y más de 20 lenguas europeas. Segundo, una fusión de pesos del checkpoint SFT con Ministral-3-14B-Instruct-2512. El número de épocas o iteraciones, el checkpoint concreto y el método y pesos de la fusión no constan en la información disponible (la propia model card los marca como pendientes).

## Capacidades

- Generación de texto y diálogo multiturno, con plantilla de chat propia (`chat_template.jinja`) que no añade prompt de sistema por defecto.
- Comprensión de imagen junto con texto (pipeline `image-text-to-text`).
- Seguimiento de instrucciones, con buen rendimiento en griego (IFEval-el 74,5 en el modelo SFT, frente a 50,3 de Ministral-3-14B-Instruct).
- Razonamiento, STEM, matemáticas y programación: presentes en la mezcla de SFT, aunque la model card señala que matemáticas y código provienen principalmente de la etapa RL del modelo instruct.
- Tool calling y function calling: cubierto en el entrenamiento; cuando se pasan herramientas junto a un prompt de sistema, las instrucciones de uso de herramientas se añaden al prompt de sistema.
- Tareas agénticas y razonamiento multi-paso: incluidas en la mezcla de SFT.
- Traducción y QA de conocimiento, con énfasis particular en el par en↔el y en traducción cultural.
- Multilingüismo amplio: 41 códigos de idioma, con cobertura de griego moderno y griego antiguo (grc), además de las principales lenguas europeas.

## Casos de uso

- Atención al cliente en griego: el modelo gestiona conversaciones multiturno con instrucciones de sistema y herramienta, lo que permite integrar consultas a bases de datos o sistemas de tickets mediante function calling con calidad de griego verificada en IFEval-el.
- Traducción editorial y cultural en↔el: obtiene 67,7 chrF en Cultural MT y 39,8 BLEU en WMT24++, por encima de Ministral-3-14B-Instruct en el primero; adecuado para localización de contenidos con matiz cultural griego.
- Asistentes educativos para exámenes panhelénicos y protipa: el modelo obtiene 60,7 y 65,5 respectivamente, lo que lo hace utilizable en preparación de examen y generación de material didáctico en griego.
- Procesamiento de documentos con imagen: al soportar entrada de imagen, puede extraer y resumir información de capturas, formularios o carteles, combinando OCR implícito con generación en griego o inglés.
- Pipeline de generación de código asistida: el modelo cubre programación en su mezcla de SFT y soporta tool calling, por lo que puede integrarse en asistentes de código para idiomas europeos; para producción de código se recomienda evaluar contra el modelo instruct con RL.
- Sistemas agénticos multilingües: las conversaciones de hasta 16K tokens con tareas agénticas permiten construir flujos con múltiples llamadas a herramientas en entornos con varios idiomas europeos.
- Clasificación y extracción de conocimiento en griego: con 61,7 en MMLU-Pro (el), es viable para QA sobre corpus griegos y tareas de razonamiento sobre conocimiento general.

## Benchmarks y rendimiento

Datos publicados en la model card (porcentajes). La mejor puntuación entre modelos sin modo thinking está en negrita en la fuente; los modelos con † emplean modo thinking y consumen muchos más tokens de salida por respuesta.

| Benchmark | Phos instruct | Phos sft | Ministral-3-14B-Instruct | Qwen3.5-9B | Gemma-4-12B-it | Apertus-v1.5-70B | EuroLLM-22B | Llama-Krikri-8B | Qwen3.5-9B † | Gemma-4-12B-it † |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| MMLU-Pro (el) | 66,3 | 61,7 | 48,5 | 61,0 | 67,1 | 45,3 | 35,7 | 32,9 | 73,5 | 75,8 |
| Panhellenic exams | 64,5 | 60,7 | 60,5 | 59,6 | 55,2 | 50,0 | 42,9 | 40,7 | 69,8 | 68,6 |
| Protipa exams | 69,0 | 65,5 | 63,4 | 68,4 | 63,2 | 58,9 | 49,2 | 47,8 | 74,6 | 72,7 |
| Greek Culture Bench | 54,7 | 54,5 | 46,5 | 46,6 | 45,1 | 50,5 | 43,9 | 49,4 | 52,3 | 52,3 |
| IFEval (el), prompt strict | 81,3 | 74,5 | 50,3 | 68,0 | 74,5 | 74,3 | 58,6 | 60,8 | 81,0 | 83,2 |
| Cultural MT en↔el (chrF) | 69,2 | 67,7 | 61,2 | 64,4 | 65,9 | 69,2 | 66,4 | 56,9 | 65,9 | 67,0 |
| WMT24++ en→el (BLEU) | 41,0 | 39,8 | no disponible* | 33,3 | 36,0 | 39,1 | 40,0 | 36,4 | 34,4 | 36,9 |

*La model card indica que el resultado de Ministral en WMT24++ (10,5 BLEU) es incoherente con el resto de sus resultados de traducción (61,2 chrF en Cultural MT), lo que apunta a un problema de evaluación; por eso no se ofrece como cifra fiable.

Los resultados de 14B en inglés y el resto de lenguas europeas se anuncian para una actualización posterior y no están disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: con 13,95B parámetros en bfloat16, el peso necesita unos 28 GB de VRAM, más memoria para el KV cache y el codificador de visión. Con cuantización de 8 bits rondaría los 14-16 GB y con 4 bits alrededor de 8-10 GB (estimaciones derivadas del tamaño, no cifras publicadas).
- GPU recomendadas: A100 40GB/80GB, H100 80GB, L40S o similares para bfloat16 con contexto largo. El modelo no cabe en GPUs consumer de 16 GB en bfloat16.
- Cabe en GPU consumer en cuantización: en 24 GB (RTX 4090, RTX 3090) solo con cuantización de 4-8 bits; no hay variantes cuantizadas publicadas en la información disponible.
- Opciones de despliegue: vLLM, con el comando documentado `vllm serve PharosAIFactory/Phos-M3-14B-sft --max-model-len 32768`, y transformers con `AutoModelForImageTextToText` en `torch.bfloat16` y `device_map="auto"`. No se documentan variantes GGUF, Ollama ni TGI.
- Parámetros de muestreo recomendados: temperatura 0,4-0,6 y top_p 0,95; temperaturas iguales o inferiores a 0,2 aumentan el riesgo de bucles de repetición.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro (el) | IFEval (el) | Licencia |
| --- | --- | --- | ---: | ---: | --- |
| Phos-M3-14B-sft | ~14B | hasta 16K en entrenamiento; 32K en el ejemplo de vLLM | 61,7 | 74,5 | Apache-2.0 |
| Ministral-3-14B-Instruct-2512 | ~14B | no disponible | 48,5 | 50,3 | no disponible |
| Qwen3.5-9B | ~9B | no disponible | 61,0 (73,5 en modo thinking) | 68,0 | no disponible |
| Gemma-4-12B-it | ~12B | no disponible | 67,1 (75,8 en modo thinking) | 74,5 | no disponible |
| EuroLLM-22B | ~22B | no disponible | 35,7 | 58,6 | no disponible |
| Llama-Krikri-8B | ~8B | no disponible | 32,9 | 60,8 | no disponible |

Frente a Ministral-3-14B-Instruct, del mismo tamaño y arquitectura, Phos-M3-14B-sft gana de forma clara en griego: +13,2 puntos en MMLU-Pro (el), +24,2 en IFEval (el) y +8,0 en Greek Culture Bench. Frente a modelos más pequeños (Qwen3.5-9B, Gemma-4-12B-it) queda por delante en tareas de griego clásico y cultural (Panhellenic, Protipa, Greek Culture Bench) y en WMT24++ en→el, pero por detrás de Gemma-4-12B-it en MMLU-Pro (el) y empatado con ella en IFEval (el). EuroLLM-22B y Llama-Krikri-8B quedan sensiblemente por debajo en prácticamente todas las métricas griegas. Los resultados de los modelos † (modo thinking) son superiores en las métricas de razonamiento y seguimiento de instrucciones, pero con mayor coste en tokens de salida.

## Limitaciones y advertencias

- Es una etapa SFT sin RLHF ni DPO ni optimización por preferencias: matemáticas, código y seguridad son más débiles que en Phos-M3-14B-instruct, y el propio autor lo advierte.
- Riesgo de alucinación no cuantificado en la información disponible; al ser un modelo de 14B sin RL de seguridad, conviene añadir verificación externa en producción.
- Riesgo de bucles de repetición con temperatura ≤ 0,2; usar 0,4-0,6.
- La ventana de contexto efectiva no se declara: las conversaciones de entrenamiento llegan a 16K tokens y el ejemplo de vLLM fija 32K, pero la arquitectura subyacente de Ministral 3 puede soportar más sin validación publicada.
- La evaluación publicada cubre solo griego e inglés; el resto de lenguas europeas no tiene resultados todavía.
- El número de épocas, el checkpoint exacto de SFT y el método y pesos de la fusión con Ministral-3-14B-Instruct-2512 no están documentados (TODO en la model card), lo que dificulta reproducir el entrenamiento.
- La identidad exacta del modelo Ministral usado en la fusión figura con «TODO: confirm the Ministral model used in the merge».
- No hay variantes cuantizadas publicadas, por lo que el despliegue en hardware limitado requiere cuantización propia.
- La plantilla de chat no añade prompt de sistema por defecto; si el sistema no lo define, el comportamiento puede ser menos controlado.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas; no obstante, la model card de Ministral-3-14B-Instruct-2512, modelo base de la fusión, no se detalla en la información disponible y conviene verificar sus términos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PharosAIFactory/Phos-M3-14B-sft
- Modelo base Phos-M3-14B-base: https://huggingface.co/PharosAIFactory/Phos-M3-14B-base
- Modelo con RL Phos-M3-14B-instruct: https://huggingface.co/PharosAIFactory/Phos-M3-14B-instruct
- Modelo de referencia Mistral: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512
- Proyecto Pharos AI Factory: https://www.pharos-aifactory.eu/
- Suites de evaluación citadas: Inspect, lm-evaluation-harness y LiveCodeBench (enlaces concretos no disponibles en la información proporcionada)
