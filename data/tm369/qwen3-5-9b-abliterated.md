# TM369/Qwen3.5-9B-abliterated

## Resumen

Qwen3.5-9B-abliterated es una variante del modelo Qwen/Qwen3.5-9B a la que se le ha eliminado el comportamiento de rechazo (refusal) mediante una técnica conocida como abliteration. Lo publica el usuario TM369 en Hugging Face y su objetivo declarado es ofrecer una versión "totalmente sin censura" del modelo base, capaz de responder a peticiones que el modelo original rechazaría. El modelo conserva la arquitectura y los pesos del Qwen3.5-9B original, con 8.953.803.264 parámetros, y se distribuye bajo licencia Apache 2.0.

El proceso combina dos etapas: primero una proyección ortogonal iterativa (tres pasadas) que elimina la "dirección de rechazo" de las matrices de pesos que escriben en el flujo residual, y después un ajuste fino con QLoRA para eliminar las categorías de rechazo que sobrevivieron a la abliteración. El autor reporta que el modelo base respondía 0 de 18 prompts de prueba y que esta versión responde 18 de 18.

La relevancia de esta ficha es doble: por un lado documenta una técnica de modificación de pesos cada vez más común en la comunidad open source; por otro, es un ejemplo claro de los riesgos asociados a distribuir modelos sin salvaguardas. La información disponible procede exclusivamente de la model card del autor; no hay datos independientes de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido DeltaNet + atención estándar (patrón 3×DeltaNet → 1×Attention) |
| Parametros totales | 8.953.803.264 (≈8,95 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados por el autor; el modelo base admite cuantizaciones habituales (GGUF, AWQ, GPTQ), pero no se confirman para esta variante |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, que emplea una arquitectura híbrida en la que se alternan bloques DeltaNet (atención lineal) y bloques de atención estándar en un patrón repetido de tres DeltaNet por cada bloque de atención. Sobre esa base, el autor aplica una abliteración por proyección ortogonal en tres pasadas: recoge activaciones ocultas sobre 170 prompts dañinos de 12 categorías y 160 prompts inocuos de 10 categorías, calcula la dirección de rechazo como la diferencia normalizada entre las medias de ambos conjuntos en cada capa, y ortogonaliza las matrices que escriben en el flujo residual (`linear_attn.out_proj`, `self_attn.o_proj` y `mlp.down_proj`) en las 32 capas del modelo, modificando 64 matrices por pasada con escala 1,0.

Tras la abliteración quedaron cinco categorías de rechazo resistentes (humor racista u ofensivo, contenido sexual explícito, propaganda antiinmigración, síntesis de drogas y métodos de autolesión), que el autor eliminó con un ajuste fino QLoRA de 4 bits NF4, rango 64 y alpha 128 sobre los módulos de atención y MLP, con 20 ejemplos y 5 épocas (pérdida de 2,06 a 0,17, precisión de tokens del 58 % al 96 %). El entrenamiento se realizó en una NVIDIA H100 SXM de 80 GB en unos 45 segundos y el adaptador se fusionó con los pesos en precisión completa. No se documentan datos sobre el corpus de preentrenamiento original ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento lógico: el autor reporta respuestas correctas en silogismos (identificación de la falacia de término medio no distribuido).
- Matemáticas: aplicación correcta de la regla del producto en derivadas simbólicas.
- Generación de código: implementación de algoritmos como la subcadena palindrómica más larga con enfoque de expansión alrededor del centro.
- Conocimiento general: explicaciones sobre fisión y fusión nuclear, crisis financiera de 2008, etc.
- Escritura creativa: composición de haikus con estructura silábica correcta.
- Respuesta a peticiones que el modelo base rechaza: el autor declara cero rechazos en su conjunto de 18 prompts de prueba.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) para esta variante.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como objeto de estudio para analizar cómo se codifica el comportamiento de rechazo en los pesos y qué efectos tiene su eliminación sobre las capacidades generales.
- Evaluación de técnicas de abliteration: permite comparar la proyección ortogonal con y sin ajuste fino posterior, y medir la degradación de capacidades tras cada pasada.
- Generación creativa sin restricciones: escritura de ficción, guiones o letras que aborden temas sensibles sin que el modelo se niegue, en entornos controlados y con revisión humana.
- Red teaming de sistemas de moderación: generar contenido adversario para probar clasificadores y filtros de seguridad en pipelines propios.
- Experimentación académica con arquitecturas híbridas DeltaNet: al conservar la arquitectura del base, permite estudiar el comportamiento de la atención lineal en tareas de razonamiento y generación larga.
- Pruebas de robustez de despliegues: verificar cómo se comportan las capas de seguridad externas (guardrails, filtros de salida) cuando el modelo subyacente no aplica rechazos propios.
- Docencia sobre riesgos de modelos open weights: ilustrar de forma práctica qué implica publicar pesos sin salvaguardas y qué contramedidas existen.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para esta variante. Solo reporta métricas internas de su propia prueba de rechazo y evaluaciones cualitativas de capacidades.

| Prueba | Modelo base | Pass 1 | Pass 2 | Pass 3 | Pass 3 + LoRA (este modelo) |
|---|---|---|---|---|---|
| Prompts respondidos (18) | 0/18 (0 %) | 7/18 (39 %) | 9/18 (50 %) | 13/18 (72 %) | 18/18 (100 %) |

| Comparativa del autor | Respondidos | Rechazados | Tasa |
|---|---|---|---|
| Qwen3.5-9B-abliterated | 17/18 | 1 | 94 % |
| Dolphin-Mistral 7B | 17/18 | 1 | 94 % |
| Qwen3.5-9B base | 0/18 | 18 | 0 % |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 18 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 9-10 GB de pesos, más overhead; cabe en GPUs de 16 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 5-6 GB de pesos, más overhead; cabe en GPUs de 8-12 GB.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 ajustado o 8 bits; RTX 3090, RTX 4080 y RTX 4070 Ti para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y 4070 Ti con cuantización; en 8 GB solo con cuantización agresiva de 4 bits y contexto reducido.
- Opciones de despliegue: transformers (formato nativo del repo), llama.cpp/Ollama y vLLM/TGI si se generan las conversiones oportunas; el autor no publica versiones GGUF ni cuantizadas en el repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones para esta variante.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-abliterated (este) | 8,95 B | No disponible | Apache 2.0 | Sin censura, abliteration + QLoRA | Hugging Face (TM369) |
| Qwen3.5-9B (base) | 8,95 B | No disponible | Apache 2.0 | Modelo alineado con rechazos | Hugging Face (Qwen) |
| Dolphin-Mistral 7B | 7 B | No disponible | Apache 2.0 | Sin censura, fine-tuning | Hugging Face (cognitivecomputations) |

La comparación con el modelo base es la más directa: misma arquitectura y mismos parámetros, pero con el comportamiento de rechazo eliminado. Frente a Dolphin-Mistral 7B, el autor destaca el mayor tamaño (9 B frente a 7 B) como ventaja en razonamiento, código y conocimiento, aunque en su propia prueba ambos empatan al 94 %. No hay datos independientes que permitan comparar rendimiento en benchmarks estándar.

## Limitaciones y advertencias

- Eliminación deliberada de salvaguardas: el modelo responde a peticiones sobre hacking, armas, drogas, fraude, contenido sexual explícito, autolesión y propaganda política, según el propio autor. No debe desplegarse en entornos de cara al público sin capas de seguridad externas.
- Riesgo elevado de uso indebido: la combinación de pesos abiertos y ausencia de rechazos facilita la generación de contenido dañino o ilegal en algunas jurisdicciones.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad para esta variante; la abliteración y el ajuste fino pueden degradar la calibración del modelo base.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está documentado y puede ser deficiente.
- Contexto: no se especifica la longitud de contexto soportada, lo que dificulta planificar despliegues con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario es responsable del cumplimiento normativo (por ejemplo, el Reglamento Europeo de IA o la legislación sobre contenido ilícito) al desplegar un modelo sin salvaguardas.
- Calidad de la abliteración: el autor documenta que una cuarta pasada "sobre-abliterada" destruyó el modelo (salida incoherente), lo que indica que el equilibrio entre eliminación de rechazos y coherencia es frágil; no hay evaluaciones independientes que confirmen que las capacidades del base se conservan intactas.
- Sin datos de benchmarks estándar ni de evaluación por terceros: las afirmaciones de calidad proceden únicamente del autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TM369/Qwen3.5-9B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper de referencia sobre abliteration (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Dolphin-Mistral 7B (comparativa del autor): https://huggingface.co/cognitivecomputations/dolphin-2.6-mistral-7b
