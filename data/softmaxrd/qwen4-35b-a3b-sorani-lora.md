# SoftMaxRD/Qwen4-35B-A3B-Sorani-LoRA

## Resumen

Qwen4-35B-A3B-Sorani-LoRA es un adaptador PEFT de tipo LoRA desarrollado por SoftMaxRD que mejora la escritura en kurdo central (sorani, código ISO `ckb`) sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer con arquitectura Mixture of Experts de 35.000 millones de parámetros totales y 3.000 millones activos por token. El adaptador no modifica los expertos del MoE, sino únicamente las proyecciones de atención y atención lineal, de modo que el modelo conserva tanto su velocidad de inferencia como sus capacidades originales en inglés y otras tareas.

El problema que aborda es concreto: los modelos multilingües de gran tamano suelen tener un rendimiento pobre en kurdo sorani, con vocabulario inventado, mezcla de palabras en inglés y uso incorrecto del alfabeto árabe en lugar de las letras sorani específicas (ک, ی, ە). El adaptador se entrena mediante preentrenamiento continuado sobre texto plano en sorani del dataset SoftMaxRD/kurdish-sorani-tier-c, con un rank de 64 y aproximadamente 57 millones de parámetros entrenables (228 MB en bf16).

La relevancia actual reside en que demuestra una mejora sustancial en la calidad del idioma (de 3,2 a 6,4 sobre 10 en una evaluación ciega) sin degradar el conocimiento factual ni la comprensión lectora en inglés, con una huella de almacenamiento mínima y compatible con llama.cpp, Transformers y vLLM. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 80.609.280 (adaptador); 35.000 millones en el modelo base |
| Parametros activos | 3.000 millones en el modelo base (MoE); ~57 millones entrenables en el adaptador |
| Longitud de contexto | no disponible (heredada del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | bf16 (adaptador); GGUF F16 para llama.cpp; el base admite UD-Q4_K_M, NVFP4 y otras tras el merge |
| Idiomas soportados | ckb (kurdo central/sorani, escritura árabe), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 64 y alpha 64 en bf16, aplicado exclusivamente a las proyecciones de atención y atención lineal del modelo base: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z` y `out_proj`. Los expertos del MoE quedan intactos, lo que preserva el coste computacional y las capacidades originales del modelo. El entrenamiento consistió en preentrenamiento continuado sobre texto plano en sorani del split `cpt_sorani` del dataset SoftMaxRD/kurdish-sorani-tier-c, con una pérdida de entrenamiento que descendió de 1,99 a aproximadamente 1,44.

El entrenamiento se realizó con Unsloth 2026.12.4, Transformers 5.26.0 y PEFT 0.22.0. Para llama.cpp, el adaptador se fusiona de forma que `in_proj_qkv` e `in_proj_z` se combinan en el tensor `attn_qkv_gate`, coincidiendo con la representación del modelo base en ese motor. La fuerza de merge óptima reportada es 1,0; con 0,5 la mejora en sorani es menor. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto y conversación multi-turno en kurdo sorani e inglés.
- Escritura mejorada en sorani: vocabulario y gramática más naturales, reducción de palabras inventadas o prestadas del inglés.
- Uso correcto del alfabeto sorani (ک, ی, ە) frente a letras exclusivamente árabes (ك, ي, ة): la tasa de error cae del 0,28 % al 0,00 %.
- Reducción de mezcla de palabras en inglés dentro de texto sorani: de 26 a 9 ocurrencias en la misma batería de respuestas.
- Conservación de conocimiento factual y comprensión lectora (sin cambios significativos respecto al base).
- Conservación del rendimiento en inglés (Belebele eng_Latn: 94,6 % → 94,9 %).
- Soporte de tool calling y function calling, agentes y razonamiento multi-paso: heredado del modelo base Qwen4-35B-A3B (no verificado de forma específica por el autor del adaptador).
- Compatibilidad con llama.cpp mediante LoRA GGUF, con Transformers + PEFT y con vLLM tras el merge.
- No entrena ni mejora kurmanji (badini).

## Casos de uso

- Atención al cliente en kurdo sorani: el adaptador permite respuestas naturales y gramaticalmente correctas en sorani sobre el modelo base, adecuado para organizaciones que atienden a población kurda en Iraq o la diáspora, con contexto largo heredado del base.
- Redacción de contenido editorial en sorani: generación de artículos, resúmenes y textos divulgativos con vocabulario sorani real en lugar de calcos del árabe o del inglés, reduciendo la carga de corrección posterior.
- Traducción y localización de productos: adaptación de interfaces, documentación y material de marketing al sorani con menor tasa de mezcla de inglés, gracias a la mejora medida en escritura.
- Asistencia educativa en sorani: generación de explicaciones y material de apoyo en materias como física, química, biología, matemáticas, historia y literatura kurda, donde el adaptador mejora la calidad lingüística de forma consistente (de 2,5 a 6,0 en física, de 3 a 7 en literatura kurda).
- Moderación y análisis de texto en sorani: clasificación y resumen de contenido en kurdo central con mejor comprensión del idioma, manteniendo la comprensión lectora del base (Belebele ckb_Arab: 80,1 % → 79,9 %).
- Despliegue en producción con llama.cpp: integración del LoRA GGUF F16 sobre el base UD-Q4_K_M con `llama-server --lora`, permitiendo servir el modelo cuantizado en infraestructura modesta sin reentrenar ni fusionar pesos.
- Investigación lingüística sobre kurdo central: evaluación de la calidad generativa en sorani con un adaptador de bajo coste (228 MB) que no altera el conocimiento del modelo base.

## Benchmarks y rendimiento

Evaluación del autor con el mismo modelo base (UD-Q4_K_M GGUF en llama.cpp) con el adaptador desactivado y activado, decodificación greedy y sin modo de razonamiento. Fecha: 2026-12-12.

| Prueba | Base | + LoRA sorani |
|---|---|---|
| Calidad del idioma sorani (escala 0–10, 12 preguntas, evaluación ciega) | 3,2 | 6,4 |
| Contenido correcto y completo (0–10) | 5,4 | 6,3 |
| Mejor respuesta en comparación directa | 1 de 12 | 11 de 12 |
| Cuestionario escolar sorani, 64 preguntas de opción múltiple | 87,5 % | 85,9 % |
| Belebele lectura, sorani (ckb_Arab, 900 preguntas) | 80,1 % | 79,9 % |
| Belebele lectura, inglés (eng_Latn, 900 preguntas) | 94,6 % | 94,9 % |
| Palabras con letras solo árabes (ك ي ة) | 0,28 % | 0,00 % |
| Palabras en inglés mezcladas en texto sorani | 26 | 9 |

Desglose de calidad lingüística por materia (base → LoRA): física 2,5 → 6,0; química 4 → 6; biología 2 → 5,5; matemáticas 5 → 6,5; historia 3 → 6,5; geografía 2 → 7; literatura kurda 3 → 7; general 5 → 8.

## Requisitos de hardware

- El adaptador en sí ocupa 228 MB en bf16 (repo de 0,4 GB), por lo que el requisito real lo determina el modelo base Qwen4-35B-A3B.
- Para el base MoE de 35B totales y 3B activos, la VRAM estimada depende de la cuantización: en Q4_K_M puede caber en GPUs de 24 GB (RTX 4090, A10G, L4) con contexto moderado; en bf16 requiere varias GPUs de 80 GB (A100/H100) o un H200.
- En consumer GPU: viable en RTX 4090 (24 GB) con cuantización Q4_K_M y contexto reducido; en GPUs de 16 GB no es recomendable para el base completo.
- Opciones de despliegue: llama.cpp (`llama-server -m  --lora sorani-lora-qwen4-35b-a3b-f16.gguf --jinja`), Transformers + PEFT, vLLM tras `merge_and_unload()` y cuantización posterior (GGUF, NVFP4).
- Latencia y throughput: no disponibles. Al no modificar los expertos del MoE, el adaptador no introduce coste adicional apreciable en inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sorani-LoRA | LoRA sobre MoE | 35B totales / 3B activos (80,6M adaptador) | no disponible | Apache 2.0 | Mejora específica en sorani; conserva inglés y conocimiento |
| Qwen/Qwen4-35B-A3B (base) | MoE | 35B totales / 3B activos | no disponible | Apache 2.0 | Referencia sin adaptador; calidad sorani 3,2/10 |
| Otros adaptadores LoRA para kurdo sorani | LoRA | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificables en la información proporcionada |

## Limitaciones y advertencias

- La calidad en sorani mejora pero no es perfecta: 6,4 sobre 10 en la evaluación ciega del autor; pueden persistir errores de vocabulario y gramática en textos importantes.
- El adaptador no corrige hechos erróneos: en las pruebas, tanto el base como el adaptador inventaron datos sobre el poeta Goran.
- El entrenamiento se basa en prosa plana en sorani; no anade conocimiento nuevo ni actualiza información factual.
- Solo se ha probado en sorani con escritura árabe; no se entrenó para kurmanji (badini) ni para otras variedades kurdas.
- Riesgo de alucinación inherente al modelo base, no mitigado por el adaptador.
- Sesgos: no se documentan sesgos específicos en la información disponible; se heredan los del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento.
- El adaptador para llama.cpp requiere la fusión específica de `in_proj_qkv` e `in_proj_z` en `attn_qkv_gate`; usar el fichero GGUF con otro formato de base puede fallar.
- Para vLLM es necesario fusionar (`merge_and_unload()`) y cuantizar el modelo resultante; el adaptador PEFT no se sirve directamente en todos los motores.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/SoftMaxRD/Qwen4-35B-A3B-Sorani-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/SoftMaxRD/kurdish-sorani-tier-c
- Dataset Belebele (evaluación): https://huggingface.co/datasets/facebook/belebele
- Carpeta de evaluación del autor: https://huggingface.co/SoftMaxRD/Qwen4-35B-A3B-Sorani-LoRA/tree/main/eval
