# yurvon-screamo/origa-translator-ep1

## Resumen

Origa Translator ep1 es un adaptador LoRA de traducción especializado en la dirección japonés a otras lenguas (inglés, ruso, coreano y vietnamita). Lo desarrolla el autor independiente yurvon-screamo como componente del stack de traducción del proyecto Origa, una plataforma de aprendizaje de japonés. El adaptador se monta sobre el modelo base `google/gemma-4-E2B-it-qat-w4a16-ct`, un Gemma de 2B parámetros cuantizado con QAT (quantization-aware training) en formato w4a16, y añade 24,16 millones de parámetros entrenables distribuidos en 205 módulos de la pila de texto.

El problema que resuelve es concreto: producir traducciones JA→X de calidad consistente dentro de un pipeline de contenido educativo, con enrutamiento de idioma fiable y sin necesidad de un modelo grande de traducción dedicado. Se entrenó durante una época sobre 600.000 pares de frases (150.000 por locale) extraídos del corpus interno de Origa, con un enfoque QAT-nativo que entrena el LoRA directamente sobre los pesos cuantizados del modelo base.

Su relevancia radica en dos aspectos: por un lado, demuestra que un adaptador de rango 16 sobre un base de 2B puede alcanzar un 83% de traducciones completas y un 99,5% de utilizables en una evaluación interna de 200 frases; por otro, documenta explícitamente las limitaciones del base (inversiones posesivas en inglés, cambios de registro en vietnamita) que no se corrigen escalando datos. Es un componente de producción, no un sistema de traducción automática de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, α=32) sobre transformer decoder-only Gemma 4 E2B |
| Parametros totales | 24,16 M entrenables en el adaptador (base: 2B, no confirmado explicitamente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base en w4a16 (QAT, CompressedTensors); adaptador en safetensors bf16 |
| Idiomas soportados | ja, en, ru, ko, vi (entrenados); zh-Hans, my, bm, th (zero-shot documentado) |
| Licencia | BSL 1.1 (adaptador y codigo); base Apache 2.0 |
| Formato de pesos | safetensors (PEFT), base en formato comprimido CompressedTensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre 205 módulos de la pila de texto del modelo base Gemma 4 E2B instruct, que a su vez está cuantizado con QAT en w4a16. El entrenamiento es QAT-nativo: el base se carga dequantizado a bf16 mediante `CompressedTensorsConfig` y el LoRA entrena directamente sobre los valores de peso cuantizados, lo que según el autor resulta 2,4 veces más rápido que bitsandbytes-NF4 con calidad equivalente.

Los datos de entrenamiento son 600.000 pares JA→X (150.000 por cada uno de los cuatro locales: en, ru, ko, vi) extraídos del corpus de contenido limpiado de Origa. El corpus es interno y no se ha publicado. Se realizó una sola época con 18.750 pasos, alcanzando val_loss de 0,6720 (en el subconjunto de 40k era 0,9505, sin plateau). El entrenamiento se ejecutó en una Intel Arc B390 (XPU) durante 21,2 horas, con checkpoint cada 50k pasos y auto-resume, sin caídas. No se menciona RLHF ni DPO; el ajuste es SFT supervisado.

## Capacidades

- Traducción de japonés a inglés, ruso, coreano y vietnamita con instrucciones en inglés o en japonés.
- Enrutamiento de idioma fiable: 200/200 aciertos en el primer intento en la evaluación interna.
- Traducción zero-shot a locales no entrenados (birmano, malayo, tailandés) con resultados usables pero no auditados; el base sin adaptador daba 0/24 usables.
- Traducción zero-shot a chino simplificado documentada en producción (156.228 frases con 99,98% de calidad tras limpieza).
- Generación de glosas de palabras, ejemplos de uso y descripciones de kanji en el pipeline de contenido.
- Soporte de chat template con `enable_thinking=False`; no se documenta modo thinking.
- No se documenta tool calling, function calling ni capacidades de agente.
- No se documenta visión ni audio (el adaptador solo toca la pila de texto).

## Casos de uso

- Traducción de contenido educativo JA→EN/RU/KO/VI: el adaptador se integra en el pipeline de Origa para traducir frases de lecciones manteniendo el registro y la naturalidad, con un 99,5% de salidas utilizables según la evaluación interna.
- Glosado de vocabulario japonés: genera definiciones breves de palabras (97.452 glosas en chino con 95,6% de cobertura) que alimentan fichas de vocabulario y diccionarios internos.
- Generación de ejemplos de uso: produce frases de ejemplo contextualizadas (22.413 en chino con 99,63% de calidad) para ilustrar palabras y estructuras gramaticales.
- Descripción de kanji: genera descripciones de caracteres kanji (2.135 con 100% de calidad reportada) para fichas de aprendizaje.
- Traducción JA→ZH en producción: el modelo cubre chino simplificado de forma zero-shot sin entrenamiento adicional, útil para ampliar locales sin reentrenar.
- Servicio de traducción por API: desplegado con vLLM y el endpoint compatible con OpenAI, permite atender peticiones de traducción con batching seguro y latencia baja gracias al base de 2B cuantizado.
- Ranking de candidatos de traducción: el adaptador forma parte de un stack con un juez de recuperación que clasifica candidatos, útil para seleccionar la mejor salida entre varias generaciones.

## Benchmarks y rendimiento

Evaluación interna del autor, revisión manual de 200 frases (50 por locale). No es un benchmark independiente.

| Metrica | Valor |
|---|---|
| Traducciones completas | 83% (166/200) |
| Traducciones utilizables (completas + parciales) | 99,5% |
| Enrutamiento de idioma (acierto al primer intento) | 200/200 |
| Locales zero-shot (my, bm, th), 24 frases | 24/24 usables (base sin adaptador: 0/24) |

El autor reporta un único fallo de 200 casos: una inversión posesiva en inglés presente desde el checkpoint de 40k, atribuida a un límite de capacidad del base de 2B. No se publican resultados de MMLU, HumanEval ni GSM8K, que no aplican a este adaptador. El informe A/B con comparación chrF frente a 6 modelos base candidatos está enlazado en la model card.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 0,1 GB; el base de 2B en w4a16 requiere aproximadamente 1,5-2 GB en inferencia, más overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU con soporte bf16; el autor entrenó en Intel Arc B390 (XPU) y documenta CUDA como alternativa.
- Cabe en GPU de consumo: sí, un base de 2B cuantizado en int4 es apto para GPUs consumer con 4-8 GB de VRAM.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 16`; transformers + peft; se documenta instalación de torch desde el índice XPU para Intel.
- Latencia y throughput: no disponibles cifras concretas; se recomienda generación greedy (`do_sample=False`) con `max_new_tokens=96`. En XPU, la generación con batch>1 y left-padding distorsiona la salida; vLLM sí soporta batching de forma segura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Origa Translator ep1 | 24,16 M adaptador sobre base 2B | no disponible | LoRA JA→4 locales, QAT | BSL 1.1 | Hugging Face |
| Modelo base Gemma 4 E2B it QAT | 2B | no disponible | Instruct generalista cuantizado | Apache 2.0 | Hugging Face |
| Alternativas MT dedicadas (NLLB, M2M-100) | 600M-54B | 512-1024 tokens tipico | MT supervisada multilingue | CC-BY-NC / MIT segun variante | Hugging Face |

No se dispone de datos de benchmarks comparativos independientes entre este adaptador y sistemas de traducción dedicados; la única comparación publicada es el informe A/B interno frente a 6 modelos base candidatos, no incluido en la información disponible.

## Limitaciones y advertencias

- Casos residuales de traducción parcial en vietnamita por cambios de registro y cortesía entre los pronombres thân/mình/bạn, y raras inversiones posesivas en inglés; el autor los atribuye a un límite de capacidad del base de 2B que no se corrige con más datos.
- Los locales zero-shot (birmano, malayo, tailandés, chino) producen salidas usables pero no auditadas; no deben usarse en producción sin revisión.
- El adaptador es un componente de pipeline de contenido, no un sistema de traducción automática de propósito general; no se recomienda para dominios ajenos al corpus de Origa.
- El corpus de entrenamiento es interno y no se ha publicado, lo que impide reproducir el entrenamiento o auditar la composición de los datos.
- Licencia BSL 1.1 para adaptador y código, con restricciones que deben revisarse antes de uso comercial; el base es Apache 2.0 pero el adaptador añade condiciones propias.
- Riesgo de alucinación y de deriva de registro en frases largas o con estructuras gramaticales poco frecuentes; no se documenta evaluación en dominios técnicos o legales.
- La carga del base requiere flags específicos (`low_cpu_mem_usage=False` y `CompressedTensorsConfig(run_compressed=False)`); sin ellos, las capas int4 se cargan como esqueletos y PEFT falla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yurvon-screamo/origa-translator-ep1
- Repositorio del proyecto Origa: https://github.com/yurvon-screamo/origa
- Licencia BSL 1.1: https://github.com/yurvon-screamo/origa/blob/master/LICENSE
- Informe A/B frente a 6 modelos: https://github.com/yurvon-screamo/origa/blob/master/translator/docs/REPORT_AB_6MODELS.md
- Script de evaluación: https://github.com/yurvon-screamo/origa/blob/master/translator/scripts/eval_wrapper.py
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-w4a16-ct
