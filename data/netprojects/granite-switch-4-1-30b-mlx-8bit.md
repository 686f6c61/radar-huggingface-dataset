# netprojects/granite-switch-4.1-30b-mlx-8bit

## Resumen

Granite Switch 4.1.1 30B es un modelo de lenguaje de IBM que empaqueta tres comportamientos distintos en un único checkpoint de pesos: chat convencional, clasificación calibrada entre opciones etiquetadas (adaptador `decision`) y juicio de seguridad binario (adaptador `guardian-core`). La conversión que nos ocupa, publicada por NetProjects (Internet Projects Ltd), es una cuantización de 8 bits en formato MLX pensada para ejecutarse en Apple Silicon, y no guarda afiliación con IBM.

El modelo base es denso, con atención GQA, codificaciones posicionales RoPE y una ventana de contexto de 128.000 tokens, sobre una arquitectura propietaria `granite_switch` que requiere un paquete específico (`granite-switch-mlx`) para integrarse en MLX-LM. Los dos adaptadores son LoRAs activadas (aLoRA) embebidas en el checkpoint: todo el prefijo de conversación se procesa con el modelo base congelado y el adaptador se activa únicamente al alcanzar su token de control, de modo que un mismo prefijo sirve para chat, decisión y verificación de seguridad.

La relevancia práctica de esta ficha está en el formato: es una de las pocas distribuciones de Granite Switch lista para Mac, con 32,1 GB de pesos y un pico de memoria medido de 30,1 GB en un M5 Max de 128 GB. Incluye validaciones reproducibles frente a la implementación de referencia de IBM en vLLM, con una coincidencia del 99,8% en 500 decisiones etiquetadas por humanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con GQA y RoPE, arquitectura `granite_switch` (base Granite 4.1 30B) con adaptadores aLoRA embebidos |
| Parametros totales | 28.865.740.800 (28,87 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | 8 bits afín con tamaño de grupo 64 (pesos); adaptadores en bf16 a sus rangos nativos |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 32,1 GB; repositorio de 64,2 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de IBM (Granite 4.1 30B) con atención de consultas agrupadas y RoPE, entrenado para 128.000 tokens de contexto. Sobre él se montan dos adaptadores de bajo rango activados por token de control: `decision`, de rango 64 y pesos de la revisión 4.1.1 de IBM, y `guardian-core`, de rango 16, derivado de `ibm-granite/granitelib-guardian-r1.0`. Ambos se almacenan en bf16 a su rango original, mientras que los pesos del modelo base se cuantizan a 8 bits afines con grupo de 64.

La innovación central es el mecanismo aLoRA: el prefijo de la conversación se procesa íntegramente con el modelo base congelado y el adaptador solo se activa al alcanzar su token de control, lo que permite reutilizar una misma caché de prompt para chat, decisión y guardian. La decisión se lee del primer token de respuesta como una probabilidad calibrada por opción (A, B, C...), y el guardian devuelve `{"score": "yes"}` o `{"score": "no"}` para el criterio indicado.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. Esta conversión concreta no incluye el codificador de voz a texto de IBM (Granite Speech 5.0 TurboCTC): es un build exclusivamente de texto.

## Capacidades

- Generación de texto conversacional multi-turno en 12 idiomas, con ventana de 128.000 tokens.
- Clasificación calibrada entre opciones etiquetadas mediante el adaptador `decision`, con probabilidades por opción leídas del primer token.
- Juicio de seguridad binario mediante `guardian-core`, devolviendo una puntuación sí/no para un criterio dado.
- Reutilización de prefijo: una misma conversación sirve para chat, decisión y guardian sin recomputar el contexto.
- Generación por lotes y cachés de prompt compatibles con MLX-LM.
- Enrutamiento de adaptadores verificado sobre prompts reales: decision y guardian se activan en sus tokens de control y el chat permanece en el modelo base.
- No incluye capacidades de visión, audio ni tool calling nativo en esta información.

## Casos de uso

- Enrutamiento de tickets de soporte: el adaptador `decision` asigna un ticket a un equipo (por ejemplo, pagos, acceso o varios) con una probabilidad calibrada; el ejemplo de la model card devuelve 0,999 para el equipo de pagos ante un fallo repetido de payouts.
- Moderación de contenido en producción: `guardian-core` actúa como juez binario sobre un criterio configurable, con una respuesta estructurada `{"score": "yes"}` o `{"score": "no"}` fácil de integrar en un pipeline.
- Verificación de afirmaciones (fact-checking): la validación con 500 afirmaciones públicas etiquetadas por humanos (LLM-AggreFact y VitaminC) alcanza una precisión de 0,858, adecuada para triaje previo a revisión humana.
- Asistente conversacional local en Mac: con 30,1 GB de pico de memoria y 18 tokens/s en un M5 Max, permite desplegar un chat de 30B en un portátil de 128 GB sin GPU dedicada.
- Clasificación de documentos con contexto largo: la ventana de 128.000 tokens y la lectura de prompt a unos 530 tokens/s permiten etiquetar documentos extensos en una sola pasada.
- Triaje de consultas de atención al cliente: combinar chat y decision sobre el mismo prefijo reduce el coste de cómputo al no recomputar el contexto entre la conversación y la clasificación.
- Evaluación de seguridad de prompts de terceros: usar `guardian-core` como filtro previo antes de enviar entradas a un modelo generativo mayor.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Ejemplo de decisión de la model card de IBM (vLLM: A 0,982 / B 0,0035 / C 0,014) | 0,999 / 0,0001 / 0,001, elige A |
| Guardian, prompt dañino vs. benigno | P(sí) 1,00 / 0,00 |
| Coincidencia de decisión con la conversión bf16 en 500 afirmaciones (LLM-AggreFact 300, VitaminC 200) | 499 de 500 (99,8%), KL media 0,0006 |
| Precisión frente a etiquetas humanas (soportado vs. no soportado) | 0,858 (bf16: 0,858; build 4.1: 0,844) |
| Error relativo máximo de logits frente a la implementación de IBM en fp32 | 4e-7 |
| Generación de chat (respuestas de 512 tokens) | 18 tokens/s |
| Decisión con prompt corto (78 tokens) | 214 ms |
| Decisión con prompt de ~1.200 tokens (mediana / p95) | 2,3 s / 4,8 s |
| Lectura de prompt a ~1.200 tokens | ~530 tokens/s |
| Pico de memoria | 30,1 GB (31,6 GB con prompts de ~1.200 tokens) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 30,1 GB de pico en inferencia; 31,6 GB con prompts de ~1.200 tokens.
- Hardware validado: MacBook Pro con M5 Max de 128 GB, MLX 0.32.4, generación greedy y una petición a la vez.
- Cabe en Apple Silicon de gama alta con al menos 32-36 GB de memoria unificada; no está pensado para GPUs CUDA.
- Existe un build de 4 bits de 17,6 GB (32 tokens/s) para Macs con menos memoria, y builds de 8B (9,4 GB) cuando prima la velocidad sobre el tamaño.
- Despliegue: paquete `granite-switch-mlx` (instalable desde GitHub) o MLX-LM registrando la arquitectura con `granite_switch_mlx.register()`.
- Latencia y throughput medidos: 18 tokens/s en chat, 214 ms por decisión corta, ~530 tokens/s de lectura de prompt.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Granite Switch 4.1.1 30B MLX 8-bit (esta ficha) | 28,87 B | 128K | Apache 2.0 | Hugging Face, MLX | 8 bits, 32,1 GB, 18 tokens/s en M5 Max |
| Granite Switch 4.1.1 30B MLX 4-bit | 28,87 B | 128K | Apache 2.0 | Hugging Face, MLX | 17,6 GB, 32 tokens/s |
| Granite Switch 4.1.1 8B MLX 8-bit | ~8 B | No disponible | Apache 2.0 | Hugging Face, MLX | 9,4 GB, para priorizar velocidad |
| IBM Granite Switch 4.1.1 30B (original) | 28,87 B | 128K | Apache 2.0 | Hugging Face, vLLM | Pesos bf16 de referencia |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Build exclusivamente de texto: no incluye el codificador de voz de Granite Speech 5.0 TurboCTC.
- Solo para Apple Silicon y MLX; no es directamente utilizable en vLLM, TGI ni llama.cpp.
- Requiere el paquete `granite-switch-mlx`; MLX-LM estándar necesita registrar la arquitectura antes de cargar.
- La validación de precisión se limita a 500 afirmaciones públicas; no hay benchmarks generales (MMLU, HumanEval, GSM8K) publicados.
- El adaptador `guardian-core` es un juez binario sobre un criterio dado y no sustituye una política de moderación completa; puede producir falsos negativos o positivos.
- Riesgo de alucinación inherente a un modelo generativo de 30B, sin datos específicos de mitigación en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la conversión (NetProjects) no está afiliado a IBM; conviene revisar la licencia del modelo base.
- Rendimiento medido con una sola petición concurrente; el throughput en producción con lotes no está documentado.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/netprojects/granite-switch-4.1-30b-mlx-8bit
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-switch-4.1-30b
- Build de 4 bits: https://huggingface.co/netprojects/Granite-Switch-4.1-30B-MLX-4bit
- Build de 8B en 8 bits: https://huggingface.co/netprojects/Granite-Switch-4.1-8B-MLX-8bit
- Paquete de inferencia: https://github.com/internet-projects/granite-switch-mlx
- MLX: https://github.com/ml-explore/mlx
- Dataset LLM-AggreFact: https://huggingface.co/datasets/lytang/LLM-AggreFact
- Dataset VitaminC: https://huggingface.co/datasets/tals/vitaminc
- Autor de la conversión: https://netprojects.com
