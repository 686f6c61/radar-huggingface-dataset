# y0uq/Qwen4-35B-A3B-P3-GGUF

## Resumen

Qwen4-35B-A3B-P3-GGUF es una publicación de cuantizaciones GGUF del modelo Qwen4-35B-A3B (arquitectura Mixture of Experts con 35.896.231.808 parámetros totales y 3B activos, según el sufijo A3B) creada por el usuario y0uq. El repositorio no contiene un modelo entrenado desde cero, sino dos ficheros GGUF derivados de cuantizaciones existentes (AgentionAI AP-Q4_K_XL e ISTA-DASLab GSQ-RCO-IQ3_S) a los que se ha integrado un adaptador LoRA de rango 2 denominado P3, orientado a eliminar el comportamiento de rechazo (abliteration).

El interés del repositorio es técnico: documenta con medidas de fidelidad de fusión (error RMS en pesos, similitud coseno de la edición en expertos enrutados y divergencia KL de siguiente token frente al modelo sin modificar) cómo la fusión del adaptador degrada o preserva el comportamiento del modelo base. Es relevante para quienes despliegan modelos Qwen4 en local con llama.cpp y necesitan cuantizaciones GGUF con el ajuste de comportamiento aplicado, así como para evaluar el coste real de las técnicas de abliteration sobre pesos ya cuantizados.

El modelo se distribuye bajo licencia Apache 2.0, con un tamaño de repositorio de 62,8 GB y 2201 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun la nomenclatura Qwen4-35B-A3B |
| Parametros totales | 35.896.231.808 |
| Parametros activos | 3B (indicado por el sufijo A3B; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_XL (variante AP) e IQ3_S (variante GSQ-RCO); el base AP incluye bloques Q5_K restaurados |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); fichero PLE separado en Q8_0; proyector de vision en BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 35.896.231.808 parámetros totales y aproximadamente 3B activos por token. El repositorio no aporta información sobre el entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO), ya que se limita a publicar cuantizaciones derivadas.

La innovación técnica del repositorio es el procedimiento de fusión del adaptador P3: un LoRA de rango 2 (fichero F16 de SC117) aplicado con fuerza 1.0 sobre 78 tensores de escritura ("writer tensors") del checkpoint BF16 de Qwen. En la variante AP se parte de la cuantización AP-Q4_K_XL y se restauran bloques Q5_K originales donde los datos de calibración predicen menor deriva respecto al AP original. En la variante GSQ se usan los formatos por tensor de ISTA-DASLab y se elige entre las asignaciones de codebook originales y una codificación nueva con la importance matrix de Unsloth. El resto de tensores, incluido MTP, son idénticos byte a byte a sus bases. Las mediciones publicadas indican una retención de fuerza P3 del 99,89 % (AP) y 99,25 % (GSQ), con error RMS en expertos enrutados de 3,79 % → 4,11 % (AP) y 14,18 % → 14,27 % (GSQ), y coseno de edición de 0,776 y 0,405 respectivamente.

## Capacidades

- Generación de texto conversacional en el modelo base Qwen4-35B-A3B.
- Razonamiento, código y matemáticas según las capacidades del modelo base (no documentadas en detalle en este repositorio).
- Capacidad multimodal: el repositorio indica que para visión debe usarse el proyector BF16 de Unsloth (mmproj-BF16.gguf), lo que implica soporte de visión en el modelo base.
- Soporte de PLE (Positional Language Embeddings o módulo equivalente) mediante fichero GGUF separado en Q8_0.
- Comportamiento de abliteration: el adaptador P3 reduce los rechazos del modelo base, según las comprobaciones de historiales con semilla incluidas en la model card.
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama.cpp para inferencia GGUF.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un MoE de 35B en hardware de consumo: las cuantizaciones IQ3_S y Q4_K_XL reducen el peso en disco y VRAM lo suficiente para ejecutar el modelo con llama.cpp en GPUs de 24 GB o configuraciones multi-GPU, manteniendo 3B parámetros activos por token.
- Evaluación de técnicas de abliteration: investigadores que comparan el efecto de adaptadores LoRA de rango bajo sobre modelos cuantizados pueden reproducir las métricas de fidelidad (error RMS, coseno de edición, KL de siguiente token) publicadas en la model card.
- Aplicaciones conversacionales sin filtros de rechazo: el ajuste P3 está orientado a escenarios donde se requiere que el modelo responda directamente a peticiones que el modelo base rechazaría, con la advertencia de que esto implica riesgos de seguridad.
- Integración en pipelines de inferencia con llama.cpp: los ficheros GGUF son directamente cargables por llama.cpp y servidores compatibles, lo que permite servir el modelo mediante una API local.
- Experimentación con cuantizaciones híbridas: la variante AP mezcla bloques Q4_K_XL y Q5_K restaurados, útil para estudiar el compromiso entre tamaño y fidelidad respecto al BF16.
- Procesamiento multimodal con proyector BF16: combinando el GGUF con el mmproj-BF16 de Unsloth se puede usar el modelo para tareas de visión, aunque el repositorio no detalla el rendimiento en esa modalidad.
- Investigación sobre fidelidad de fusión de LoRA en pesos cuantizados: el repositorio documenta metodología y mediciones reproducibles para estudiar cómo se propaga una edición de pesos a través de la cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente mediciones internas de fidelidad de fusión y una comprobación cualitativa de tareas:

| Medición | AP-Q4_K_XL-P3 | GSQ-RCO-IQ3_S-P3 |
|---|---:|---:|
| Fuerza P3 retenida (agregada) | 99,89 % | 99,25 % |
| Coseno de edición en expertos enrutados | 0,776 | 0,405 |
| Error de pesos en expertos enrutados (antes → después) | 3,79 % → 4,11 % | 14,18 % → 14,27 % |

| Comprobación KL de siguiente token (AP) | Media / peor KL original | Media / peor KL actualizado |
|---|---:|---:|
| Conjunto inicial (72 tokens) | 0,02173 / 0,13803 | 0,01885 / 0,07284 |
| Conjunto retenido (96 tokens) | 0,04446 / 0,27858 | 0,03899 / 0,30602 |

Comprobación de tareas muestreada (código, matemáticas, razonamiento y comportamiento): AP original 10/20, AP P3 original 9/20, AP P3 actualizado 13/20. La model card califica esta comparación como limitada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 35.896.231.808 parámetros, una cuantización IQ3_S ocupa aproximadamente 13-15 GB y Q4_K_XL aproximadamente 18-20 GB, más overhead de contexto y el fichero PLE Q8_0 separado.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el modelo cuantizado en IQ3_S podría caber en GPUs de 24 GB (RTX 4090, RTX 3090) y en A100/H100 con holgura; Q4_K_XL requeriría 24 GB o más.
- Cabe en consumer GPU: probablemente en RTX 4090/3090 con IQ3_S; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (herramientas y encoders GGUF mencionados en la model card); otros motores no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| y0uq/Qwen4-35B-A3B-P3-GGUF | 35,9B totales / ~3B activos | No disponible | Apache 2.0 | Cuantizaciones GGUF con adaptador P3 fusionado |
| agentionai/Qwen4-35B-A3B-AP-GGUF | 35,9B totales / ~3B activos | No disponible | No disponible | Base de la variante AP; sin adaptador P3 |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35,9B totales / ~3B activos | No disponible | No disponible | Base de la variante GSQ; incluye fichero PLE Q8_0 |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35,9B totales / ~3B activos | No disponible | No disponible | Origen del adaptador P3 y de las notas de método |

## Limitaciones y advertencias

- El adaptador P3 está diseñado para reducir rechazos (abliteration), lo que puede aumentar la probabilidad de respuestas dañinas o inapropiadas; no se recomienda su uso en producción sin filtros adicionales.
- La variante GSQ-RCO-IQ3_S-P3 es la versión original y presenta un coseno de edición de 0,405 y un error de pesos del 14,27 %, lo que indica una fidelidad baja respecto al BF16; el autor anuncia una mejora en preparación.
- Las mediciones de fidelidad son muestreadas y no constituyen una evaluación exhaustiva de capacidades; la propia model card califica la comprobación de tareas como limitada.
- El fichero PLE debe descargarse por separado (ISTA Q8_0); usar el GGUF sin él puede degradar el comportamiento.
- Para visión es necesario el proyector BF16 de Unsloth; el repositorio no documenta el rendimiento multimodal.
- La licencia Apache 2.0 del repositorio no aclara necesariamente las restricciones de los modelos base (Qwen4, AgentionAI, ISTA-DASLab), cuyas licencias no están disponibles en la información proporcionada.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponible.

## Enlaces

- Repositorio principal: https://huggingface.co/y0uq/Qwen4-35B-A3B-P3-GGUF
- Modelo base AP: https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF
- Modelo base GSQ: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Fichero PLE Q8_0: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/blob/main/ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf
- Proyector de visión BF16: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/main/mmproj-BF16.gguf
- Importance matrix de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/3260a77d6f04ad2a5b227b1915b6a1d148140fad/imatrix_unsloth.gguf_file
- Adaptador P3 y notas de método: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Checkpoint BF16 de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
