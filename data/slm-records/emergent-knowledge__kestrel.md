# SLM-Records/Emergent-Knowledge__kestrel

## Resumen

Kestrel es un modelo de lenguaje base en inglés de 98,6 millones de parámetros desarrollado por Emergent Knowledge (publicado bajo el perfil SLM-Records en Hugging Face). Se trata de un checkpoint a escala completa entrenado desde cero sobre 110.000 millones de tokens brutos (43.890 millones de posiciones forward) en una única GPU, y supone la primera versión completa tras el checkpoint previo Kestrel Preview (7.850 millones de tokens).

El modelo combina un backbone híbrido recurrente con atención agrupada (GQA), una memoria de n-gramas tensorizada (TN-gram) y entrenamiento con superposición de tokens decreciente. Todo el código se exporta en PyTorch estándar con `trust_remote_code=True`, sin extensiones CUDA personalizadas, lo que facilita su ejecución en GPU, Apple Silicon o CPU.

Su relevancia radica en explorar hasta dónde puede llevar un preentrenamiento cuidadoso a un modelo por debajo de 100 millones de parámetros, resultando útil para investigación, experimentos de fine-tuning y estudio de arquitecturas sample-efficient.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida recurrente: 24 capas alternando 3:1 entre Gated DeltaNet-2 (18 capas) y Grouped-Query Attention (6 capas) |
| Parametros totales | 98.631.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización estándar aplicable vía herramientas de terceros) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch, requiere `trust_remote_code=True`) |

Otros detalles de arquitectura relevantes: tamaño oculto 576, feed-forward SwiGLU con dimensión intermedia 1.088, embeddings de entrada y salida atados (tied), tokenizador BPE de 4.100 tokens (4.160 con padding).

## Arquitectura y entrenamiento

El backbone tiene 24 capas con tamaño oculto 576 y alternancia 3:1: 18 capas de Gated DeltaNet-2 (4 cabezas × 128) y 6 capas de Grouped-Query Attention (9 cabezas de consulta, 3 de clave-valor × 64) con RoPE, QK-norm y mezcla de residuales de valor. La red feed-forward usa SwiGLU con dimensión intermedia 1.088. Los residuales se agrupan en 8 bloques de 3 capas (Block Attention Residuals). La memoria TN-gram incorpora embeddings de n-gramas tensorizados de órdenes 2, 3, 4 y 5 (rango CP 224) insertados antes de las capas 2 y 18.

El entrenamiento se ejecutó en 142.011 pasos sobre una única GPU RTX PRO 6000 Blackwell en dos fases. La primera, de 91.148 pasos, aplicó Decaying Token-Superposition Training (90.000 millones de tokens brutos / 23.890 millones de posiciones forward) sobre `OptimalScale/ClimbMix` globalmente barajado, reduciendo el tamaño de bag de 7 a 2 en etapas de 15.000 millones de tokens, con warmup lineal de 1.000 pasos y TN-gram desactivado (`tn_scale = 0.0`). La segunda, de 50.863 pasos (20.000 millones de tokens), usó predicción estándar de siguiente token y decaimiento 1 − √t con batch `192 × 2.048` sobre una mezcla de 18 fuentes descontaminada con 16-gramas (web, libros de texto, Q&A, matemáticas, ciencia y aritmética procedimental), activando TN-gram de 0.0 a 1.0 en los primeros 1.000 pasos. La optimización empleó MuonEq-R (lr pico 0.01, weight decay 0.05) en pesos 2-D y AdamW (lr pico 3e-3) en embeddings, normas, convoluciones y factores de memoria.

## Capacidades

- Generación de texto en inglés, con énfasis en razonamiento estructurado y preguntas con carga de recuperación de información.
- Modelo base preentrenado, sin ajuste por instrucciones: no incluye RLHF, DPO ni modo de razonamiento explícito.
- No soporta tool calling ni function calling de forma nativa.
- No incluye capacidades multimodales (visión, audio) ni modo thinking con etiquetas think.
- Multilingüe limitado: entrenado exclusivamente en inglés.
- Ventana de contexto de 2.048 tokens, apta para tareas de contexto corto.
- Capacidades matemáticas y aritméticas procedimentales adquiridas parcialmente durante el preentrenamiento (ver ArithMark-3).

## Casos de uso

- Investigación en arquitecturas sample-efficient: base para estudios comparativos sobre híbridos recurrentes (Gated DeltaNet-2 + GQA) frente a transformers estándar en rangos sub-100M.
- Fine-tuning para tareas específicas en inglés: punto de partida económico para adaptar a clasificación, resumen o generación controlada mediante SFT o LoRA.
- Generación de continuaciones y texto genérico: adecuado para prototipos de generación de texto con contexto corto (hasta 2.048 tokens) en entornos sin GPU de gran memoria.
- Evaluación de metodologías de entrenamiento: referencia reproducible para probar Token-Superposition Training, MuonEq-R o TN-gram en modelos pequeños.
- Aritmética y resolución de problemas numéricos sencillos: entrenado sobre corredores procedimentales y matemáticos (ArithMark-3 con 41,80%).
- Ejecución en dispositivo (edge/CPU): al ser un modelo de ~98,6M de parámetros en PyTorch puro sin extensiones CUDA, cabe en equipos modestos, Apple Silicon y CPU para demostraciones o pipelines de bajo coste.
- Base para destilación: modelo profesor-alumno en experimentos de compresión o estudio de transferencia de conocimiento hacia modelos aún más pequeños.

## Benchmarks y rendimiento

Evaluado zero-shot (`limit=None`) en la suite de la Open SLM Leaderboard (`lm-eval`, `acc_norm` en ARC, HellaSwag y PIQA; scoring de log-likelihood oficial en ArithMark-3):

| Benchmark | Kestrel (98,6M, 110,0B raw) |
|---|---:|
| ARC-Easy | 56,57% |
| ARC-Challenge | 28,75% |
| HellaSwag | 42,00% |
| PIQA | 66,54% |
| ArithMark-3 | 41,80% |
| Intelligence Index (3-bench) | 26,43 |
| Intelligence Index (legacy AM-3 weighted) | 25,71 |

El NLL de validación held-out es 1,987. Frente al Kestrel Preview (7,85B tokens) el escalado completo a 110B tokens mejora HellaSwag en +7,5 puntos y ARC-Easy en +4,0 puntos.

## Requisitos de hardware

- VRAM para inferencia: el modelo tiene ~98,6M parámetros. En fp32 ocupa ~0,4 GB de pesos; en bf16/fp16 ~0,2 GB. Con activaciones y buffer KV la inferencia residual es muy baja (por debajo de 1 GB en cualquier cuantización razonable).
- GPU recomendadas: cualquier GPU moderna sirve (RTX 3060, RTX 4090, A100, H100). Cabe holgadamente en GPU de consumo y también en GPU integradas y Apple Silicon.
- Cabe en consumer GPU: sí, en todas las gamas actuales. También en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; por el código personalizado no se garantiza compatibilidad directa con vLLM, llama.cpp, Ollama o TGI sin portar la arquitectura.
- Latencia y throughput: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---:|---|---|---|
| Kestrel | 98,6M | 2.048 | Apache-2.0 | Híbrido recurrente (Gated DeltaNet-2 + GQA, TN-gram) |
| Kestrel Preview | (no disponible) | (no disponible) | (no disponible) | Versión previa parcial (7,85B tokens) |
| Kestrel 1.1 / 1.5 / 1.6 | no disponible | no disponible | no disponible | Evoluciones posteriores de la familia |

Otras alternativas sub-100M de la misma categoría (por ejemplo, modelos de la familia SmolLM o Qwen) no aparecen en la información proporcionada; no se comparan por falta de datos verificables.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no es fiable siguiendo instrucciones directamente, requiere fine-tuning o prompts de continuación.
- Conocimiento del mundo limitado y techo de razonamiento acotado por su tamaño (98,6M de parámetros); ARC-Challenge en 28,75% y HellaSwag en 42,00% indican margen amplio de mejora.
- Riesgo de alucinación alto en preguntas factuales por la escasa capacidad de conocimiento del mundo.
- Solo inglés; cualquier uso en otros idiomas degradará severamente la calidad.
- Ventana de contexto corta (2.048 tokens), insuficiente para tareas de contexto largo o agentes multi-paso extensos.
- Sin soporte nativo de tool calling ni function calling.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python del repositorio; revisar el código antes de desplegar en producción.
- Licencia Apache-2.0 permite uso comercial, pero con las garantías y condiciones estándar de dicha licencia (sin garantía).
- El modelo se ha creado y actualizado el 31 de diciembre de 2026, con 0 descargas y 0 likes; implica una comunidad todavía incipiente y escaso soporte externo.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/Emergent-Knowledge__kestrel
- Referencia citada de Kestrel Preview: https://huggingface.co/Emergent-Knowledge/kestrel-preview
- Kestrel 1.1: https://huggingface.co/Emergent-Knowledge/kestrel-1.1
- Kestrel 1.5: https://huggingface.co/Emergent-Knowledge/kestrel-1.5
- Kestrel 1.6: https://huggingface.co/Emergent-Knowledge/kestrel-1.6
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Gated DeltaNet-2 (paper): https://arxiv.org/abs/2605.22791
- Attention Residuals (paper): https://arxiv.org/abs/2603.15031
- TN-gram (paper): https://arxiv.org/abs/2606.08347
- Token-Superposition Training (paper): https://arxiv.org/abs/2605.06546
- MuonEq (paper): https://arxiv.org/abs/2603.28254
- Proveedor de cómputo (Lium): https://lium.io
