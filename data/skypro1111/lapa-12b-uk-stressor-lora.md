# skypro1111/lapa-12b-uk-stressor-lora

## Resumen

Lapa-12B Ukrainian Lexical Stress Teacher (v16) es un adaptador LoRA acompañado de una cabeza personalizada (`VowelStressHead`) que predice la posición del acento léxico en palabras ucranianas, desarrollado por el usuario skypro1111 sobre el modelo base `lapa-llm/lapa-12b-pt` (arquitectura Gemma 3 de 12B parámetros). El problema que resuelve es la desambiguación de homógrafos y la acentuación correcta en contextos discursivos donde la palabra discriminante puede aparecer antes o después del homógrafo, algo crítico para síntesis de voz (TTS) en ucraniano.

La innovación principal consiste en convertir el decodificador causal Gemma 3 en un codificador bidireccional completo mediante desenmascaramiento de atención estilo LLM2Vec en las 48 capas de texto, lo que permite que el modelo "vea" tanto contexto a la izquierda como a la derecha. El repositorio solo contiene los pesos del adaptador y la cabeza (~276 MB) en lugar de los 24 GB del modelo base.

El modelo está marcado como **archivado (legacy v16)** por el propio autor, que recomienda las versiones v22 de los modelos `modern-liberta-large-uk-stressor` y `roberta-wechsel-large-uk-stressor` (con hasta +5 puntos porcentuales en UK-StressBench v1.0.2). Se conserva únicamente por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional (Gemma 3 12B adaptado con desenmascaramiento de atención estilo LLM2Vec) + LoRA + cabeza `VowelStressHead` |
| Parametros totales | ~276 MB en adaptador y cabeza (base de 12B congelada, ~24 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 512 tokens de visibilidad bidireccional en atención completa y deslizante |
| Tipos de cuantizacion | 4-bit NF4 (QLoRA para entrenamiento; inferencia en ~7,1 GB VRAM) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (PEFT/LoRA, bf16 para adaptador, fp32 para la cabeza) |

## Arquitectura y entrenamiento

El modelo parte de `lapa-llm/lapa-12b-pt` (revisión `b8687549c90a72be2fca579664d3c6e0117b8c8d`), un decodificador multimodal `Gemma3ForConditionalGeneration`. El autor aplica cuatro modificaciones: (1) eliminación de `vision_tower`, `multi_modal_projector` y `lm_head`, conservando solo los 48 capas del transformer de texto (hidden=3840); (2) desenmascaramiento bidireccional de la atención en las 48 capas (`use_bidirectional_attention=True`, `is_causal=False` en cada módulo de atención), con máscara booleana 4D no-padding propagada a los dos tipos de capa (`full_attention` y `sliding_attention`); (3) adaptación QLoRA con r=32, α=64, dropout=0,05 sobre las 7 proyecciones lineales de las 48 capas (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`); (4) cabeza custom `VowelStressHead(d_teacher=3840, head_dim=512)` con pooling de subword a palabra basado en offsets, CNN por carácter (kernel k=5), codificaciones posicionales, máscara de vocales y token `NO_STRESS`.

El entrenamiento se realizó sobre el dataset `skypro1111/uk-stress-dataset` (creado junto con `skypro1111/xlmr-large-uk-stressor`) y se usó como maestro discursivo y árbitro de anotación. Se verificó la bidireccionalidad con un test de perturbación automática: cambiar la última palabra de una frase modifica el estado oculto del primer token (y no en el control causal). El modelo se usó para distilar después el modelo compacto `lilstressor-uk` (22,6M parámetros). No se especifica el número exacto de tokens de entrenamiento ni la composición completa del dataset en la información disponible.

## Capacidades

- Predicción de acento léxico en ucraniano con modo estricto de acento único (single-stress TTS).
- Desambiguación de homógrafos con contexto discursivo bidireccional.
- Manejo de anáfora inversa, catáfora prospectiva ("lookahead") y cambios de tema entre frases.
- Robustez ante ruido de sustitución de caracteres (`ґ → г`).
- Cobertura de nombres propios y neologismos fuera de vocabulario (OOV).
- Integración como teacher model para destilación y como árbitro de anotación de datasets.
- Salida diseñada para TTS: token especial `NO_STRESS` para casos no aplicables.
- Inferencia standalone en 4-bit NF4 sin necesidad del checkpoint completo de 12B.
- No dispone de tool calling, agentes, visión ni capacidades multimodales tras recortar `vision_tower`.

## Casos de uso

- Acentuación automática en pipelines de TTS ucraniano: el modelo predice la sílaba tónica de cada palabra homógrafa usando hasta 512 tokens de contexto bidireccional, reduciendo errores de pronunciación en cadenas de síntesis de voz.
- Desambiguación en diálogos pregunta-respuesta: la métrica `dialogue_qa` (87,50%) muestra que el acceso a la respuesta siguiente permite acentuar correctamente homógrafos que dependen del turno del interlocutor.
- Control de calidad de datasets de acentuación: dado su rol como árbitro de anotación junto a XLM-R Large, es útil para validar etiquetas en nuevas muestras de texto.
- Generación de maestros para destilación: su salida en `discourse_cross_sent` (78,79% de precisión de par estricta) sirve como teacher de modelos pequeños como `lilstressor-uk` (22,6M).
- Procesamiento de textos con catáfora ("lookahead"): útil en titulares, guiones y diálogos donde el término discriminante está en la frase siguiente; la métrica `cataphora_lookahead` alcanza el 70,45% y el 100% en `cross_sent_lookahead_v1`.
- Normalización previa a locución profesional (audiolibros, doblaje): maneja cambios de tema (`topic_pivot`, 83,72%) y frases cortas (99,38% de precisión objetivo).
- Investigación sobre arquitecturas bidireccionales con LLMs causales: el código y las modificaciones de atención están documentadas en la model card y sirven como referencia reproducible.
- Robustez en textos con errores tipográficos: la métrica `robustness_noise` (98,31%) lo hace útil para fuentes de baja calidad o introducidas por OCR.

## Benchmarks y rendimiento

| Metrica | Lapa 12B v16 (bidi) | XLM-R Large v16 | LilStressor v17 (22,6M) |
|---|---:|---:|---:|
| UK-StressBench v1 Composite | 93,69% | 93,59% | 89,67% |
| `discourse_cross_sent` (Strict Pair Acc, 165 pares) | 78,79% | 74,55% | 52,73% |
| `short_phrases` (Target Acc) | 99,38% | 99,07% | 98,45% |
| `unambig_and_morph` (Target Acc) | 99,51% | 99,48% | 99,40% |
| `robustness_noise` (Target Acc) | 98,31% | 96,20% | 98,73% |
| `head_homographs` (Macro-F1) | 97,88% | 99,16% | 97,31% |
| `longtail_homographs` (Macro-F1) | 97,08% | 97,40% | 95,57% |
| `oov_names_neologisms` (Target Acc) | 90,45% | 92,27% | 92,73% |
| UNLP 2025 Official Macro-F1 | 82,79% | 84,85% | 80,94% |
| UNLP 2025 Doublet-Aware (PR#3) Macro-F1 | 88,95% | 90,90% | 87,44% |
| UNLP 2025 Unambiguous Acc | 99,25% | 99,24% | 99,46% |

Desglose de `discourse_cross_sent`: `anaphora_back` 73,68%; `cataphora_lookahead` 70,45% (100% en `cross_sent_lookahead_v1`, 22/22); `dialogue_qa` 87,50% (+15,0 pp sobre XLM-R Large); `topic_pivot` 83,72%; `robustness_noise` (`ґ → г`) 98,0% frente a 86,0% en XLM-R Large.

Latencia: 31,9 ms por ítem en RTX 3090 Ti con 4-bit NF4 + bf16, frente a 8,0 ms de XLM-R Large y 4,49 ms de `lilstressor-uk` en CPU de 4 hilos.

## Requisitos de hardware

- VRAM estimada: ~7,1 GB en 4-bit NF4 + bf16 para el stack completo (base Gemma 3 12B congelada + adaptador + cabeza).
- GPU recomendadas: RTX 3090 Ti (referencia medida: 31,9 ms por ítem) u otras GPU con 8+ GB de VRAM.
- Cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; requiere aproximadamente 8 GB de VRAM con cuantización NF4.
- El adaptador solo ocupa ~276 MB (adaptador ~262 MB en bf16 + cabeza ~14 MB fp32), pero cargarlo exige el modelo base completo.
- Opciones de despliegue: inferencia standalone documentada en 4-bit NF4; la librería declarada es `peft`, compatible con transformers/PEFT. No se detallan integraciones específicas con vLLM, llama.cpp u Ollama.
- Latencia medida: 31,9 ms por ítem en RTX 3090 Ti; el modelo no es el más rápido de la familia, la alternativa alumna (`lilstressor-uk`) corre en 4,49 ms en CPU 4T.
- Para entrenamiento o ajuste fino se necesita hardware superior al de inferencia (no disponible en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | UKSB Composite | Licencia | Estado |
|---|---|---|---|---|---|
| `skypro1111/lapa-12b-uk-stressor-lora` (v16) | ~276 MB adaptador sobre 12B | 512 tokens bidi | 93,69% | gemma | Archivado (legacy v16) |
| `skypro1111/modern-liberta-large-uk-stressor` (v22) | 410,1M | no disponible | 98,88% (UKSB) | no disponible | Activo, recomendado |
| `skypro1111/roberta-wechsel-large-uk-stressor` (v22) | 356,7M | no disponible | 98,44% (UKSB) | no disponible | Activo, recomendado |
| `skypro1111/lilstressor-uk` (v22_pure) | 22,61M | no disponible | 96,37% (UKSB) | no disponible | Activo, producción |
| `skypro1111/lilstressor-uk-discdepth` (v22_pure) | 23,28M | no disponible | 83,00% (UNLP) | no disponible | Activo, research |
| `skypro1111/xlmr-large-uk-stressor` (v16) | 560M | no disponible | 93,59% | no disponible | Referencia de comparación |

El modelo v16 ha sido superado por las versiones v22 de la familia en todas las métricas principales de UK-StressBench y en latencia (XLM-R Large: 8,0 ms vs 31,9 ms), por lo que su uso en producción no está recomendado.

## Limitaciones y advertencias

- El autor marca el modelo como **archivado (legacy v16)** y recomienda migrar a las versiones v22; no se mantendrá actualizado.
- La licencia `gemma` impone restricciones de uso comercial según los términos de uso de Gemma; revisar antes de desplegar en productos comerciales.
- El modelo está especializado exclusivamente en ucraniano y en predicción de acento léxico; no es un LLM de propósito general y ha perdido la salida `lm_head`.
- Requiere cargar el modelo base Gemma 3 de 12B (~24 GB originales), aunque cuantizado a NF4 ocupa ~7,1 GB; el adaptador solo no es funcional por sí mismo.
- El contexto bidireccional se limita a 512 tokens, lo que puede afectar a discursos con dependencias acentuales a mayor distancia.
- La precisión en catáforas "lookahead" (70,45%) y en `discourse_cross_sent` (78,79%) es sensiblemente inferior a la de frases cortas o no ambiguas (~99%), por lo que en esos casos hay margen de error notable.
- La métrica `head_homographs` (97,88%) y `oov_names_neologisms` (90,45%) son inferiores a las de XLM-R Large (99,16% y 92,27%), indicando mayor debilidad en homógrafos frecuentes y nombres propios/no vistos.
- Latencia alta (31,9 ms por ítem en RTX 3090 Ti) frente a alternativas más pequeñas; no apto para streaming de baja latencia.
- El modelo no ha sido evaluado para otros idiomas ni tareas distintas de la acentuación; extrapolar su uso puede producir resultados no válidos.
- Riesgo de alucinación en la predicción de acento: al tratarse de una tarea de clasificación por token, puede asignar posiciones de acento plausibles pero incorrectas en OOV y homógrafos atípicos.

## Enlaces

- Hugging Face: https://huggingface.co/skypro1111/lapa-12b-uk-stressor-lora
- Modelo base: https://huggingface.co/lapa-llm/lapa-12b-pt
- Dataset: https://huggingface.co/datasets/skypro1111/uk-stress-dataset
- Teacher v22 LiBERTa Large: https://huggingface.co/skypro1111/modern-liberta-large-uk-stressor
- Teacher v22 RoBERTa Wechsel Large: https://huggingface.co/skypro1111/roberta-wechsel-large-uk-stressor
- Producción v22 `lilstressor-uk`: https://huggingface.co/skypro1111/lilstressor-uk
- GitHub `lilstressor-uk`: https://github.com/skypro1111/lilstressor-uk
- Research `lilstressor-uk-discdepth`: https://huggingface.co/skypro1111/lilstressor-uk-discdepth
- GitHub `lilstressor-uk-discdepth`: https://github.com/skypro1111/lilstressor-uk-discdepth
- Comparativa XLM-R Large v16: https://huggingface.co/skypro1111/xlmr-large-uk-stressor
