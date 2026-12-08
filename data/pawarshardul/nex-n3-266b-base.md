# pawarshardul/Nex-N3-266B-Base

## Resumen

Nex N3-266B-Base es un modelo base de tipo Mixture-of-Experts (MoE) desarrollado por el Shanghai Innovation Institute (SII), con 265.400 millones de parámetros totales y 13.800 millones de parámetros activos por token. Se trata del checkpoint posterior a la fase de annealing de la familia Nex N3-266B, entrenado desde cero sobre 15,8 billones de tokens en dos meses, incluyendo una etapa final de 400.000 millones de tokens con contexto de 1 millón y annealing coseno.

El modelo se construye sobre la arquitectura de atención dispersa con indexador aprendido de DeepSeek-V4-Flash, sustituyendo las tres primeras capas MoE con enrutamiento por hash por capas densas SwiGLU, reemplazando Sinkhorn mHC por Identity HC (tasa de expansión 4) y omitiendo el módulo MTP. Su ventana de contexto alcanza 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto largo orientados a preentrenamiento y postentrenamiento a gran escala.

Es relevante porque ofrece un rendimiento líder en su clase de parámetros activos (12B-15B) tanto en evaluación de modelos base como tras un ajuste fino ligero (Tiny-SFT), superando a alternativas con hasta cuatro veces más parámetros activos como Nemotron-3-Ultra-Base (550B-A55B). Se distribuye bajo licencia Apache 2.0 y está pensado como punto de partida para SFT y RL, no para uso conversacional directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexN3ForCausalLM (MoE con atención dispersa CSA/HCA e indexador aprendido, basada en DeepSeek-V4-Flash) |
| Parametros totales | 265.432.180.897 (265,4B) |
| Parametros activos | 13,8B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer MoE de 43 capas (3 densas + 40 MoE), con tamaño oculto de 4.096, tamaño intermedio FFN denso de 14.336 y tamaño de experto de 2.048. Cada capa MoE dispone de 256 expertos enrutados (6 activos) más 1 experto compartido. El patrón de atención comienza con 2 capas de atención de ventana deslizante (SWA, ventana 128) y continúa con 21 capas CSA y 20 capas HCA alternadas. La atención usa 64 cabezas con dimensión de cabeza 512, con Q LoRA de rango 1.024 y 8 grupos de salida con LoRA de rango 1.024. El indexador aprendido tiene 64 cabezas, dimensión 128 y top-512. La conexión residual es Identity HC con tasa de expansión 4, con activación SwiGLU y normalización RMSNorm. El vocabulario es de 129.280 tokens.

El entrenamiento cubre 15,8 billones de tokens distribuidos en tres fases de longitud de contexto creciente: 7,5T a 64K, 4,9T a 256K y 3,0T a 1M, seguidas de una etapa de annealing de 400.000 millones de tokens a 1M con annealing coseno. Existe además un checkpoint previo al annealing (`nex-agi/Nex-N3-266B-Phase3`, 15,4T tokens con LR constante) para quienes necesiten continuar el preentrenamiento con annealing personalizado. Los datos de preentrenamiento están publicados como dataset (`nex-agi/Nex-N3-266B-Base-PretrainData`, más de 500B tokens). No se menciona en la información disponible el uso de RLHF o DPO; el modelo es un base sin alineación.

## Capacidades

- Generación de texto autoregresiva como modelo base de preentrenamiento.
- Razonamiento y matemáticas: se reportan evaluaciones de matemáticas formales (Math Formal) y capacidad de resolución de problemas.
- Capacidad agéntica: evaluación en seis benchmarks agénticos en entornos reales, con resultados líderes en 5 de 6.
- Generación y optimización de código: KernelBench reporta Fast@1.2 del 73,6% y speedup geométrico medio de 2,60x.
- Contexto largo: ventana de 1M tokens gracias a atención dispersa CSA/HCA con indexador aprendido.
- Multilingüe limitado a inglés y chino.
- No se menciona soporte explícito de tool calling ni function calling (modelo base sin alineación).
- No se menciona modo thinking, visión ni audio.

## Casos de uso

- Postentrenamiento con SFT y RL: el checkpoint está diseñado explícitamente para servir de base a ajuste supervisado y aprendizaje por refuerzo, con un recetario Tiny-SFT publicado (un epoch, ~10B tokens, 7 dominios) que permite reproducir el rendimiento reportado.
- Investigación en contexto largo: con 1M tokens de ventana y entrenamiento a esa longitud, es adecuado para tareas de recuperación de información en documentos extensos, resumen de corpus grandes y razonamiento sobre múltiples fuentes.
- Generación de código en pipelines: su rendimiento en KernelBench (73,6% Fast@1.2, 2,60x de speedup) lo hace útil como base para asistentes de optimización de kernels y código de bajo nivel tras el ajuste correspondiente.
- Evaluación comparativa de arquitecturas MoE: al publicar datos de preentrenamiento y receta de ajuste, sirve como referencia reproducible para estudiar el efecto de la atención dispersa y del enrutamiento de expertos.
- Agentes multi-paso en entornos reales: los benchmarks agénticos reportados (5 de 6 ganados) indican que, tras un SFT ligero, puede emplearse en tareas de interacción con herramientas y entornos simulados.
- Preentrenamiento continuado: el checkpoint Phase3 permite continuar el preentrenamiento con annealing personalizado antes de la fase final, útil para dominios especializados.
- Investigación en matemáticas formales: la evaluación Math Formal sugiere utilidad como base para demostración automática y razonamiento simbólico tras ajuste.

## Benchmarks y rendimiento

La model card reporta resultados agregados, pero no publica las tablas numéricas completas de cada benchmark en el texto disponible. Los datos disponibles son:

| Evaluacion | Resultado reportado |
|---|---|
| Base model prompted (media, lm-evaluation-harness) | 80,63 (puesto #1 entre 4 modelos base de 12B-15B activos) |
| Tiny-SFT general (media, 18 tareas) | 76,30 (puesto #1, 12 de 18 tareas ganadas) |
| Tiny-SFT agéntico | #1 en 5 de 6 benchmarks; supera a Nemotron-3-Ultra-Base (550B-A55B) en los 6 |
| KernelBench (Fast@1.2 / speedup geométrico) | 73,6% / 2,60x |
| Tasa media de recitación (screening de contaminación L3) | 0,35% (la más baja; ningún benchmark por encima del 5%) |

No se detallan en la información disponible los valores individuales de MMLU, HumanEval, GSM8K u otros benchmarks concretos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 531 GB solo para pesos (tamaño del repo), más overhead de activaciones y caché KV para contexto largo.
- En cuantización de 8 bits: del orden de 265 GB; en 4 bits: del orden de 133 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: clústeres multi-GPU con A100 80GB u H100 80GB; se requieren al menos 7-8 GPUs A100/H100 para BF16, y más para contexto de 1M por el coste de la caché KV.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni siquiera en cuantización agresiva.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere `custom_code`); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nex N3-266B-Base | 265,4B / 13,8B | 1M | Apache 2.0 | #1 en media base (80,63) y Tiny-SFT (76,30) |
| Nemotron-3-Ultra-Base | 550B / 55B | no disponible | no disponible | Superado por Nex N3 en Tiny-SFT general y en los 6 benchmarks agénticos pese a ~4x parámetros activos |
| DeepSeek-V4-Flash | no disponible | no disponible | no disponible | Arquitectura de referencia sobre la que se construye Nex N3 |

Los modelos base de 12B-15B activos comparados en la evaluación no se identifican por nombre en la información disponible.

## Limitaciones y advertencias

- Modelo base sin alineación: no apto para uso conversacional directo ni despliegue con usuarios finales sin SFT/RL y barreras de seguridad externas.
- Riesgo de alucinación y de generar contenido inapropiado al no existir moderación ni ajuste de instrucciones.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni evaluado.
- El contexto de 1M implica un coste de memoria y latencia elevado; no se han publicado cifras de throughput.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de alineación traslada al integrador la responsabilidad sobre seguridad y cumplimiento.
- Requiere `trust_remote_code` por el código personalizado de la arquitectura; conviene auditar el código antes de ejecutarlo.
- No se dispone de información sobre sesgos específicos medidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pawarshardul/Nex-N3-266B-Base
- Modelo original del autor: https://huggingface.co/nex-agi/Nex-N3-266B-Base
- Checkpoint Phase3 (pre-annealing): https://huggingface.co/nex-agi/Nex-N3-266B-Phase3
- Repositorio GitHub: https://github.com/sii-nex/Nex-N3-266B-Base
- Informe técnico (PDF): https://github.com/sii-nex/Nex-N3-266B-Base/tree/main/report.pdf
- Dataset de preentrenamiento: https://huggingface.co/datasets/nex-agi/Nex-N3-266B-Base-PretrainData
- Dataset Tiny-SFT: https://huggingface.co/datasets/nex-agi/Nex-N3-266B-Base-Tiny-SFT
- Space interactivo (L0 a L5 Evolution Explorer): https://huggingface.co/spaces/nex-agi/Nex-N3-266B-Base-PretrainData
