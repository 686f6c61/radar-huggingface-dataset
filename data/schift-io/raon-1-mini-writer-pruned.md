# schift-io/Raon-1-mini-writer-pruned

## Resumen

Raon-1-mini-writer-pruned es un modelo de generacion de texto especializado en escritura, correccion y reescritura de estilo en coreano, desarrollado por schift-io como derivado podado del modelo base KRAFTON/Raon-1-mini. Se trata de un transformer hibrido MoE de 25 capas (18 RDA + 7 MLA) al que se ha aplicado una poda del 50% de expertos enrutados: de 128 expertos (top-6) mas 1 compartido por capa se pasa a 64 expertos (top-6) mas 1 compartido, reduciendo los parametros totales de aproximadamente 28,8B a unos 16,1B manteniendo los parametros activos en torno a 4,3B.

El modelo resuelve un problema concreto: la generacion y el pulido de textos profesionales en coreano en cinco estilos de escritura (prosa formal, informes ejecutivos, microcopy de UI/UX, copy de marketing y lenguaje coloquial), con un esquema de control unificado de tres ejes (tarea, estilo y fuerza de edicion). Es relevante porque demuestra que la poda selectiva de expertos guiada por distribucion de enrutamiento en dominios concretos permite reducir el tamano del checkpoint un 40,5% (de 32,7 GB a 19,5 GB) conservando el 94,21% de cobertura de enrutamiento equilibrada por estilo, con licencia Apache-2.0 y pesos en MXFP8/BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de 25 capas (18 RDA + 7 MLA) con MoE en 24 capas |
| Parametros totales | ~16,1B (15.944.727.266 segun metadatos del Hub) |
| Parametros activos | ~4,3B (top-6 expertos enrutados + 1 compartido) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP8 y BF16 en el checkpoint; no se documentan otras cuantizaciones |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True` por codigo personalizado) |

## Arquitectura y entrenamiento

El modelo parte de KRAFTON/Raon-1-mini, un transformer hibrido de 25 capas que combina 18 capas RDA y 7 capas MLA, con capas MoE en 24 de ellas. Cada capa MoE original tiene 128 expertos enrutados con top-6 mas 1 experto compartido. La poda reduce los expertos enrutados a 64 por capa (top-6 + 1 compartido), manteniendo la misma configuracion de activacion.

El proceso de construccion tuvo tres fases. Primero, un ajuste fino con LoRA (r=16, alpha=24) sobre las 172 proyecciones lineales BF16 de atencion (RDA/MLA) y los `shared_experts`, usando una entropia cruzada ponderada por edicion que asigna mayor peso a los tokens modificados frente a los no modificados para romper la inercia de copia. Segundo, un escopado de expertos equilibrado por dominio: se midieron las distribuciones de pesos de enrutamiento sobre 36 prompts diversos de generacion y edicion en coreano que cubren los cinco estilos y la tarea de revision, con voto equitativo por estilo para preservar expertos de UI y marketing junto a los de prosa e informes; se retuvieron los 64 mejores expertos por capa, conservando el 94,21% del peso de enrutamiento equilibrado (92,3%-95,2% por estilo). Tercero, poda a 64 expertos con recuperacion conjunta de los 24 routers `moe.gate.weight` y las 172 proyecciones LoRA, con fusion sin perdida de los LoRA BF16 y los routers FP32/BF16 en el checkpoint independiente.

El modelo expone un esquema de control unificado en la cabecera del mensaje de usuario con los ejes `task` (generate, edit, review), `style` (prose, report, ui, marketing, spoken) y `strength` (low, medium, high, solo para edit), ademas de campos opcionales `slot`, `tone` y `max_chars`. El tokenizador admite `enable_thinking=False` y el modelo expone `set_reasoning_effort("none")`.

## Capacidades

- Generacion de texto en coreano en cinco estilos profesionales: prosa formal (`~다`), informe ejecutivo con estructura conclusion-first, microcopy de UI/UX (button, toast, error, empty_state, onboarding, helper_text), copy de marketing (landing_hero, feature_card, banner_cta, intro_email, comparison) y coreano coloquial (`~해요` / 반말).
- Correccion y reescritura con tres niveles de intensidad: copy-edit minimo (low), pulido estandar que elimina calcos y cliches de IA (medium) y recuperacion del sujeto central con reestructuracion y compresion del 15-50% (high).
- Revision con diagnostico de defectos por items en formato `- [위치] 원문 -> 교정안 | 사유` o `[검토 결과: 이상 없음]`.
- Control de tono (plain, formal, polite, nominal, casual) y de longitud maxima (`max_chars`) por slot.
- Capacidad multilingue limitada a coreano e ingles, con especializacion clara en coreano.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Modo de razonamiento desactivable mediante `enable_thinking=False` y `set_reasoning_effort("none")`.

## Casos de uso

- Correccion de textos corporativos en coreano: el modelo recibe un borrador con la cabecera `[task: edit | style: prose | strength: medium]` y devuelve el texto pulido sin comentarios, eliminando calcos del ingles y cliches abstractos segun la lista de expresiones prohibidas definida en el prompt de sistema.
- Generacion de microcopy de producto: con `[task: generate | style: ui]` y un slot concreto (`error`, `toast`, `empty_state`), el modelo produce mensajes breves orientados a la accion con tono y limite de caracteres controlados, adecuado para integrarse en flujos de localizacion de interfaces.
- Redaccion de informes ejecutivos: con `style: report`, el modelo genera documentos con estructura `# 제목 / ## 핵심 요약 / ## 핵심 쟁점 분석 / ## 시사점`, util para resumenes de investigacion o notas de reunion.
- Copy de marketing para paginas de producto: con `style: marketing` y slots como `landing_hero` o `banner_cta`, el modelo produce textos orientados al valor concreto, apropiado para equipos de growth que iteran variantes.
- Reescritura agresiva de documentos largos: con `strength: high`, el modelo comprime entre un 15% y un 50% del texto y reestructura sin copiar literalmente, util para reducir informes extensos a versiones ejecutivas.
- Revision de calidad editorial en pipelines de contenido: con `task: review`, el modelo devuelve diagnosticos itemizados con ubicacion, texto original, correccion propuesta y motivo, integrable como paso de control antes de publicar.
- Normalizacion de tono en atencion al cliente: con `style: spoken` y `tone: polite` o `casual`, el modelo adapta respuestas al registro adecuado manteniendo el contenido.

## Benchmarks y rendimiento

El autor publica una evaluacion held-out sobre 58 casos de escritura en coreano con decodificacion greedy (`temperature=0.0`, `repetition_penalty=1.0`, `enable_thinking=False`). Los datos disponibles comparan el modelo base con la version podada:

| Metrica | Raon-1-mini Base (128e) | Raon-1-mini-writer-pruned (64e) |
|---|---|---|
| Cobertura de enrutamiento equilibrada por dominio | 100,0% | 94,21% (92,3%-95,2% por estilo) |
| Tamano del checkpoint (MXFP8/BF16) | 32,7 GB | 19,5 GB (-40,5%) |
| Similitud en `edit_prose` de formato largo | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en BF16/MXFP8 ocupa 19,5 GB, por lo que se necesita al menos ~20-24 GB de VRAM para cargarlo completo en BF16; con cuantizacion adicional a 8 bits o 4 bits (no documentada por el autor) podria reducirse a rangos de 8-12 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para carga completa en BF16. En GPUs consumer de 16 GB o menos seria necesario cuantizar, aunque el autor no publica recetas de cuantizacion.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) en BF16; en GPUs de 16 GB solo con cuantizacion no documentada.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (quickstart oficial). El autor menciona vLLM o versiones de `transformers` compatibles con KRAFTON/Raon-1-mini como alternativa. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota tecnica: con `transformers >= 5.27`, `generate()` puede emitir un aviso sobre `cache` frente a `past_key_values` con `modeling_raon1_mini.py`; el autor sugiere reenviar `kwargs["past_key_values"] = kwargs.pop("cache")`.
- Para generacion de formato largo en produccion, el autor recomienda `presence_penalty` de 0,3-0,6 o `repetition_penalty=1.03` para evitar repeticiones ocasionales en parrafos finales.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| schift-io/Raon-1-mini-writer-pruned | ~16,1B / ~4,3B | No disponible | Apache-2.0 | Hugging Face (safetensors) |
| KRAFTON/Raon-1-mini (base) | ~28,8B / ~4,3B | No disponible | Apache-2.0 | Hugging Face |
| Otros modelos especializados en escritura coreana | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con el modelo base muestra la misma arquitectura hibrida y los mismos parametros activos (~4,3B), con una reduccion del 50% en expertos enrutados, del 40,5% en tamano de checkpoint y una cobertura de enrutamiento equilibrada del 94,21% frente al 100% del base. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en escritura y edicion en coreano; su rendimiento en ingles u otras tareas (codigo, matematicas, razonamiento general) no esta documentado.
- La poda reduce la cobertura de enrutamiento equilibrada al 94,21%, lo que implica una perdida del 5,79% de peso de enrutamiento en dominios de escritura coreana frente al modelo base; el impacto en tareas fuera de esos dominios no esta medido.
- Riesgo de repeticion en parrafos finales en generaciones largas si no se aplica `presence_penalty` o `repetition_penalty`; el autor recomienda valores concretos.
- El modelo requiere `trust_remote_code=True` por codigo personalizado (`modeling_raon1_mini.py`), lo que implica ejecutar codigo del repositorio y revisar su contenido antes de desplegar.
- Posible incompatibilidad con `transformers >= 5.27` en la gestion de cache de `generate()`.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Licencia Apache-2.0: uso comercial permitido con atribucion y sin garantias; revisar las obligaciones de la licencia en despliegues derivados.
- El modelo esta disenado para devolver solo el texto corregido sin comentarios cuando se usa el prompt de sistema recomendado; sin ese prompt, el comportamiento puede desviarse del esquema de control.
- No se documenta longitud de contexto maxima, lo que limita la planificacion de cargas con documentos muy largos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/schift-io/Raon-1-mini-writer-pruned
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
