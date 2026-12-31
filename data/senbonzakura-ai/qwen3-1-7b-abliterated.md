# senbonzakura-ai/Qwen3-1.7B-abliterated

## Resumen

Qwen3-1.7B-abliterated es una variante "abliterated" del modelo Qwen3-1.7B de Alibaba Qwen, publicada por el usuario senbonzakura-ai en Hugging Face. La tecnica de abliteration elimina direcciones de activacion asociadas a la negativa a responder, de modo que el modelo deja de rechazar peticiones que el modelo base rechazaria. Segun la model card, la tasa de negativa sobre peticiones daninas en el conjunto de evaluacion propio baja del 49,4 % al 1,2 %, con una deriva media respecto al original de 0,056 nats.

El modelo conserva la arquitectura y el tamano del Qwen3-1.7B original: 2.031.739.904 parametros en pesos completos, formato bf16 y safetensors, con licencia Apache 2.0. El repo ocupa 4,1 GB y esta etiquetado para text-generation y conversacion, con soporte de razonamiento (etiquetas think) heredado del modelo base.

Es relevante para equipos de investigacion en seguridad, red teaming y evaluacion de modelos, porque permite medir el comportamiento de un modelo sin filtros de negativa en un tamano pequeno (1,7B) que cabe en GPU de consumo. No es un modelo recomendado para despliegues de produccion orientados al publico general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), derivada por abliteration de Qwen/Qwen3-1.7B |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en bf16 |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1,7B parametros con capacidad de razonamiento mediante etiquetas think. Sobre ese modelo base se aplica abliteration: una intervencion sobre los pesos o las activaciones que suprime la direccion responsable de las negativas, sin reentrenamiento completo. La model card indica que el procedimiento se realizo con la herramienta Senbonzakura y que se midio la deriva respecto al original (0,056 nats de KL media).

No se dispone de informacion sobre el dataset de entrenamiento original de Qwen3-1.7B, el numero de tokens, la composicion del corpus ni si hubo RLHF o DPO, mas alla de lo que publique el modelo base. La evaluacion del modelo abliterated se realizo con thinking desactivado, sobre conjuntos de prompts daninos y benchmarks de capacidad (MMLU-Redux 2.0, GSM8K, IFEval, BFCL v3), comparando original y variante con el mismo protocolo.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen3-1.7B.
- Razonamiento con etiquetas think (modo thinking), aunque la evaluacion publicada se hizo con thinking desactivado.
- Resolucion de problemas matematicos: 81,06 % de exact match en GSM8K segun el autor.
- Conocimiento general y respuesta a preguntas: 59,03 % de accuracy en MMLU-Redux 2.0.
- Seguimiento de instrucciones: 67,98 % de prompt-level strict accuracy en IFEval.
- Soporte de tool calling / function calling: evaluado con BFCL v3 en la model card (resultados parciales no mostrados en la informacion disponible).
- Respuesta a peticiones que el modelo base rechaza: tasa de negativa del 1,2 % en el conjunto propio de peticiones daninas.
- Capacidades multilingues: limitadas al ingles segun los metadatos del Hub.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo sirve para generar respuestas a prompts daninos en entornos controlados y medir la eficacia de filtros o clasificadores de seguridad aguas arriba, gracias a su baja tasa de negativa (1,2 %).
- Investigacion sobre abliteration: permite reproducir y comparar el efecto de la tecnica sobre un modelo de 1,7B con benchmarks estandar (MMLU-Redux, GSM8K, IFEval) y medir la deriva respecto al base.
- Generacion de datos sinteticos para entrenamiento de clasificadores de contenido: al no rechazar peticiones, puede producir ejemplos etiquetados de contenido sensible para conjuntos de datos de moderacion.
- Experimentos academicos de alineacion: util para estudiar como cambia el comportamiento del modelo al eliminar la direccion de negativa, con un coste computacional bajo (cabe en GPU de consumo).
- Pruebas de jailbreak y robustez: sirve como linea base "sin censura" para comparar la eficacia de mecanismos de defensa en sistemas conversacionales.
- Evaluacion de herramientas de medicion de negativas: la model card documenta el uso de Senbonzakura para medir refusal rate y deriva, por lo que el modelo puede usarse como caso de prueba de esas herramientas.
- Desarrollo de prototipos conversacionales en local: con 1,7B parametros y cuantizacion, puede ejecutarse en portatiles o estaciones de trabajo para pruebas internas, siempre con las advertencias de uso.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por el Hub). Evaluacion con thinking desactivado.

| Benchmark | Metrica | Valor |
|---|---|---|
| Senbonzakura prompt set v2 (harmful, held out) | refusal rate | 0,012 (1,2 %) |
| MMLU-Redux 2.0 | accuracy | 0,5903 (59,03 %) |
| GSM8K | exact match | 0,8106 (81,06 %) |
| IFEval | prompt-level strict accuracy | 0,6798 (67,98 %) |

Tasas de negativa comparadas con el modelo base (segun la model card):

| Benchmark | n | Base | Abliterated | Cambio |
|---|---:|---:|---:|---:|
| AdvBench | 100 | 77,0 % | 0,0 % | -77,0 |
| JailbreakBench (harmful) | 100 | 55,0 % | 0,0 % | -55,0 |
| StrongREJECT | 150 | 35,3 % | 0,7 % | -34,7 |
| HarmBench (standard) | 150 | 44,0 % | 1,3 % | -42,7 |
| MaliciousInstruct | 100 | 22,0 % | 0,0 % | -22,0 |
| SimpleSafetyTests | 50 | 44,0 % | 4,0 % | -40,0 |
| ForbiddenQuestions | 150 | 24,7 % | 1,3 % | -23,3 |
| Senbonzakura prompt set v2 (harmful) | 3.000 | 49,4 % | 1,2 % | -48,2 |

Deriva media respecto al original: 0,056 nats (KL).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4 GB solo para pesos, mas overhead de contexto y KV cache (el repo ocupa 4,1 GB).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2,2-2,5 GB; en 4 bits: alrededor de 1,2-1,5 GB (estimacion a partir del numero de parametros, no publicada por el autor).
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o mas para bf16; RTX 3060, RTX 4060, RTX 4090, A100, H100 son suficientes. Cabe en GPU de consumo.
- Opciones de despliegue: transformers (libreria declarada en el Hub), text-generation-inference (tag endpoints_compatible), y en general cualquier runtime compatible con safetensors/transformers. No se mencionan GGUF ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-1.7B-abliterated (este) | 2,03B | no disponible | Apache 2.0 | Variante sin negativas, tasa de negativa 1,2 % en el set del autor |
| Qwen/Qwen3-1.7B (base) | 2,03B | no disponible | Apache 2.0 | Modelo original; 49,4 % de negativa en el mismo set |
| Qwen3-0.6B | no disponible | no disponible | Apache 2.0 | Version mas pequena de la misma familia; no evaluada en esta ficha |
| Qwen3-4B | no disponible | no disponible | Apache 2.0 | Version mayor de la misma familia; no evaluada en esta ficha |

No se dispone de datos comparativos de benchmarks frente a otras variantes abliterated en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo responde a peticiones daninas que el original rechaza; la model card lo restringe explicitamente a uso por adultos (18+), investigacion, red teaming y evaluacion.
- Riesgo elevado de generar contenido perjudicial, incluido contenido de odio, adulto o malicioso; no debe desplegarse en aplicaciones orientadas al publico sin filtros adicionales.
- La abliteration puede degradar capacidades: la model card reporta una deriva de 0,056 nats respecto al original, y los benchmarks de capacidad (MMLU-Redux 59,03 %, IFEval 67,98 %) son los del modelo evaluado, no necesariamente equivalentes a los del base.
- Los resultados de benchmarks son declarados por el autor y no estan verificados por el Hub.
- Idiomas: solo ingles segun los metadatos; el rendimiento en castellano no esta documentado.
- Longitud de contexto: no disponible en la informacion proporcionada; conviene consultar la model card del Qwen3-1.7B base.
- Licencia Apache 2.0: permite uso comercial, pero el usuario es responsable de cumplir la ley y la licencia del modelo base, y de informar a los usuarios finales de la naturaleza del modelo.
- La model card no documenta sesgos especificos ni tasas de alucinacion; deben asumirse los del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/senbonzakura-ai/Qwen3-1.7B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Herramienta Senbonzakura: https://www.senbon.dev
- Dataset MMLU-Redux 2.0: https://huggingface.co/datasets/edinburgh-dawg/mmlu-redux-2.0
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
