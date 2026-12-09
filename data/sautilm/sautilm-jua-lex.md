# sautilm/SautiLM-Jua-Lex

## Resumen

SautiLM-Jua-Lex es un modelo de lenguaje de 270 millones de parámetros desarrollado por MusanTek Research para el ecosistema SautiLM, con sede en Bunia (Ituri, República Democrática del Congo). Se trata de un ajuste fino mediante LoRA del modelo base Gemma 3 270M IT de Google, orientado a su despliegue 100% offline en dispositivos móviles Android de gama baja. El modelo forma parte del nivel "Jua" de la arquitectura por capas de SautiLM, que incluye clasificadores de visión (Nuru), modelos de 1B/4B (Kuu) y una futura capa ultrarrápida (Radi).

El modelo está especializado en léxico y terminología del pueblo Bbadha, con un diccionario de 1.150 entradas empaquetado en una base de datos SQLite (`bbadha_lexicon.sqlite`). Su propósito principal es servir como componente lingüístico dentro de una aplicación móvil que combina el modelo con motores deterministas de guardrails para tareas de recuperación léxica y asistencia en contextos legales y clínicos en África Oriental.

La relevancia de este modelo radica en su enfoque de despliegue extremo: un artefacto de 283,48 MB en formato LiteRT-LM cuantizado a INT8 dinámico, ejecutable en dispositivos con Android 8.0+ y 2 GB de RAM. No obstante, sus propios autores advierten que el rendimiento paramétrico puro es muy limitado (15,0% en evaluación semántica de dominio), por lo que su uso en producción exige obligatoriamente el emparejamiento con sistemas deterministas de verificación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Google Gemma 3 270M IT (Gemma3ForCausalLM), 18 capas, hidden_size=640 |
| Parámetros totales | 270M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (cache_length) |
| Tipos de cuantización | dynamic_wi8_afp32 (INT8 dinámico con activaciones FP32) |
| Idiomas soportados | Francés (fr), inglés (en), suajili (sw) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | LiteRT-LM (`.litertlm`), safetensors en el repositorio |
| Tamaño del artefacto | 283,48 MB |
| Tamaño del repositorio | 0,9 GB |
| Hardware objetivo | Android 8.0+ (API 26+), ≥2 GB RAM, CPU ARM Cortex-A53/A55 |
| Datos de entrenamiento | 22.600 ejemplos verificados (1.150 entradas del diccionario Bbadha) |
| Configuración LoRA | r=16, alpha=32 |
| Pasos de entrenamiento | 261 |
| Pérdida de entrenamiento | 1,5486 (mejor validación: 1,7824) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 3 270M IT de Google, un transformer causal con 18 capas y dimensión oculta de 640. Sobre esta base se aplicó un ajuste fino mediante LoRA con rango 16 y alpha 32, entrenado durante 261 pasos sobre un conjunto de 22.600 ejemplos verificados. El proceso de entrenamiento alcanzó una pérdida final de 1,5486 y una mejor pérdida de validación de 1,7824.

La exportación se realizó mediante `litert-torch` con cuantización `dynamic_wi8_afp32`, que combina pesos INT8 dinámicos con activaciones en FP32, optimizada para ejecución en CPU ARM. El modelo incluye un diccionario léxico Bbadha de 1.150 entradas empaquetado como base de datos SQLite, que actúa como fuente de verdad externa para tareas de recuperación terminológica. No se documenta el uso de RLHF o DPO en la información disponible. La verificación en tiempo de ejecución reportó una puntuación de 6/8 tanto en el modelo base de 0 pasos como en el modelo seleccionado, lo que sugiere que el ajuste fino no mejoró de forma medible esa métrica concreta.

## Capacidades

- Generación de texto en francés, inglés y suajili.
- Recuperación léxica asistida del diccionario Bbadha (1.150 entradas) mediante integración con `BbadhaDeterministicLexiconEngine`.
- Asistencia en contextos legales con verificación de citas mediante `LegalCitationVerifier`.
- Asistencia clínica con guardrails mediante `ClinicalMobileGuard`.
- Ejecución 100% offline en dispositivos Android de gama baja.
- Integración con el SDK `sautilm_sdk` y su política de niveles (`MODEL_TIER_POLICY`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- **Consulta léxica Bbadha en campo sin conectividad**: la aplicación móvil consulta el diccionario SQLite integrado y usa el modelo para generar respuestas en lenguaje natural, con el motor determinista como fuente de verdad para evitar alucinaciones terminológicas.
- **Asistencia legal en juzgados de la RDC**: el modelo se integra con `LegalCitationVerifier` para ofrecer orientación sobre legislación de la RDC y OHADA, verificando cada cita contra fuentes deterministas antes de mostrarla al usuario.
- **Triaje clínico móvil con guardrails**: mediante `ClinicalMobileGuard`, el modelo puede asistir en la recogida de síntomas y orientación general, con prohibición explícita de dosificación pediátrica libre.
- **Educación multilingüe offline**: generación de explicaciones y material de apoyo en francés, inglés y suajili en escuelas sin acceso a internet, aprovechando el reducido tamaño del artefacto (283 MB) y su ejecución en dispositivos de 2 GB de RAM.
- **Traducción asistida fr/en/sw en dispositivos de gama baja**: el modelo puede servir como componente de traducción básica dentro de aplicaciones de mensajería o atención al ciudadano, con contexto de 2048 tokens suficiente para turnos conversacionales cortos.
- **Integración en aplicaciones Android de ONGs y administraciones**: el formato LiteRT-LM y el SDK permiten empaquetar el modelo directamente en APKs, facilitando su distribución en regiones con conectividad limitada.
- **Prototipado de asistentes de voz en suajili**: aunque el modelo no procesa audio, puede actuar como capa de generación de texto detrás de un sistema de reconocimiento de voz, dentro de la arquitectura prevista para la capa Radi.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| `domain_eval_v2` (semántico, pesos paramétricos puros) | 15,0% |
| `bbadha_eval_v1` (pesos paramétricos puros) | 5,56% |
| `bbadha_eval_v1` (híbrido con RAG) | 47,78% |
| `bbadha_eval_v1` (motor determinista `BbadhaDeterministicLexiconEngine`) | 81,11% |
| Verificación en tiempo de ejecución | 6/8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores corresponden a evaluaciones internas del autor y evidencian que el rendimiento paramétrico puro del modelo es muy bajo, siendo el motor determinista el que aporta la precisión real en producción.

## Requisitos de hardware

- **VRAM/RAM estimada**: el artefacto LiteRT-LM ocupa 283,48 MB; se recomienda un mínimo de 2 GB de RAM en el dispositivo.
- **GPU recomendadas**: no aplica; el modelo está diseñado para ejecución en CPU ARM Cortex-A53/A55.
- **Compatibilidad con GPU de consumo**: no está optimizado para GPU; su formato LiteRT-LM está pensado para CPU móvil.
- **Opciones de despliegue**: LiteRT-LM (formato nativo), integración mediante `sautilm_sdk` en aplicaciones Android. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponibles en la información proporcionada. La capa Radi (aún planificada) apunta a latencias inferiores a 50 ms para routing y clasificación, pero no corresponde a este modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| SautiLM-Jua-Lex | 270M | 2048 | Gemma Terms of Use | LiteRT-LM | Léxico Bbadha, offline móvil |
| Gemma 3 270M IT (base) | 270M | 32K (según especificación de Gemma 3) | Gemma Terms of Use | Safetensors, GGUF | Propósito general |
| Qwen2.5-0.5B-Instruct | 500M | 32K | Apache 2.0 | Safetensors, GGUF | Propósito general multilingüe |
| SmolLM2-360M-Instruct | 360M | 8K | Apache 2.0 | Safetensors, GGUF | Propósito general |

La comparativa se limita a modelos de tamaño similar; no se dispone de benchmarks comparativos directos en la información proporcionada. La principal diferencia de SautiLM-Jua-Lex es su especialización léxica y su empaquetado para despliegue offline en Android, frente a la orientación generalista de las alternativas.

## Limitaciones y advertencias

- **Rendimiento paramétrico muy bajo**: 15,0% en `domain_eval_v2` y 5,56% en `bbadha_eval_v1` sin RAG. Los autores exigen emparejarlo con motores deterministas en producción.
- **Prohibición de uso libre en dominios sensibles**: nunca debe usarse para dosificación pediátrica libre, citas legales sin verificación ni recuperación de diccionario sin el motor determinista.
- **Contexto limitado**: 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- **Cobertura lingüística reducida**: solo francés, inglés y suajili; no se documenta soporte de lingala, swahili congoleño ni otras lenguas locales.
- **Riesgo de alucinación**: elevado en recuperación terminológica y citas, mitigado únicamente por los guardrails externos.
- **Licencia Gemma**: sujeta a los Términos de Uso de Gemma, con restricciones de uso comercial y obligaciones de atribución que deben revisarse antes de un despliegue en producción.
- **Sin soporte documentado de tool calling ni agentes**: no apto para flujos agénticos sin capa externa.
- **Ecosistema cerrado**: el despliegue está ligado al SDK `sautilm_sdk` y al formato LiteRT-LM, sin soporte documentado para runtimes estándar de la comunidad.
- **Métricas de verificación limitadas**: la verificación en tiempo de ejecución de 6/8 no mejora respecto al modelo base, lo que cuestiona la ganancia del ajuste fino en esa dimensión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sautilm/SautiLM-Jua-Lex
- Modelo base: https://huggingface.co/unsloth/gemma-3-270m-it
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Sitio web de SautiLM: https://sautilm.com
- MusanTek: https://musantek.com
