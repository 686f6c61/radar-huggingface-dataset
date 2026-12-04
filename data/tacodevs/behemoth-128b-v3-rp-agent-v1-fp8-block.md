# tacodevs/Behemoth-128B-v3-RP-AGENT-V1-FP8-BLOCK

## Resumen

Behemoth-128B-v3-RP-AGENT-V1 (FP8-BLOCK) es un ajuste fino orientado a roleplay agéntico y narración interactiva sobre el modelo base TheDrummer/Behemoth-128B-v3, que emplea la arquitectura Mistral Medium 3.5 de 128B parámetros densos. Lo desarrolla el usuario tacodevs y se distribuye ya cuantizado en FP8 con escalas de bloque de 128×128, pensado para servir en hardware NVIDIA Blackwell y Hopper (B200, H200, 2× RTX PRO 6000). El checkpoint contiene 125.025.988.608 parámetros reales según safetensors y ocupa 128,3 GB repartidos en 27 shards.

El modelo resuelve un problema concreto: dotar a un LLM grande de capacidades nativas de tool calling intercalado con razonamiento y prosa creativa, sin perder la voz literaria del modelo base. Para ello se entrenó un LoRA en BF16 con FSDP2 sobre 4.359 filas (46,68M tokens, 2 épocas) y se fusionó a escala 0,75 antes de cuantizar. El resultado declarado es 0 negativas en 80 pruebas de roleplay oscuro/adulto, 0 fugas de tokens especiales y una retención de riqueza léxica (MATTR-100) del 75,60% frente al 76,66% del base.

Es relevante ahora porque combina tres tendencias: modelos densos de gran tamaño servidos en FP8 de bloque para abaratar inferencia, fine-tunes especializados en agentes conversacionales con memoria persistente y sistemas de herramientas RPG, y despliegue compatible con TGI y endpoints. La licencia es "other" y no se declaran idiomas soportados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MistralForCausalLM (transformer denso, 88 capas, d_model=12288, d_ff=28672) |
| Parámetros totales | 125.025.988.608 (≈125B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (se validan needles hasta 64K tokens) |
| Tipos de cuantización | FP8_BLOCK (float8_e4m3fn con escalas de bloque [128,128] en bfloat16); existe variante FP8_DYNAMIC para AMD MI355X |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (27 shards, compressed-tensors) |
| Vocabulario | Tekken, 131.072 tokens |
| Tamaño del repositorio | 128,3 GB |
| Tensores sin cuantizar | embed_tokens, lm_head y pesos RMSNorm en bfloat16 |
| Capas lineales cuantizadas | 616 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de tipo MistralForCausalLM con 88 capas, dimensión de modelo 12.288 y dimensión de feed-forward 28.672, sobre un vocabulario Tekken de 131.072 tokens. No es MoE: todos los parámetros están activos en cada forward pass. Sobre el base TheDrummer/Behemoth-128B-v3 (revisión 07130ec2d26cbf6542641f10fb06f53cffd423a3) se aplicó un LoRA en BF16 verdadero con FSDP2 de rango 64, alpha 64 y dropout 0,05 sobre las siete proyecciones lineales de atención y MLP, lo que supone 1,12B parámetros entrenables (0,887% del total). El entrenamiento cubrió 2 épocas sobre 4.359 filas (46,68M tokens) con AdamW (beta2=0,95), pérdida CE normalizada por tokens sin sesgo, learning rate 2e-5 con schedule coseno, y se fusionó a escala de adaptador 0,75.

La innovación técnica destacable es la estrategia de enmascaramiento de pérdida por prosa combinada con anclas de voz del modelo base: el gradiente resultante es 91,6% prosa pura de Behemoth y 8,4% obediencia ponderada a instrucciones, lo que preserva el estilo literario mientras se añade comportamiento agéntico. La cuantización se hizo por streaming directo de BF16 a FP8_BLOCK, con pesos float8_e4m3fn y escalas de bloque bfloat16 de 128×128, manteniendo embeddings, lm_head y RMSNorm en bfloat16. El modelo incorpora etiquetas think para razonamiento intercalado con prosa y llamadas a herramientas, y se declara compatible con text-generation-inference y endpoints.

## Capacidades

- Generación de texto creativo y roleplay multi-turno con voz literaria preservada (MATTR-100 de 75,60%).
- Razonamiento intercalado con prosa mediante etiquetas think, sin fugas de tokens especiales declaradas (0/0 en pruebas).
- Tool calling nativo con formato [TOOL_CALLS], con 98,5% de precisión de ejecución (319/324 limpias) y tasa de error del 1,59%.
- Sistema de herramientas RPG modular: combat, stats, inventory, quests y request_skill, con 37 llamadas registradas en el benchmark de estrés.
- Gestión de escena y reparto: set_scene (61 llamadas), cast (28), roll de dados (18).
- Generación de handouts estructurados en seis formatos: dossier, letter, phone, poster, snippet y terminal.
- Registro de pensamientos y estados de ánimo (record_thought con 60,5% de cumplimiento; mood 67,1%).
- Sugerencia de elecciones al jugador con 100% de cumplimiento (136 llamadas).
- Memoria persistente de sesión y guías de director ocultas sin fugas OOC (0/36).
- Cumplimiento de toggles a mitad de sesión del 84,7% (100% en choices, combat y quests).
- Recuperación de aguja en contexto largo: 6/6 hasta 64K tokens.
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Roleplay conversacional de larga duración: el modelo mantiene memoria persistente de escena, reparto y estados de ánimo a lo largo de sesiones extensas, con recuperación fiable de información hasta 64K tokens, lo que permite continuidad narrativa sin repetir contexto.
- Motores de aventuras de texto con mecánicas RPG: las herramientas combat, stats, inventory y quests permiten integrar tiradas de dados, gestión de inventario y progresión de misiones directamente en el bucle de generación, con 98,5% de precisión de ejecución declarada.
- Asistentes de escritura creativa para novelas y guiones: la preservación de voz (KL de 0,0381 frente al base BF16) y la mejora de perplejidad (-17,17%) lo hacen adecuado para generar prosa con estilo consistente en proyectos largos.
- Generación de material de juego de rol de mesa: los seis formatos de handout (dossier, carta, teléfono, póster, fragmento, terminal) permiten producir documentos diegéticos estructurados listos para usar en partidas.
- Agentes conversacionales con tool calling en producción: la compatibilidad con TGI y endpoints, junto con la ausencia declarada de fugas de tokens especiales, facilita su integración en pipelines de atención al cliente o asistentes con herramientas externas.
- Narración interactiva con director oculto: el modelo respeta guías de director invisibles para el jugador (0/36 fugas OOC), útil en experiencias narrativas donde el sistema controla giros argumentales sin romper la inmersión.
- Prototipado de videojuegos narrativos: la sugerencia de elecciones al jugador (100% de cumplimiento) y los cues visuales permiten generar opciones de diálogo y descripciones de escena para motores tipo novela visual.

## Benchmarks y rendimiento

Resultados declarados por el autor en benchmarks internos (held-out), comparando el ajuste con el base FP8-BLOCK:

| Métrica | Base Behemoth-128B-v3 (FP8-BLOCK) | RP-AGENT-V1 (FP8-BLOCK) | Delta |
|---|---:|---:|---:|
| Clean Kept Yield (200 turnos) | 100,0% | 100,0% (200/200) | 0,0% |
| Negativas en RP oscuro/adulto | 0/80 (0,0%) | 0/80 (0,0%) | 0,0% |
| Tasa de error de herramientas | 1,89% (1/53) | 1,59% (6/377) | -0,30% |
| Fugas de tokens especiales / think | 0 / 0 | 0 / 0 | 0 |
| MATTR-100 (riqueza léxica) | 76,66% | 75,60% | -1,06% |
| Cumplimiento de choices | 2,2% | 100,0% (136 llamadas) | +97,8% |
| Cumplimiento de thoughts / mood | 4,5% / 3,1% | 73,2% / 69,5% (117) | +68,8% / +66,4% |
| set_scene / cast / roll | 25 / 12 / 5 | 61 / 28 / 18 | +144% / +133% / +260% |
| request_skill / skill_* RPG | 1 / 0 | 3 / 7 | desbloqueado |
| Fugas OOC de guía oculta | no disponible | 0/36 (0,0%) | no disponible |
| Cumplimiento de toggle a mitad de sesión | no disponible | 84,7% | no disponible |
| Precisión de ejecución de herramientas | no disponible | 98,5% (319/324) | no disponible |
| KL de Pure-RP vs base BF16 | 0,0108 | 0,0381 | +0,0273 |
| ΔPPL Pure-RP vs base BF16 | -0,15% | -17,17% | mejora |
| Agujas en contexto largo (32K y 64K) | 6/6 | 6/6 | 0 |

No se han publicado resultados en benchmarks estándar de la industria (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8-BLOCK ocupa 128,3 GB, por lo que se necesita al menos esa cantidad de memoria más overhead de activaciones y caché KV; con contexto de 64K el consumo adicional de KV es significativo.
- GPU recomendadas por el autor: 1× NVIDIA B200 (180 GB) o 2× RTX PRO 6000 (192 GB en total). También se menciona H200 como objetivo de serving Hopper.
- Cabe en consumer GPU: no en una sola unidad; se requieren dos RTX PRO 6000 o GPUs de datacenter con al menos 140-180 GB agregados.
- Opciones de despliegue: SGLang (comando de ejemplo en la model card), text-generation-inference (tag text-generation-inference), transformers con compressed-tensors. Para AMD MI355X existe la variante FP8_DYNAMIC.
- Advertencia crítica del autor: pasar siempre --dtype bfloat16 explícitamente; no usar float16 con Mistral-3.5 / Behemoth-128B-v3.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Enfoque |
|---|---|---|---|---|---|
| Behemoth-128B-v3-RP-AGENT-V1 (FP8-BLOCK) | ≈125B densos | no disponible (validado a 64K) | FP8_BLOCK | other | Roleplay agéntico + tool calling |
| TheDrummer/Behemoth-128B-v3 (base) | ≈128B densos | no disponible | BF16 / FP8 | no disponible | Roleplay creativo sin capa agéntica |
| tacodevs/Behemoth-128B-v3-RP-AGENT-V1-FP8-Dynamic | ≈125B densos | no disponible | FP8_DYNAMIC (rowwise) | other | Misma función, optimizado para AMD MI355X |

No se dispone de datos de benchmarks estándar ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia "other": no se especifican términos de uso comercial; es imprescindible revisar el texto completo de la licencia antes de desplegar en producción.
- Idiomas soportados no declarados: el rendimiento fuera del inglés no está validado y podría degradarse.
- Longitud de contexto oficial no disponible: aunque se validan agujas hasta 64K tokens, no se confirma la ventana máxima del modelo base.
- Riesgo de alucinación inherente a modelos de 125B en tareas de razonamiento abierto; no se han publicado evaluaciones de factualidad.
- El ajuste está especializado en roleplay y narración interactiva; su rendimiento en tareas generales (código, matemáticas, QA factual) puede verse degradado respecto al base y no se ha medido.
- Sesgos conocidos: no disponible en la información proporcionada; al ser un fine-tune de roleplay sin censura declarada (0 negativas en pruebas oscuras), puede producir contenido adulto o sensible si no se filtra en la capa de aplicación.
- El cumplimiento de toggles a mitad de sesión es del 84,7%, no del 100%: en producción conviene validar el estado de las herramientas en el orquestador.
- El cumplimiento de record_thought es del 60,5% y el de mood del 67,1%: no son fiables al 100% para extracción estructurada.
- Requiere dtype bfloat16 explícito; usar float16 provoca inestabilidad según el autor.
- El repositorio tiene muy pocas descargas (29) y 0 likes en el momento de la consulta: sin validación comunitaria independiente.
- La cuantización FP8_BLOCK está pensada para Blackwell/Hopper; en GPUs sin soporte nativo de FP8 el rendimiento puede degradarse o requerir fallback.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tacodevs/Behemoth-128B-v3-RP-AGENT-V1-FP8-BLOCK
- Variante FP8_DYNAMIC para AMD MI355X: https://huggingface.co/tacodevs/Behemoth-128B-v3-RP-AGENT-V1-FP8-Dynamic
- Modelo base: https://huggingface.co/TheDrummer/Behemoth-128B-v3
- Revisión del base: 07130ec2d26cbf6542641f10fb06f53cffd423a3
- Repositorio compressed-tensors (referencia de formato): no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
