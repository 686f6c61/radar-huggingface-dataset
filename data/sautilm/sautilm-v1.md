# sautilm/SautiLM-v1

## Resumen

SautiLM-Jua es un ajuste fino (fine-tuning) del modelo Gemma 3 270M IT de Google, desarrollado por el colectivo SautiLM / MusanTek Research en Bunia (Ituri, República Democrática del Congo). Se presenta como un modelo de IA de borde (edge-AI) 100% offline orientado a dispositivos Android de gama baja, con un enfoque explícito en el multilingüismo de África Oriental (swahili, francés e inglés) y en dominios verticales como salud, agricultura, educación y derecho.

El modelo se distribuye principalmente como un artefacto LiteRT-LM (`sautilm-jua.litertlm`, 283,48 MB) cuantizado en INT8 con formato `dynamic_wi8_afp32`, pensado para ejecutarse en CPUs ARM Cortex-A53/A55 con un mínimo de 2 GB de RAM. La arquitectura subyacente es `Gemma3ForCausalLM` con 18 capas, `hidden_size=640` y una longitud de caché de 2048 tokens, lo que lo sitúa en la categoría de modelos ultracompactos.

Su relevancia actual reside en la propuesta de un ecosistema modular por niveles (Jua 270M, Kuu 1B/4B, Nuru TFLite y Radi en desarrollo) con salvaguardas deterministas obligatorias en producción. El autor es transparente sobre las limitaciones del modelo base a 270M parámetros y documenta métricas de evaluación internas que condicionan su uso a pipelines híbridos con RAG y verificadores deterministas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Gemma3ForCausalLM`), 18 capas, `hidden_size=640` |
| Parametros totales | 270M (modelo base Gemma 3 270M IT) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (`cache_length=2048`) |
| Tipos de cuantizacion | INT8 dinámico (`dynamic_wi8_afp32`) para LiteRT-LM |
| Idiomas soportados | sw (swahili), fr (francés), en (inglés) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | `.litertlm` (LiteRT-LM), safetensors en el repo |
| Tamano del repo | 1,7 GB |
| Tamano del artefacto principal | 283,48 MB (`sautilm-jua.litertlm`) |
| Modelo base | `unsloth/gemma-3-270m-it` |
| Hardware objetivo | Android 8.0+ (API 26+), ≥ 2 GB RAM, ARM Cortex-A53/A55 |
| Libreria | `litert-lm` |
| Datos de entrenamiento | 24.981 ejemplos verificados (1.150 entradas del diccionario Bbadha) |
| Entrenamiento | 476 pasos, LoRA `r=16, alpha=32`; train loss 2,3435; best val 2,1581 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 270M IT: un transformer decoder-only de 18 capas con dimensión oculta de 640 y ventana de caché de 2048 tokens. Sobre esta base se aplicó un ajuste fino con LoRA (`r=16`, `alpha=32`) durante 476 pasos, con una pérdida de entrenamiento final de 2,3435 y una mejor pérdida de validación de 2,1581. El conjunto de datos de ajuste consta de 24.981 ejemplos verificados, e incluye 1.150 entradas del diccionario Bbadha empaquetadas en `bbadha_lexicon.sqlite`.

La exportación se realizó mediante `litert-torch` con cuantización dinámica INT8 (`dynamic_wi8_afp32`), generando el artefacto `.litertlm` de 283,48 MB para ejecución en dispositivos Android. El autor declara un entrenamiento con "zero-leakage" y una verificación en tiempo de ejecución que pasa de 10/18 a 11/18 tras el ajuste. No se documentan detalles sobre la composición exacta del dataset, el uso de RLHF/DPO ni innovaciones arquitectónicas propias más allá de la integración con el ecosistema SautiLM.

## Capacidades

- Generación de texto en swahili, francés e inglés.
- Ajuste específico a dominios verticales mediante variantes del ecosistema: STEM, Lex (derecho Bbadha), Med, Agri, Ius (derecho DRC/OHADA), Fin y Civ.
- Integración con el motor determinista `BbadhaDeterministicLexiconEngine` para consulta léxica fiable.
- Soporte de ejecución 100% offline en dispositivos Android de gama baja.
- Empaquetado como artefacto LiteRT-LM para despliegue en aplicaciones móviles (`com.musantek.sautilm`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Consulta léxica offline en swahili: el modelo se combina con el motor determinista Bbadha (81,11% de precisión semántica declarada en `bbadha_eval_v1`) para ofrecer definiciones y traducciones sin conexión en zonas con conectividad limitada.
- Triage clínico móvil de baja complejidad: la variante `SautiLM-Jua-Med` se acompaña del `ClinicalMobileGuard` para evitar dosificación pediátrica en formato libre; adecuado para orientación inicial en centros de salud rurales de la RDC.
- Asistencia educativa STEM offline: `SautiLM-Jua-STEM` puede responder preguntas de contenido curricular en dispositivos Android de 2 GB de RAM, sin depender de la nube.
- Orientación jurídica preliminar: `SautiLM-Jua-Ius` (derecho DRC/OHADA) se usa junto con `LegalCitationVerifier` para evitar citas no fundamentadas, en un contexto de acceso limitado a servicios legales.
- Soporte agrícola en campo: `SautiLM-Jua-Agri` puede ofrecer respuestas sobre prácticas agrícolas en swahili y francés en dispositivos de bajo coste, sin cobertura de red.
- Integración en aplicaciones Android de terceros: gracias al artefacto LiteRT-LM de 283 MB, el modelo puede embeberse en apps que requieran procesamiento de lenguaje natural local con requisitos mínimos de hardware.
- Filtrado y clasificación de texto en pipelines híbridos RAG: el modelo puede actuar como componente generativo dentro de un sistema con recuperación, dado que su uso aislado está explícitamente desaconsejado por el autor.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Contexto |
|---|---|---|
| `domain_eval_v2` (semántico, pesos crudos) | 15,0% | Modelo 270M sin salvaguardas |
| `bbadha_eval_v1` (pesos crudos) | 5,56% | Modelo 270M sin salvaguardas |
| `bbadha_eval_v1` (híbrido con RAG) | 47,78% | Modelo + recuperación |
| `bbadha_eval_v1` (`BbadhaDeterministicLexiconEngine`) | 81,11% | Motor determinista, sin hardcoding |
| Verificación en runtime | 10/18 → 11/18 | Base 0-step frente a modelo ajustado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ≥ 2 GB de RAM en dispositivo (artefacto INT8 de 283,48 MB más overhead del runtime).
- CPU objetivo: ARM Cortex-A53/A55; no se documenta soporte GPU.
- Sistema operativo: Android 8.0+ (API 26+).
- Cabe en dispositivos móviles de gama baja; no se especifican requisitos para GPU de escritorio.
- Opciones de despliegue: runtime LiteRT-LM (`litert-lm`) integrado en la app `com.musantek.sautilm`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SautiLM-Jua | 270M | 2048 | sw, fr, en | Gemma Terms of Use | LiteRT-LM INT8 |
| Gemma 3 270M IT (base) | 270M | 2048 (cache) | multilingüe | Gemma Terms of Use | safetensors, GGUF |
| Qwen2.5-0.5B-Instruct | 500M | 32.768 | multilingüe | Apache 2.0 | safetensors, GGUF |
| SmolLM2-360M-Instruct | 360M | 8192 | principalmente inglés | Apache 2.0 | safetensors, GGUF |

La comparativa se limita a la categoría de modelos ultracompactos; no se dispone de datos de rendimiento comparables entre SautiLM-Jua y estas alternativas en los benchmarks publicados.

## Limitaciones y advertencias

- Con 270M parámetros, el modelo obtiene solo un 15,0% semántico en `domain_eval_v2` y un 5,56% en `bbadha_eval_v1` sin salvaguardas; el autor prohíbe explícitamente su uso en formato libre para dosificación pediátrica, citas legales no fundamentadas o recuperación léxica sin apoyo.
- En producción debe desplegarse emparejado con guardas deterministas (`BbadhaDeterministicLexiconEngine`, `ClinicalMobileGuard`, `LegalCitationVerifier`).
- Ventana de contexto limitada a 2048 tokens, insuficiente para conversaciones largas o documentos extensos.
- Cobertura lingüística restringida a swahili, francés e inglés; no se documentan otros idiomas.
- Licencia Gemma Terms of Use: impone restricciones de uso comercial y obligaciones de atribución que deben revisarse antes de integrar el modelo en productos.
- Riesgo de alucinación inherente a modelos de este tamaño; el autor lo reconoce y mitiga con RAG y verificadores externos.
- No se documentan sesgos específicos, pero el ajuste con 24.981 ejemplos verificados puede introducir sesgos de dominio y de la región de origen.
- El modelo está diseñado para Android/LiteRT-LM; no hay evidencia de soporte en otros runtimes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sautilm/SautiLM-v1
- Modelo base: https://huggingface.co/unsloth/gemma-3-270m-it
- Sitio web de SautiLM: https://sautilm.com
- MusanTek: https://musantek.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
