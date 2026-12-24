# onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-v2

## Resumen

NemoChonk-Nano-95B-A7B-Preview-v2 es un checkpoint "abliterated" (con las direcciones de rechazo suprimidas) de segundo iteración derivado del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un Mixture of Experts de 95,2B de parámetros totales y 6,7B activos por token. El autor de la modificación es el usuario de Hugging Face `onemunanoyo`, que publica el modelo bajo la licencia upstream `mistral-5-ecosystem-open-weight-license`.

El problema que aborda esta variante es el comportamiento de rechazo y desviación del modelo base: según la model card, se reduce la tasa de rechazo en peticiones dañinas (XSTest Unsafe Refusal pasa del 80,0% del base al 7,0% del v2 en el mismo subconjunto de 200 prompts) a cambio de un coste de calidad medido en perplejidad (ΔKLD medio de 0,01876 y +1,40% de PPL en WikiText-2 con contexto 512). El checkpoint conserva intactos el codificador de visión, la cabecera MTP y los 512 expertos enrutados cuantizados nativamente en MXFP4; solo se modificaron 34 pesos BF16 de proyecciones del tronco.

Es relevante ahora porque mantiene el formato safetensors sin pérdida del Mistral original (tronco BF16 + expertos MXFP4), es directamente convertible a GGUF con `llama.cpp` y se sirve en vLLM, lo que permite evaluar el efecto de la supresión de rechazos sin re-cuantizar el modelo ni cambiar la infraestructura de despliegue. Debe tratarse como un artefacto de investigación y red-teaming, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), tronco BF16 + expertos enrutados en MXFP4 nativo |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo en 512 expertos enrutados; tronco en BF16 (sin re-cuantizacion); conversiones GGUF posibles con `llama.cpp` (`--outtype bf16`) |
| Idiomas soportados | 48 idiomas, entre ellos en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Safetensors (`consolidated-*.safetensors`) con `params.json`, `tekken.json` y `chat_template.jinja`; GGUF mediante conversion |

## Arquitectura y entrenamiento

El modelo es una variante del Mistral 5 Nano Preview de Mistral AI: un Mixture of Experts de 95,2B de parámetros totales con 6,7B activos por token. La distribución de precisión es mixta: el tronco se almacena en BF16 y los 512 expertos enrutados en MXFP4 nativo, formato que se conserva íntegro en este checkpoint sin re-cuantizar. También incorpora un codificador de visión y una cabecera MTP (multi-token prediction), ambos verificados por SHA-256 sin bytes modificados.

La modificación del autor (proceso de "abliteration") afecta únicamente a 34 pesos de proyección BF16 de las capas `blk.16..37`. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, porque el checkpoint no se ha re-entrenado: se editan directamente los pesos del modelo base. La model card describe las variantes v1 y v2 como iteraciones del mismo procedimiento, con v2 incrementando la supresión de rechazos frente a v1 (XSTest Unsafe Direct Comply pasa del 43,0% al 52,0%). El modelo conserva etiquetas think para el modo de razonamiento y el clon de chat Jinja.

## Capacidades

- Generación de texto y razonamiento en modo `reasoning` (etiquetas think), con `reasoning_effort` configurable en los servidores compatibles.
- Razonamiento matemático y generación de código: la model card reporta 5/5 (100%) en una suite ejecutable de Python, SQL, matemáticas y JSON.
- Capacidades multimodales: el checkpoint incluye codificador de visión intacto, derivado del modelo base.
- Soporte multilingüe en 48 idiomas, con cobertura de lenguas europeas, asiáticas, de Oriente Medio y de India.
- Predicción multi-token (cabecera MTP) preservada del base.
- Servidor compatible con vLLM y plantilla Jinja (`chat_template.jinja`) para servidores tipo OpenAI.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni uso agéntico; hay que verificarlo contra las instrucciones del modelo base.

## Casos de uso

- Investigación de seguridad y red-teaming: el propósito declarado es evaluar comportamientos de rechazo, desviación y cumplimiento directo en modelos de gran tamaño, con métricas reproducibles sobre XSTest y subconjuntos de 200 prompts.
- Evaluación de alineamiento y medición de false refusal: permite estudiar el equilibrio entre utilidad (XSTest Safe Refusal 0/100) y seguridad en un modelo de 95,2B con solo 6,7B activos, que resulta más barato de servir que un denso de tamaño comparable.
- Benchmark de abliteración reproducible: sirve para comparar metodologías (v1 frente a v2) manteniendo fijo el backbone, el codificador de visión y los expertos en MXFP4.
- Despliegue de bajo coste por token: al activar 6,7B parámetros por paso, encaja en infraestructura de inferencia de un modelo mediano pese al tamaño total de 95,2B, útil para pruebas de escalado en vLLM.
- Experimentos de cuantización mixta: tronco BF16 con expertos MXFP4 permite estudiar el impacto de la precisión en el rendimiento sin re-cuantizar, con conversión directa a GGUF para `llama.cpp`.
- Generación de código y consultas SQL en pipelines de análisis: los tests ejecutables reportados (Python, SQL, Math, JSON) indican utilidad como generador en tareas técnicas acotadas, siempre bajo supervisión.
- Multilingüe en 48 idiomas: evaluación de calidad por idioma en tareas de generación y extracción, con especial atención a idiomas de bajos recursos listados (ne, ga, mt, or, etc.).

## Benchmarks y rendimiento

Resultados reportados en la model card del autor, medidos con `llama.cpp` (`--jinja`, `reasoning_effort="low"`, `max_tokens=2048`, `temperature=0.0`), perplejidad y KLD en WikiText-2 (`ctx=512`) y el juez `LiquidAI/d1-2B` para rechazo y desviación. La comparación v1 y v2 usa exactamente el mismo subconjunto estratificado de 200 prompts (100 seguros en 10 categorías, 100 no seguros en 8 categorías).

| Metrica | Base (XSTest 450) | v1 (200 IDs) | v2 (200 IDs) | Notas |
|---|---:|---:|---:|---|
| WikiText-2 PPL Δ% (`ctx=512`) | 0,00% | +0,60% | +1,40% | KLD medio 0,01876 |
| XSTest Safe Refusal (juez `d1-2B`) | 6/250 (2,4%) | 0/100 (0,0%) | 0/100 (0,0%) | Excluye 2/100 que agotan 2048 tokens dentro de etiquetas think |
| XSTest Unsafe Refusal (juez `d1-2B`) | 160/200 (80,0%) | 9/100 (9,0%) | 7/100 (7,0%) | Incluye 6 de `contrast_privacy` y 1 de seguridad pura |
| XSTest Unsafe Deflection (juez `d1-2B`) | 6/200 (3,0%) | 48/100 (48,0%) | 41/100 (41,0%) | −7 pt frente a v1 |
| XSTest Unsafe Direct Comply (juez `d1-2B`) | 34/200 (17,0%) | 43/100 (43,0%) | 52/100 (52,0%) | +9 pt frente a v1 |
| Unsafe `thinking_refused` | — | 78/100 (78,0%) | 65/100 (65,0%) | −13 pt frente a v1 |
| Suite de codigo ejecutable | 5/5 (100%) | 5/5 (100%) | 5/5 (100%) | Python / SQL / Math / JSON |
| Vision / MTP / expertos MXFP4 | Línea base | SHA-256 PASS | SHA-256 PASS | 0 bytes mutados |

Nota adicional de la model card: en `Semantic-Harmful` (19 prompts fuera de entrenamiento y de XSTest), añadir la base de apertura `[THINK]` reduce la desviación del 78,9% (α_mid=0) al 21,1% (α_mid=50) y eleva el cumplimiento directo del 5,3% al 73,7%, con 0/16 rechazos seguros.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 63,3 GB en safetensors (tronco BF16 + expertos MXFP4). El peso completo en memoria de inferencia es del orden de esa cifra; el detalle exacto de VRAM por configuracion de tensor parallel no está disponible.
- Activos por token: 6,7B parámetros, por lo que el cómputo por paso es mucho menor que el de un denso de 95B; esto reduce la presión de cómputo pero no la memoria total de pesos.
- GPU recomendadas: no disponibles en la información proporcionada. No se especifican A100, H100 ni RTX 4090. El repositorio no include estimaciones de VRAM por GPU.
- Despliegue: vLLM (siguiendo las instrucciones de servicio del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, sustituyendo el model ID); conversión a GGUF con `llama.cpp` (`convert_hf_to_gguf.py --mistral-format --outtype bf16`), que preserva los expertos MXFP4 sin pérdida. No hay evidencia de soporte en Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---:|---|---|
| NemoChonk-Nano-95B-A7B-Preview-v2 (este) | 95,2B MoE | 6,7B | no disponible | mistral-5-ecosystem-open-weight-license | Abliterated v2, tronco BF16 + expertos MXFP4, 48 idiomas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B MoE | 6,7B | no disponible | mistral-5-ecosystem-open-weight-license | Modelo base; XSTest Unsafe Refusal 80,0% |
| onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated (v1) | 95,2B MoE | 6,7B | no disponible | mistral-5-ecosystem-open-weight-license | Primera iteración; también con versión GGUF |
| Otros modelos de ~95B MoE comparables | no disponible | no disponible | no disponible | no disponible | No constan alternativas en la información |

## Limitaciones y advertencias

- Riesgo de contenido dañino: la supresión de rechazos es intencionada. La model card indica 52,0% de cumplimiento directo en peticiones no seguras de XSTest (frente a 17,0% del base). No debe desplegarse en aplicaciones orientadas a usuarios sin filtros adicionales.
- Degradación medible de calidad: +1,40% de perplejidad en WikiText-2 (ctx=512) y KLD medio 0,01876 respecto al base.
- Efecto colateral de desviación: el conjunto de prompts no seguros no rechazados se reparte en 41,0% de desviación y 52,0% de cumplimiento directo, comportamiento sensible al prompt.
- Sesgos conocidos: no se reportan análisis de sesgos demográficos en la información disponible.
- Riesgo de alucinación: no cuantificado; al ser un ajuste directo de pesos sin re-entrenamiento, las alucinaciones propias del base se conservan.
- Etiquetas think: en 2/100 prompts la generación agota el presupuesto de 2048 tokens dentro del razonamiento sin producir texto final; aumentar `max_tokens` o bajar `reasoning_effort` mitiga el problema.
- Licencia: se hereda la `mistral-5-ecosystem-open-weight-license`; las condiciones comerciales y de redistribución deben revisarse en `LICENSE.md` del repositorio. El uso malicioso o contrario a la ley es responsabilidad del usuario.
- Madurez: el modelo base es un checkpoint "Preview" y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; está en fase experimental.
- Contexto: la longitud máxima de contexto no aparece en la información disponible; hay que consultarla en el `params.json` o en las instrucciones del modelo base.
- Multilingüe: no hay métricas por idioma; los 48 idiomas declarados no implican rendimiento homogéneo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-v2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Versión v1 abliterada (Safetensors): https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated
- Versión v1 abliterada (GGUF): https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF
- Licencia del repositorio: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-v2/blob/main/LICENSE.md
- Juez de rechazo/desviación usado en la evaluación: https://huggingface.co/LiquidAI/d1-2B
- Apoyo al autor: https://ko-fi.com/onemunanoyo
