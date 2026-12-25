# SZLHOLDINGS/SZL-Khipu-1.5B-abstain

## Resumen
SZL-Khipu-1.5B-abstain es un adaptador publicado por SZLHOLDINGS sobre `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, un modelo derivado de la familia Qwen2.5 de 1.5B parámetros en su variante instructiva cuantizada a 4 bits. El repo se distribuye con pesos en safetensors y GGUF y está etiquetado como `llama.cpp`, además de las etiquetas propias del autor `szl-kind:adapter` y `szl-audit:2026-12-21`. El problema que aborda es acotado y poco común: el entrenamiento de comportamientos de "abstention" (abstenerse de responder cuando la información no está fundamentada) y de grounding sobre planes/instrucciones, medidos con tres evaluaciones internas del propio autor.

Su relevancia ahora es más metodológica que de rendimiento: el autor publica una "evidence lattice" explícita que distingue qué evidencias existen (licencia, base, entrenamiento, evaluación, firma) y cuáles no (benchmarks estándar "NOT RUN", held-out desconocido, gap en GitHub). Las métricas declaradas son internas y de muestra muy pequeña: 11/11 en validación de planes, 4/5 en grounding y 3/6 en abstención, todas sin verificación externa (`verified: false`). El modelo se declara solo en inglés (`en`) y Apache-2.0.

Se trata, por tanto, de un artefacto de investigación pequeño (1.5B) orientado a experimentar con comportamiento de abstención y anclaje factual en un modelo consumer-grade, no de un modelo generalista listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5-1.5B-Instruct); el repo se distribuye como adaptador (`szl-kind:adapter`), arquitectura base no detallada en la información disponible |
| Parametros totales | 1.5B nominales según nombre del repo; recuento de parámetros sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no se declara en la información proporcionada) |
| Tipos de cuantizacion | Base cuantizada a 4 bits (bnb-4bit en el modelo base); el repo incluye GGUF, niveles concretos no disponibles |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors y GGUF (librería declarada: `llama.cpp`) |

## Arquitectura y entrenamiento
El modelo parte de `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, es decir, la variante instructiva de Qwen2.5 con 1.5B parámetros cuantizada a 4 bits mediante bitsandbytes y preparada por Unsloth. Sobre esa base se publica un adaptador de tipo LoRA (etiqueta `szl-kind:adapter`), lo que implica que el repo aporta pesos diferenciales y conversiones a GGUF para ejecución con `llama.cpp`, no un modelo reentrenado desde cero.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO; la relación exacta entre adaptador y base aparece como `UNKNOWN` en la propia card del autor. La innovación declarada es el objetivo de entrenamiento: un comportamiento de abstención y de anclaje ("grounding") evaluado con tres conjuntos propios (`szl-plan-valid`, `szl-grounding`, `szl-abstention`) y recibos firmados (`eval_receipt.signed.json`, `training_receipt.signed.json`) con verificación de firma `VERIFIED_SIG`.

## Capacidades
- Generación de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Validación y generación de planes: el autor reporta 11/11 en `plan valid`.
- Grounding: anclaje de respuestas a información de contexto, con 4/5 reportado.
- Abstención: capacidad de declinar responder cuando falta fundamento, con 3/6 reportado.
- Compatible con endpoints (`endpoints_compatible`) y con el runtime `llama.cpp` para inferencia local.
- Elección de planes versus abstención: la card menciona explícitamente "Khipu stays gated and unpromoted while its restricted abstention condition is unresolved", lo que sugiere una política de compuerta restrictiva sobre cuándo decidir.
- No se reportan capacidades de visión, audio, tool calling, function calling ni modo de razonamiento explícito; no disponibles en la información proporcionada.
- Multilingüismo: limitado a inglés según el campo `language`.

## Casos de uso
- Validación de planes generados por otros agentes: usar el modelo como verificador barato (1.5B, cuantizado a 4 bits) que comprueba si un plan propuesto es estructuralmente válido antes de ejecutarlo, aprovechando el 11/11 reportado en `szl-plan-valid`.
- Filtro de abstención en pipelines RAG: colocar el modelo como segunda capa que decide si una respuesta candidata está suficientemente anclada en el contexto recuperado, y forzar abstención cuando no lo esté; el 4/5 en grounding y 3/6 en abstención permiten calibrarlo como señal, no como decisión final.
- Guardarraíl en asistentes de atención al cliente: intercalar el modelo para detectar preguntas fuera de cobertura y responder con una negativa explícita en lugar de alucinar; su tamaño permite ejecutarlo en paralelo con el modelo principal sin coste significativo.
- Clasificación de consultas "responder / no responder" en entornos con corpus cerrado: en un buscador interno, el modelo etiqueta qué consultas tienen base documental suficiente antes de invocar al generador grande.
- Experimentación en investigación sobre calibración y abstención: por sus recibos firmados y la evidencia declarada explícitamente, es útil como caso de estudio reproducible sobre cómo documentar evaluación de modelos pequeños.
- Inferencia local en portátiles o CPU: al estar en GGUF y con 1.5B de parámetros, permite prototipar los flujos anteriores en máquinas sin GPU dedicada usando `llama.cpp`.
- Evaluación comparativa de adaptadores: usar la estructura de recibos y la "evidence lattice" como plantilla para auditar otros adaptadores propios antes de promocionarlos.

## Benchmarks y rendimiento
Resultados declarados por el autor (modelo pequeño, muestra muy reducida, `verified: false`):

| Tarea | Dataset | Metrica | Resultado | Verificado |
|---|---|---|---|---|
| Plan valid | SZL plan valid (n=11) | pass_rate | 1.0 (11/11) | false |
| Grounding | SZL grounding (n=5) | pass_rate | 0.8 (4/5) | false |
| Abstention | SZL abstention (n=6) | pass_rate | 0.5 (3/6) | false |

La card del autor indica explícitamente `standard_benchmarks: NOT_RUN` y `STD BENCH: NOT_RUN`. No hay datos de MMLU, HumanEval, GSM8K ni equivalentes en la información proporcionada. Tamaños de muestra de 5, 6 y 11 casos no permiten inferencias estadísticamente significativas.

## Requisitos de hardware
- VRAM estimada: para un modelo de 1.5B en 4 bits, aproximadamente 1-1.5 GB de pesos más overhead de contexto; el repo ocupa 3.2 GB en disco al incluir safetensors del adaptador y ficheros GGUF. La estimación exacta depende del nivel GGUF elegido, no disponible.
- GPU recomendadas: no se especifican en la información proporcionada; por tamaño, cabe holgadamente en cualquier GPU consumer.
- Compatible con GPU consumer: sí, cualquier GPU moderna (por ejemplo, las de 8 GB o más permiten además contextos largos).
- Opciones de despliegue: `llama.cpp` (librería declarada), GGUF vía `llama-cli`/`llama-server`, Ollama y otros runtimes compatibles; el repo está marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Khipu-1.5B-abstain | 1.5B (adaptador) | No disponible | Solo tres evaluaciones internas (n≤11), no verificadas | Apache-2.0 | Hugging Face, público |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | No disponible en esta ficha | Benchmarks oficiales del fabricante no recogidos aquí | Apache-2.0 | Hugging Face |
| unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit | 1.5B (4 bits) | Igual que la base | No disponible | Apache-2.0 | Hugging Face |
| Otros adaptadores de abstención/grounding | No disponible | — | No disponible | — | — |

La comparativa directa con alternativas de la misma tarea (abstención y grounding en modelos de 1.5B) no está disponible: no se han encontrado modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Tamaño de evaluación insuficiente: las métricas se basan en 5, 6 y 11 ejemplos; el 3/6 en abstención indica una fiabilidad moderada (50%) y no es generalizable.
- Metodología no estándar: no se han ejecutado benchmarks estándar (`NOT_RUN`), por lo que no es comparable con el resto del ecosistema.
- Verificación: `held-out: UNKNOWN`, `github: GAP` (repositorio nombrado sin commit enlazado) y las métricas figuran como no verificadas.
- Requisitos de confianza: la firma del recibo `eval_receipt.signed.json` verifica contra la clave embebida, pero la `keyId` no está emparejada con un registro público de claves SZL.
- Sesgos: no se han publicado análisis de sesgos; por ser un modelo en inglés y derivado de Qwen2.5, hereda los sesgos de la base sin ajuste documentado.
- Riesgo de alucinación: presente, como en cualquier modelo de 1.5B; la abstención solo funciona en la mitad de los casos evaluados.
- Idiomas: solo inglés declarado; uso en español no está soportado ni evaluado.
- Licencia: Apache-2.0 permite uso comercial, pero el autor indica que el modelo "stays gated and unpromoted" por una condición restrictiva de abstención no resuelta, por lo que no debe tratarse como línea base promocionada.
- Uso de producción: los recibos de evaluación no son verificables externamente y el adaptador no declara la relación exacta con la base; requieren revisión propia antes de cualquier despliegue.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-abstain
- Revisión concreta del repo (recibos y evaluaciones): https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-abstain/tree/7d587d6875251a3cf206148d6197202dbe74d442
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Origen GitHub declarado: `szl-holdings/szl-atelier` (sin commit enlazado; URL no disponible en la información proporcionada)
- Banner del modelo: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-abstain/resolve/main/assets/banner.svg
