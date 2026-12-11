# NeuralNotwerk/Decider-4B-Radiance-IQ8R

## Resumen

Decider-4B Radiance IQ8R es una conversión cuantizada del modelo roudone/Decider-4B, un tronco Qwen3.5-4B con una cabeza de puntero que produce decisiones tipadas en lugar de texto generativo. En vez de generar respuestas libres, el modelo devuelve tres tipos de salida estructurada: `noul` (probabilidad booleana), `choice` (selección entre opciones) y `score` (puntuación numérica). Esto lo convierte en una herramienta de clasificación y decisión, no en un generador de texto.

La conversión, publicada por NeuralNotwerk, empaqueta los pesos del tronco en int8 (RTN con grupos de 256 y rotación FWHT-128) con activaciones int8, mientras que la cabeza de puntero se mantiene en bf16. El artefacto resultante ocupa 5,7 GiB y se sirve mediante Radiance, un motor de inferencia con soporte para ROCm, que en una AMD Radeon AI PRO R9700 reporta entre 4,4 y 7,7 veces más velocidad que el servidor vLLM de la versión original.

El modelo es relevante para quienes necesitan decisiones deterministas y auditables (moderación, enrutamiento, evaluación de criterios) sobre hardware AMD consumer o profesional, con una licencia Apache 2.0 que permite uso comercial. Su naturaleza no generativa y su API de decisiones tipadas lo diferencian de los LLM convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (Qwen3.5: 24 capas gated-delta-net + 8 capas gated-attention) con cabeza de puntero para decisiones tipadas |
| Parametros totales | 4B (modelo base Decider-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens de estado, 12288 tokens por fila de pregunta, 32768 tokens en total por petición |
| Tipos de cuantizacion | W8A8 int8 (RTN, grupos de 256, rotación FWHT-128); cabeza en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (Radiance); 5,7 GiB |

## Arquitectura y entrenamiento

El modelo base Decider-4B parte de un tronco Qwen3.5-4B compuesto por 24 capas gated-delta-net y 8 capas gated-attention, sobre el que se añade una cabeza de puntero que transforma el estado oculto de un token especial de decisión en logits tipados. La conversión IQ8R cuantiza el tronco a int8 con cuantización por grupos de 256 elementos y rotación FWHT-128, manteniendo las activaciones en int8, mientras que la cabeza de puntero permanece en bf16 para preservar precisión en las proyecciones q y k.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados ni si hubo fases de RLHF o DPO en la información proporcionada. La innovación técnica destacable es el formato de decisión tipada: cada pregunta se procesa como una secuencia causal independiente, la primera se ejecuta sola y las siguientes reutilizan el estado compartido mediante caché de prefijo (bloques de atención más checkpoints de delta-net cada 512 tokens). El parche de Radiance incluye un plugin de arquitectura específico (`arch/decider`) y un adaptador de servidor que replica el manejo de peticiones del release original.

## Capacidades

- Clasificación binaria tipada (`noul`): devuelve probabilidad de verdadero/falso para una instrucción dada.
- Selección entre opciones (`choice`): elige una opción entre hasta 255 alternativas por pregunta.
- Puntuación numérica (`score`): asigna una puntuación a un criterio sobre un estado dado.
- Procesamiento de 1 a 16 preguntas por petición, cada una con su propio tipo y criterio.
- Soporte de estados largos de hasta 8192 tokens y filas de pregunta de hasta 12288 tokens.
- Manejo de texto con tokens especiales escapados, JSON anidado con floats y booleanos, criterios vacíos o nulos y espacios Unicode.
- API HTTP compatible con el servidor original (`/v1/systemone`, `/healthz`), con respuestas 422 para peticiones malformadas y 404 para modelo desconocido.
- No es un modelo generativo: no produce texto libre, tool calling ni razonamiento multi-paso.

## Casos de uso

- Moderación de contenido: evaluar si un mensaje del usuario es destructivo, ofensivo o viola una política, usando preguntas `noul` sobre el estado de la conversación; la ventana de 8192 tokens permite incluir contexto amplio de la sesión.
- Enrutamiento de peticiones: decidir a qué departamento o pipeline derivar una consulta mediante preguntas `choice` con hasta 255 opciones, aprovechando la velocidad del servidor Radiance en hardware AMD.
- Evaluación de criterios de calidad: puntuar respuestas de un LLM con preguntas `score` sobre criterios definidos, integrándolo en pipelines de evaluación automática.
- Clasificación de tickets de soporte: asignar categoría y prioridad con una combinación de `choice` y `score` en una sola petición multi-pregunta.
- Filtrado previo en agentes: antes de ejecutar una acción, consultar al modelo si la acción propuesta es segura o destructiva (`noul`), como paso de validación en un agente autónomo.
- Detección de intención en asistentes conversacionales: clasificar la intención del usuario entre un conjunto cerrado de opciones para dirigir el flujo de diálogo.
- Auditoría de decisiones: registrar las probabilidades devueltas por el modelo como evidencia auditable en sistemas que requieren trazabilidad de decisiones automatizadas.

## Benchmarks y rendimiento

Los datos disponibles comparan la fidelidad del motor Radiance IQ8R frente a la referencia en Hugging Face transformers (147 peticiones, 735 preguntas). Un "flip" significa que un `noul` cruza el umbral 0.5 o 0.92, un `choice` cambia su argmax o un `score` cambia tras redondeo.

| Motor | Flips / 735 | Diferencia máxima absoluta de probabilidad | Media | Tokens vs `encode()` |
|---|---|---|---|---|
| Servidor vLLM original, una petición a la vez | 15 | 0.058 | 0.008 | idénticos |
| Servidor vLLM original, 4 peticiones concurrentes | 26 (frente a su propia ejecución serial) | 0.92 | 0.023 | idénticos |
| Radiance bf16 (mismo parche, sin cuantizar) | 18 | 0.059 | 0.008 | idénticos |
| Radiance IQ8R (este archivo) | 23 | 0.102 | 0.014 | idénticos |

En velocidad, el servidor Radiance sobre una AMD Radeon AI PRO R9700 (gfx1201, 32 GB) sirve la API `/v1/systemone` entre 4,4 y 7,7 veces más rápido que el servidor vLLM del release. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo `.rad` ocupa 5,7 GiB; se recomienda al menos 8 GB de VRAM para el modelo más overhead del servidor.
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201, 32 GB) es la plataforma validada; el motor Radiance está orientado a ROCm.
- Cabe en GPU consumer AMD con ROCm y al menos 8 GB de VRAM; no se ha validado en GPUs NVIDIA en la información disponible.
- Opciones de despliegue: Radiance (requiere compilar con el parche incluido y Docker con acceso a `/dev/kfd` y `/dev/dri`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: se reporta una mejora de 4,4 a 7,7 veces frente a vLLM en la misma GPU, sin cifras absolutas de latencia o tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decider-4B Radiance IQ8R | 4B | 8192 estado / 32768 total | Decisiones tipadas (noul, choice, score) | Apache 2.0 | Hugging Face, formato `.rad` |
| roudone/Decider-4B (original) | 4B | no disponible | Decisiones tipadas | no disponible en la información | Hugging Face |
| Qwen3.5-4B (tronco base) | 4B | no disponible | Texto generativo | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo frente a otras alternativas de clasificación tipada en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.
- La cuantización IQ8R introduce 23 flips frente a la referencia transformers en 735 preguntas, con una diferencia máxima de probabilidad de 0.102; en producción, validar umbrales de decisión contra la referencia.
- El servidor vLLM original produce respuestas distintas bajo concurrencia (26 flips frente a su propia ejecución serial), por lo que las comparaciones deben hacerse contra la referencia transformers, no entre motores bajo carga.
- La plataforma validada es únicamente AMD con ROCm (gfx1201); el soporte en otras GPUs no está confirmado.
- Dos tests del parche fallaron en el host del autor (EPYC 7532) por razones ajenas al parche; 204 tests pasan.
- No se dispone de información sobre sesgos, composición del dataset de entrenamiento ni evaluación multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Decider-4B podría tener condiciones adicionales no reflejadas en la información disponible; verificar antes de desplegar.
- El límite de 16 preguntas por petición y 255 opciones por `choice` restringe los casos de clasificación con muchas categorías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/Decider-4B-Radiance-IQ8R
- Modelo base: https://huggingface.co/roudone/Decider-4B
- Repositorio de Radiance: https://codeberg.org/StillDeadcode/radiance
