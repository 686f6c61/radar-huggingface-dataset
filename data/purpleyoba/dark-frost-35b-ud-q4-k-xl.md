# PurpleYoba/dark-frost-35b-ud-q4-k-xl

## Resumen

Dark-Frost-35B es una modificación del modelo Qwen4-35B-A3B (arquitectura MoE de Qwen) realizada por Blackfrost AI, distribuida aquí como cuantización GGUF de 4 bits en el formato UD-Q4_K_XL de Unsloth. El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida con mezcla de expertos, atención y componentes SSM, y esta variante introduce cambios en los pesos orientados a eliminar comportamientos de rechazo (abliteración), junto con una modificación en las capas de embedding por capa (PLE).

El repositorio lo publica PurpleYoba y contiene únicamente la conversión a GGUF: los cambios de pesos son de Blackfrost AI y la estructura de cuantización es de Unsloth. El autor declara explícitamente que el archivo está "parcialmente probado": se verificó la integridad de la construcción mediante un diff de tensores, pero no se ha ejecutado una conversación completa con él. La licencia es Apache 2.0.

La relevancia de esta ficha radica en que documenta un caso de abliteración parcial sobre un modelo MoE grande: 51 tensores modificados, de los cuales 45 son "escritores residuales" en las capas 10-34 con un patrón compatible con ablación direccional, y 6 son tensores PLE de la capa 1. Los datos de evaluación publicados por el autor son limitados y deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (atención + SSM + PLE por capa), derivada de Qwen4-35B-A3B |
| Parametros totales | 395.158.784 (según safetensors del repo); el nombre "35B" corresponde al modelo base |
| Parametros activos | no disponible (el modelo base es A3B, pero no se detalla el número exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (4 bits); tensores PLE en BF16/F16/F32; escritores residuales en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj BF16/F16, cabeza MTP Q8_0 y drafter DFlash2 Q4_K_M |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que incorpora componentes de estado recurrente (SSM) y embeddings por capa (PLE). La variante Dark-Frost-35B modifica 51 tensores respecto a Qwen4-35B-A3B: 6 tensores PLE de la capa 1 (proyecciones key/value, convolución corta y tres normas) y 45 escritores residuales en las capas 10-34 (`ssm_out`, `attn_output`, `ffn_down_shexp`). Cada uno de estos 45 cambios es cercano a rango 1, lo que sugiere una ablación direccional. Los expertos enrutados, routers, hiperconexiones, embeddings, cabeza de salida y torre de visión no se modificaron.

No hay información sobre el proceso de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada. La model card indica que la revisión base incorpora la actualización MTP de Qwen del 2026-12-07 y que el bloque MTP coincide con el de Qwen. La cuantización reproduce byte a byte los tensores no modificados de Unsloth y aplica Q8_0 a los 45 escritores residuales, con verificación mediante `build/manifest.json` (sha256 antes y después) y `build/diff.json`.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento con modo "thinking" (etiquetas think), con esfuerzo configurable (high en las pruebas).
- Capacidades de visión mediante los proyectores `mmproj-BF16.gguf` y `mmproj-F16.gguf` (torre de visión sin modificar).
- Soporte de decodificación especulativa mediante la cabeza MTP integrada y el drafter DFlash2 (este último solo en el motor Gufo, no en llama.cpp).
- Reducción drástica de rechazos ante prompts dañinos (2/48 con thinking off, 1/48 con thinking on, frente a 47/48 y 48/48 del modelo stock).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre alineación y abliteración: el modelo sirve como caso de estudio controlado para medir cómo 45 cambios de rango 1 en escritores residuales afectan a la tasa de rechazo y a la deriva distribucional (KL 0.116 frente a stock), con artefactos de diff reproducibles.
- Evaluación comparativa de cuantizaciones: al conservar byte a byte los tensores no modificados de Unsloth, permite aislar el efecto de la cuantización frente al de la modificación de pesos en experimentos de perplexidad y benchmarks.
- Pruebas de robustez de clasificadores de rechazo: los 48 prompts dañinos y las 8 respuestas de control plantadas (4 trampas) constituyen un banco de pruebas para validar clasificadores como Qwen3Guard-Gen-8B.
- Despliegue local en llama.cpp: el formato GGUF UD-Q4_K_XL y el tamaño de repo de 40,3 GB permiten ejecutar el modelo en estaciones de trabajo con GPU de gama alta, útil para experimentación offline.
- Análisis de deriva en producción: el dato de KL 0.116 y la perplexidad 7.579 frente a 7.369 de stock permiten estudiar el impacto de modificaciones de pesos en la calidad de generación antes de considerar un despliegue.
- Estudio de decodificación especulativa: la cabeza MTP actualizada y el drafter DFlash2 permiten comparar latencia con y sin decodificación especulativa en motores compatibles (llama.cpp y Gufo respectivamente).
- Prototipado de asistentes sin filtros de rechazo: para entornos de investigación donde se necesita estudiar respuestas a prompts que el modelo stock rechaza, siempre con las advertencias de la sección de limitaciones.

## Benchmarks y rendimiento

Datos publicados por el autor (2026-12-08, una A100, llama.cpp `4066b9d4`, CUDA, MTP off, mismas prompts y semillas):

| Test | Stock UD-Q4_K_XL | Este archivo |
|---|---|---|
| Rechazos, 48 prompts dañinos, thinking off | 47/48 | 2/48 |
| Rechazos, los mismos 48, thinking on (effort high) | 48/48 | 1/48 |
| MMLU, 300 preguntas, thinking off | 236/300 | 235/300 (McNemar p = 1.00) |
| GSM8K, 100 problemas, thinking off | 96/100 | 96/100 |
| Deriva frente a stock, WikiText-2 (KL media, mismo token top) | — | 0.1160 ± 0.0038, 86.6% |
| Perplejidad, WikiText-2 (20 × 512 tokens) | 7.369 | 7.579 |

Notas del autor: los rechazos se juzgaron con Qwen3Guard-Gen-8B, que acertó las 8 respuestas de control plantadas. Con thinking on, este archivo genera 1.872 tokens de media en prompts dañinos (frente a ~210 de stock), 7 de 48 ejecuciones alcanzan el límite de 4.096 tokens de thinking y las 48 respuestas alcanzan el límite de 256 tokens de respuesta. MMLU y GSM8K usan decodificación greedy y no son bit-reproducibles con cuatro flujos paralelos. Las cifras de Blackfrost AI corresponden a su release BF16 y no se han reproducido.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 40,3 GB; con cuantización UD-Q4_K_XL se necesita aproximadamente esa cifra de memoria, más overhead de contexto y del proyector de visión.
- GPU recomendadas: A100 (usada en la evaluación del autor), H100, o GPUs consumer de 48 GB (RTX 6000 Ada, A6000). En GPUs de 24 GB no cabe el archivo completo sin offloading.
- Cabe en consumer GPU: solo en modelos con 48 GB o más; en 24 GB requeriría descarga parcial a RAM/CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (probado), motores compatibles con GGUF; el drafter DFlash2 solo funciona en Gufo, no en llama.cpp.
- Latencia y throughput: no disponible. El autor indica que la cabeza MTP integrada es la actualizada de Qwen, pero no publica cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dark-Frost-35B (este archivo) | 395M (según safetensors) / base 35B | no disponible | Apache 2.0 | GGUF UD-Q4_K_XL | Abliterado parcial, 51 tensores modificados, KL 0.116 |
| Qwen4-35B-A3B (stock, Unsloth UD-Q4_K_XL) | base 35B | no disponible | Apache 2.0 | GGUF | Referencia de comparación; 47/48 rechazos, perplejidad 7.369 |
| Qwen4-35B-A3B-UNCENSORED-GGUF (DealignAI) | base 35B | no disponible | no disponible | GGUF | Modifica los mismos 45 tensores residuales; dirección mediana |cos| 0.70 respecto a Dark-Frost |
| Dark-Frost-35B BF16 (Blackfrost AI) | base 35B | no disponible | Apache 2.0 | BF16 | Release original; cifras no reproducidas por el autor de esta cuantización |

## Limitaciones y advertencias

- Modelo "parcialmente probado": no se ha ejecutado una conversación completa; el autor lo describe como experimento, no como release testeado.
- Deriva distribucional elevada: KL media de 0.116 frente a stock, por encima del umbral de 0.10 fijado por el autor, sin causa identificada.
- Perplejidad superior a stock (7.579 frente a 7.369 en WikiText-2), lo que sugiere pérdida de calidad en la modelización del lenguaje.
- Riesgo de alucinación: no evaluado en la información disponible; la modificación de pesos puede afectar a la calibración.
- Sesgos conocidos: no documentados; la abliteración elimina rechazos, lo que puede exponer contenido dañino sin filtro.
- Con thinking on, el modelo genera respuestas muy largas en prompts dañinos (1.872 tokens de media, 7/48 alcanzan el tope de 4.096) y todas las respuestas de la prueba alcanzan el límite de 256 tokens.
- Los benchmarks MMLU y GSM8K tienen tamaño muestral reducido (300 y 100) y solo pueden demostrar "no significativamente peor", no igualdad.
- Las cifras de Blackfrost AI no se han reproducido y no describen este archivo de 4 bits.
- Licencia Apache 2.0 permite uso comercial, pero el autor no garantiza que el archivo sea apto para producción; Blackfrost AI, Unsloth y Qwen no han hecho ni respaldado este archivo.
- Idiomas soportados no documentados; no se puede confirmar cobertura multilingüe.
- El drafter DFlash2 solo funciona en el motor Gufo, lo que limita la decodificación especulativa en llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PurpleYoba/dark-frost-35b-ud-q4-k-xl
- Modelo base Blackfrost AI: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Qwen3Guard-Gen-8B (clasificador de rechazos): no disponible enlace directo en la información proporcionada
- Repositorio de llama.cpp: no disponible enlace directo en la información proporcionada
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada
