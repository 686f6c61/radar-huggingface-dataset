# Uzhi-AI/Uzhi-Decide-9B

## Resumen

Uzhi-Decide-9B (优智决策 9B) es un modelo de decisión calibrado de 9.653 millones de parámetros desarrollado por Uzhi-AI mediante post-entrenamiento sobre Qwen/Qwen3.5-9B en BF16 sin pérdida (19 GB de pesos). Su propósito no es la generación de texto libre, sino la evaluación de decisiones tipadas: recibe un estado contextual (texto, JSON o entrada multimodal de imagen/documento) junto con una o varias preguntas estructuradas y devuelve distribuciones de probabilidad calibradas sobre las opciones propuestas.

El modelo cubre tres modalidades de pregunta: `choice` (entre 2 y 255 opciones candidatas en un único paso forward), `noul` binaria (probabilidad sí/no) y `score` ordinal (distribución sobre 0..K-1 y valor esperado). Está diseñado como "System-1": responde en un único prefill de vLLM sin tokens de decodificación en el modo por defecto, lo que permite latencias de un solo paso en GPU de 24 GB (RTX 4090) o aceleradores de 64 GB (Ascend 910B).

Su relevancia actual radica en que ocupa la primera posición mundial entre modelos de 9B o menos en el índice oficial `apolinario/decision-index` 0.3 (57,28 de Decision Index en el panel completo de 37 benchmarks, con 140.178 peticiones), superando a referencias de 27B como Kev 27B (56,69) y superando a JPT-9B (46,96) en 10,32 puntos. Incluye además visión nativa con los 333 pesos visuales del modelo base intactos bit a bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen/Qwen3.5-9B, con registros latentes (latent-registers) y profundidad adaptativa |
| Parametros totales | 9.653.104.368 (9,65B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 sin perdida (19 GB); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se post-entrena en BF16 sin pérdida, conservando los 333 pesos nativos de visión del modelo base sin modificar (`visual_keys_modified = 0`, `all_finite = true`), lo que garantiza que las capacidades multimodales originales no sufren degradación. La arquitectura incorpora mecanismos de "latent registers" y profundidad adaptativa, orientados a producir decisiones calibradas en un único pase de prefill.

El entrenamiento se centra en "typed decisions" (decisiones tipadas) y probabilidades calibradas, con el objetivo de que las distribuciones de salida sean fiables para tareas de clasificación, enrutamiento, guardrails, evaluación (judge) y modelos de recompensa. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La variante publicada (`v1.0`) supera a su backbone interno `v8.0` en `v8_val_clean` (2.145 muestras) con un 92,07% / 92,89 AA (+0,74 pp) y en 8 subconjuntos oficiales del decision-index (+0,44 pp).

## Capacidades

- Evaluación de decisiones tipadas: `choice` (2-255 opciones en un único forward), `noul` binaria (sí/no) y `score` ordinal (0..K-1 con valor esperado).
- Salida de distribuciones de probabilidad calibradas sobre todas las opciones suministradas.
- Inferencia en un único prefill de vLLM con 0 tokens de decodificación en modo por defecto.
- Procesamiento multimodal nativo de imagen, documento y texto (image-text-to-text) con pesos visuales intactos.
- Soporte de estado contextual en texto plano o JSON.
- Profundidad adaptativa mediante el runtime externo Uzhi-Decide Engine (salida temprana en capas intermedias con T=1.0 y calibración híbrida que preserva el orden).
- Aplicaciones de clasificación, enrutamiento (routing), guardrails, juez (judge) y modelo de recompensa (reward-model).
- Capacidades multilingües limitadas a inglés y chino.

## Casos de uso

- Enrutamiento de consultas en sistemas multiagente: dado un estado y un conjunto de agentes candidatos, `choice` devuelve la probabilidad calibrada de cada uno en un único forward, lo que permite integrar el router en producción sin coste de decodificación.
- Guardrails de seguridad en línea: con `noul` binaria, el modelo puntúa si una entrada o acción debe bloquearse; su latencia de un solo paso (p50 de 134,7 ms en el panel de referencia) es compatible con filtros en tiempo real.
- Clasificación zero-shot de tickets y correos: `choice` sobre etiquetas definidas por el usuario, sin reentrenamiento, con distribuciones calibradas que permiten umbrales de confianza.
- Evaluación de respuestas (judge) y modelos de recompensa: `score` ordinal o `noul` para valorar salidas de otros modelos en pipelines de RLHF o filtrado, aprovechando la calibración de probabilidades.
- Verificación de documentos con componente visual: al conservar la visión nativa, puede clasificar capturas, formularios o páginas escaneadas junto con texto en una misma pregunta tipada.
- Triage médico-administrativo o financiero de baja latencia: decisiones `choice`/`score` sobre categorías predefinidas (prioridad, riesgo, categoría de reclamación) ejecutables en GPU de consumo de 24 GB.
- Auditoría y reproducibilidad de decisiones: el dataset companion DI03-Runs (140.178 filas) permite reproducir y comparar las puntuaciones del modelo en 37 benchmarks oficiales.

## Benchmarks y rendimiento

Resultados sobre el panel completo de 37 benchmarks del `apolinario/decision-index` 0.3 (140.178 peticiones, `"complete": true`):

| Modelo | Parametros | Decision Index (Skill) | Raw Index | Knowledge | Language | Retrieval | Tools | Arts |
|---|---|---|---|---|---|---|---|---|
| Torchcast Decision 27B | 27B | 65,10 | 73,59 | 46,66 | 71,93 | 66,85 | 84,53 | 54,37 |
| Perplexity Decider v1.1 | 27B | 62,25 | 71,49 | 47,55 | 67,44 | 61,26 | 80,13 | 49,94 |
| Cloudflare clef | Cerrado | 61,71 | 70,95 | 47,34 | 65,72 | 62,84 | 78,90 | 48,20 |
| Quyet-1.0-Large | Large | 60,79 | 69,75 | 50,25 | 68,40 | 69,77 | 65,18 | 41,87 |
| Fastino GLiDE no-thinking | 28B | 59,06 | 69,56 | 45,75 | 63,61 | 58,42 | 78,57 | 43,27 |
| TypeSafe Jev | Cerrado | 57,96 | 68,38 | 55,66 | 57,79 | 55,42 | 75,15 | 39,08 |
| **Uzhi-Decide-9B** | **9B** | **57,28** | **67,41** | **47,18** | **56,95** | **65,18** | **71,45** | **42,52** |
| Kev 27B | 27B | 56,69 | 67,53 | 45,67 | 60,53 | 68,79 | 66,82 | 30,89 |
| JPT-9B | 9B | 46,96 | 59,78 | 30,92 | 53,72 | 44,36 | 67,44 | 28,78 |

Resultados adicionales citados por el autor: panel Core de 16 benchmarks (47.600 peticiones) con 75,60 Skill / 82,96 Raw; GSM8K 90,43%; PhishNChips 91,50%; Humicroedit 34,55%; ARC-Easy 98,15%; ARC-Challenge 94,43%; MMLU 76,73% (82,55% raw); SGD 65,41%; RouterBench 52,66%; BPoMP 90,90%; JevBench 82,68%. Latencia en el gate `c=1`: media 505,5 ms, p50 de 134,7 ms, p80 de 510,8 ms.

## Requisitos de hardware

- Pesos BF16 de 19,3 GB, por lo que la inferencia completa cabe en una GPU de 24 GB (RTX 4090), ascend 910B de 64 GB o A800 de 80 GB.
- GPU recomendadas según el autor: RTX 4090 (24 GB), Ascend 910B (64 GB), A800 (80 GB).
- No se documentan variantes cuantizadas (GGUF/INT4/INT8), por lo que ejecutarlo en GPU de consumo inferior a 24 GB no está soportado en la información disponible.
- Despliegue: vLLM (prefill único, 0 tokens de decodificación por defecto), transformers; compatibilidad con endpoints (tag `endpoints_compatible`).
- Latencia medida en el panel de 16 benchmarks: media 505,5 ms, mediana 134,7 ms, p80 510,8 ms.
- El runtime companion Uzhi-Decide Engine añade salida temprana en capas intermedias con calibración híbrida para reducir latencia adicional.

## Comparativa con modelos similares

| Aspecto | Uzhi-Decide-9B | JPT-9B | Kev 27B |
|---|---|---|---|
| Parametros | 9B | 9B | 27B |
| Decision Index (Skill, 37 benchmarks) | 57,28 | 46,96 | 56,69 |
| Raw Index | 67,41 | 59,78 | 67,53 |
| Knowledge | 47,18 | 30,92 | 45,67 |
| Retrieval | 65,18 | 44,36 | 68,79 |
| Tools | 71,45 | 67,44 | 66,82 |
| Licencia | Apache-2.0 | No disponible | No disponible |
| Disponibilidad | Abierto (Hugging Face) | Abierto | Abierto |

Frente a referencias de 27B o modelos cerrados del mismo panel (Torchcast Decision 27B, Perplexity Decider v1.1, Cloudflare clef), el modelo queda por debajo en puntuación global pero superior a Kev 27B y con ventaja en el segmento de 9B o menos. La comparativa no incluye benchmarks generales de generación de lenguaje (como MMLU pasa a ser display-only con 76,73%), ya que el modelo está especializado en decisión y no en generación abierta.

## Limitaciones y advertencias

- El modelo está orientado exclusivamente a decisión tipada y clasificación; no es un generador de texto conversacional ni un razonador de múltiples pasos (requiere el companion System-2 Uzhi-Verify-9B para verificación profunda).
- Idiomas soportados únicamente inglés y chino; el español no está declarado, por lo que su uso en producción en español debe validarse empíricamente.
- Los benchmarks publicados son autoinformados por el autor mediante el pipeline oficial del decision-index; no se han verificado de forma independiente.
- Solo se distribuyen pesos en BF16, lo que exige al menos 24 GB de VRAM y dificulta el despliegue en entornos de baja memoria.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones hereditarias de Qwen/Qwen3.5-9B.
- Riesgo de alucinación y sesgos no evaluados de forma específica en la información disponible; las probabilidades calibradas deben usarse con umbrales definidos por el usuario.
- La longitud de contexto máxima no está documentada, lo que impide planificar aplicaciones con contextos largos.
- El modelo tiene 0 descargas y 0 likes en el Hub en la fecha de publicación, por lo que su adopción y madurez en producción son aún incipientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Uzhi-AI/Uzhi-Decide-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Hermano 4B: https://huggingface.co/Uzhi-AI/Uzhi-Decide-4B
- Dataset de resultados DI-0.3: https://huggingface.co/datasets/Uzhi-AI/Uzhi-Decide-DI03-Runs
- Companion System-2: https://huggingface.co/Uzhi-AI/Uzhi-Verify-9B
