# Trecto/Qwen4-35B-A3B-Unbound-1.4-BCQ-M

## Resumen
Qwen4-35B-A3B-Unbound-1.4-BCQ-M es una cuantización en formato BCQ-M (tier medio) del modelo nokeepai/Qwen4-35B-A3B-Unbound v1.4, un fine-tune sin capa de seguridad (uncensored) del Qwen4-35B-A3B original. Lo publica el autor Trecto y está pensado específicamente para ejecutarse en GPUs AMD BC-250 (16 GB de VRAM) mediante el runtime PreonStar (p36), con soporte Vulkan.

El modelo mantiene la arquitectura MoE de Qwen4-35B-A3B, con unas capacidades multimodales (pipeline image-text-to-text) y multilingües (en, zh, pt, es, ja, ko, ru, ar). La cuantización BCQ-M reduce el peso residente en VRAM a 12,43 GiB y preserva la calidad respecto al teacher BF16, con una KL media de 0,0448 y un top-1 del 94,37 % en el conjunto eval6.

Su relevancia radica en habilitar modelos MoE de ~20,5 mil millones de parámetros en hardware consumer con una velocidad de decodificación de 99,3 t/s (sin MTP) y 154,2 t/s (con MTP), además de ofrecer contextos seguros de hasta ~160K tokens en una BC-250.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (transformer con GDN, hyper-connections y router; MTP opcional) |
| Parámetros totales | 20.480.458.752 (20,48 B según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | ~160K seguro con SealKV K4V2 (16 GB BC-250); ~214K con K2V2; ~131K con Q4/Q4 sin MTP |
| Tipos de cuantización | BCQ-M (q8r/q6r en trunk, XCOAL + u8 scales en expertos, lm_head bucketed q8r/nf4b, PLE q4 o Q8_0); visión q6r o q8r |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingual |
| Licencia | apache-2.0 (con términos de atribución de nokeep en NOTICE) |
| Formato de pesos | BCQ-M nativo (no GGUF); safetensors por capa + binarios GGUF para PLE y mmproj de visión |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura MoE de Qwen4-35B-A3B, que el autor describe con un trunk de atención/GDN/hyper-connection/router y 40 capas de expertos enrutados (`experts_00..39.safetensors`), además de una tabla PLE n-gram host-mmap y un head MTP opcional para decodificación especulativa. El `lm_head` utiliza un esquema bucketed con 72.700 filas calientes en q8r y 175.620 filas frías en nf4b.

La cuantización BCQ-M se evaluó contra el teacher BF16 de Unbound v1.4 con el evaluador `bcq_eval6.py`, sin cuantización de KV en tiempo de ejecución. Los expertos fueron recuantizados respecto a la build 1.3; el head, PLE y MTP son idénticos a versiones anteriores. El modelo base Unbound v1.4 es un fine-tune que elimina la capa de seguridad de Qwen4-35B-A3B; no se dispone de detalles sobre datos de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO) en la información proporcionada.

## Capacidades
- Generación de texto, razonamiento, matemáticas y código (evaluado en dominios tools, agentic_code, math y chat).
- Capacidad multimodal image-text-to-text con proyector de visión opcional (mmproj q6r o q8r).
- Tool calling y function calling (dominio tools evaluado con PPL 1,464 y top-1 97,74 %).
- Razonamiento agéntico multi-paso y generación de código de agente (dominio agentic_code con KL 0,0351).
- Multilingüe en inglés, chino, portugués, español, japonés, coreano, ruso y árabe.
- Decodificación especulativa vía head MTP opcional (`--mtp-draft 5 --mtp-margin 1.0`).
- Modo sin censura (uncensored): sigue instrucciones que Qwen4-35B-A3B original rechaza.

## Casos de uso
- Agentes de código en pipelines de CI/CD: el modelo puede generar y revisar código con tool calling y razonamiento multi-paso (dominio agentic_code evaluado), integrándose como paso de generación y validación en automatizaciones.
- Atención al cliente o chat conversacional en local: con contextos de ~160K tokens en una BC-250, permite conversaciones multi-turno extensas sin depender de la nube, aunque requiere una capa externa de moderación.
- Asistentes de análisis de imágenes: el proyector de visión opcional (q6r/q8r) permite consultas sobre documentos o capturas dentro del mismo runtime Vulkan.
- Inferencia de modelos de ~20B MoE en hardware consumer AMD BC-250: el formato BCQ-M está optimizado para 12,43 GiB de VRAM y ofrece velocidades de 99–154 t/s, viable para servidores de pruebas locales.
- Evaluación de modelos sin censura en entornos controlados: útil en investigación sobre comportamientos de modelos sin alineamiento de seguridad, con las precauciones adecuadas.
- Traducción y procesamiento multilingüe (en, zh, pt, es, ja, ko, ru, ar): el modelo soporta ocho idiomas y puede gestionar tareas de traducción o resumen en esos idiomas en local.
- Experimentación con decodificación especulativa (MTP): el head MTP incluido permite probar técnicas de aceleración de decodificación en el runtime p36.

## Benchmarks y rendimiento

Evaluación eval6 frente al teacher BF16 de Unbound v1.4 (top-4096, sin cuantización KV en runtime):

| Dominio | Tokens | BF16 PPL | BCQ-M PPL | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,465 | 1,464 | 0,0162 | 97,74 % | 99,98 % |
| agentic_code | 10.013 | 2,481 | 2,487 | 0,0351 | 94,13 % | 99,78 % |
| math | 14.916 | 1,874 | 1,855 | 0,0458 | 95,99 % | 99,91 % |
| chat | 17.080 | 3,256 | 3,265 | 0,0587 | 92,04 % | 99,83 % |
| Todos los tokens de asistente | 47.398 | 2,359 | 2,355 | 0,0448 | 94,37 % | 99,86 % |

El control GPTQ obtuvo 0,1267 KLD y 89,0 % top-1. No se midieron eval6 sobre el runtime p36, pass@1 ni la comprobación del head multilingüe.

Velocidad en AMD BC-250 (`p36-bench`, contexto 2K, 128 tokens, PreonStar `393480d`, PLE Q8_0, 2026-12-19):

| Modo | Decode |
|---|---:|
| MTP off | 99,3 t/s |
| MTP on (`--mtp-draft 5 --mtp-margin 1.0`) | 154,2 t/s |

Prefill: 904 t/s a 2K.

## Requisitos de hardware
- VRAM residente: 12,43 GiB en BCQ-M; encaja en GPU AMD BC-250 de 16 GB.
- PLE en host mmap: opcional Q8_0 de 20,27 GiB; la tabla q4 ocupa 10,13 GiB.
- Visión: proyector q6r de 338 MiB o q8r de 444 MiB.
- GPU recomendadas: AMD BC-250 (objetivo principal, Vulkan). Otras GPU Vulkan no están documentadas.
- Runtime: exclusivamente PreonStar (`p36`), no compatible con llama.cpp, vLLM, Ollama ni TGI por usar formato BCQ-M nativo.
- Commit mínimo de PreonStar: `4882b3d`+ (bucketed head) y `9c7d94e`+ (Q8_0 PLE).
- Latencia/throughput: decode 99,3 t/s sin MTP y 154,2 t/s con MTP; prefill 904 t/s a 2K en BC-250.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen4-35B-A3B-Unbound-1.4-BCQ-M (este) | 20,48 B (MoE) | ~160K–214K (según KV) | BCQ-M (PreonStar) | Apache-2.0 | Hugging Face (512 descargas) |
| nokeepai/Qwen4-35B-A3B-Unbound (base) | ~35B (según nombre) | no disponible | safetensors/BF16 | Apache-2.0 según base | Hugging Face |
| Trecto/Qwen4-35B-A3B-BCQ-M (versión 1.3) | ~20,48 B | similar | BCQ-M | Apache-2.0 | Hugging Face |

No hay datos de benchmarks comparativos de los modelos base en la información disponible.

## Limitaciones y advertencias
- Modelo sin capa de seguridad: sigue instrucciones dañinas que Qwen4-35B-A3B rechaza; no debe exponerse a usuarios finales sin moderación propia.
- Formato BCQ-M propietario: solo funciona con PreonStar, lo que limita la portabilidad frente a GGUF o safetensors estándar.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han reportado métricas de pass@1 ni evaluación de head multilingüe.
- Evaluación limitada: eval6 se hizo con el evaluador Torch, no sobre el runtime p36; no hay datos de benchmarks estándar como MMLU o HumanEval.
- Tamaño del repo de 48,1 GB; las tablas PLE consumen RAM de host (hasta 20,27 GiB con Q8_0).
- Licencia Apache-2.0 pero con términos de atribución de nokeep (NOTICE) que deben respetarse.
- El contexto seguro depende de la configuración KV (SealKV) y del presupuesto de 16 GB de la BC-250.

## Enlaces
- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.4-BCQ-M
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Versión previa BCQ-M: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
- Repositorio PreonStar (p36): https://github.com/Trecto34/PreonStar
- Sitio nokeep: https://nokeep.ai
