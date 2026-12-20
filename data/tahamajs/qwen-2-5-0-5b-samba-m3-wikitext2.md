# tahamajs/qwen-2.5-0.5b-samba-m3-wikitext2

## Resumen

`qwen-2.5-0.5b-samba-m3-wikitext2` es un checkpoint experimental publicado por `tahamajs` (Hoosha AI) que parte de `Qwen/Qwen2.5-0.5B` y sustituye quirúrgicamente los bloques de atención de su decodificador por el módulo `samba_m3` del registro `ATTENTION_REGISTRY` de NeuralOps. El módulo `SAMBAM3Block` combina atención local de ventana deslizante con un componente de tipo Mamba espectral, dentro de la línea de trabajo de atención subcuadrática del proyecto Attention Zoo.

El objetivo no es ofrecer un modelo de producción, sino validar una técnica de cirugía de atención y destilación de conocimiento: tras reemplazar 18 de las 24 capas con `samba_m3` (patrón híbrido 3:1), la perplejidad en WikiText-2 pasa de 2553,41 en el estado posterior a la cirugía a 219,15 tras 49 pasos de destilación en dos etapas. El repositorio es pequeño (0,2 GB) y contiene únicamente los pesos de atención (`attention_weights.safetensors`, 143,49 MB), no un modelo completo autónomo.

Es relevante ahora porque documenta de forma reproducible y con telemetría detallada un flujo de sustitución de capas de atención en un transformer denso de 0,5B parámetros, un tipo de experimento cada vez más común para investigar alternativas a la atención cuadrática con coste de entrenamiento bajo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida transformer: `Qwen2Attention` sustituida por `SAMBAM3Block` (atención local de ventana deslizante + Mamba espectral) en patrón `hybrid_3_1` |
| Parámetros totales | 0,5B (heredados de `Qwen/Qwen2.5-0.5B`; no se detalla el recuento exacto tras la cirugía) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con `seq_len=512`) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (solo pesos de atención: `attention_weights.safetensors`, 143,49 MB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` y aplica una cirugía de atención con patrón `hybrid_3_1`: 18 de las 24 capas se transplantan con `samba_m3` mediante el adaptador `QwenAttentionAdapter`, y 6 capas de anclaje cuadrático completo se conservan en los índices 3, 7, 11, 15, 19 y 23. El adaptador mapea las proyecciones de `Qwen2Attention` (14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) con expansión automática 7x de las cabezas KV cuando es necesario y respeta el contrato de bypass de una sola `o_proj`. El bloque `SAMBAM3Block` declara soporte causal, bidireccional, de atención cruzada y de GQA nativo, sin RoPE.

El entrenamiento es una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`): la etapa 1 congela el backbone y alinea representaciones con MSE y coseno por capa a peso 0,25, con `lm_head` desactivado (15 pasos, 55,5 s); la etapa 2 aplica destilación de representaciones multicapa con peso coseno 0,50 (34 pasos, 127,0 s). En total, 49 pasos y 182,9 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 15875 MB en autocast FP16 y parámetros maestros del estudiante en FP32.

## Capacidades

- Generación de texto causal autorregresiva, heredada del checkpoint base `Qwen2.5-0.5B`.
- Atención subcuadrática experimental: ventana deslizante local combinada con Mamba espectral en 18 de las 24 capas.
- Soporte declarado de atención bidireccional y de atención cruzada a nivel de módulo `SAMBAM3Block`.
- Soporte nativo de GQA (14 cabezas de consulta, 2 cabezas KV) con expansión 7x en el adaptador.
- Conversación básica en inglés, según la etiqueta `conversational` del repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como banco de pruebas reproducible para medir el impacto de sustituir atención cuadrática por `samba_m3` en un transformer denso de 0,5B, comparando la perplejidad antes (2553,41) y después (219,15) de la destilación.
- Validación de la tubería de cirugía de atención: permite comprobar el funcionamiento de `apply_qwen_attention_surgery` con `attn_key="samba_m3"` y `pattern="hybrid_3_1"` sobre un modelo Qwen2.5-0.5B antes de escalar a modelos mayores.
- Experimentos de destilación de conocimiento con presupuesto mínimo: con 49 pasos y 182,9 s de entrenamiento se obtiene una recuperación de perplejidad de -2334,26 puntos, útil como línea base para comparar estrategias de alineación de representaciones.
- Pruebas de integración con la librería `neuralops`: el repositorio incluye una API de carga en una línea (`load_surgeried_model`) que permite verificar el ecosistema de pesos modulares quirúrgicos en entornos de desarrollo.
- Evaluación de bloques híbridos en pipelines de generación de texto en inglés: el modelo puede generar continuaciones de texto cortas (por ejemplo, `max_new_tokens=32` en el ejemplo de la model card) para inspección cualitativa del efecto de la cirugía.
- Docencia y divulgación técnica: su tamaño reducido (0,2 GB de repositorio) y su telemetría detallada lo hacen adecuado para explicar conceptos de atención lineal, ventana deslizante y destilación por capas en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Causal Language Modeling | `Salesforce/wikitext` (`wikitext-2-raw-v1`, validation) | Perplejidad | 219,15 |

Telemetría de entrenamiento declarada por el autor:

| Métrica / etapa | Valor |
|---|---|
| Perplejidad causal pre-KD (etapa 0) | 2553,41 |
| Perplejidad causal post-KD | 219,15 |
| Delta de perplejidad | -2334,26 |
| Etapa 1 (alineación con backbone congelado) | 15 pasos, 55,5 s |
| Etapa 2 (KD de representaciones multicapa) | 34 pasos, 127,0 s |
| Pasos y tiempo totales | 49 pasos, 182,9 s |
| VRAM pico en GPU | 15875 MB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento consumió 15875 MB en FP16 con parámetros maestros FP32. Para inferencia en FP16 de un modelo de 0,5B se espera un consumo muy inferior, pero no se documenta.
- GPU recomendadas: no disponible; el autor no indica GPU concretas.
- Cabe en GPU de consumo: probablemente sí por el tamaño de 0,5B, pero no hay confirmación en la documentación.
- Opciones de despliegue: la model card solo documenta carga mediante `transformers` con `apply_qwen_attention_surgery` y mediante `neuralops.hub.load_surgeried_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-samba-m3-wikitext2` | 0,5B | No disponible | PPL 219,15 en WikiText-2 (autor) | MIT | Hugging Face |
| `Qwen/Qwen2.5-0.5B` (base) | 0,5B | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |
| Otros modelos del Attention Zoo de NeuralOps | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas de la misma categoría no está disponible en la información proporcionada; el único punto de referencia es el checkpoint base `Qwen/Qwen2.5-0.5B`, del que no se incluyen métricas en esta ficha.

## Limitaciones y advertencias

- El repositorio contiene solo los pesos de atención (`attention_weights.safetensors`); es necesario descargar `Qwen/Qwen2.5-0.5B` y aplicar la cirugía para poder ejecutar el modelo.
- La perplejidad de 219,15 en WikiText-2 es alta en términos absolutos y el autor no la compara con el modelo base sin cirugía, por lo que no se puede evaluar la degradación respecto al original.
- Los resultados de benchmarks están marcados como no verificados en el `model-index`.
- El modelo está entrenado y etiquetado únicamente para inglés.
- El entrenamiento se realizó con `seq_len=512`; no se documenta la longitud de contexto efectiva tras la cirugía.
- Riesgo de alucinación y sesgos: no documentados, pero aplican los del checkpoint base, no evaluados en esta ficha.
- Licencia MIT: permite uso comercial, pero el modelo es experimental y no está validado para producción.
- Dependencia de la librería `neuralops` y de scripts del repositorio del autor (`scripts.benchmarks.qwen_zoo_train_mix`), lo que introduce acoplamiento a código externo no versionado en el propio repositorio de Hugging Face.
- El bloque `SAMBAM3Block` declara `supports_rope: N/A`, lo que puede afectar a la extrapolación de contexto más allá de la longitud de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-samba-m3-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia en GitHub: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Política de uso de IA del autor: https://tahamajlesi.me/ai-policy/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
