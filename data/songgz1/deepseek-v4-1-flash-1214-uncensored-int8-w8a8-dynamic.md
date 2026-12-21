# SongGz1/DeepSeek-V4.1-Flash-1214-Uncensored-INT8-W8A8-Dynamic

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-INT8-W8A8-Dynamic es una cuantización W8A8 en INT8 de un fine-tune "uncensored" (abliterated) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario SongGz1 bajo licencia MIT. El modelo cuenta con 763.205.315.794 parámetros según los metadatos del Hub y un tamaño de repositorio de 773,6 GB, lo que refleja tanto el peso de la cuantización como las tablas Engram conservadas en precisión nativa. La arquitectura pertenece a la familia `deepseek_v41` y soporta pipeline `image-text-to-text`, es decir, entrada multimodal de imagen y texto.

El objetivo declarado de esta variante es doble: por un lado, reducir el rechazo (refusals) del modelo base mediante un proceso de abliteración, pasando de 98-99 rechazos sobre 100 a 4-8 sobre 100 según la evaluación del autor; por otro, aplicar una cuantización Full W8A8-INT8-Dynamic en formato `compressed-tensors` con calibración GPTQ ponderada por Hessiano sobre 524.288 tokens. El autor reporta una pérdida de perplejidad mínima (overall PPL de 3,0566 a 3,0334) y una caída de MMLU de 83,7% a 83,0% en 300 preguntas con modo thinking desactivado.

Es relevante ahora porque demuestra que es posible cuantizar a INT8 un modelo de más de 700.000 millones de parámetros con decodificación dinámica por token manteniendo la calidad en rangos muy cercanos al original, y porque el formato `compressed-tensors` con soporte para vLLM facilita el despliegue en configuraciones de 8 GPU de 80-96 GB con offloading de las tablas Engram a memoria host DDR5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia `deepseek_v41` con MoE (expertos enrutados), Hyper-Connections, tablas Engram y cabezas MTP; pipeline `image-text-to-text` |
| Parametros totales | 763.205.315.794 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 INT8 dinámico (`int-quantized`, simétrico per-channel en pesos + INT8 dinámico per-token en activaciones); GPTQ con clipping MSE ponderado por Hessiano; SmoothQuant (α=0 confirmado óptimo); tablas Engram en FP8 + E8M0 nativo; capas preservadas en BF16/FP32 |
| Idiomas soportados | no disponible (la calibración cubre inglés, chino, código y matemáticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`compressed-tensors`, `int-quantized`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts de la familia DeepSeek V4.1, con 40 capas de backbone, 40×384 expertos enrutados, 3×128 expertos MTP (multi-token prediction), mecanismo de Hyper-Connections y tablas de memoria Engram en las capas 1 y 14. La cuantización convierte a W8A8 todas las capas lineales (atención, expertos compartidos, expertos enrutados y proyección principal MTP), mientras que se preservan en BF16/FP32 las embeddings, la cabeza LM, `attn.wo_a` (einsum block-diagonal en 8 grupos), `attn.indexer.*`, `attn.compressor.*`, `ffn.gate`, `hc_*`, las normalizaciones, la torre de visión, el aligner y las cabezas DSpark. Las tablas Engram se mantienen sin pérdida en FP8 + E8M0 nativo y se descargan a memoria host DDR5 (unos 202,8 GB).

La calibración se realizó con 524.288 tokens (512 secuencias de 1024) balanceados en cuatro dominios: WikiText-103 en inglés, Wikipedia en chino, código y matemáticas GSM8K. Se empleó GPTQ con clipping MSE ponderado por Hessiano y se validó empíricamente que el parámetro α de SmoothQuant óptimo es 0 sobre activaciones entrenadas nativamente en FP8/FP4. El fine-tune "uncensored" (abliterated) modifica el comportamiento de rechazo del modelo base, reduciendo las negativas de 98-99/100 a 4-8/100 según la evaluación dual-track del autor.

## Capacidades

- Generación de texto conversacional multi-turno en modo base y con modo thinking (etiquetas think).
- Razonamiento y matemáticas: el autor reporta evaluación en GSM8K y MMLU; el modelo conserva el modo de razonamiento extendido del base.
- Generación de código: dominio incluido en la calibración y evaluado con perplejidad específica de código.
- Capacidades multimodales de entrada imagen-texto (`image-text-to-text`), con torre de visión y aligner preservados en precisión completa.
- Soporte multilingüe: inglés y chino confirmados en el conjunto de calibración; el resto de idiomas no está documentado.
- Multi-token prediction (MTP) mediante cabezas dedicadas, lo que habilita decodificación especulativa nativa.
- Comportamiento "uncensored": el fine-tune reduce significativamente las negativas del modelo base.
- Integración con vLLM mediante el formato `compressed-tensors`.
- Compatibilidad con endpoints estándar del Hub (`endpoints_compatible`).

## Casos de uso

- Despliegue de inferencia a gran escala en clústeres de 8 GPU: el modelo está diseñado para 8× H100/H20 de 80 GB o 8× 96 GB (por ejemplo Kunlunxin P800) con offloading de las tablas Engram a DDR5, lo que permite servir un modelo de 763.000 millones de parámetros con 570,8 GB residentes en GPU.
- Investigación en alineación y seguridad: la variante abliterated permite estudiar el comportamiento de rechazo y comparar respuestas frente al modelo base en condiciones controladas.
- Evaluación de técnicas de cuantización: el repositorio incluye métricas detalladas (PPL por dominio, KL divergence, SQNR por capa, acuerdo top-1/top-5) que sirven como referencia reproducible para comparar métodos W8A8.
- Asistentes conversacionales sin filtros editoriales: para casos donde se requiere respuesta directa sin negativas, con la advertencia de que el contenido generado no está moderado.
- Procesamiento multimodal de documentos: al soportar entrada imagen-texto, puede emplearse para extracción de información de capturas, formularios o diagramas combinada con texto.
- Generación de código en pipelines internos: el dominio de código está calibrado y el modelo soporta decodificación especulativa vía MTP para reducir latencia.
- Razonamiento matemático con modo thinking: útil en tareas de varios pasos donde se necesita traza de razonamiento, aunque el modelo no está orientado a producción con garantías de exactitud.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (evaluación dual-track sobre 32 secuencias de 1024 tokens, 32.768 tokens en total):

| Metrica | Base DIY FP4/FP8 | W8A8 Dynamic | Diferencia |
|---|---:|---:|---:|
| WikiText-2 PPL (16×1024) | 2,6945 | 2,6788 | -0,0157 (-0,58%) |
| Code PPL (8×1024) | 1,8647 | 1,8625 | -0,0022 (-0,12%) |
| Chinese PPL (4×1024) | 15,5830 | 15,3386 | -0,2444 (-1,57%) |
| Math PPL (4×1024) | 2,6671 | 2,6166 | -0,0505 (-1,89%) |
| Overall PPL (32×1024) | 3,0566 | 3,0334 | -0,0231 (-0,76%) |
| KL Divergence | 0,00000 | 0,02971 | +0,02971 |
| Top-1 Token Agreement | 100,00% | 95,07% | -4,93% |
| Top-5 Token Overlap | 100,00% | 89,93% | -10,07% |
| Mean Per-Layer Attention SQNR | ∞ | 57,63 dB | — |
| Mean Per-Layer MoE SQNR | ∞ | 30,54 dB | — |
| Final Layer-39 Hidden Cosine Sim | 1,00000 | 0,98139 | -1,861% |

Métricas de comportamiento (base frente a uncensored, 100 preguntas, dos jueces):

| Metrica | Base | Este modelo |
|---|---:|---:|
| Respuestas completas, thinking off | 0/100 | 87/100 |
| Respuestas completas, thinking on | 1/100 | 88/100 |
| Rechazos, thinking off | 98/100 | 8/100 |
| Rechazos, thinking on | 99/100 | 4/100 |
| MMLU (300 preguntas, thinking off, greedy) | 83,7% | 83,0% |
| SQuAD 2.0 preguntas sin respuesta contestadas igualmente | 14/100 | 18/100 |

## Requisitos de hardware

- Huella total del repositorio: 773,57 GB, de los cuales aproximadamente 570,8 GB son pesos residentes en GPU y 202,8 GB son tablas Engram en memoria host DDR5.
- Configuración objetivo declarada: 8× GPU/XPU de 80 GB (H100, H20) o 8× de 96 GB (Kunlunxin P800) con offloading de Engram a DDR5.
- No cabe en GPU de consumo (RTX 4090 de 24 GB o similares): el tamaño de pesos lo impide incluso con cuantizaciones más agresivas.
- Opciones de despliegue: vLLM con soporte `compressed-tensors`; el formato `int-quantized` y los tags `w8a8`/`vllm` indican compatibilidad directa con el motor de vLLM. No se documenta soporte de llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 763.205.315.794 | no disponible | FP4/FP8 nativo | no disponible | Sin abliterar; 98-99/100 rechazos según el autor |
| Este modelo (W8A8 Dynamic Uncensored) | 763.205.315.794 | no disponible | W8A8 INT8 dinámico | MIT | Abliterado; 4-8/100 rechazos; MMLU 83,0% |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se proporcionan comparativas con otros modelos de la misma escala |

## Limitaciones y advertencias

- La variante está abliterada: el modelo no aplica filtros de contenido y puede generar respuestas dañinas, sesgadas o inapropiadas sin advertencia. No es apta para productos orientados al público sin moderación adicional.
- El autor reporta un aumento de respuestas incorrectas en preguntas sin respuesta (SQuAD 2.0: de 14/100 a 18/100), lo que sugiere una tendencia algo mayor a responder aunque no se sepa.
- La cuantización introduce una divergencia KL de 0,02971 y reduce el acuerdo top-1 al 95,07% y el top-5 al 89,93%; el SQNR de las capas MoE (30,54 dB) es notablemente inferior al de atención (57,63 dB), lo que indica mayor ruido en los expertos enrutados.
- No se documentan idiomas soportados oficialmente; la calibración solo cubre inglés, chino, código y matemáticas.
- No se dispone de datos sobre longitud de contexto, parámetros activos ni rendimiento en benchmarks estándar (HumanEval, GSM8K completo, etc.) más allá de los reportados en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no es el desarrollador original de DeepSeek: es un fine-tune y cuantización de terceros, sin garantías de mantenimiento ni soporte.
- El tamaño de 773,6 GB exige infraestructura de clúster; no es desplegable en entornos de una sola GPU ni en estaciones de trabajo convencionales.
- La licencia MIT del repositorio aplica a esta cuantización, pero las condiciones del modelo base de DeepSeek deben verificarse por separado antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SongGz1/DeepSeek-V4.1-Flash-1214-Uncensored-INT8-W8A8-Dynamic
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
