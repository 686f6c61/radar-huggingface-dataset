# SimeronAI/Marlin-4B

## Resumen

Marlin-4B es un modelo de lenguaje de 4.205.751.296 parámetros desarrollado por SimeronAI (Konstantinos Sarantinos y Gregory Sarantinos, Simeron Technologies) mediante ajuste fino de Qwen/Qwen3.5-4B. Su propuesta principal es el "silent reasoning": el modelo razona dentro de un presupuesto interno acotado de hasta 512 slots y devuelve respuestas visibles muy cortas, sin añadir parámetros extra respecto al modelo base. Se distribuye bajo licencia Apache-2.0, en inglés, con pesos en safetensors y GGUF.

El interés actual del modelo radica en su relación entre precisión y coste de decodificación. Según la model card, obtiene un 66,0 % de media en una batería de seis exámenes con un GGUF de 2,6 GB (Q4_K_M), por delante de modelos de 8B a 24B como Mistral Small 3.2 24B, Phi-4 14B, Gemma 3 12B, Qwen3-8B y Llama 3.1 8B, y con una latencia estimada de 11,2 s frente a 40,8 s de Qwen3.5-9B a 100 GB/s. La reducción en tokens visibles es notable: 5,0 tokens en GPQA Diamond y 8,4 en MATH-500, frente a 1.656,5 y 979,9 del Qwen3.5-9B de serie.

La ficha se basa en la información publicada en el Hub y en la model card; el modelo figura con 0 descargas y 0 likes en el momento de la consulta, y no se dispone de documentación adicional sobre datos de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (etiqueta `qwen3_5_text`), con "silent reasoning" en presupuesto interno acotado (≤ 512 slots) |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (Q4_K_M, IQ3_M); pesos completos en safetensors |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

Otros datos del Hub: tamaño del repositorio de 13,4 GB, pipeline `text-generation`, librería `transformers`, base `Qwen/Qwen3.5-4B` con relación `finetune`, y compatibilidad con endpoints.

## Arquitectura y entrenamiento

Marlin-4B parte de Qwen/Qwen3.5-4B y mantiene su arquitectura transformer sin añadir parámetros: el mecanismo de "silent reasoning" opera sobre el propio modelo, con un presupuesto interno acotado de hasta 512 slots, y la salida visible se limita a pocos tokens. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF, DPO u otras técnicas de alineación.

La innovación técnica destacada es la decodificación acotada con presupuesto de razonamiento y la evaluación con `k=1` (drop-in) y `k=8` (early-stop), que reduce de forma sustancial los tokens visibles manteniendo la precisión. La model card incluye un protocolo de evaluación zero-shot con `temperature=0.0`, `max_tokens=2048` para las líneas base y `B=512` para Marlin. No se dispone de más detalle arquitectónico en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento interno acotado ("silent reasoning") con respuestas visibles cortas.
- Razonamiento científico y matemático: GPQA Diamond, MATH-500 y GSM8K.
- Generación de código: HumanEval, MBPP y LiveCodeBench v6.
- Seguimiento de instrucciones: IFEval en modo prompt-strict.
- Razonamiento multi-paso y evaluación con early-stop (`k=8`).
- Capacidades conversacionales (etiqueta `conversational`).
- Solo inglés (`en`).
- No se documenta soporte de tool calling, function calling, visión, audio ni agentes en la información disponible.

## Casos de uso

- Asistente local en portátil con Apple Silicon: con un GGUF Q4_K_M de 2,6 GB y unos 114,9 tok/s en Apple M4 Max, el modelo puede ejecutarse íntegramente en memoria unificada para consultas de código y matemáticas sin depender de la nube.
- Atención al cliente automatizada: sus respuestas visibles cortas (media de 149,5 tokens por pregunta) reducen el coste de salida y la latencia en conversaciones multi-turno; el contexto máximo no está documentado, por lo que habría que validarlo antes de producción.
- Generación de código en pipelines de CI/CD: con 86,6 % en HumanEval y 77,8 % en MBPP, puede emplearse para sugerencias, parches y revisión de código en entornos con presupuesto de memoria reducido.
- Tutoría de matemáticas y ciencias: 71,8 % en MATH-500 y 89,4 % en GSM8K permiten usarlo como asistente de resolución de problemas con explicaciones breves, adecuado para aplicaciones educativas en dispositivos de gama media.
- Procesamiento por lotes en servidores con GPU modesta: el tamaño de 2,6 GB en Q4_K_M permite desplegar varias instancias en una sola GPU consumer o en una H100 con alta concurrencia, reduciendo el coste por consulta frente a modelos de 9B o mayores.
- Evaluación de seguimiento de instrucciones: con 78,4 % en IFEval prompt-strict, sirve para prototipar agentes de formato estructurado y validación de salidas en inglés.
- Razonamiento con latencia estricta: el presupuesto acotado de 512 slots y el early-stop (`k=8`) lo hacen adecuado para aplicaciones interactivas donde el tiempo de respuesta es crítico, como autocompletado o clasificación asistida.

## Benchmarks y rendimiento

Resultados publicados en la model card (protocolo zero-shot greedy, `temperature=0.0`, `max_tokens=2048` en líneas base y `B=512` en Marlin):

| Benchmark | Métrica | Marlin-4B | Qwen3.5-9B (Stock) | Qwen3-8B | Gemma 3 12B | Mistral Small 3.2 24B | Qwen3.5-4B (Base) |
|---|---|---|---|---|---|---|---|
| GPQA Diamond | Pass@1 | 54,0 | 49,5 | 46,5 | 35,4 | 52,0 | 56,1¹ |
| MATH-500 | Pass@1 | 71,8 | 78,4 | 77,0 | 77,4 | 71,4 | 58,8 |
| HumanEval | Pass@1 | 86,6 | 88,4 | 86,0 | 84,2 | 81,1 | 86,0 |
| MBPP | Pass@1 | 77,8 | 82,1 | 76,3 | 80,9 | 75,5 | 75,1 |
| IFEval | Prompt Strict | 78,4 | 81,9 | 79,5 | 80,6 | 72,3 | 78,4 |
| LiveCodeBench v6 | Pass@1 | 27,4 | 32,6 | 21,1 | 25,1 | 28,0 | 26,3 |
| Media 6 exámenes | Media (%) | 66,0 | 68,8 | 64,4 | 63,9 | 63,4 | 63,4 |
| GGUF 4 bits | Disco (GB) | 2,6 | 5,3 | 5,0 | 7,5 | 14,3 | 2,6 |
| Decode estimado (100 GB/s) | s / pregunta | 11,2 | 40,8 | 25,8 | 37,9 | 78,4 | 20,1 |
| Respuesta visible media | Tokens / pregunta | 149,5 | 770,5 | 515,4 | 505,9 | 548,2 | 774,0 |

¹ El Qwen3.5-4B base alcanza 56,1 en GPQA solo con `max_tokens=4096` sin acotar (2.528,7 tokens visibles, 37,9 % alcanzando el límite); forzado a concisión (6,0 tokens visibles) cae a 42,9.

Resultados adicionales citados en la model card: decodificación estándar `k=1` (53,0 GPQA, 70,8 MATH-500, 84,2 HumanEval, 76,3 MBPP, 79,7 IFEval, 24,6 LiveCodeBench v6, 64,8 % de media) y benchmarks extendidos `k=8` (82,5 MMLU-Redux, 65,7 MMLU-Pro, 89,4 GSM8K, 66,0 CRUXEval, 70,0 % de media en 10 exámenes). En la comparativa de 13 modelos de 3B a 24B, Marlin-4B supera a Phi-4 14B (62,3 %), Nanbeige 4.1 3B (59,3 %), Qwen2.5-7B (58,8 %), NVIDIA Dory 2.0-4B (51,8 %), Llama 3.1 8B (47,9 %), Phi-4-mini 3.8B (46,0 %) y Llama 3.2 3B (41,0 %); solo Qwen3.5-9B (68,8 %) y Qwen3-14B (68,1 %) quedan por encima.

Latencia en H100 PCIe con BF16 `B=512` (`k=8`): 54,0 en GPQA Diamond con 1,38 s; el resto de valores de esa tabla no está completo en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,6 GB en GGUF Q4_K_M y 2,0 GB en IQ3_M; los pesos completos en safetensors ocupan 13,4 GB en el repositorio.
- GPU recomendadas: H100 PCIe para BF16 con `B=512`; Apple M4 Max para inferencia local (114,9 tok/s en Q4_K_M, 106,2 tok/s en IQ3_M).
- Compatible con GPU consumer: sí, gracias a las cuantizaciones GGUF de 2,0-2,6 GB, que caben en tarjetas de 4-8 GB de VRAM.
- Opciones de despliegue: `transformers` (librería declarada), GGUF para motores compatibles tipo llama.cpp/Ollama; la model card enlaza demo en Spaces y cuaderno de Colab. No se documenta soporte explícito de vLLM o TGI.
- Latencia y throughput: 11,2 s por pregunta estimados a 100 GB/s; 114,9 tok/s (Q4_K_M) y 106,2 tok/s (IQ3_M) en Apple M4 Max; 1,38 s en GPQA Diamond con BF16 `B=512` (`k=8`) en H100 PCIe.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media 6 exámenes | GGUF 4 bits | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Marlin-4B | 4,2B | No disponible | 66,0 % | 2,6 GB | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen3.5-4B (base) | 4B | No disponible | 63,4 % | 2,6 GB | No disponible en la información | Hugging Face |
| Qwen3.5-9B | 9B | No disponible | 68,8 % | 5,3 GB | No disponible en la información | Hugging Face |
| Qwen3-8B | 8B | No disponible | 64,4 % | 5,0 GB | No disponible en la información | Hugging Face |
| Gemma 3 12B | 12B | No disponible | 63,9 % | 7,5 GB | No disponible en la información | Hugging Face |
| Mistral Small 3.2 24B | 24B | No disponible | 63,4 % | 14,3 GB | No disponible en la información | Hugging Face |

Marlin-4B iguala en tamaño de cuantización al Qwen3.5-4B base (2,6 GB) pero mejora su media de 63,4 % a 66,0 %, y se queda a 2,8 puntos de Qwen3.5-9B con menos de la mitad de huella en disco y aproximadamente 3,6 veces menos tiempo de decodificación estimado.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de rendimiento multilingüe.
- La longitud de contexto no está documentada, lo que impide planificar cargas con ventanas largas sin validación previa.
- El modelo tiene 0 descargas y 0 likes en el Hub y fue creado en diciembre de 2026; no hay validación independiente de los resultados publicados.
- Los benchmarks proceden de la propia model card y de un harness propio; conviene reproducirlos antes de adoptarlo en producción.
- El presupuesto acotado de razonamiento puede degradar tareas que requieren cadenas de pensamiento largas; la model card muestra que el Qwen3.5-4B base cae de 56,1 a 42,9 en GPQA al forzarlo a concisión.
- Riesgo de alucinación no cuantificado en la información disponible.
- Licencia Apache-2.0: permite uso comercial con atribución y avisos de licencia; no se documentan restricciones adicionales.
- No se documenta soporte de tool calling, agentes, visión ni audio, por lo que no debe asumirse en diseños que dependan de esas capacidades.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/SimeronAI/Marlin-4B
- Licencia: https://huggingface.co/SimeronAI/Marlin-4B/blob/main/LICENSE
- Demo en Spaces: https://huggingface.co/spaces/SimeronAI/Marlin-4B-Demo
- Cuaderno de Colab: https://colab.research.google.com/github/simeronAI/marlin/blob/main/examples/marlin_4b_colab.ipynb
- Paper: https://arxiv.org/abs/2612.39723
- Página del paper en Hugging Face: https://huggingface.co/papers/2612.39723
- Repositorio GitHub: https://github.com/simeronAI/marlin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
