# TraceofLight/Huihui-Qwen4-35B-A3B-abliterated-CJKGate

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-CJKGate es un ajuste fino de la capa de salida (`lm_head`) sobre huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, un modelo derivado de Qwen/Qwen4-35B-A3B (Apache-2.0). El autor, TraceofLight, modifica unicamente `lm_head.weight` para reducir la fuga de idioma en respuestas en coreano, japones y chino: palabras en ingles sueltas, caracteres Han solo-chinos en japones, Hangul en japones, Han o Kana en coreano, etc. El resto de tensores, el tokenizador y la plantilla de chat permanecen identicos al modelo base.

La arquitectura es un transformer MoE de Qwen4 con 35B parametros totales y 3B activos (segun la nomenclatura del ID), con capacidad image-text-to-text segun el pipeline declarado en el Hub. El repositorio pesa 117,6 GB en safetensors BF16. El modelo esta etiquetado como `abliterated` y `uncensored`, lo que implica que se ha aplicado una tecnica de abliteracion para eliminar la direccion de rechazo, con las implicaciones de seguridad que ello conlleva.

Su relevancia practica es acotada pero concreta: es una correccion quirurgica de un problema de mezcla de idiomas (language mixing) que afecta a modelos multilingues en contextos CJK, y lo hace sin coste de inferencia adicional, ya que el termino de compuerta es lineal en el estado oculto y se pliega dentro de `lm_head`. Existe tambien un empaquetado NVFP4 para el motor Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4), pipeline image-text-to-text |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | 3B (segun nomenclatura A3B del ID; no confirmado en model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 safetensors; NVFP4 (pack Basalt de 41,55 GiB) |
| Idiomas soportados | ko, ja, zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); NVFP4 en repo separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B a traves de la variante abliterated de huihui-ai. La unica modificacion respecto al modelo base es `lm_head.weight`, construida en dos pasos sumados en FP32 y redondeados a BF16 una sola vez (error relativo del 0,20%): primero se mezcla a una proporcion adecuada la LoRA de LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (release v3.2), y despues se anade una compuerta CJK de rango 3 aplicada como termino matricial extra sobre la LoRA.

La compuerta opera con la formula Δlogit(t) = − Σ_{ℓ ∈ {ko, ja, zh}} (d_ℓ · h) · p[ℓ, class(t)], donde h es el estado oculto final, d_ℓ es una direccion que puntua la fuerza del idioma ℓ en la respuesta, class(t) es la clase de escritura del token (Hangul, Kana, Han, Han solo-chino, Latin dividido por forma) y p es una tabla de penalizaciones no negativas por idioma y clase. Las clases del propio sistema de escritura de la respuesta tienen penalizacion cero. Como el termino es lineal en h, se pliega en `lm_head` sin coste de inferencia. La compuerta se ajusta sobre contextos en coreano, japones y chino; las respuestas en ingles no son objetivo. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en coreano, japones, chino e ingles.
- Razonamiento con modo thinking activable y desactivable (el modelo base soporta thinking; la model card reporta resultados con thinking off y on).
- Capacidad image-text-to-text segun el pipeline declarado en el Hub (vision no detallada en la model card).
- Supresion de fuga de idioma en respuestas CJK: reduccion medida de palabras en latin o escritura extranjera.
- Soporte multilingue limitado a ko, ja, zh, en.
- Modelo abliterated/uncensored: sin direccion de rechazo, lo que amplia el rango de respuestas pero elimina salvaguardas.
- No se menciona soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente en coreano, japones o chino: el modelo mantiene la respuesta en el idioma del usuario sin insertar palabras en ingles ni caracteres de otra escritura, lo que reduce la necesidad de post-procesado o filtros de idioma en produccion.
- Generacion de documentacion tecnica en japones: evita la aparicion de caracteres Han solo-chinos en respuestas japonesas, un problema frecuente en modelos multilingues entrenados mayoritariamente en chino.
- Traduccion y localizacion asistida entre ko, ja, zh y en: la compuerta reduce la contaminacion cruzada entre escrituras, util en pipelines de localizacion donde la salida debe ser mono-idioma.
- Chatbots de soporte en coreano con terminologia tecnica: la evaluacion en KMMLU-HARD y MMLU-ProX ko muestra rendimiento comparable al base, adecuado para dominios tecnicos.
- Razonamiento matematico en contexto CJK: los resultados de MATH-500 (0,602) y HRM8K gsm8k (0,914) indican capacidad matematica solida, util para tutoria o resolucion de problemas en esos idiomas.
- Investigacion sobre mezcla de idiomas: el modelo sirve como caso de estudio de intervencion quirurgica en `lm_head` sin reentrenamiento, replicable para otros pares de idiomas.
- Despliegue en el motor Basalt con el pack NVFP4 (41,55 GiB): reduce el requisito de VRAM frente a BF16 para entornos con GPU de 48 GB.

## Benchmarks y rendimiento

Fuga de idioma (fugas por 10.000 caracteres, comparado con huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, medido sobre el pack NVFP4 Basalt):

| Idioma de respuesta | Thinking | huihui | Este modelo | Diferencia [IC 95%] |
|---|---|---|---|---|
| Coreano | off | 46,6 | 2,0 | −44,7 [−64,3, −29,1] |
| Coreano | on | 68,0 | 3,4 | −64,6 [−83,3, −47,7] |
| Japones | off | 58,4 | 4,6 | −53,8 [−67,5, −42,2] |
| Japones | on | 128,0 | 5,7 | −122,3 [−228,5, −65,3] |
| Chino | off | 3,4 | 0,4 | −3,0 [−5,2, −1,3] |
| Chino | on | 3,9 | 0,6 | −3,3 [−5,0, −1,7] |

Capacidad general (lm-evaluation-harness 0.4.13, thinking off, decodificacion greedy):

| Tarea | Metrica | huihui | Este modelo |
|---|---|---|---|
| IFEval (541 preguntas) | prompt / instruction strict | 0,799 / 0,859 | 0,795 / 0,857 |
| MATH-500 (500 preguntas) | math_verify | 0,574 | 0,602 |
| GPQA Diamond (198 preguntas) | flexible-extract | 0,662 | 0,712 |
| MMLU-Pro (1.400 preguntas) | exact match | 0,740 | 0,755 |
| MMLU-ProX en / ja / ko / zh (25 por materia) | exact match | 0,746 / 0,683 / 0,674 / 0,677 | 0,763 / 0,654 / 0,649 / 0,680 |
| KMMLU-HARD (15 por materia) | exact match | 0,422 | 0,412 |
| HRM8K gsm8k (1.319 preguntas) | exact match | 0,917 | 0,914 |
| HRM8K ksm / math / mmmlu / omni_math (100 cada una) | exact match | 0,45 / 0,97 / 0,96 / 0,45 | 0,43 / 0,97 / 0,95 / 0,45 |

El autor indica que todas las diferencias de capacidad estan dentro del error estandar o del ruido entre ejecuciones.

## Requisitos de hardware

- VRAM estimada en BF16: el repositorio pesa 117,6 GB, por lo que la inferencia en BF16 requiere aproximadamente 118 GB de VRAM o descarga a CPU/offload; no cabe en una GPU consumer.
- Pack NVFP4 Basalt: 41,55 GiB, lo que encaja en GPUs de 48 GB (por ejemplo A6000, L40S, RTX 6000 Ada) y potencialmente en configuraciones de 40 GB con margen ajustado.
- GPU recomendadas: A100 80 GB, H100 80 GB o multi-GPU para BF16; para NVFP4, GPUs de 48 GB con soporte del motor Basalt.
- No cabe en GPUs consumer (RTX 4090 de 24 GB) en BF16 ni en NVFP4 segun los tamanos publicados.
- Opciones de despliegue: transformers (formato BF16 safetensors) y el motor Basalt (pack NVFP4). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fuga CJK | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (CJKGate) | 56,8B totales / 3B activos | no disponible | 0,4-5,7 fugas/10k car. | Apache-2.0 | Hugging Face + pack NVFP4 |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 56,8B totales / 3B activos | no disponible | 3,4-128,0 fugas/10k car. | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B (nomenclatura) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA sobre Qwen4-35B-A3B | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a la familia Qwen4-35B-A3B porque no se dispone de datos de modelos de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- Con thinking activado, preguntar sobre temas relacionados con Corea en japones o chino puede hacer que el razonamiento cambie a coreano; el autor indica que huihui hace lo mismo.
- La compuerta solo se ajusta para coreano, japones y chino; las respuestas en ingles no son objetivo y no se garantiza mejora en otros idiomas.
- Modelo abliterated/uncensored: se ha eliminado la direccion de rechazo, por lo que puede generar contenido sensible o inapropiado sin salvaguardas. Requiere moderacion externa en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks de capacidad no miden factualidad.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de salvaguardas traslada la responsabilidad legal y etica al desplegador.
- El modelo base y sus derivados pueden heredar sesgos de los datos de entrenamiento de Qwen4, no documentados en esta ficha.
- La longitud de contexto no esta disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- El pipeline declarado es image-text-to-text, pero la model card no documenta capacidades de vision; conviene verificar antes de asumirlas.
- Solo 150 descargas y 0 likes en el Hub: modelo reciente (creado el 14 de diciembre de 2026) con validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/TraceofLight/Huihui-Qwen4-35B-A3B-abliterated-CJKGate
- Repo NVFP4 Basalt: https://huggingface.co/TraceofLight/Huihui-Qwen4-35B-A3B-abliterated-CJKGate-NVFP4-Basalt
- Modelo base huihui: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Motor Basalt: https://github.com/jesdga95/basalt
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
