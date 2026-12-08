# Pawora/drawing-extraction-qwen3.5-2b-w4a16

## Resumen

drawing-extraction-qwen3.5-2b-w4a16 es la versión cuantizada a 4 bits del modelo Pawora/drawing-extraction-qwen3.5-2b, un modelo de visión-lenguaje de 2.274 millones de parámetros afinado específicamente para la extracción de información estructurada a partir de planos técnicos. Lo desarrolla Pawora (Pawel Orawiec) como parte del proyecto drawing-extraction-vlm, y esta variante concreta corresponde a la configuración E2 de la puerta de calidad P1.3 del proyecto: pesos INT4 con activaciones BF16 (esquema W4A16, GPTQ) empaquetados en formato compressed-tensors para su servicio con vLLM.

El modelo resuelve un problema acotado pero crítico en entornos de ingeniería y fabricación: leer un plano técnico enviado como imagen y devolver los campos críticos en formato estructurado. La cuantización a 4 bits busca reducir el coste de memoria y aumentar el throughput de servicio sin degradar la precisión de extracción, y según la model card la pérdida de F1 frente al modelo BF16 es de solo 0,33 puntos porcentuales.

Es relevante ahora porque demuestra un flujo de trabajo completo de cuantización GPTQ con llm-compressor sobre un VLM híbrido (atención lineal Gated DeltaNet más atención completa), con métricas de precisión, velocidad y VRAM medidas sobre una única RTX 3090. La arquitectura subyacente es Qwen3.5, con un codificador visual y una cabeza de predicción multi-token que se mantienen en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3.5, con capas de atención lineal Gated DeltaNet y atención completa; codificador visual más modelo de lenguaje |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 9.728 tokens (configurado con `--max-model-len 9728` en vLLM) |
| Tipos de cuantizacion | W4A16 GPTQ: pesos INT4 simétricos, grupo 128, activaciones BF16; formato compressed-tensors con kernels Marlin en vLLM |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors); repo de 3,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5 y combina un codificador visual con un modelo de lenguaje que alterna capas de atención lineal (Gated DeltaNet) y capas de atención completa. La cuantización se aplicó únicamente a las capas `Linear` del modelo de lenguaje; se mantuvieron en BF16 el `lm_head`, el codificador visual, los embeddings de tokens, las capas de atención lineal Gated DeltaNet y la cabeza de predicción multi-token. Esta decisión es coherente con el perfil medido: el tiempo por plano está dominado por el codificador visual, que la cuantización de los pesos del LLM no modifica.

La cuantización se realizó con llm-compressor 0.15.0 mediante `oneshot` y `GPTQModifier`, con un conjunto de calibración de 256 planos generados (imagen, prompt y respuesta del generador), con semillas disjuntas respecto al benchmark congelado y verificadas contra su lock. El modelo base se entrenó para la tarea de extracción de campos críticos de planos técnicos con el prompt `extract-v3`; los detalles de entrenamiento del modelo BF16 (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades

- Extracción de información estructurada de planos técnicos: recibe una imagen de plano (lado largo de 2.560 px) y devuelve los campos críticos definidos por el prompt `extract-v3`.
- Comprensión de imagen y texto conjunta (pipeline image-text-to-text).
- Conversación multi-turno en formato conversacional.
- Predicción multi-token mediante cabeza dedicada (conservada en BF16).
- Servicio de alto rendimiento con vLLM, incluido procesamiento concurrente (hasta 32 peticiones simultáneas en las pruebas).
- Soporte opcional de atención visual INT8 mediante plugin externo de vLLM (`DX_VIT_ATTN=int8`), que no forma parte de estos pesos.
- Tool calling, function calling, capacidades de agente, matemáticas avanzadas, audio o modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de planos de ingeniería en producción: el modelo recibe cada plano como imagen y devuelve los campos críticos estructurados, integrándose en un pipeline que procesa lotes de planos. Con 32 peticiones concurrentes alcanza 0,853 planos/s en una RTX 3090, lo que permite procesar miles de documentos al día por GPU.
- Migración de archivos históricos a bases de datos: extracción automatizada de metadatos (referencias, cotas, materiales) de planos escaneados para poblar un sistema de gestión documental, con la ventaja de que el modelo cabe en 8,9 GB de VRAM en servicio concurrente.
- Validación y control de calidad documental: comparar los campos extraídos por el modelo con los registrados en el ERP o PLM para detectar discrepancias antes de la fabricación.
- Servicio de extracción bajo demanda con vLLM: desplegar el modelo con `vllm serve` y `--max-num-seqs 32` para atender peticiones concurrentes de varias aplicaciones internas desde una sola GPU consumer o profesional.
- Procesamiento en el borde o en estaciones de trabajo: con 4,4 GB de VRAM en servicio de una sola petición, el modelo puede ejecutarse en GPUs de gama media para extracción puntual en entornos sin clúster.
- Investigación sobre cuantización de VLMs: servir como referencia reproducible para estudiar el impacto de W4A16 GPTQ en tareas de extracción visual, comparando la pérdida de F1 (0,33 puntos) frente al modelo BF16.
- Prototipado rápido de asistentes técnicos: al estar en formato conversacional y con licencia Apache-2.0, puede integrarse en demos y productos internos sin restricciones de uso comercial.

## Benchmarks y rendimiento

Precisión sobre el split `test`, F1 de campos críticos:

| Configuracion | Todos (540) | Generados (480) | Reales (60) |
|---|---|---|---|
| BF16, PyTorch, 32 peticiones concurrentes (E0) | 0,891 | 0,916 | 0,252 |
| Este modelo, vLLM, 32 peticiones concurrentes (E2) | 0,888 | 0,913 | 0,234 |
| Este modelo + plugin de atención visual INT8 | 0,886 | 0,911 | 0,234 |

Velocidad y memoria en una RTX 3090, split `dev`:

| Motor | Peticiones concurrentes | Planos/s | p50 (s) | VRAM pico (MiB) |
|---|---|---|---|---|
| BF16, PyTorch (E0) | 32 | 0,433 | 76,13 | 22.844 |
| Este modelo, vLLM | 1 | 0,344 | 2,86 | 4.422 |
| Este modelo, vLLM | 32 | 0,853 | 33,43 | 8.890 |
| + atención visual INT8 | 32 | 1,054 | 26,73 | no disponible |

La puerta P1.3 exigía 3,5 veces el throughput de PyTorch BF16 y un 45 % menos de memoria; el modelo alcanza 1,97 veces y una reducción del 25,8 %, por lo que la puerta se registró como no superada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4,4 GB en servicio de una sola petición con vLLM; 8,9 GB con 32 peticiones concurrentes (medido en RTX 3090).
- GPU recomendadas: RTX 3090 (Ampere, SM 8.6) es la plataforma de referencia medida. Al usar kernels Marlin de vLLM, se recomienda Ampere o superior; no se aprovechan núcleos FP8 en Ampere y el modelo no usa FP8.
- Cabe en GPU consumer: sí, con holgura en GPUs de 8 GB o más para servicio de una petición; se recomienda 12 GB o más para concurrencia.
- Opciones de despliegue: vLLM es la vía soportada y medida (`vllm serve Pawora/drawing-extraction-qwen3.5-2b-w4a16 --max-model-len 9728 --max-num-seqs 32`). El cliente de referencia del proyecto es `drawing-serve-bench` (`scripts/p1_3_serve.sh`). Soporte en llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: p50 de 2,86 s por plano con una petición y 33,43 s con 32 concurrentes; 0,853 planos/s con 32 peticiones. Con el plugin de atención visual INT8, 1,054 planos/s y p50 de 26,73 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drawing-extraction-qwen3.5-2b-w4a16 (este) | 2.274 M | 9.728 | F1 0,888 (test, todos) | Apache-2.0 | Hugging Face, vLLM |
| drawing-extraction-qwen3.5-2b (BF16) | no disponible | no disponible | F1 0,891 (test, todos) | Apache-2.0 | Hugging Face |
| Modelos generalistas tipo Qwen2.5-VL 3B o similares | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas de la misma categoría (VLMs de 2-3 mil millones de parámetros para extracción documental) no está disponible en la información proporcionada. El único punto de comparación documentado es el modelo base BF16, frente al que esta variante pierde 0,33 puntos de F1 pero reduce la VRAM pico de 22.844 MiB a 8.890 MiB en servicio concurrente.

## Limitaciones y advertencias

- Rendimiento muy bajo en planos reales: F1 de 0,234 en el subconjunto de 60 planos reales, frente a 0,913 en los 480 planos generados. El modelo funciona bien en datos sintéticos pero no generaliza a planos reales, lo que limita su uso en producción sin validación previa.
- La puerta de calidad P1.3 no se superó: se esperaba 3,5 veces el throughput de BF16 y un 45 % menos de memoria; se obtuvo 1,97 veces y 25,8 %.
- El tiempo por plano está dominado por el codificador visual, que no se cuantiza; la ganancia de velocidad de la cuantización es limitada.
- Riesgo de alucinación en campos no visibles o ambiguos del plano: no hay datos publicados sobre tasas de error por campo.
- Idiomas soportados no documentados; la tarea está diseñada en torno al prompt `extract-v3` y a un esquema de campos concreto.
- Sesgos conocidos: no disponible.
- Licencia Apache-2.0 permite uso comercial, pero el autor remite a la model card BF16 para las mismas fortalezas y debilidades; conviene leerla antes de desplegar.
- El plugin de atención visual INT8 es externo y no forma parte de estos pesos; su uso añade complejidad operativa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pawora/drawing-extraction-qwen3.5-2b-w4a16
- Modelo base BF16: https://huggingface.co/Pawora/drawing-extraction-qwen3.5-2b
- Repositorio del proyecto: https://github.com/pawel-orawiec/drawing-extraction-vlm
- Resumen de resultados de test: https://github.com/pawel-orawiec/drawing-extraction-vlm/blob/main/artifacts/test/summary.md
- Diario del proyecto (journey): https://github.com/pawel-orawiec/drawing-extraction-vlm/blob/main/docs/journey.md
- ADR sobre motor y cuantización: https://github.com/pawel-orawiec/drawing-extraction-vlm/blob/main/docs/adr/0003-engine-and-quantization.md
- Plugin de atención visual INT8: https://github.com/pawel-orawiec/drawing-extraction-vlm/tree/main/plugins/vllm-int8-vitattn
