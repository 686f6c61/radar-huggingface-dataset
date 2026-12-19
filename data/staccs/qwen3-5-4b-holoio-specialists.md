# staccs/Qwen3.5-4B-HoloIO-Specialists

## Resumen

Qwen3.5-4B-HoloIO-Specialists es una colección de 18 adaptadores LoRA de rango 8, entrenados sobre el modelo base Qwen/Qwen3.5-4B, publicada por el usuario staccs en Hugging Face. Cada adaptador está especializado en una categoría concreta (razonamiento, código, salida estructurada, seguridad, legal, finanzas, etc.) y se distribuye en el formato propietario HoloIO `.a`/`.b` (safetensors crudos), acompañado de un manifiesto JSON por categoría y un fichero `specialist_speedrun.json` con los resultados de evaluación.

El artefacto no es un modelo completo, sino un conjunto de adaptadores de ~47,6 MB cada uno (unos 0,9 GB en total en el repositorio) pensados para ser cargados dinámicamente por un servidor compatible con HoloIO. Su relevancia radica en la propuesta de "especialistas" ligeros que se activan por tarea sobre un mismo modelo base de 4B, con un coste de almacenamiento y entrenamiento muy reducido (220 pasos, batch 4, learning rate 2e-4, semilla 8401).

La evaluación publicada es autoinformada, con `canonical_claims: false` y sin verificación independiente: sobre 60 prompts sintéticos por categoría, la precisión media tras aplicar el adaptador es de 0,9204, con 12 de las 18 categorías en 1,0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (rango 8, alpha 16, escala 2,0) sobre el modelo base Qwen/Qwen3.5-4B; la arquitectura del base no se detalla en la información disponible |
| Parametros totales | No disponible para el modelo base; cada adaptador ocupa 47.610.320 bytes en disco |
| Parametros activos | No aplica (no es MoE; son adaptadores LoRA sobre un transformer denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors crudos, sin cuantización declarada) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (repositorio) y Apache-2.0 (modelo base); el usuario debe cumplir ambas |
| Formato de pesos | Safetensors crudos en formato HoloIO `.a`/`.b` (no son directorios PEFT estándar); manifiestos JSON por categoría |

## Arquitectura y entrenamiento

El artefacto consiste en 18 adaptadores LoRA de rango 8 con alpha 16 y escala 2,0, entrenados sobre Qwen/Qwen3.5-4B. El entrenamiento se realizó el 19 de diciembre de 2026 en un pod con una NVIDIA L40S, usando el harness `train_hfindex_specialists.py` de HoloIO. Los hiperparámetros declarados son: 220 pasos, tamaño de batch 4, learning rate 0,0002, 260 ejemplos de entrenamiento (`train_n`) y 60 de evaluación (`eval_n`), semilla 8401.

No se detalla la composición del dataset de entrenamiento, el número total de tokens vistos ni si se aplicaron técnicas de alineación como RLHF o DPO. La innovación técnica destacable es el formato de distribución: los adaptadores se empaquetan como safetensors crudos con sufijos `.a`/`.b` que un servidor HoloIO-compatible debe interpretar, en lugar de seguir la convención estándar de PEFT. Cada adaptador incluye un manifiesto JSON con su `adapter_sha256`, y el autor declara que los hashes LFS de los ficheros de pesos coinciden con los del manifiesto, verificado vía la API de Hugging Face.

## Capacidades

- Generación de texto y razonamiento en tareas de decisión (`reasoning-decision`, 0,9667 de precisión en la evaluación autoinformada).
- Generación de código (`coding`, 0,8167).
- Salida estructurada y formatos estrictos (`structured-output`, 1,0).
- Conocimiento científico-médico (`science-medical`, 0,7) y legal (`legal`, 1,0).
- Seguridad (`security`, 1,0), criptografía (`crypto`, 0,3, la categoría más débil) y finanzas (`finance`, 0,9).
- Orquestación de agentes (`agent-harness`, 1,0) y citación de conocimiento (`knowledge-citation`, 1,0).
- Investigación sobre alineación (`alignment-research`, 1,0), estilo creativo (`creative-style`, 1,0), multimodal (`multimodal`, 1,0), recuperación/embeddings (`retrieval-embedding`, 0,8833), corrección de lenguaje (`language-fix`, 1,0), diálogo asistencial (`dialogue-care`, 1,0) y marketing/SEO (`marketing-seo`, 1,0).
- Las etiquetas think del modelo base Qwen3.5-4B aparecen en el chat template por defecto y provocan que el base emita un preámbulo "Thinking Process:" que el harness de evaluación no puntúa; los adaptadores parecen suprimir o reconducir ese comportamiento en las microtareas evaluadas.
- No se documenta soporte explícito de tool calling, function calling ni capacidades de visión o audio más allá de la etiqueta de categoría `multimodal`.

## Casos de uso

- Enrutado por especialista en pipelines de agentes: un orquestador HoloIO puede cargar el adaptador de la categoría adecuada (por ejemplo, `agent-harness` o `structured-output`) según la tarea, evitando mantener 18 modelos completos en memoria y reduciendo el coste a ~47,6 MB por adaptador.
- Generación de salida estructurada en integraciones de API: el adaptador `structured-output` alcanza 60/60 en exact match sobre microtareas deterministas, lo que lo hace adecuado para respuestas con formato fijo (JSON, campos tabulares) en pipelines de extracción.
- Asistencia legal y financiera de dominio acotado: los adaptadores `legal` (1,0) y `finance` (0,9) pueden emplearse en tareas de clasificación o respuesta exacta sobre consultas de dominio, siempre que se validen con datos propios antes de producción.
- Soporte de diálogo asistencial: el adaptador `dialogue-care` (1,0) está orientado a conversaciones de atención al usuario con formato de respuesta controlado, útil en flujos de triaje o FAQ.
- Investigación en alineación y evaluación de especialistas: el adaptador `alignment-research` (1,0) y el fichero `specialist_speedrun.json` permiten reproducir el harness de evaluación y comparar la adquisición de familias de tareas entre adaptadores.
- Marketing y SEO automatizado: el adaptador `marketing-seo` (1,0) puede generar respuestas de formato exacto para tareas de metadatos, títulos o clasificación de contenidos.
- Recuperación y embeddings: el adaptador `retrieval-embedding` (0,8833) sirve para tareas de emparejamiento o recuperación sobre microtareas deterministas, aunque su precisión es inferior a la de otras categorías.

## Benchmarks y rendimiento

Evaluación autoinformada del autor (`canonical_claims: false`), 60 prompts retenidos por categoría, decodificación greedy, exact match en la primera línea, `max_new_tokens=24`:

| Categoria | Base acc | After acc | After ok/n |
|---|---:|---:|---:|
| reasoning-decision | 0,0 | 0,9667 | 58/60 |
| coding | 0,0 | 0,8167 | 49/60 |
| structured-output | 0,0 | 1,0 | 60/60 |
| science-medical | 0,0 | 0,7 | 42/60 |
| security | 0,0 | 1,0 | 60/60 |
| language | 0,0 | 1,0 | 60/60 |
| crypto | 0,0 | 0,3 | 18/60 |
| finance | 0,0 | 0,9 | 54/60 |
| agent-harness | 0,0 | 1,0 | 60/60 |
| knowledge-citation | 0,0 | 1,0 | 60/60 |
| alignment-research | 0,0 | 1,0 | 60/60 |
| creative-style | 0,0 | 1,0 | 60/60 |
| legal | 0,0 | 1,0 | 60/60 |
| multimodal | 0,0 | 1,0 | 60/60 |
| retrieval-embedding | 0,0 | 0,8833 | 53/60 |
| language-fix | 0,0 | 1,0 | 60/60 |
| dialogue-care | 0,0 | 1,0 | 60/60 |
| marketing-seo | 0,0 | 1,0 | 60/60 |

Media tras aplicar el adaptador: 0,9204; 12 de 18 categorías en 1,0. La precisión base de 0,0 en todas las categorías se debe a que el modelo base emite un preámbulo "Thinking Process:" bajo el chat template por defecto y el harness de exact match usa `max_new_tokens=24`; el autor advierte que esto no implica que el base carezca de conocimiento latente. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; cada adaptador LoRA ocupa 47.610.320 bytes (~45,4 MiB) y se suma a la huella del modelo base Qwen3.5-4B, cuyo tamaño en VRAM no se detalla en la información proporcionada.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA L40S; no se especifican GPU recomendadas para inferencia.
- Cabe en GPU consumer: no disponible (depende del modelo base de 4B y de la cuantización elegida, no documentada).
- Opciones de despliegue: requiere un servidor HoloIO-compatible que entienda el payload safetensors `.a`/`.b`; no son directorios PEFT estándar, por lo que vLLM, llama.cpp, Ollama o TGI no se mencionan como soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-HoloIO-Specialists | Adaptadores LoRA rango 8 sobre base 4B | No disponible | 0,9204 media autoinformada en 18 categorías | Apache-2.0 | Hugging Face, formato HoloIO `.a`/`.b` |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 0,0 en el harness del autor por el preámbulo think | Apache-2.0 | Hugging Face, pesos estándar |
| Adaptadores PEFT estándar sobre Qwen3.5-4B | LoRA variable | No disponible | No disponible | Según autor | Hugging Face, formato PEFT |

No se dispone de datos de otros modelos comparables en la información proporcionada; la comparativa se limita al modelo base y a la categoría genérica de adaptadores PEFT.

## Limitaciones y advertencias

- Evaluación autoinformada con `canonical_claims: false`; ningún verificador independiente ha reproducido los números.
- Las tareas son microtareas sintéticas y deterministas de las mismas familias usadas en entrenamiento; miden adquisición de familia de tarea y cumplimiento de formato, no razonamiento amplio, calidad abierta ni seguridad.
- La precisión base de 0,0 en todas las categorías es un artefacto del harness (`max_new_tokens=24` y preámbulo "Thinking Process:"), no una medida de la capacidad real del base.
- n pequeño por categoría (60); la siguiente capa de evaluación es un banco de pruebas pre-registrado en el dataset companion https://huggingface.co/datasets/staccs/arrow-specialists-proof.
- La carga de adaptadores exige un servidor HoloIO-compatible que entienda el payload safetensors `.a`/`.b`; no son directorios PEFT estándar.
- Licencia Apache-2.0 para el repositorio y Apache-2.0 para el modelo base; el usuario debe cumplir ambas.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Categorías con rendimiento bajo: `crypto` (0,3) y `science-medical` (0,7), que no deberían usarse en producción sin validación adicional.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide evaluar su idoneidad multilingüe o para contextos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.5-4B-HoloIO-Specialists
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset companion de pruebas: https://huggingface.co/datasets/staccs/arrow-specialists-proof
