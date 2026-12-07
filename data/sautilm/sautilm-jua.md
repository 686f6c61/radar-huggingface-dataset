# sautilm/SautiLM-Jua

## Resumen

SautiLM-Jua es un modelo de lenguaje de tipo edge-AI desarrollado por MusanTek Research (Bunia, Ituri, República Democrática del Congo) para el ecosistema SautiLM. Se trata de un ajuste fino supervisado del modelo base `unsloth/gemma-3-270m-it` de Google, orientado a inferencia 100 % offline en dispositivos Android de gama baja (API 26+, 2 GB de RAM, CPU ARM Cortex-A53/A55). Forma parte de una arquitectura por niveles en la que Jua ocupa el escalón móvil estándar de 270M parámetros, por debajo de la familia Kuu (1B móvil / 4B escritorio).

El modelo se distribuye como un artefacto LiteRT-LM cuantizado en INT8 dinámico (`dynamic_wi8_afp32`) de 283,48 MB, pensado para ejecutarse sin conexión en teléfonos de recursos limitados. Su entrenamiento se realizó sobre 24.981 ejemplos verificados con LoRA (r=16, alpha=32) durante 476 pasos, e incluye un léxico estructurado de 1.150 entradas del diccionario Bbadha en SQLite.

La relevancia del modelo es fundamentalmente contextual: cubre el hueco de asistentes de IA para lenguas y dominios del este de África (suajili, francés, inglés) en escenarios de conectividad intermitente. No obstante, el propio autor advierte que, con 270M parámetros, los pesos paramétricos puros rinden muy por debajo de lo aceptable en tareas de dominio (15,0 % semántico en `domain_eval_v2`), por lo que en producción debe combinarse obligatoriamente con guardas deterministas y RAG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, `Gemma3ForCausalLM`), 18 capas, `hidden_size=640` |
| Parametros totales | 270M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (`cache_length=2048`) |
| Tipos de cuantizacion | INT8 dinámico (`dynamic_wi8_afp32`), formato LiteRT-LM |
| Idiomas soportados | suajili (sw), francés (fr), inglés (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | `.litertlm` (LiteRT-LM); repo con safetensors |
| Tamano del artefacto | 283,48 MB (repo: 1,7 GB) |
| Hardware objetivo | Android 8.0+ (API 26+), ≥ 2 GB RAM, ARM Cortex-A53/A55 |
| Datos de entrenamiento | 24.981 ejemplos verificados (incluye 1.150 entradas del léxico Bbadha) |
| Metodo de ajuste | LoRA (r=16, alpha=32), 476 pasos |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 270M IT: un transformer decoder-only de 18 capas con dimensión oculta de 640 y ventana de contexto de 2048 tokens. Sobre esta base se aplicó un ajuste fino supervisado mediante LoRA con rango 16 y alpha 32 durante 476 pasos, partiendo de la versión instruida de Unsloth. La pérdida de entrenamiento final fue 2,3435 y la mejor de validación 2,1581.

El conjunto de datos consta de 24.981 ejemplos verificados, con entrenamiento descrito como de "zero-leakage", e incorpora un léxico estructurado del diccionario Bbadha (1.150 entradas) almacenado en `bbadha_lexicon.sqlite`. La exportación se realizó con `litert-torch` aplicando cuantización dinámica INT8 con activaciones en FP32, optimizada para CPU ARM. No se documentan fases de RLHF o DPO, ni detalles sobre la composición lingüística exacta del corpus más allá del recuento total de ejemplos.

## Capacidades

- Generación de texto en suajili, francés e inglés, con especial orientación a dominios técnicos y profesionales (STEM, medicina, agricultura, derecho, finanzas, cívico).
- Soporte de recuperación aumentada mediante léxico determinista externo (Bbadha) para consultas de diccionario.
- Integración con guardas específicas de dominio: `ClinicalMobileGuard` para dosificación pediátrica y `LegalCitationVerifier` para citas legales.
- Ejecución 100 % offline en dispositivo, sin dependencia de red.
- Clasificación y enrutamiento dentro de la arquitectura multi-nivel SautiLM (Jua como nivel móvil estándar).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en este modelo concreto.

## Casos de uso

- Asistencia educativa offline en zonas rurales: el modelo puede responder consultas de STEM en suajili y francés en un teléfono Android de gama baja sin conectividad, apoyándose en la variante Jua-STEM del ecosistema.
- Consulta de vocabulario Bbadha: combinado con `BbadhaDeterministicLexiconEngine`, permite recuperar definiciones del diccionario de 1.150 entradas con una precisión semántica del 81,11 % en `bbadha_eval_v1`, evitando el recuerdo libre no fundamentado.
- Triaje clínico móvil con salvaguardas: la variante Jua-Med puede orientar consultas sanitarias básicas en zonas sin cobertura, siempre con `ClinicalMobileGuard` para impedir dosificación pediátrica libre.
- Orientación legal en la RDC: la variante Jua-Ius (derecho DRC/OHADA) puede ofrecer información preliminar sobre normativa, con `LegalCitationVerifier` para impedir citas no fundamentadas.
- Asistencia agrícola de campo: consultas sobre cultivos y prácticas en suajili desde dispositivos de bajo coste, alineadas con la variante Jua-Agri.
- Enrutamiento y clasificación en el ecosistema SautiLM: Jua actúa como nivel móvil estándar que decide cuándo derivar a Kuu (1B/4B) o a las capas de visión Nuru.
- Aplicaciones de ayuda humanitaria y ONG en el este de África: despliegue en terminales Android sin infraestructura de red, con contexto de 2048 tokens suficiente para interacciones breves.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| `domain_eval_v2` (pesos paramétricos puros) | 15,0 % semántico |
| `bbadha_eval_v1` (pesos puros) | 5,56 % |
| `bbadha_eval_v1` (híbrido con RAG) | 47,78 % |
| `bbadha_eval_v1` (`BbadhaDeterministicLexiconEngine`) | 81,11 % |
| Verificación en runtime (base 0 pasos) | 10/18 |
| Verificación en runtime (modelo seleccionado) | 11/18 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el artefacto INT8 ocupa 283,48 MB; se recomienda un mínimo de 2 GB de RAM en el dispositivo.
- CPU: ARM Cortex-A53/A55 o superior; sistema Android 8.0+ (API 26+).
- GPU dedicada: no aplica; el modelo está diseñado para inferencia en CPU móvil.
- Cabe en cualquier smartphone Android moderno de gama baja o media.
- Despliegue: runtime LiteRT-LM (`litert-torch` para exportación); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| SautiLM-Jua | 270M | 2048 | LiteRT-LM INT8 móvil | Gemma Terms | Ajuste de dominio para sw/fr/en, offline |
| Gemma 3 270M IT (base) | 270M | 2048 | safetensors, GGUF | Gemma Terms | Modelo generalista de Google, sin especialización africana |
| Qwen2.5-0.5B-Instruct | 500M | 32K | safetensors, GGUF | Apache 2.0 | Mayor contexto y licencia permisiva, pero no optimizado para móvil offline ni suajili |
| SmolLM2-360M-Instruct | 360M | 8K | safetensors, GGUF | Apache 2.0 | Alternativa edge de Hugging Face, sin especialización lingüística del este de África |

## Limitaciones y advertencias

- Con 270M parámetros, el rendimiento en tareas de dominio con pesos puros es muy bajo (15,0 % en `domain_eval_v2`, 5,56 % en `bbadha_eval_v1`); el autor exige emparejarlo con guardas deterministas en producción.
- Riesgo elevado de alucinación en dominios sensibles: prohibido el uso para dosificación pediátrica libre, citas legales no fundamentadas o recuperación de diccionario sin RAG.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Cobertura lingüística restringida a suajili, francés e inglés; no se documentan otras lenguas del este de África.
- Licencia Gemma Terms of Use: impone restricciones de uso comercial y obligaciones de atribución; revisar antes de desplegar en producto.
- El ecosistema SautiLM se encuentra en fase temprana (variantes Kuu en pre-piloto, Radi planificada); la madurez de las guardas asociadas debe validarse de forma independiente.
- No se documentan evaluaciones estándar de seguridad, sesgo o toxicidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sautilm/SautiLM-Jua
- Modelo base: https://huggingface.co/unsloth/gemma-3-270m-it
- Sitio web de SautiLM: https://sautilm.com
- MusanTek: https://musantek.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
