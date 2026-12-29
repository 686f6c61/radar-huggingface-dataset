# sautilm/SautiLM-v1

## Resumen

SautiLM-v1 (también referido en su model card como SautiLM-Jua) es un modelo de generación de texto de 270 millones de parámetros desarrollado por SautiLM Research en Bunia, Ituri, República Democrática del Congo. Se trata de un ajuste fino (fine-tuning con LoRA) del modelo base `unsloth/gemma-3-270m-it` de Google, Orientado a despliegue 100 % offline en dispositivos móviles Android de gama baja (ARM Cortex-A53/A55, ≥ 2 GB de RAM) mediante LiteRT-LM.

El modelo resuelve el problema de disponer de inferencia de lenguaje natural en entornos con conectividad nula o intermitente y recursos de cómputo muy limitados, incorporando cobertura del idioma suajili, francés e inglés y un léxico especializado bbadha (1.150 entradas digitalizadas del diccionario de Mertens, 2001). Es relevante ahora porque forma parte de una arquitectura modular por niveles (Jua 270M, Nuru TFLite ≤ 45 MB, Kuu 1B/4B, Radi < 50 ms) pensada para aplicaciones soberanas de salud, agricultura, educación y derecho en África Oriental y la RDC.

El bundle exportado ocupa 283,48 MB en cuantización INT8 dinámica (`dynamic_wi8_afp32`), lo que permite su despliegue en terminales móviles sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Google Gemma 3 270M IT (`Gemma3ForCausalLM`, 18 capas, `hidden_size=640`) |
| Parametros totales | 270M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (`cache_length=2048`) |
| Tipos de cuantizacion | `dynamic_wi8_afp32` (INT8 dinámica); el repo contiene además safetensors en precisión completa |
| Idiomas soportados | suajili (sw), francés (fr), inglés (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | LiteRT-LM (`.litertlm`, 283,48 MB) y safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de Google Gemma 3 270M IT (`Gemma3ForCausalLM`), un transformer causal de 18 capas con `hidden_size=640` y ventana de contexto de 2048 tokens. Sobre esa base se aplicó un ajuste fino supervisado con LoRA (`r=16, alpha=32`) durante 476 pasos, con una pérdida de entrenamiento final de 2,3435 y una mejor pérdida de validación de 2,1581.

El conjunto de entrenamiento consta de 24.981 ejemplos verificados, con énfasis en "zero-leakage training", e incluye las 1.150 entradas del léxico bbadha almacenadas en `bbadha_lexicon.sqlite`, procedentes del *Dictionnaire bbadha-swahili-français* de F. Mertens (2001, Musée royal de l'Afrique centrale). No se indica en la información disponible si se aplicaron técnicas de RLHF o DPO posteriores al ajuste supervisado. La exportación a LiteRT-LM se realizó mediante `litert-torch` con cuantización INT8 dinámica (`dynamic_wi8_afp32`) para reducir el peso a 283,48 MB.

## Capacidades

- Generación de texto en suajili, francés e inglés con 2048 tokens de contexto.
- Ajuste específico para terminología y consulta del léxico bbadha (1.150 entradas).
- Ejecución completamente offline en dispositivos Android 8.0+ (API 26+) con ARM Cortex-A53/A55 y ≥ 2 GB de RAM.
- Integración prevista con módulos deterministas de salvaguarda: `BbadhaDeterministicLexiconEngine` (81,11 % de precisión semántica honesta sin hardcoding en `bbadha_eval_v1`), `ClinicalMobileGuard` y `LegalCitationVerifier`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponible en la información proporcionada.
- Verificación de runtime: 11/18 en el test de verificación (frente a 10/18 del modelo base sin ajuste).

## Casos de uso

- **Consulta lexicográfica bbadha/suajili offline en zonas rurales**: el modelo se usa junto con `BbadhaDeterministicLexiconEngine` para responder consultas sobre el léxico bbadha en dispositivos Android sin conectividad, con la salvaguarda determinista corrigiendo la recuperación paramétrica (que por sí sola solo alcanza 5,56 % en `bbadha_eval_v1`, elevado a 47,78 % con RAG híbrido y a 81,11 % con el motor determinista).
- **Asistente sanitario móvil con guardas clínicas**: integrado en la app `com.musantek.sautilm` junto con `ClinicalMobileGuard`, el modelo genera respuestas informativas de salud en suajili o francés para personal sanitario en zonas sin red, bloqueando cualquier sugerencia de dosificación pediátrica libre no validada.
- **Asistencia educativa STEM básica offline**: como parte de la familia SautiLM-Jua-STEM, se usa para explicaciones y ejercicios en enseñanzas básicas en contextos donde no hay acceso a internet, aprovechando el tamaño reducido (283 MB) para instalación en terminales de bajo coste.
- **Verificación de citas legales en la RDC**: en combinación con `LegalCitationVerifier`, el modelo ayuda a redactar borradores de documentos con referencias a la normativa DRC/OHADA que luego son verificadas por el módulo determinista antes de mostrarse al usuario, evitando alucinaciones de citas legales.
- **Clasificación y enrutado previo en pipelines de voz offline**: el modelo actúa como primera etapa de comprensión de texto transcrito por sistemas de reconocimiento de voz locales, alimentando una futura capa de enrutado (tier SautiLM-Radi, < 50 ms) para decidir qué módulo especializado responde.
- **Traducción y ayuda a la redacción trilingüe suajili-francés-inglés**: para agentes comunitarios y ONG que operan en contextos multiidioma en África Oriental, el modelo permite redactar mensajes o resúmenes en los tres idiomas del modelo sin conexión.
- **Formularios y asistentes de campo en agricultura**: junto con `SautiLM-Nuru-Agri` (clasificador de visión TFLite), el modelo interpreta resultados de clasificación de imágenes de cultivos y genera recomendaciones textuales interpretables por agricultores en suajili.

## Benchmarks y rendimiento

| Evaluación | Resultado (base 0-step) | Resultado (SautiLM-Jua) | Notas |
|---|---|---|---|
| Verificación de runtime | 10/18 | 11/18 | Test interno del autor |
| `domain_eval_v2` (semántico paramétrico) | no disponible | 15,0 % | Reconocido como insuficiente por el propio autor |
| `bbadha_eval_v1` (paramétrico puro) | no disponible | 5,56 % | Uso solo con guardas |
| `bbadha_eval_v1` (RAG híbrido) | no disponible | 47,78 % | Requiere motor externo |
| `bbadha_eval_v1` (`BbadhaDeterministicLexiconEngine`) | no disponible | 81,11 % | Motor determinista externo, no del modelo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son evaluaciones internas del autor y la mayoría miden el sistema completo, no el modelo por sí solo.

## Requisitos de hardware

- **VRAM / memoria para inferencia**: no requiere VRAM; el bundle LiteRT-LM ocupa 283,48 MB en disco y el requisito mínimo es ≥ 2 GB de RAM total en dispositivo.
- **GPU recomendadas**: no aplica para ejecución móvil; el modelo está optimizado para CPU ARM Cortex-A53/A55 mediante LiteRT-LM. Para ejecución en escritorio con safetensors, se requiere una GPU con al menos 2-4 GB de VRAM (cálculo estimado, no confirmado por el autor).
- **Consumer GPU**: cabe holgadamente en cualquier GPU de consumo (≥ 4 GB), aunque su diseño objetivo es móvil; no se proporcionan cifras específicas para RTX 4090, etc.
- **Opciones de despliegue**: LiteRT-LM (runtime objetivo oficial, Android 8.0+ / API 26+); para los pesos safetensors se puede usar llama.cpp, Ollama, vLLM o TGI, aunque no están documentadas por el autor.
- **Latencia y throughput**: no disponible. El tier SautiLM-Radi anunciado apunta a < 50 ms, pero corresponde a un modelo futuro, no a SautiLM-Jua.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue móvil offline | Idiomas |
|---|---|---|---|---|---|
| SautiLM-v1 (SautiLM-Jua) | 270M | 2048 | Gemma Terms of Use | Sí, LiteRT-LM (283 MB) | sw, fr, en |
| `unsloth/gemma-3-270m-it` (base) | 270M | 2048 | Gemma Terms of Use | Sí (vía conversión) | multilingüe (según model card original) |
| Gemma 3 1B IT | 1B | no disponible en esta búsqueda | Gemma Terms of Use | Parcial; mayor huella | multilingüe |
| SautiLM-Kuu 1B (misma familia) | 1B | no disponible | Gemma Terms of Use (según familia) | Sí, orientado a móvil superior | sw, fr, en (según familia) |

Los datos de contexto y benchmarks de los modelos comparados no están detallados en la información proporcionada; las comparativas anteriores se limitan a lo confirmado. No se dispone de comparativas con modelos de tamaño similar fuera de la familia Gemma 3.

## Limitaciones y advertencias

- **Rendimiento semántico muy bajo sin guardas**: el autor documenta 15,0 % en `domain_eval_v2` y 5,56 % en `bbadha_eval_v1` con pesos paramétricos puros. El modelo **nunca debe usarse en producción sin los módulos deterministas** (`BbadhaDeterministicLexiconEngine`, `ClinicalMobileGuard`, `LegalCitationVerifier`).
- **Prohibiciones explícitas de uso**: dosificación pediátrica en texto libre, citas legales sin verificación y recuperación no asistida de diccionario están vetadas por política del propio autor (`sautilm_sdk.MODEL_TIER_POLICY`).
- **Riesgo de alucinación elevado**: dado el tamaño (270M) y la evaluación de runtime de 11/18, la fiabilidad factual en dominios especializados es baja.
- **Ventana de contexto limitada a 2048 tokens**, insuficiente para documentos largos o conversaciones multi-turno extensas.
- **Cobertura idiomática limitada a suajili, francés e inglés**: no se garantiza competencia en otras lenguas africanas ni en variantes dialectales del bbadha fuera del léxico incluido.
- **Licencia Gemma Terms of Use**: impone condiciones específicas de uso comercial y redistribución, incluida la prohibición de usos dañinos; es responsabilidad del integrador revisar el cumplimiento antes del despliegue comercial.
- **Base Gemma 3 preentrenada por Google**: los sesgos heredados del modelo base no han sido auditados específicamente en el ajuste.
- **Hardware de destino muy restringido**: Android 8.0+, ARM Cortex-A53/A55 y ≥ 2 GB de RAM; no apto para otros entornos sin reconversión.
- **Ecosistema en desarrollo**: SautiLM-Radi (< 50 ms) es un modelo planificado, y Kuu-Ius / Kuu-Med están en fase pre-piloto; el ecosistema completo todavía no está en producción general.

## Enlaces

- Hugging Face: https://huggingface.co/sautilm/SautiLM-v1
- Modelo base: https://huggingface.co/unsloth/gemma-3-270m-it
- Sitio del proyecto SautiLM: https://sautilm.com
- Socio técnico MusanTek: https://www.musantek.com
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
