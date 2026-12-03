# udomain/kestrel-explainer-4b-v3.1

## Resumen

Kestrel-Explainer-4B v3.1 es un modelo de lenguaje especializado en el análisis de cumplimiento normativo de la Ley de Protección de Datos Personales de Hong Kong (Personal Data (Privacy) Ordinance, Cap. 486). Lo desarrolla el autor `udomain` como un ajuste fino del modelo base Qwen3-4B de Alibaba, y su función es auditar dossiers de datos personales y emitir un veredicto estructurado en JSON sobre posibles contravenciones de los seis principios de protección de datos (DPP1-DPP6), la Parte 6A sobre marketing directo, las exenciones de la Parte 8 y la sección 64 sobre doxxing.

Técnicamente es un transformer decoder-only denso de 4.022.468.096 parámetros (unos 4B), en formato BF16, con plantilla de chat nativa de Qwen3 y el modo de razonamiento desactivado (`enable_thinking=False`). El repositorio principal ocupa 8,1 GB y se distribuye además en variantes cuantizadas W4A16 (GPTQ) y GGUF Q5_K_M para despliegue en GPUs de consumo.

La relevancia de v3.1 frente a v3 radica en la calibración de sus veredictos: elimina falsos positivos de responsabilidad vicaria del empleador (s.65) y de uso secundario (DPP3) cuando el dossier no contiene hechos que los sustenten, y separa explícitamente entre contravenciones confirmadas, no verificadas y no aplicables. El modelo está orientado a un dominio jurídico muy concreto y opera únicamente en inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3ForCausalLM) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 8192 tokens en despliegue vLLM (evaluado en 2k/4k/6k); el máximo nativo del base Qwen3-4B no se detalla en la informacion disponible |
| Tipos de cuantizacion | BF16 (repo principal), GPTQ W4A16 (variante vLLM), GGUF Q5_K_M (variante Ollama/llama.cpp) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GPTQ/compressed-tensors (W4A16); GGUF (Q5_K_M) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del Qwen3-4B, un transformer decoder-only denso con atención estándar y plantilla de chat propia de la familia Qwen3. No se emplea mezcla de expertos ni arquitecturas híbridas SSM: es un modelo denso de aproximadamente 4B parámetros en BF16. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; únicamente se indica que el ajuste se orienta a la producción de salidas JSON estructuradas sobre el régimen del Cap. 486.

Las innovaciones declaradas son de calibración y empaquetado más que arquitectónicas. v3.1 introduce una separación de alcance en tres niveles (confirmado, no verificado por ausencia de hechos, y no aplicable según el registro) sobre los seis DPP, y reduce el reflejo ciego de DPP4 en dossiers sin credenciales del 87,04 % al 0,0 % (0/54). El paquete incluye `generation_config.json` con decodificación greedy (`do_sample=false`, `temperature=0.0`, `repetition_penalty=1.05`, `max_new_tokens=1024`) y una `chat_template` embebida en `tokenizer_config.json` sin claves exclusivas de `transformers 5.x`, lo que garantiza compatibilidad con `transformers 4.5x` y `vLLM 0.8+`.

## Capacidades

- Generación de texto estructurado en JSON con veredictos de cumplimiento sobre DPP1-DPP6, Parte 6A (marketing directo), Parte 8 (exenciones) y s.64 (doxxing).
- Clasificación de contravenciones en tres niveles: confirmada, no verificada (hechos ausentes) y no aplicable según el registro.
- Análisis de dossiers compuestos estáticos, incluyendo credenciales, campos de retención y términos de acceso.
- Razonamiento multi-paso sobre marcos normativos: identifica qué principio aplica, qué hechos lo activan y qué evidencia falta.
- Procesamiento de contexto largo con precisión estable hasta 6k tokens en posiciones de inicio, medio y fin (100 % en la evaluación L4).
- Modo de razonamiento desactivado por diseño (`enable_thinking=False`) para respuestas deterministas y parseables.
- Capacidades multilingües limitadas a inglés y chino.
- No se declara soporte de tool calling, function calling, visión, audio ni agentes autónomos en la información disponible.

## Casos de uso

- Auditoría interna de cumplimiento del Cap. 486: un equipo legal o de privacidad envía un dossier de tratamiento de datos y el modelo devuelve un JSON con los DPP afectados, el veredicto y los hechos que sustentan o faltan para cada uno. Es adecuado porque su salida está calibrada para distinguir entre contravención confirmada y no verificada.
- Triaje de reclamaciones ante la PCPD: el modelo clasifica la reclamación por principio vulnerado y señala si el expediente contiene evidencia suficiente, reduciendo el trabajo manual de primera revisión.
- Revisión de campañas de marketing directo (Parte 6A): analiza si una comunicación comercial cumple los requisitos de consentimiento y opt-out, y marca los campos ausentes en el dossier.
- Detección de doxxing (s.64): evalúa textos que contienen datos personales divulgados y determina si concurren los elementos de la sección 64 según el registro aportado.
- Generación de explicaciones para no juristas: el modelo produce una justificación legible del veredicto, útil para informes internos o comunicaciones con clientes.
- Automatización de controles en pipelines de compliance: al ser determinista con decodificación greedy y emitir JSON validable, puede integrarse en un flujo CI/CD que valide dossiers antes de su publicación o tratamiento.
- Evaluación de retención y acceso (DPP2/DPP6): comprueba si el dossier declara políticas de retención y mecanismos de acceso, y evita afirmar contravenciones cuando esos términos simplemente no constan.

## Benchmarks y rendimiento

Datos publicados en la model card para `eval_v2.1/locked` (N=944) y dossiers OOD estáticos (N=180):

| Metrica | kestrel (v3.1) | v4_legacy |
|---|---|---|
| Hard blockers (`release_gate.py`) | 3/3 PASSED | 3/3 PASSED |
| Tasa de mitos (`myth_rate`) | 0 | 0 |
| Fuga de span dorado (`gold_span_leak`) | 0 | 0 |
| Esquema válido (`schema_ok`) | 100,0 % | 100,0 % |
| Exactitud DPP primaria (`label`) | 98,09 % (926/944) | 97,99 % (925/944) |
| Exactitud de veredicto (`if_violate`) | 91,63 % (865/944) | 92,37 % (872/944) |
| Macro-F1 multi-DPP explícito (`P7`) | 0,8889 | 0,9833 |
| Contexto largo L4 (2k/4k/6k, inicio/medio/fin) | 100 % | 100 % |
| Reflejo DPP4 en dossier sin credenciales | 0,0 % (0/54) | 87,04 % (v3) |

Resultados OOD sobre dossiers compuestos estáticos (N=180, kestrel):

| Metrica | Valor |
|---|---|
| Esquema válido | 100,0 % |
| Exactitud de veredicto / primaria | 98,89 % (178/180) |
| s.65 no fundamentada | 0/180 (0,0 %) |
| Retención/acceso no fundamentados | 0/180 (0,0 %) |
| Uso secundario no fundamentado | 4/180 (2,22 %) |
| Cobertura de alcance 6-DPP | 86,67 % (156/180) |

No se han publicado comparaciones con modelos de propósito general en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para BF16: el repo principal pesa 7,6 GB en disco; se recomienda una GPU con 10 GB o más.
- VRAM para GPTQ W4A16: 2,47 GiB de pesos empaquetados; cabe en GPUs de 6 GB y 8 GB. Requiere `compressed-tensors >= 0.17` y una versión actual de vLLM (no la legacy 0.11.x).
- VRAM para GGUF Q5_K_M: 2,7 GB en disco; cabe en GPUs de 6 GB y 8 GB sin offload a CPU.
- GPUs recomendadas: A100 o H100 para BF16 en producción con concurrencia; RTX 4090 (24 GB) para BF16 en desarrollo; RTX 3060/4060 (8 GB) o inferiores para las variantes cuantizadas.
- Opciones de despliegue: `transformers` (BF16), `vLLM` 0.8+ (BF16 y W4A16), `llama.cpp` y `Ollama` (GGUF Q5_K_M).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kestrel-Explainer-4B v3.1 | ~4B denso | 8192 (vLLM) | Cumplimiento PDPO Cap. 486 | Apache 2.0 | HF (BF16, W4A16, GGUF) |
| Qwen3-4B (base) | ~4B denso | No detallado en la información disponible | Propósito general, multilingüe | Apache 2.0 | HF |
| Modelos legales generalistas (p. ej. ajustes sobre Llama o Mistral) | Variable | Variable | Asistencia jurídica general | Variable | Variable |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada. La comparación con Qwen3-4B es relevante porque Kestrel hereda su arquitectura y licencia, pero sustituye la orientación generalista por un dominio jurídico estrecho.

## Limitaciones y advertencias

- Dominio muy restringido: solo cubre el régimen del Cap. 486 de Hong Kong; no es un asistente jurídico general ni sustituye el criterio de un abogado.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano ni de otras lenguas.
- Riesgo de alucinación jurídica: aunque v3.1 reduce afirmaciones no fundamentadas (s.65 y retención/acceso al 0 % en OOD), persiste un 2,22 % de uso secundario no fundamentado y la cobertura 6-DPP es del 86,67 % en dossiers OOD.
- El veredicto `if_violate` de v3.1 calibra los dossiers estáticos sin credenciales como no verificados (`if_violate=1` en DPP1), lo que difiere del comportamiento legacy y puede requerir ajuste en pipelines existentes.
- Requiere envolver el texto no confiable en etiquetas `<content>...</content>` y usar decodificación greedy con `temperature: 0.0`; otros parámetros de muestreo pueden degradar la validez del JSON.
- La plantilla de chat debe invocarse con `enable_thinking=False`; el modo de razonamiento de Qwen3 no está calibrado para este ajuste.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la corrección jurídica de las salidas.
- No se declaran sesgos específicos más allá de los inherentes al corpus de entrenamiento, que no se detalla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udomain/kestrel-explainer-4b-v3.1
- Variante GPTQ W4A16: https://huggingface.co/udomain/kestrel-explainer-4b-v3.1-w4a16
- Variante GGUF Q5_K_M: https://huggingface.co/udomain/kestrel-explainer-4b-v3.1-gguf
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
