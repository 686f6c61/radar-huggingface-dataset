# salihyesil59/Kagan-Bilge-9B-GGUF

## Resumen

Kagan-Bilge-9B es un modelo de chat en formato GGUF derivado de BILGEM-AI/Bilge-9B-base mediante un ajuste fino con LoRA. Lo desarrolla el usuario de Hugging Face salihyesil59 y no es un modelo oficial de TUBITAK BILGEM, tal como aclara el propio autor. Su rasgo diferencial es que fuerza un razonamiento interno en turco antes de responder: el bloque de pensamiento es siempre en turco, mientras que la respuesta final se emite en el idioma de la pregunta (turco o ingles).

El modelo resuelve el problema de disponer de un asistente conversacional con capacidades de razonamiento y de llamada a herramientas (tool calling) orientado al ecosistema turco, un nicho con pocas alternativas abiertas. Con 9.031.693.312 parametros (aproximadamente 9B), se distribuye exclusivamente en cuantizaciones GGUF, lo que facilita su despliegue en llama.cpp, Ollama o LM Studio.

Es relevante ahora porque combina un modo de razonamiento explicito con soporte de tool calling compatible con OpenAI (formato Hermes), lo que permite integrarlo en agentes existentes. La longitud de contexto no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Bilge-9B-base, ajuste LoRA) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M, IQ4_XS, IQ3_XXS (mas imatrix) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-license-1.0 (other) |
| Formato de pesos | GGUF; LoRA en PEFT (r=64) |

## Arquitectura y entrenamiento

El modelo parte de Bilge-9B-base y aplica un ajuste fino con LoRA en bf16, con rango r=64, alpha=64, sobre todas las capas lineales y durante una unica epoca. La perdida se calcula unicamente sobre la parte del asistente (bloque de pensamiento, respuesta y token de fin de texto). El dataset de entrenamiento consta de 7466 conversaciones compuestas por mezclas como wiro_dolphin (1500), itu_fonksiyon (1500), selimc_openthoughts (1100), itu_jupyter (900), alican_cot (800), wiro_en (700), bilal_cagri (600), ademas de conjuntos menores de identidad, pensamiento corto, conversaciones multiturno y una sola muestra de skill. Aproximadamente una cuarta parte de las conversaciones plantean la pregunta en un idioma extranjero, manteniendo el razonamiento en turco.

Una innovacion tecnica destacable es el uso de una matriz de importancia (imatrix) calculada a partir del texto de pensamiento en turco del propio corpus de entrenamiento, empleada para generar las cuantizaciones GGUF. El formato de chat usa marcadores de rol en texto plano y etiquetas think para delimitar el razonamiento, sin tokens especiales nuevos. El modelo requiere una regla de pre-tokenizador especifica (`tokenizer.ggml.pre = bilge`) que se incorpora a llama.cpp mediante el PR #34397.

## Capacidades

- Generacion de texto conversacional multiturno en turco e ingles.
- Razonamiento explicito con bloque de pensamiento siempre en turco, independientemente del idioma de la pregunta.
- Razonamiento matematico (evaluado en GSM8K-TR).
- Llamada a herramientas compatible con OpenAI en formato Hermes: definiciones en `<tools>`, invocaciones en `<tool_call>` y resultados en `<tool_response>`.
- Integracion con agentes y razonamiento multi-paso.
- Seguimiento de instrucciones en turco (evaluado con ifeval_tr).
- Capacidad de decidir cuando no invocar ninguna herramienta si no hay una adecuada, y de solicitar informacion faltante.
- Soporte de Agent Skills (SKILL.md) solo de forma incipiente: el autor indica que no hay datos de entrenamiento especificos, por lo que depende de la habilidad general de tool calling.

## Casos de uso

- Asistente conversacional en turco para atencion al cliente: el modelo mantiene el razonamiento en turco y responde en el idioma del usuario, lo que resulta util en entornos bilingues turco-ingles.
- Agentes con herramientas en produccion: gracias al tool calling compatible con OpenAI, puede conectarse a APIs externas (calendario, busqueda, bases de datos) a traves de `llama-server --jinja`, que traduce los bloques a `tool_calls`.
- Razonamiento matematico asistido: con un 62,0% de acierto en GSM8K-TR, es adecuado para resolver problemas aritmeticos de varios pasos en turco, por ejemplo en herramientas educativas.
- Generacion de codigo en notebooks: parte del entrenamiento incluye el conjunto itu_jupyter (900 conversaciones), lo que lo hace util para asistencia de codigo interactiva en entornos tipo Jupyter.
- Despliegue en hardware de consumo: las cuantizaciones IQ3_XXS (3,7 GB) e IQ4_XS (5,0 GB) permiten ejecutarlo en GPUs consumer y en CPU mediante llama.cpp u Ollama.
- Automatizacion de flujos con decision de herramienta: puede determinar si conviene invocar una funcion, pedir datos faltantes o responder directamente, lo que sirve para orquestacion de tareas.
- Evaluacion de instruction following en turco: util como componente en pipelines que requieren respetar restricciones de formato o contenido en ese idioma.

## Benchmarks y rendimiento

Los resultados publicados por el autor, medidos con vLLM, dos muestras por pregunta, temperature 0.8, presence_penalty 1.0 y un maximo de 8192 tokens:

| Modelo | Set | Muestras | Precision % | Razonamiento en turco % | Idioma de respuesta correcto % |
|---|---|---:|---:|---:|---:|
| Kagan-Bilge-9B | arac (tool calling) | 600 | 52,7 | 97,8 | 73,4 |
| Kagan-Bilge-9B | dil (idioma extranjero) | 40 | 80,0 | 90,0 | 89,7 |
| Kagan-Bilge-9B | gsm8k_tr | 400 | 62,0 | 85,5 | 98,7 |
| Kagan-Bilge-9B | ifeval_tr | 60 | 46,7 | 96,7 | 97,7 |

No se han publicado resultados de TurkishMMLU ni la comparacion con el modelo base sin ajustar; el autor indica que esa tabla esta pendiente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,6 GB para Q8_0, 5,5 GB para Q4_K_M, 5,0 GB para IQ4_XS y 3,7 GB para IQ3_XXS, mas el overhead de contexto.
- Cabe en GPUs consumer: IQ3_XXS e IQ4_XS caben en tarjetas de 8 GB; Q4_K_M requiere al menos 8 GB y Q8_0 alrededor de 12 GB.
- GPUs recomendadas: RTX 3060/4060 Ti (8-16 GB) para cuantizaciones bajas; RTX 4090, A100 o H100 para Q8_0 con contextos largos.
- Opciones de despliegue: llama.cpp (`llama-server --jinja`), Ollama y LM Studio (requieren una version con soporte del pre-tokenizador `bilge`), vLLM recomendado para razonamientos largos, y Transformers + PEFT con el adaptador LoRA.
- Nota de compatibilidad: hasta que se fusione el PR #34397 de llama.cpp, es necesario compilar con ese parche; Ollama y LM Studio necesitan una version que incluya el soporte.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de comparacion con modelos de la misma categoria en la informacion proporcionada. Como referencia estructural, el modelo base BILGEM-AI/Bilge-9B-base comparte arquitectura y tamano, pero carece del ajuste LoRA para razonamiento en turco y tool calling. No se dispone de cifras de rendimiento de alternativas comparables.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Kagan-Bilge-9B | ~9B | no disponible | bilge-community-license-1.0 | GGUF, LoRA |
| Bilge-9B-base | ~9B | no disponible | no disponible | safetensors |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no es oficial de TUBITAK BILGEM; es un derivado independiente, lo que conviene tener en cuenta para trazabilidad y soporte.
- Riesgo de bucle en el razonamiento: sin `presence_penalty` (recomendado 1.0) el modelo repite frases en preguntas dificiles; segun el autor, las respuestas truncadas en GSM8K-TR bajan del 65% al 10% con ese ajuste.
- No debe usarse `repetition_penalty` distinto de 1.0: suprime el token `think` de la etiqueta de cierre y rompe la respuesta. Ollama y LM Studio pueden aplicar 1.1 por defecto, por lo que hay que fijarlo manualmente a 1.0.
- La funcion `generate` de Transformers no admite `presence_penalty`; para razonamientos largos se recomienda vLLM o llama.cpp.
- Precision limitada en tool calling (52,7%) e instruction following en turco (46,7%), lo que exige validacion en produccion.
- Idiomas limitados a turco e ingles; el razonamiento siempre en turco puede resultar inadecuado para usuarios que no lo dominen.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia bilge-community-license-1.0 es de tipo "other"; deben revisarse sus terminos para uso comercial antes de desplegar.
- Compatibilidad dependiente de un PR no fusionado de llama.cpp, lo que puede complicar el despliegue hasta su integracion.
- El soporte de Agent Skills es minimo (una sola muestra de entrenamiento).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/salihyesil59/Kagan-Bilge-9B-GGUF
- Adaptador LoRA: https://huggingface.co/salihyesil59/Kagan-Bilge-9B-LoRA
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/34397
