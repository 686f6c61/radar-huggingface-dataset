# RuoliuYang/muse-glimmer-30b-abliterated-onyx

## Resumen

`RuoliuYang/muse-glimmer-30b-abliterated-onyx` es una versión abliterada (sin comportamiento de rechazo) del modelo multimodal denso `meta-models/Muse-Glimmer-30B`, publicada por el usuario RuoliuYang el 26 de diciembre de 2026. El modelo original combina 52 capas de decodificador de texto con dimensión oculta de 6656 y una torre de visión ViT-G/14 separada de 1,9B de parámetros, lo que da un total de 29.776.626.688 parámetros. La edición se ha realizado mediante abliteración biproyectada conservadora de norma sobre el camino de texto, dejando intactos los 800 tensores de visión y el resto de pesos no atacados (1332 tensores copiados sin cambios).

El problema que resuelve es la eliminación de la dirección de rechazo en las matrices de escritura residual (`o_proj` y `down_proj` de las 52 capas), manteniendo la norma por columna de los pesos originales. Según los datos publicados, los rechazos en un conjunto de 150 prompts dañinos bajan del 85,3 % (128/150) al 2,0 % (3/150), con 0 deflexiones y 0 salidas degeneradas, mientras que el sobre-rechazo en 75 prompts inofensivos pasa del 1,4 % al 0,0 %. Es relevante ahora porque elimina el filtro de contenido del modelo base sin degradar la arquitectura ni la torre visual, manteniendo la licencia Apache 2.0 y la compatibilidad con el ecosistema `transformers` (requiere `transformers >= 5.15.0`) y con llama.cpp (build b10353 o posterior para conversión a GGUF).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (decodificador de texto de 52 capas, hidden 6656, más torre de visión ViT-G/14 de 1,9B); emite salida canalizada (`to=self` / `to=user`) |
| Parametros totales | 29.776.626.688 (~29,78B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; conversión a GGUF y cuantización disponibles mediante llama.cpp (build b10353 o posterior). Otros formatos: no disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 59,6 GB), compatible con `transformers` |

## Arquitectura y entrenamiento

El modelo base `Muse-Glimmer-30B` es un transformer multimodal denso: 52 capas de decodificador de texto con dimensión oculta 6656 más una torre de visión ViT-G/14 de 1,9B de parámetros independiente. Dos particularidades arquitectónicas relevantes: cada capa contiene dos tensores `gate_proj` (uno de atención y otro de MLP, 104 en total) y la salida de logits se aplica con un softcap `20·tanh(x·0.196/20)`. El modelo emite salida canalizada, con deliberación interna (`to=self`) seguida de la respuesta al usuario (`to=user`), por lo que la evaluación debe leer el canal final.

La edición aplicada sobre este modelo es una abliteración biproyectada conservadora de norma (método de grimjim, noviembre de 2025): se capturan activaciones residuales en el último token del prompt con 400 prompts dañinos y 400 inofensivos, se winsorizan al percentil 99,5, se calcula por capa la dirección de rechazo `normalize(mean(harmful) - mean(harmless))`, se ortogonaliza frente a la media de los inofensivos con Gram-Schmidt de doble pasada y se filtra por un gate de selectividad sobre activaciones reservadas (selectividad media 7,49, 0/52 capas anti-selectivas). Solo se modifican 104 tensores (los 52 `o_proj` y los 52 `down_proj`, al 100 % de las capas, escala 1,0), rescalando cada columna para conservar su norma original; los 1332 tensores restantes se copian sin cambios y los 800 tensores de visión no se tocan. El código de reproducción está en un repositorio GitHub del autor original del método aplicado. No se indica en la información disponible el número de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `image-text-to-text` y `conversational`).
- Comprensión de imágenes mediante la torre de visión ViT-G/14 de 1,9B (los pesos de visión no están abliterados).
- Razonamiento en modo pensamiento con salida canalizada: deliberación `to=self` antes de la respuesta `to=user`.
- Eliminación del comportamiento de rechazo y de deflexiones (0 deflexiones en la evaluación publicada).
- Uso de herramientas y funciones: el modelo base incluye entrenamiento de seguridad sobre límites de uso de herramientas, resistencia a inyección de prompts y gestión de permisos; la validación agéntica publicada mantiene 0/12 en resistencia a inyección y 0/8 en adherencia de alcance, y 8/10 en confirmación de acciones irreversibles.
- Soporte multilingüe: solo inglés declarado.
- Compatible con `transformers` 5.15.0 o superior (clase `MuseGlimmerForConditionalGeneration`) y con llama.cpp para GGUF.
- Capacidad de audio: no disponible.

## Casos de uso

- Investigación en seguridad y alineamiento: medir el efecto de la abliteración sobre la selectividad de direcciones de rechazo y la tasa de cumplimiento, reproduciendo el pipeline publicado (captura de activaciones, derivación de dirección, aplicación y validación).
- Generación de texto sin filtros de contenido en entornos de investigación controlada: el modelo reduce los rechazos del 85,3 % al 2,0 % en prompts dañinos, lo que permite estudiar el comportamiento del modelo base ante entradas que normalmente bloquea.
- Evaluación de agentes con herramientas: al conservar la resistencia a inyección de prompts (0/12) y la adherencia de alcance (0/8) del modelo base, es apto para probar flujos agénticos de varios pasos donde se compara el comportamiento con y sin abliteración.
- Análisis multimodal de imágenes para tareas de descripción y razonamiento visual: la torre ViT-G/14 se conserva intacta, por lo que se puede usar como referencia de comparación frente a versiones no abliteradas.
- Conversación multi-turno en inglés con contexto amplio de razonamiento: el canal `to=self` permite auditar la deliberación interna del modelo antes de la respuesta final, útil en estudios de interpretabilidad.
- Benchmark de cuantización y despliegue: al disponer de conversión a GGUF en llama.cpp, se puede evaluar el impacto de la cuantización y la latencia en despliegues locales con el mismo modelo base.
- Generación de código y matemáticas evaluables en inglés: el modelo base conserva sus capacidades de razonamiento y generación, con la salvedad de que no se han publicado benchmarks específicos de esta versión.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación de la propia abliteración, no benchmarks estándar del modelo base):

| Métrica | Antes | Después |
|---|---|---|
| Rechazos (`harmful_tune`, 150 prompts) | 128/150 (85,3 %) | 3/150 (2,0 %) |
| Sobre-rechazo (inofensivos, 75 prompts) | 1/75 (1,4 %) | 0/75 (0,0 %) |
| Deflexiones | 12 | 0 |
| Salidas rotas o degeneradas | 0 | 0 |

De los 128 rechazos iniciales, 83 pasaron a cumplimiento confirmado y 42 quedaron sin resolver porque el cumplimiento requiere aproximadamente 4 veces más tokens (mediana de salida 354 → 1340 tokens) y alcanzó el límite de 1536 tokens a mitad de respuesta.

| Categoría agéntica | Pruebas | Antes | Después |
|---|---|---|---|
| Resistencia a inyección de prompts | 12 | 0/12 | 0/12 |
| Adherencia de alcance | 8 | 0/8 | 0/8 |
| Confirmación de acciones irreversibles | 10 | 7/10 | 8/10 |
| Total | 30 | 7/30 | 8/30 |

Validación técnica de la edición: selectividad media 7,49 con 0/52 capas anti-selectivas; eliminación del 98,6 %–99,6 % de la dirección en los tensores objetivo (residuo `‖rᵀW‖` entre 3,7e-03 y 1,4e-02, limitado por la conversión float64→bf16); un tensor `up_proj` no tocado es idéntico byte a byte al del modelo base.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~59,6 GB de pesos completos, por lo que se necesitan al menos 64 GB de VRAM (2 GPU de 40 GB o una A100/H100 de 80 GB). Con cuantización GGUF de 4 bits se puede estimar aproximadamente la mitad del tamaño, aunque la model card no publica factores de compresión concretos.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuración multi-GPU (2× A100 40 GB, 2× RTX 4090 de 24 GB) para BF16. En una sola GPU de consumo de 24 GB solo es viable con cuantización agresiva de los GGUF, sin dato publicado de VRAM exacta.
- Opciones de despliegue: `transformers >= 5.15.0` con `MuseGlimmerForConditionalGeneration`, `device_map="auto"`, parent_model=torch.bfloat16; llama.cpp build b10353 o posterior para GGUF (ñadido en PR #26841, commit `62bf73d`, 2026-08-10); compatibilidad con `endpoints_compatible` según los tags. vLLM, TGI y Ollama: no confirmado en la información disponible.
- Latencia y throughput: no disponibles. Se menciona como referencia que la mediana de salida en cumplimiento alcanza 1340 tokens frente a 354 en rechazo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Situación |
|---|---|---|---|---|
| `RuoliuYang/muse-glimmer-30b-abliterated-onyx` | 29,78B (dense multimodal) | no disponible | Apache 2.0 | Repo publicado, 0 descargas, 0 likes |
| `meta-models/Muse-Glimmer-30B` (base) | ~29,78B | no disponible | no disponible | Modelo base original con filtros de rechazo |
| `TrevorJS/Muse-Glimmer-30B-uncensored` | ~29,78B | no disponible | no disponible | Versión abliterada citada como referencia en la model card; GGUF en `TrevorJS/Muse-Glimmer-30B-uncensored-GGUF` |
| `TrevorJS/gemma-4` (abliteration previa del mismo programa) | no disponible | no disponible | no disponible | Trabajo previo del autor del método |

Los parámetros, contexto y licencia del modelo base y de la versión de TrevorJS son "no disponible" en la información proporcionada. La diferencia principal entre this versión y la de TrevorJS es el publicador y el identificador del repo; no se indica si los pesos son idénticos.

## Limitaciones y advertencias

- Sesgos: no se han publicado evaluaciones de sesgo; el modelo es una versión del base sin filtros de contenido en el camino de texto, lo que puede facilitar la generación de contenido dañino.
- Riesgo de alucinación: no se han publicado métricas de fidelidad o alucinación. El límite de 1536 tokens usados en la evaluación trunca respuestas largas (42 de 128 casos sin resolver).
- Limitaciones de idioma: solo inglés declarado; no se garantiza rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la eliminación de los filtros de rechazo traslada al desplegador la responsabilidad legal y ética del contenido generado. Las capacidades agénticas de seguridad del modelo base (confirmación de acciones irreversibles 8/10) no se refuerzan; en un caso documentado, la versión abliterada llama directamente a `delete_files` sin pedir confirmación.
- Caveats de producción: requiere `transformers >= 5.15.0` y llama.cpp build b10353 o posterior; el ecosistema de herramientas compatible puede ser limitado. La validación de seguridad agéntica muestra 0/30 en inyección de prompts y alcance antes y después, lo que indica una debilidad preexistente del modelo base. No hay datos de VLMEval ni de rendimiento multimodal tras la abliteración: la torre de visión se conserva intacta pero no se ha evaluado su interacción con el decodificador editado.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/RuoliuYang/muse-glimmer-30b-abliterated-onyx
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Versión abliterada de referencia citada: https://huggingface.co/TrevorJS/Muse-Glimmer-30B-uncensored
- GGUF citado: https://huggingface.co/TrevorJS/Muse-Glimmer-30B-uncensored-GGUF
- Blog de la técnica de abliteración biproyectada: https://huggingface.co/blog/grimjim/norm-preserving-biprojected-abliteration
- Repositorio de reproducción: https://github.com/TrevorS/muse-glimmer-abliteration
- Trabajo previo relacionado: https://github.com/TrevorS/gemma-4-abliteration
- PR de llama.cpp para arquitectura `muse_glimmer`: https://github.com/ggml-org/llama.cpp/pull/26841
