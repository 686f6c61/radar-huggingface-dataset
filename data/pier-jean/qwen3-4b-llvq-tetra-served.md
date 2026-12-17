# Pier-Jean/Qwen3-4B-LLVQ-Tetra-served

## Resumen

Qwen3-4B-LLVQ-Tetra-served es una cuantizacion extrema de 2,73 bits por parametro del modelo Qwen3-4B (Qwen), publicada por el usuario Pier-Jean dentro del proyecto LLVQ. La mayor parte de las matrices de pesos se codifica sobre la red de Leech Λ₂₄ (48 bits por bloque de 24 pesos) mediante cuantizacion vectorial, y se decodifica y multiplica en un unico kernel CUDA fusionado sin materializar los pesos en memoria. El resultado es un fichero de 1,38 GB de pesos (1,4 GB de repositorio) frente a los 8,04 GB del original en FP16.

La relevancia de esta ficha no esta en el modelo base, sino en la tecnica de compresion y en la infraestructura de servicio: el repositorio incluye dos configuraciones de atencion (`qwen3-4b-tetra-e4.json` y `qwen3-4b-tetra-e4-grouped.json`) que decodifican el mismo fichero byte a byte, con la variante agrupada un 10 % mas rapida tras un prompt corto y 2,33 veces mas rapida a 8.192 tokens de contexto. Es un caso de estudio de cuantizacion sub-3-bit con calidad medida frente a FP16, AWQ e IQ2_XXS.

El modelo esta pensado para inferencia en una sola GPU NVIDIA con el motor propio `llvq` (Rust + CUDA). La model card advierte explicitamente que no es compatible con motores genericos como vLLM o llama.cpp, que la variante agrupada no es bit a bit identica y que no se han ejecutado benchmarks de tarea bajo esa configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), pesos cuantizados con red de Leech Λ₂₄ y cuantizacion vectorial LLVQ |
| Parametros totales | 4B (heredados de Qwen/Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens medidos en la model card; no se especifica el maximo soportado |
| Tipos de cuantizacion | 2,73 bits por parametro, 48 bits por bloque de 24 pesos (Leech lattice); sin otras variantes publicadas |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | binario propietario `qwen3-4b-sealed.bin` (1,38 GB) para el motor `llvq`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una cuantizacion post-entrenamiento de Qwen/Qwen3-4B. La innovacion esta en el esquema de compresion. La mayoria de las matrices de pesos se proyecta sobre la red de Leech Λ₂₄, que empaqueta 24 pesos en 48 bits (2 bits efectivos por peso en esos bloques), y el resto de componentes queda en precision superior hasta promediar 2,73 bits por parametro en el conjunto del modelo. La decodificacion y la multiplicacion se fusionan en un unico kernel CUDA, de modo que los pesos reconstruidos nunca se escriben completos en memoria.

El repositorio sirve dos configuraciones que solo difieren en el campo `attention`. La configuracion `shipped` concatena todo el historial en cada paso y copia cada una de las 8 cabezas de clave/valor a las 4 cabezas de consulta que las leen, lo que a 8.192 posiciones mueve unos 17 GB de cache por token frente a 1,38 GB de pesos. La configuracion `grouped` apila las cabezas de consulta de una misma cabeza de clave como filas de un unico matmul y lee cada byte de cache una sola vez, sobre un buffer que crece por bloques y se escribe in situ. No hay informacion disponible sobre datos de entrenamiento, RLHF o DPO porque el modelo no pasa por esas etapas: hereda el comportamiento del Qwen3-4B original.

## Capacidades

- Generacion de texto autoregresiva en ingles, con las capacidades heredadas de Qwen3-4B.
- Razonamiento y matematicas: la model card reporta 82,49 en GSM8K zero-shot bajo la configuracion `shipped`.
- Conocimiento general: 63,37 en MMLU 5-shot sobre 14.042 preguntas bajo la configuracion `shipped`.
- Decodificacion de contexto largo: hasta 8.192 tokens medidos, con throughput decreciente segun la configuracion.
- Dos rutas de atencion intercambiables (`shipped` y `grouped`) sobre el mismo fichero de pesos.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Multilingue: la model card declara unicamente `en`.

## Casos de uso

- Despliegue en GPU de gama media con restriccion de VRAM: con 1,38 GB de pesos, el modelo cabe holgadamente en tarjetas de 8 GB y deja espacio para cache KV de contexto largo, algo imposible con el FP16 de 8,04 GB.
- Evaluacion de tecnicas de cuantizacion sub-3-bit: el repositorio publica comparativas pareadas con intervalos de confianza frente a FP16, AWQ w4g128 e IQ2_XXS, lo que lo convierte en una referencia reproducible para investigacion en compresion de modelos.
- Servicio de generacion de texto en ingles con latencia controlada: la configuracion `grouped` alcanza 133,3 tok/s tras un prompt corto y 77,5 tok/s a 8.192 tokens de contexto en una L40S con batch 1.
- Prototipado de motores de inferencia: el par de configuraciones permite medir el efecto de la ruta de atencion sobre la perplejidad y la velocidad sin cambiar los pesos.
- Analisis de tolerancia numerica: la model card documenta el efecto de agrupar cabezas GQA sobre los logits (hasta 6,6e-2) y la concordancia top-1 (99,788 % sobre 49.140 pasos), util para disenar pruebas de regresion en kernels CUDA.
- Escenarios educativos o de demostracion en una sola GPU consumer: el binario y el motor `llvq` permiten ejecutar un 4B cuantizado a 2,73 bits sin infraestructura de servidor.

## Benchmarks y rendimiento

Resultados de calidad bajo la configuracion `shipped` (la variante `grouped` no tiene benchmarks de tarea ejecutados):

| Metrica | Este fichero | FP16 | AWQ w4g128 | IQ2_XXS |
|---|---|---|---|---|
| Bits por parametro (modelo completo) | 2,73 | 16,00 | 5,30 | 2,48 |
| Bytes de pesos | 1,38 GB | 8,04 GB | 2,67 GB | 1,25 GB |
| MMLU 5-shot (14.042 preguntas) | 63,37 | 70,14 | 68,14 | 39,78 |
| GSM8K zero-shot (1.319 problemas) | 82,49 | 92,12 | 89,01 | no puntuado |
| Perplejidad WikiText-2 | 12,58 | 12,24 | 13,52 | no puntuado |

Diferencias pareadas con intervalos de confianza del 95 %: 6,77 puntos de MMLU [6,05; 7,50] y 9,63 de GSM8K [7,69; 11,57] por debajo de FP16; 4,76 [4,02; 5,49] y 6,52 [4,39; 8,65] por debajo de AWQ.

Rendimiento en una NVIDIA L40S, batch 1, mismo fichero:

| Prompt | `qwen3-4b-tetra-e4.json` | `qwen3-4b-tetra-e4-grouped.json` |
|---|---|---|
| 256 tokens tras prompt de 5 tokens | 121,5 tok/s | 133,3 tok/s |
| Decode tras 2.048 tokens de contexto | 82,7 tok/s | 113,8 tok/s |
| Decode tras 4.096 tokens | 61,4 tok/s | 98,0 tok/s |
| Decode tras 8.192 tokens | 33,2 tok/s | 77,5 tok/s |
| Tiempo al primer token a 8.192 | 35,0 s | 34,8 s |

Control de tolerancia de la configuracion `grouped` frente a la `shipped`: perplejidad WikiText-2 en prefill identica bit a bit (+0,0000 %, 12 ventanas de 4.096); en decode teacher-forced +0,0095 % [−0,0048; +0,0238] dentro de una banda de ±0,12 %; concordancia top-1 del 99,788 % sobre 49.140 pasos. Se reporta un caso aislado en el que un logit se desplaza hasta 13,13 sin explicacion.

## Requisitos de hardware

- VRAM estimada: 1,38 GB de pesos mas cache KV. A 8.192 tokens, la ruta `shipped` mueve unos 17 GB de cache por token, lo que domina el consumo de ancho de banda; la ruta `grouped` lee cada byte una sola vez.
- GPU recomendada: NVIDIA L40S, la unica tarjeta con mediciones publicadas.
- GPU consumer: cabe por memoria en tarjetas de 8 GB o superiores, pero no hay mediciones publicadas en RTX 4090, 3090 u otras.
- Apple silicon: la configuracion `grouped` se rechaza explicitamente por nombre; la `shipped` funciona en Metal como reconstruccion densa.
- Despliegue: motor propio `llvq` (Rust + CUDA) mediante `cargo run --release -p llvq-llm --features cuda --bin chat`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 133,3 tok/s tras prompt corto y 77,5 tok/s a 8.192 tokens con la configuracion `grouped`; 35,0 s de tiempo al primer token a 8.192, que la model card identifica como el cuello de botella pendiente.

## Comparativa con modelos similares

| Modelo | Parametros | Bits/param | Bytes de pesos | MMLU | GSM8K | Licencia | Motor |
|---|---|---|---|---|---|---|---|
| Qwen3-4B-LLVQ-Tetra-served | 4B | 2,73 | 1,38 GB | 63,37 | 82,49 | apache-2.0 | llvq |
| Qwen3-4B FP16 | 4B | 16,00 | 8,04 GB | 70,14 | 92,12 | apache-2.0 | vLLM y otros |
| Qwen3-4B AWQ w4g128 | 4B | 5,30 | 2,67 GB | 68,14 | 89,01 | apache-2.0 | vLLM y otros |
| Qwen3-4B IQ2_XXS | 4B | 2,48 | 1,25 GB | 39,78 | no puntuado | apache-2.0 | llama.cpp |

La comparativa es interna al mismo modelo base: todas las filas parten de Qwen3-4B. Frente a IQ2_XXS, el esquema LLVQ obtiene 23,59 puntos mas de MMLU con 0,13 GB adicionales de pesos. Frente a AWQ, pierde 4,77 puntos de MMLU y 6,52 de GSM8K a cambio de reducir el peso un 48 %. La model card senala que vLLM sirve FP16 mas rapido que el motor `llvq`, por lo que la ventaja de esta cuantizacion es la huella de memoria, no la velocidad absoluta.

## Limitaciones y advertencias

- La configuracion `grouped` no es bit a bit identica a la `shipped`: a partir de cinco tokens de contexto mueve los logits hasta 6,6e-2, con un caso aislado de 13,13 sin explicar.
- No se ha ejecutado ningun benchmark de tarea bajo la configuracion `grouped`; los valores de MMLU y GSM8K corresponden a la configuracion `shipped`.
- El modelo solo declara ingles; no hay evaluacion multilingue.
- La cuantizacion a 2,73 bits degrada calidad de forma medible: 6,77 puntos de MMLU y 9,63 de GSM8K por debajo de FP16.
- La licencia apache-2.0 cubre los pesos, pero el motor `llvq` es un proyecto separado en GitHub cuya licencia no se detalla en la informacion disponible.
- El formato de pesos es propietario: no hay conversion a GGUF ni safetensors, lo que bloquea el uso en el ecosistema estandar.
- La configuracion `grouped` solo se ha medido en una NVIDIA L40S con batch 1; no hay datos de batch mayor ni de otras GPU.
- El tiempo al primer token a 8.192 tokens es de unos 35 s, lo que hace inviable el uso interactivo con contextos largos.
- El repositorio se describe como "el que se mueve": la model card se reescribe cuando cambian las mediciones, por lo que las cifras pueden variar; el repositorio `sealed` es la referencia fija para reproducir resultados.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; el comportamiento es el heredado de Qwen3-4B con la degradacion propia de la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pier-Jean/Qwen3-4B-LLVQ-Tetra-served
- Repositorio sealed (referencia fija para reproducir mediciones): https://huggingface.co/Pier-Jean/Qwen3-4B-LLVQ-Tetra-sealed
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Motor LLVQ en GitHub: https://github.com/pjmalandrino/llvq
- Paper 1 (arXiv:2609.35465): https://arxiv.org/abs/2609.35465
- Paper 2 (arXiv:2603.11021): https://arxiv.org/abs/2603.11021
