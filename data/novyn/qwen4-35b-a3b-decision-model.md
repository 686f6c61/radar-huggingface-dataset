# novyn/Qwen4-35B-A3B-Decision-Model

## Resumen

Qwen4-35B-A3B-Decision-Model es un adaptador de decisión construido sobre el modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario novyn en Hugging Face. No se trata de un modelo entrenado desde cero ni de un fine-tuning convencional: únicamente se sustituye la capa de salida (head) del modelo original por una matriz FP32 de 255 posiciones cuyos pesos se copian del head nativo de tokens, sin ningún tipo de entrenamiento adicional. El objetivo es convertir un modelo generativo en un clasificador de decisiones que selecciona entre opciones suministradas en un único forward pass, con el modo de razonamiento (thinking) desactivado.

El repositorio pesa solo 2,1 MB e incluye el head de decisión en FP32, el tokenizer y un cargador en Python. El backbone de 114 GB del modelo Qwen4-35B-A3B se descarga por separado y se mantiene congelado en BF16. La propuesta es relevante porque ofrece una interfaz de decisión determinista y con probabilidades explícitas sobre etiquetas, evitando la generación token a token y sus problemas de formato, a la vez que reutiliza las capacidades de representación de un modelo de 35 mil millones de parámetros con arquitectura MoE (A3B indica aproximadamente 3 mil millones de parámetros activos).

La liberación está fechada en diciembre de 2026, bajo licencia Apache-2.0, y declara una evaluación local sobre el conjunto público JevBench de 231 casos con una precisión del 87,45%. El modelo está pensado para escenarios de enrutamiento, clasificación y puntuación de criterios donde se necesita una respuesta categórica con distribución de probabilidad, no texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con head de decisión lineal de 255 posiciones |
| Parametros totales | 35B (modelo base); head de decisión: 255 × 2048 = 522.240 parámetros en FP32 |
| Parametros activos | ~3B (arquitectura A3B del modelo base) |
| Longitud de contexto | 16.384 tokens (límite de entrada del cargador; rechaza entradas mayores sin truncar) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en FP32; el backbone se usa en BF16) |
| Idiomas soportados | No disponible (heredados del modelo base Qwen4, no declarados en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (head FP32); backbone BF16 descargado aparte |

## Arquitectura y entrenamiento

El adaptador no entrena ningún parámetro. La única modificación respecto al modelo base es la sustitución de la capa de salida: se instala un head sin sesgo de 255 × 2048 en FP32 cuyos pesos se copian del head nativo de tokens de Qwen4-35B-A3B. Las posiciones 0–9 corresponden a los tokens de dígito nativos; las posiciones posteriores usan códigos de letra de un solo token, porque el tokenizer de Qwen4 divide los números de varios dígitos. El cargador traduce esos códigos internos de vuelta a las etiquetas suministradas por el usuario, preservando el orden de las opciones.

El backbone y el vocabulario de entrada permanecen intactos. La inferencia usa pesos BF16 para el backbone y aritmética FP32 para el head, con los IDs de chat originales de Qwen y una revisión concreta de Transformers fijada en `requirements.txt`. El modelo base está anclado al commit `c06f0c19d9411aba77f8d5948f69ae825c7161cb`. La tabla de embeddings de n-gramas completa permanece en memoria de CPU. No hay RLHF, DPO ni ajuste supervisado: la model card etiqueta explícitamente el repositorio como `no-training`. La innovación técnica es, por tanto, metodológica: reutilizar el head de un modelo generativo como clasificador de opciones con probabilidades calibradas por softmax sobre un subconjunto de posiciones.

## Capacidades

- Selección de opciones: `choice` devuelve la etiqueta elegida y un mapa de probabilidades sobre las opciones suministradas (2–255 opciones de texto).
- Evaluación binaria de criterio: `noul` devuelve la probabilidad de que un criterio verdadero se cumpla frente a uno falso.
- Puntuación ordinal: `score` devuelve el nivel esperado (base cero) dentro de una lista ordenada de criterios.
- Entrada de estado en texto plano o JSON.
- Decisión en un único forward pass, sin generación token a token ni salida JSON generada.
- Modo thinking desactivado de forma explícita.
- Rechazo determinista de entradas de más de 16.384 tokens, sin truncado silencioso.
- No soporta tool calling, function calling ni razonamiento multi-paso más allá de la decisión única.
- Capacidades multilingües: no disponibles (no declaradas).
- Sin visión ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el estado de la conversación y las acciones disponibles (reembolso, cierre, escalado), `choice` devuelve la acción con su distribución de probabilidad, lo que permite aplicar umbrales de confianza y derivar a revisión humana cuando la probabilidad máxima es baja.
- Moderación y triaje de contenido: `noul` evalúa si un texto cumple un criterio de política (por ejemplo, "requiere revisión manual") frente a su negación, con una probabilidad explícita en lugar de una respuesta generada.
- Evaluación automática de respuestas de modelos: `score` puntúa de forma ordinal si una respuesta cumple plenamente, parcialmente o no cumple una instrucción, útil en pipelines de evaluación de LLM donde se necesita una escala consistente.
- Clasificación de intención en asistentes conversacionales: con 2–255 etiquetas de intención y el historial como estado, el modelo selecciona la intención en un solo paso, reduciendo la latencia frente a la generación autoregresiva.
- Priorización de incidencias: `score` sobre una lista ordenada de severidades (baja, media, alta, crítica) a partir de la descripción del incidente, para alimentar sistemas de ticketing.
- Decisión de acciones en agentes: en un bucle de agente, `choice` puede seleccionar la siguiente herramienta o acción entre un conjunto acotado, siempre que la decisión no requiera razonamiento multi-paso generativo.
- Verificación de requisitos en documentación: `noul` comprueba si un documento cumple un criterio concreto (por ejemplo, "incluye cláusula de cancelación") con probabilidad asociada.

## Benchmarks y rendimiento

| Modelo | Correctas | Precision |
|---|---:|---:|
| Qwen4-35B-A3B-Decision-Model | 202/231 | 87,45% |

Evaluación local sobre el conjunto público completo JevBench de 231 casos, con thinking desactivado y sin entrenamiento. Cada caso usó un forward pass completo del modelo. Todos los outputs fueron válidos. Los casos probados tenían entre 2 y 6 opciones. Una respuesta difiere del head nativo en BF16 porque el FP32 resuelve de forma distinta un empate de logits redondeado. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el backbone de 114 GB en BF16 requiere al menos ~114 GB de VRAM; el head FP32 añade ~2,1 MB.
- GPU recomendadas: una GPU Blackwell de 96 GiB fue el entorno probado según la model card, junto con 128 GiB de RAM de host. Para el backbone de 114 GB en BF16 se necesita hardware de clase H100/H200/B200 o múltiples GPU.
- No cabe en GPU de consumo (RTX 4090, 24 GB) en BF16; requeriría cuantización del backbone, no documentada ni soportada por el cargador incluido.
- La tabla de embeddings de n-gramas completa permanece en memoria de CPU, por lo que se necesita RAM de host abundante.
- Opciones de despliegue: únicamente el cargador Python incluido (`qwen4_decision.Decider`); la model card advierte explícitamente de no usar `AutoModel.from_pretrained` sobre este repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; cada decisión implica un forward pass completo del modelo de 35B.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores de decisión sobre modelos MoE) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo selecciona entre opciones o devuelve probabilidades sobre criterios.
- El límite de 16.384 tokens es estricto: las entradas más largas se rechazan, no se truncan, lo que puede romper pipelines que esperan truncado automático.
- Requiere el cargador propio; usar `AutoModel.from_pretrained` sobre el repositorio no funciona.
- Depende de una revisión concreta de Transformers y de un commit fijado del modelo base; actualizaciones del backbone pueden invalidar el head.
- El repositorio pesa 2,1 MB pero la descarga real del backbone es de 114 GB, con requisitos de hardware de centro de datos.
- La evaluación se limita a 231 casos de JevBench con 2–6 opciones; no hay datos sobre robustez con 255 opciones ni sobre dominios fuera de ese conjunto.
- Sesgos conocidos: no documentados; hereda los del modelo base Qwen4, no evaluados aquí.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas fuera de la distribución de evaluación.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado.
- Licencia Apache-2.0 permite uso comercial, pero la atribución del modelo base Qwen debe conservarse según lo indicado en la model card.
- El modo thinking está desactivado de forma fija; no hay opción de activarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/novyn/Qwen4-35B-A3B-Decision-Model
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
