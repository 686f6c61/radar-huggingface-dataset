# Rhine-AI/basil-1b-tsd

## Resumen

Basil-1B-TSD es un checkpoint ajustado de Basil-1B, un modelo de lenguaje de difusión de mil millones de parámetros (1.000.251.680 parámetros según los metadatos del Hub) desarrollado por Rhine AI Lab en la Universidad de Basilea y orientado a matemáticas y código. Frente al checkpoint base, Basil-1B-TSD incorpora Temporal Self-Distillation (TSD), un método de destilación propio descrito en arXiv:2609.15177 que acelera la decodificación en paralelo de los modelos de difusión: cada bloque de tokens se genera de forma iterativa en lugar de token a token.

El modelo parte de un entrenamiento desde cero sobre aproximadamente 89B de tokens y unas 1.900 horas de GPU, sin pesos preentrenados en su linaje, y utiliza una arquitectura de transformer en bucle (looped transformer) con difusión por bloques de estado uniforme y tamaño de bloque 32. Cada pasada hacia delante ejecuta 29 bloques con 1.000 millones de parámetros: un preludio de 2 bloques, un núcleo de 5 bloques reutilizado hasta 4 veces y una coda de 7 bloques.

Su relevancia actual radica en que combina una huella de 1.000 millones de parámetros con una velocidad de decodificación muy alta en un único H200 (hasta 1.459 tok/s en FP8 y 903 tok/s en BF16) manteniéndose a la altura de Gemma-3-1B y LLaDA-8B en GSM8K, MATH-500, MBPP y HumanEval, y con una licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle con difusion por bloques de estado uniforme (looped transformer + block diffusion, block size 32) |
| Parametros totales | 1.000.251.680 (1B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | max_seq = 4864 tokens en el ejemplo de inferencia (ver limitaciones) |
| Tipos de cuantizacion | BF16 y FP8 estatica por tensor (float8_e4m3fn, con lm_head en BF16) |
| Idiomas soportados | Ingles (tag `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 2.0 GB) |

## Arquitectura y entrenamiento

Basil-1B-TSD deriva de Rhine-AI/basil-1b, un modelo de lenguaje de difusión entrenado desde cero sobre aproximadamente 89B de tokens en unas 1.900 horas de GPU. La arquitectura es un transformer en bucle: un preludio de 2 bloques, un núcleo de 5 bloques reutilizado hasta 4 veces y una coda de 7 bloques, de forma que cada pasada hacia delante recorre 29 bloques manteniendo un único conjunto de 1.000 millones de parámetros. La decodificación emplea difusión por bloques de estado uniforme con tamaño de bloque 32: cada bloque se inicializa con tokens aleatorios y se refina en paralelo, mientras los bloques anteriores permanecen fijos y se cachean. El postentrenamiento incluyó RL con GDSD (arXiv:2605.29398).

La innovación específica de este checkpoint es la Temporal Self-Distillation (TSD, arXiv:2609.15177), aplicada sobre Basil-1B. Por bloques, la distribución top-K del profesor en el momento de confirmación del bloque se destila en los pasos de desruido anteriores mediante top-K JSD_0.5 más un ancla de reverse-KL congelada con semilla emparejada, sobre rollouts verificados de Matemáticas, Código y STEM. El objetivo es agudizar la confianza en los pasos tempranos y elevar la aceptación en paralelo entre un 11 y un 17 %, de modo que se confirman más tokens por pasada hacia delante, a costa de aproximadamente un punto de precisión frente a basil-1b en FP8.

## Capacidades

- Generación de texto autoregresiva y en modo de difusión por bloques con decodificación paralela.
- Modo de razonamiento explícito: en modo think razona dentro de etiquetas think antes de responder; en modo no-think el turno del asistente se prellena con un bloque think vacío. El modo se controla en la inferencia.
- Razonamiento matemático: problemas de matemáticas de primaria y secundaria (GSM8K) y matemáticas de nivel de competición aproximado (MATH-500).
- Generación de código: resolución de problemas de programación en Python evaluados en MBPP y HumanEval.
- Razonamiento en dominios STEM, según los rollouts de entrenamiento de TSD.
- Conversación multi-turno (pipeline text-generation, tag conversational).
- No se documentan tool calling, function calling, capacidades de agente, visión ni audio en la información disponible.

## Casos de uso

- Resolución de problemas matemáticos como servicio de API: el modelo obtiene 73,5 % en GSM8K y 46,2 % en MATH-500 en la configuración de máxima precisión (prefix_eb, BF16), por lo que es adecuado para tutores automáticos de matemáticas con respuestas razonadas paso a paso en modo think.
- Generación de código asistida en editores o CI: con 47,0 % en HumanEval y 37,0 % en MBPP en BF16, y 44,5 %/34,2 % en FP8, puede integrarse en pipelines de generación de funciones y tests unitarios con revisión humana posterior.
- Inferencia de alta velocidad en GPU única para prototipado de agentes conversacionales: alcanza 903 tok/s en BF16 y hasta 1.459 tok/s en FP8 sobre un H200, lo que permite sesiones interactivas con latencia baja por token generado.
- Servicios desplegados con presupuesto de memoria reducido: un modelo de 1B con 2,0 GB de pesos en safetensors cabe en GPUs de consumo medio y permite servir matemáticas y código a bajo coste frente a modelos de 8B.
- Evaluación de investigación en decodificación paralela: el modelo expone tres modos de operación (prefix_eb, gated_of, self_of) que permiten estudiar el compromiso entre precisión y throughput en modelos de difusión.
- Procesamiento por lotes de ejercicios y problemas STEM autogenerados para datasets sintéticos: el modo de decodificación por bloques genera tokens en paralelo, lo que reduce el coste por muestra frente a decodificación autorregresiva de este tamaño.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre splits de test completos: GSM8K (1.319), MATH-500 (500, 4k), MBPP (500) y HumanEval (164); en total 2.483 preguntas, zero-shot, 1× H200, batch size 1. FP8 es float8_e4m3fn estática por tensor con lm_head en BF16.

| Operating point | --mode | --precision | GSM8K | MATH-500 | MBPP | HumanEval | Avg | tok/s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Prefix-EB (precision maxima) | prefix_eb | bf16 | 73,5% | 46,2% | 37,0% | 47,0% | 50,93% | 903 |
| Gated-OF + free | gated_of | fp8 | 70,8% | 45,2% | 34,2% | 44,5% | 48,68% | 1.318 |
| Order-free (velocidad maxima) | self_of | fp8 | 70,1% | 41,2% | 35,0% | 42,1% | 47,10% | 1.459 |

Para comparación, el checkpoint base Rhine-AI/basil-1b publica: BF16/FP8 sin pérdida 49,97 % a 749 tok/s, gated_of_nofree 49,78 % a 1.111 tok/s y FP8 gated_of 49,71 % a 1.185 tok/s. La model card afirma que Basil-1B está a la altura de Gemma-3-1B y LLaDA-8B en GSM8K, MATH-500, MBPP y HumanEval, sin desglosar cifras de esos modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: 2,0 GB para los pesos en BF16 según el tamaño del repo; cifras concretas de VRAM total con memoria de activaciones no disponibles.
- Precisión BF16: funciona en cualquier GPU CUDA moderna, según la model card.
- Precisión FP8: requiere arquitecturas Hopper o Blackwell (SM90+), por ejemplo H100 o H200. El benchmark de referencia se midió en 1× H200.
- GPU de consumo: no se especifican modelos concretos; con pesos de 1B en BF16 el modelo es compatible con tarjetas CUDA modernas, pero las cifras de rendimiento publicadas son solo para H200.
- Despliegue: el repositorio oficial Rhine-AI-Lab/basil incluye el motor `SigmaFastBlockEngine` y la CLI `basil-infer` con `uv sync`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ni formato GGUF en la información disponible.
- Latencia y throughput: 903 tok/s (BF16, prefix_eb), 1.318 tok/s (FP8, gated_of) y 1.459 tok/s (FP8, self_of), medidos con batch size 1 en un H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (fuente) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Basil-1B-TSD | 1.000.251.680 | max_seq 4864 en ejemplo de inferencia | Avg 50,93% (BF16), 48,68%–47,10% (FP8) | Apache 2.0 | Hugging Face + GitHub |
| Basil-1B | ~1B | No disponible | Avg 49,97% (BF16/FP8 sin pérdida) | Apache 2.0 | Hugging Face + GitHub |
| Gemma-3-1B | No disponible en la informacion | No disponible | Citado a la misma precision por el autor (cifras no disponibles) | No disponible | No disponible |
| LLaDA-8B | 8B (segun nombre) | No disponible | Citado a la misma precision por el autor (cifras no disponibles) | No disponible | No disponible |

La model card indica que Basil-1B iguala a Gemma-3-1B y LLaDA-8B en GSM8K, MATH-500, MBPP y HumanEval tras entrenarse con al menos 22 veces menos tokens, y que es más rápido que cualquier otro modelo de difusión medido. No se proporcionan tablas comparativas detalladas con los valores de los modelos alternativos.

## Limitaciones y advertencias

- Exactitud modesta en código: los mejores resultados son 47,0 % en HumanEval y 37,0 % en MBPP, insuficientes para uso autónomo sin verificación humana en producción.
- Riesgo de alucinación inherente a un modelo de 1B entrenado con unos 89B de tokens; no se documentan tasas de alucinación.
- Solo inglés: la model card declara únicamente el idioma `en`; el rendimiento en otros idiomas no está garantizado.
- Contexto limitado: el ejemplo de despliegue fija max_seq = 4864; no se documenta una ventana mayor.
- Diferencia de precisión por modo: FP8 penaliza dependiendo del modo de decodificación; en self_of la caída frente a BF16 es de casi 4 puntos en la media (47,10 % frente a 50,93 %).
- FP8 requiere Hopper o Blackwell (SM90+); en GPUs anteriores solo está disponible BF16.
- Dependencia de código propio: la inferencia documentada utiliza el motor del autor (SigmaFastBlockEngine) y no se lista compatibilidad con frameworks estándar de despliegue.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; consultar los términos completos de la licencia.
- Los benchmarks publicados corresponden a 1× H200 con batch size 1; el rendimiento en otros entornos no está verificado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Rhine-AI/basil-1b-tsd
- Hugging Face del checkpoint base: https://huggingface.co/Rhine-AI/basil-1b
- Blog: https://basil.rhinelab.ai
- Paper principal (Basil-1B): https://arxiv.org/abs/2612.37545
- Paper de Temporal Self-Distillation (TSD): https://arxiv.org/abs/2609.15177
- Paper de GDSD: https://arxiv.org/abs/2605.29398
- Codigo de inferencia: https://github.com/Rhine-AI-Lab/basil
- Rhine AI Lab: https://rhinelab.ai
