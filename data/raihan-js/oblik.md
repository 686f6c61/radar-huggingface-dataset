# raihan-js/oblik

## Resumen

Oblik es un modelo de lenguaje causal de tipo Mixture-of-Experts (MoE) desarrollado por el usuario raihan-js, entrenado desde cero con foco en bengalí e inglés. Cuenta con 1.081 millones de parámetros totales y 417 millones activos por token (top-2 de 8 expertos enrutados más un experto compartido, sin contar embeddings ni cabeza de salida), 16 capas, dimensión de modelo de 2048 y atención GQA con 16 cabezas de consulta y 4 de clave-valor. La ventana de contexto es de 4.096 tokens y el tokenizador es BPE con un vocabulario de 65.536 entradas.

Es relevante porque publica pesos abiertos y una receta de entrenamiento para una combinación lingüística infrarrepresentada como es el bengalí en arquitecturas MoE a pequeña escala, bajo licencia Apache 2.0. No obstante, la propia model card reconoce que se trata de un modelo base débil, entrenado con un presupuesto reducido (0,603 mil millones de tokens, en lugar del plan de 6B previsto), cuyos resultados en evaluaciones se sitúan en torno al azar o por debajo de modelos de tamaño comparable como Qwen3-0.6B.

Su valor principal es, por tanto, el de artefacto experimental y punto de partida para ajuste fino (fine-tuning), no el de un modelo listo para competición en tablas de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Mixture-of-Experts (MoE): 16 capas, d_model 2048, GQA 16q/4kv |
| Parametros totales | 1.081.378.816 (aprox. 1,08B) |
| Parametros activos | 417M (top-2 de 8 expertos enrutados + 1 compartido; embeddings y cabeza excluidos) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | Bengalí e inglés (mezcla de entrenamiento 40% bengalí / 50% inglés / 10% código y matemáticas) |
| Licencia | Apache 2.0 (código y pesos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Oblik es un transformer causal con capas MoE: 16 capas, dimensión de modelo 2.048 y atención de queries agrupadas (GQA) con 16 cabezas de consulta y 4 de clave-valor, con enrutamiento top-2 sobre 8 expertos más un experto compartido, lo que arroja 417M parámetros activos sobre 1.081M totales. El tokenizador es BPE con vocabulario de 65.536, diseñado con un criterio explícito de eficiencia (bengalí ≤2,2 tokens por palabra, inglés ≤1,5, contando cifras como palabras).

El entrenamiento se realizó desde cero con 0,603B de tokens (2.300 pasos de 262.144 tokens por paso), un presupuesto reducido respecto al plan inicial de 6B. La mezcla de datos fue 40% bengalí, 50% inglés y 10% código y matemáticas, con un suelo mínimo del 25% para bengalí. Las fuentes incluyen Common Crawl WET en bengalí e inglés, Wikipedia en bengalí, corpus públicos de noticias bengalíes de Hugging Face y una porción de código y matemáticas de fuentes con licencias permisivas. La model card declara explícitamente que no se incluyó PII ni datos de NID de ciudadanos, y que la procedencia por fuente está documentada en `data/mixed/provenance.jsonl`. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación posteriores al preentrenamiento.

## Capacidades

- Generación de texto autoregresiva en bengalí e inglés como modelo base (no ajustado para instrucciones).
- Procesamiento de código y matemáticas de forma limitada, ya que solo el 10% de los datos de entrenamiento pertenece a esos dominios.
- Soporte de ventana de contexto de 4.096 tokens, suficiente para documentos cortos y conversaciones breves.
- Capacidad multilingüe limitada a los dos idiomas de entrenamiento; no hay declaración de soporte para otros.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso de agente ni modos "thinking" o etiquetas think.
- No se documentan capacidades de visión ni audio.
- No es un modelo conversacional fuera de la caja: requiere ajuste fino supervisado para seguir instrucciones.

## Casos de uso

- Investigación sobre arquitecturas MoE en lenguas de bajos recursos: el modelo sirve como referencia reproducible con pesos abiertos para estudiar enrutamiento de expertos en bengalí e inglés, con una receta de entrenamiento y procedencia documentada.
- Base para ajuste fino (fine-tuning) supervisado en tareas concretas: los usuarios pueden entrenar tareas de clasificación, resumen o generación de texto sobre bengalí usando el modelo como base, según la guía `finetune/LORA_GUIDE.md`, aprovechando los 417M parámetros activos para mantener bajo el coste computacional.
- Prototipado de completados de texto (autocompletado) en inglés y bengalí: el modelo, aun en estado base, puede producir continuaciones de texto útiles para experimentos de escritura asistida o generación de plantillas, dentro de su ventana de 4K tokens.
- Investigación sobre eficiencia de tokenización en bengalí: el diseño BPE con vocabulario de 65.536 y los criterios declarados permiten estudiar el efecto de la tokenización en la calidad de modelos pequeños para esta lengua.
- Educación y demostraciones sobre MoE: por su tamaño moderado y licencia Apache 2.0, es un candidato razonable para laboratorios docentes o asignaturas de aprendizaje automático donde se quiera ilustrar el funcionamiento de mezcla de expertos con un modelo real.
- Base para experimentos de modelos derivados con RAG (recuperación aumentada): la model card menciona explícitamente la posibilidad de construir ediciones derivadas para usos institucionales (por ejemplo, gubernamentales) apoyándose en RAG en lugar de memorizar datos sensibles en los pesos.

## Benchmarks y rendimiento

La model card reporta las siguientes evaluaciones para el modelo Oblik frente a SmolLM2-360M y Qwen3-0.6B, obtenidas en CPU con decodificación greedy y semilla fija 42, usando el mismo harness y plantilla de prompt para los tres modelos:

| Benchmark | Oblik | SmolLM2-360M | Qwen3-0.6B |
|---|---|---|---|
| Held-out val loss (bengalí) | 3.956 (ppl 52.3) | 0.994 (ppl 2.7) | 1.418 (ppl 4.1) |
| Held-out val loss (inglés) | 3.732 (ppl 41.7) | 2.085 (ppl 8.0) | 2.427 (ppl 11.3) |
| Belebele-Bangla accuracy (n=900) | 25,6% | 23,2% | 27,9% |
| FLORES-200 bn chrF (n=997) | 0,0014 | 0,0029 | 0,0102 |
| Custom Bengali QA (n=237), "contains" | 6,3% | 3,4% | 10,1% |

Advertencias de la model card sobre estas cifras: la comparación de val loss entre modelos es problemática porque la entropía por token no es comparable entre tokenizadores (SmolLM2 usa un tokenizador con byte-fallback que hace muy predecible el bengalí por token). En QA de bengalí, el exact-match es 0.0 para todos y el juicio de un juez LLM también es muy bajo; la métrica discriminatoria elegida es "contains". En FLORES-200, todos los modelos base fallan en traducción inglés→bengalí (472/997, 775/997 y 476/997 registros puntúan exactamente 0.0 para Oblik, SmolLM2 y Qwen3 respectivamente).

Lectura honesta de la model card: Oblik se sitúa en o cerca del azar en Belebele (25,6% frente a un azar del 25%), vence a SmolLM2-360M en Belebele y QA-contains pero queda por debajo en FLORES chrF, y queda por detrás de Qwen3-0.6B en QA-contains y FLORES. El objetivo de situarse dentro del 10% relativo de Qwen3-0.6B solo se cumple en Belebele. La propia tarjeta concluye que se trata de pesos abiertos y una receta, no de un modelo que gane tablas.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 2,2 GB en el repositorio en bf16, por lo que la inferencia en bf16 requiere aproximadamente 2,5-3 GB de VRAM, dependiendo del tamaño de la caché KV y del lote. Con cuantización a 8 bits o 4 bits el requisito bajaría sensiblemente, pero no se han publicado cuantizaciones oficiales en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en bf16 (por ejemplo, RTX 3050 8 GB, RTX 3060, RTX 4060 Ti); los modelos profesionales (A100, H100) pueden soportar lotes grandes y mayor throughput, aunque no son necesarios para la inferencia de un modelo de este tamaño.
- Cabe en GPU de consumo: sí; con 2,2 GB de pesos en bf16 es viable en GPUs de consumo modernas de 4-8 GB de VRAM.
- Opciones de despliegue: el repositorio distribución pesa 2,2 GB y el formato de pesos es safetensors, compatible con las bibliotecas estándar de Hugging Face Transformers. No se menciona explícitamente soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible; al ser un modelo MoE con safetensors y licencia Apache 2.0, en principio sería integrable con vLLM y TGI, pero no está documentado.
- Latencia y throughput estimados: no disponible; la model card no aporta cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Belebele-Bangla | QA-contains (bn) | FLORES-200 chrF (bn) |
|---|---|---|---|---|---|---|
| **Oblik** | 1.081M / 417M (MoE) | 4.096 | Apache 2.0 | 25,6% | 6,3% | 0,0014 |
| SmolLM2-360M | 362M / denso | 8.192 (según doc. pública) | Apache 2.0 | 23,2% | 3,4% | 0,0029 |
| Qwen3-0.6B | 600M / denso | 32.768 (según doc. pública) | Apache 2.0 | 27,9% | 10,1% | 0,0102 |

Notas de la comparativa: la extensión de contexto de SmolLM2-360M y Qwen3-0.6B se indica según documentación pública de esos modelos, no extraída de la información proporcionada en esta ficha. En los datos de benchmark facilitados por la model card de Oblik, Qwen3-0.6B lidera las tres tareas evaluadas; Oblik supera a SmolLM2-360M en Belebele y QA-contains, pero queda por debajo en FLORES chrF. La única ventaja estructural de Oblik es su arquitectura MoE con 417M parámetros activos, lo que reduce el coste computacional por token frente a un modelo denso comparable en total de parámetros.

## Limitaciones y advertencias

- Modelo base (no ajustado a instrucciones): no responde como un asistente conversacional fuera de la caja; el exact-match en QA es 0.0 en todos los modelos evaluados, incluido Oblik.
- Modelo pequeño (1.081M parámetros totales): se esperan lagunas factuales y baja calidad en tareas de razonamiento.
- La calidad en bengalí está limitada por la escasez de datos web en esa lengua; la propia model card lo señala como cota superior.
- Ventana de contexto reducida (4.096 tokens), inferior a la de modelos comparables como SmolLM2-360M o Qwen3-0.6B.
- No hay ajuste de seguridad (safety tuning) en la versión v1; la responsabilidad de despliegue recae en quienes hagan fine-tuning.
- Rendimiento muy bajo en traducción inglés→bengalí (chrF 0,0014), con alta proporción de salidas degeneradas o vacías; no usar para tareas de traducción sin ajuste previo.
- La licencia Apache 2.0 permite uso comercial y modificación, pero la model card recomienda verificar las licencias subyacentes de las fuentes de datos (Common Crawl, corpus de noticias de Hugging Face) para usos redistributivos.
- Comparación de val loss entre modelos engañosa por diferencias de tokenizador; no usar ese número para Rankear modelos.
- Datos de evaluación obtenidos en CPU con decodificación greedy y un único harness; no se han reproducido en GPU ni con configuraciones de muestreo alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/raihan-js/oblik
- Repositorio de código, receta de entrenamiento y ficheros de procedencia mencionados en la model card (no se facilitan URL directas): `model/oblik_model.py`, `data/mixed/provenance.jsonl`, `eval/results/2026-12-25-<model>-<task>.json`, `finetune/LORA_GUIDE.md`
- Modelos comparados mencionados: SmolLM2-360M y Qwen3-0.6B (no se incluyen enlaces directos en la información disponible)
