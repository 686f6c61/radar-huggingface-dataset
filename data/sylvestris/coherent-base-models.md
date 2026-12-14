# sylvestris/coherent-base-models

## Resumen

Coherent Base Models es un repositorio unificado de adaptadores PEFT (LoRA) desarrollado por el usuario sylvestris que convierte modelos base preentrenados (Llama-3.1-70B, Llama-3.1-8B, Inkling-2-Mini-Base y Qwen3-8B-Base) en generadores narrativos de largo alcance, sin bucles y con múltiples personajes, evitando el colapso típico que introduce el RLHF/SFT de asistente. El programa abarca las versiones v1 a v7.4 e incluye recetas de coherencia atencional con parámetros eficientes, tokens latentes de planificación `<|beat|>`, entrenamiento unlikelihood sobre ciclos de diálogo de 1.408 tokens en dos rondas y etapas de "gusto literario" en las capas MLP tardías o en el router MoE.

El modelo estrella es el adaptador sobre Llama-3.1-70B en su variante v7.4, que según la model card obtiene un 95,8% de victorias (46–2, p = 2,02e-11) frente al baseline Llama-3.1-8B V6_matched en evaluaciones ciegas contrabalanceadas con continuaciones de 1.000 tokens. El repositorio ocupa 2,2 GB y se distribuye como adaptadores LoRA en formato safetensors bajo licencia Apache 2.0.

Es relevante porque propone una alternativa técnica a la alineación conversacional estándar: en lugar de SFT/RLHF de asistente, aplica objetivos de coherencia y unlikelihood sobre modelos base para tareas de generación narrativa larga, un nicho donde los modelos alineados suelen perder capacidad de planificación multi-turno y de mantenimiento de voces de personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-3.1-70B, Llama-3.1-8B, Inkling-2-Mini-Base MoE con SWA, Qwen3-8B-Base); adaptadores LoRA/PEFT |
| Parametros totales | No disponible en la model card (el backbone Llama-3.1-70B tiene ~70B; Llama-3.1-8B ~8B) |
| Parametros activos | No disponible (Inkling-2-Mini-Base es MoE, sin cifra publicada en la card) |
| Longitud de contexto | No disponible explícitamente; la card menciona ventanas de 1.024 tokens SWA en Inkling y ciclos de diálogo de 1.408 tokens en UL |
| Tipos de cuantizacion | No disponible (el backbone de referencia para 70B es bnb-4bit: unsloth/Meta-Llama-3.1-70B-bnb-4bit) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); fichero auxiliar llama70b_v74_extra.pt con deltas del token `<|beat|>` |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre backbones transformer decoder-only. La receta de tres etapas para la variante flagship v7.4 sobre Llama-3.1-70B combina: (1) una etapa de coherencia con LoRA `qkvo16` (rango 16 en las proyecciones q, k, v y o) más un token latente `<|beat|>` (id 128217, `<|reserved_special_token_209|>`) que el modelo emite silenciosamente antes de cambios de escena o párrafo para planificar turnos de diálogo y estado de hablantes; (2) una etapa de "gusto literario" que ajusta las MLPs tardías (capas L56 a L79) con anclaje KL, en la variante Arm B; y (3) una etapa final de unlikelihood (UL) de dos rondas sobre ciclos de diálogo de 1.408 tokens, con el gusto congelado en Arm B o con todas las MLPs congeladas en Arm A (`full_ul`).

Para Inkling-2-Mini-Base (arquitectura MoE con 40 capas de atención de ventana deslizante de 1.024 tokens y 8 capas globales MoE) se aplica un "router steering" sobre 24 matrices `mlp.gate` seguido de UL con router congelado. En los adaptadores de 8B (v7.3 y v6) se usan objetivos de coherencia adicionales como `L_foil`, `L_plant`, `L_kv` y `L_copresent`, orientados a mantener selectividad KV entre premisas y precisión en cambios de voz entre personajes copresentes. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto narrativo de largo alcance con planificación latente mediante el token `<|beat|>`.
- Mantenimiento de coherencia multi-personaje en escenas con varios hablantes copresentes (la card reporta 80,91% de precisión en voice-swap sin etiquetas explícitas `[CHAR]` en v6).
- Reducción de bucles en continuaciones de 1.000 tokens (tasas de loop reportadas de 0,0% en varias variantes).
- Generación de diálogo multi-turno con ciclos de 1.408 tokens.
- Control de "gusto literario" mediante ajuste de MLPs tardías o del router MoE, orientado a pacing y subtexto.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Generación de ficción y narrativa larga: el adaptador sobre Llama-3.1-70B mantiene coherencia de personajes y evita bucles en continuaciones de 1.000 tokens, adecuado para capítulos y relatos extensos donde los modelos alineados tienden a degradar la planificación.
- Diálogo multi-personaje en videojuegos y narrativa interactiva: el token `<|beat|>` permite planificar cambios de escena y turnos de habla antes de emitir texto, útil para sistemas de diálogo con varios NPC en escena.
- Prototipado de asistentes narrativos sin colapso de alineación: al partir de modelos base y aplicar UL en lugar de SFT de asistente, se conserva la distribución del modelo base, útil para investigación sobre alineación alternativa.
- Evaluación de técnicas de PEFT en investigación: los adaptadores LoRA `qkvo16` y las recetas de UL son reproducibles y comparables entre backbones de 8B y 70B, lo que facilita estudios controlados de coherencia.
- Fine-tuning continuado sobre dominios literarios específicos: al ser adaptadores LoRA sobre backbones estándar, se pueden componer con otros adaptadores o continuar el entrenamiento con datasets propios.
- Despliegue con cuantización 4-bit del backbone: la referencia a `unsloth/Meta-Llama-3.1-70B-bnb-4bit` indica que el adaptador está pensado para cargarse sobre el backbone cuantizado, reduciendo requisitos de memoria en entornos de investigación.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluaciones ciegas contrabalanceadas O1/O2, continuaciones de 1.000 tokens, claves SHA-256 precomprometidas):

| Modelo | Base | Matchup vs Llama-3.1-8B V6_matched | 2–0 Scene Sweeps | Loop rate 1.000t (loop14 / loop10) | Coherencia teacher-forced (2p-KV / copresent-swap / voiceswap) |
|---|---|---|---|---|---|
| Llama70B_v74_taste_then_ul | Llama-3.1-70B | 46–2 (95,8%, p = 2,02e-11) | 22–0 | 4,2% / 0,0% | 76,3% / 86,3% (100% raw 51/51) / 79,1% |
| Llama70B_v74_full_ul | Llama-3.1-70B | 44–4 (91,7%, p = 1,07e-9) | 21–1 | 0,0% / 4,2% | 73,7% / 88,2% (98,0% raw) / 77,3% |
| Inkling_v74_router_then_ul | Inkling-2-Mini-Base | 12–36 (25,0% vs 8B; 32–16 [66,7%, p = 0,029] vs Inkling_v74_full_ul) | 14–6 (vs Inkling_full_ul) | 0,0% / 0,0% | Bottleneck diagnosticado en SWA 1.024t (W33 a W34/W36) |
| V73_copresent_kv_ul | Llama-3.1-8B | Baseline de coherencia 8B v7.3 | — | 0,0% / 0,0% | Mejora en swap de 3 personas copresentes y selectividad KV |
| V6_voicestate_qkvo16_ul | Llama-3.1-8B | 36–12 (75,0% vs 8B Base); 7,2/10 vs capítulos humanos | — | 0,0% | 80,91% voice-swap sin etiquetas `[CHAR]` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la card. Como referencia, el backbone Llama-3.1-70B en bf16 requiere del orden de 140 GB, mientras que la variante bnb-4bit referenciada (`unsloth/Meta-Llama-3.1-70B-bnb-4bit`) reduce el requisito a aproximadamente 40 GB, más el pequeño adaptador LoRA. El backbone Llama-3.1-8B en bf16 requiere aproximadamente 16 GB.
- GPU recomendadas: para el flagship de 70B, A100 80GB, H100 80GB o configuraciones multi-GPU; para las variantes de 8B, RTX 4090, A6000 o A100.
- Cabe en consumer GPU: las variantes de 8B sí (RTX 4090 o GPUs con 16 GB o más en bf16; menos con cuantización). El flagship de 70B no cabe en una GPU consumer individual salvo con cuantización agresiva y offload.
- Opciones de despliegue: la card muestra carga con `transformers` + `peft` (PeftModel.from_pretrained). No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Coherent Base Models v7.4 (este) | Llama-3.1-70B / 8B, Inkling-2-Mini-Base, Qwen3-8B-Base | Adaptadores LoRA (backbone hasta ~70B) | No disponible (ciclos UL de 1.408t; SWA 1.024t en Inkling) | Coherencia narrativa largo alcance sin RLHF de asistente | Apache 2.0 | Hugging Face (sylvestris/coherent-base-models) |
| Llama-3.1-70B Instruct | Llama-3.1-70B | ~70B | 128.000 tokens (según documentación pública de Meta) | Asistente alineado con SFT/RLHF | Licencia Llama 3.1 | Hugging Face / Meta |
| Qwen3-8B-Base | Qwen3-8B | ~8B | No disponible en esta ficha | Modelo base preentrenado | Apache 2.0 (según documentación pública de Qwen) | Hugging Face |
| Inkling-2-Mini-Base | Inkling-2-Mini | MoE (40 SWA + 8 global) | 1.024 tokens SWA | Modelo base MoE | No disponible | Hugging Face |

La comparativa se limita a los backbones referenciados en la propia card; no se han encontrado en la información disponible modelos directamente equivalentes en el nicho de coherencia narrativa vía UL.

## Limitaciones y advertencias

- Modelo de investigación: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- El adaptador de Inkling-2-Mini-Base muestra un rendimiento inferior al de 8B (25,0% en matchup) y un bottleneck diagnosticado en la atención SWA de 1.024 tokens; no es adecuado como opción principal.
- La evaluación se realizó con un juez denominado "Opus 5.5" y matchups ciegos contrabalanceados, pero no hay benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparación con el ecosistema general.
- El token `<|beat|>` requiere aplicar deltas manualmente sobre embeddings y lm_head desde `llama70b_v74_extra.pt`; si no se aplica, el comportamiento puede degradarse. Además, debe eliminarse `<|reserved_special_token_209|>` del texto decodificado.
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera del dominio narrativo.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial está sujeto además a la licencia del backbone subyacente (Llama 3.1 tiene su propia licencia de comunidad).
- No se documentan salvaguardas de contenido ni filtros de seguridad; el modelo parte de bases sin alineación de asistente, por lo que puede generar contenido no deseado.
- El tamaño del repo (2,2 GB) y la multiplicidad de subcarpetas (v1 a v7.4) implican que hay que seleccionar explícitamente el subfolder correcto al cargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sylvestris/coherent-base-models
- Backbone Llama-3.1-70B bnb-4bit: https://huggingface.co/unsloth/Meta-Llama-3.1-70B-bnb-4bit
- Backbone NousResearch/Meta-Llama-3.1-8B: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B
- Backbone thinkingmachines/Inkling-2-Mini-Base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Backbone Qwen/Qwen3-8B-Base: https://huggingface.co/Qwen/Qwen3-8B-Base
