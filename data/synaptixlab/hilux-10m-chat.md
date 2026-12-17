# SynaptixLab/Hilux-10M-Chat

## Resumen

Hilux-10M-Chat es un modelo de lenguaje causal de 9,85 millones de parámetros desarrollado por SynaptixLab, construido sobre una arquitectura decoder personalizada de estilo Llama denominada `MicroLlama`. Está preentrenado desde cero con 2,2 mil millones de tokens y se distribuye en formato `safetensors` en `float16` con un tamaño de repositorio de 0,1 GB (aproximadamente 19,7 MB de pesos). Su diseño prioriza la inferencia local ultraligera, la experimentación arquitectónica y el despliegue en entornos con recursos muy limitados.

A pesar de su escala reducida, integra componentes modernos de Transformer: Grouped-Query Attention con 8 cabezas de consulta y 2 de clave/valor (ratio 4:1), QK-Norm por cabeza con RMSNorm, RoPE con theta 100.000, SwiGLU en las capas feed-forward y embeddings atados entre entrada y salida. La longitud de contexto es de 512 tokens y el vocabulario de 8.192 tokens mediante un tokenizador BPE personalizado.

El modelo se publica bajo licencia Apache 2.0 y está orientado exclusivamente al idioma inglés. Su relevancia radica en servir como banco de pruebas reproducible para investigar técnicas de entrenamiento a escala de ~10M parámetros (máscara causal consciente de documentos, WSD, Z-loss) y como base para despliegues en dispositivos edge donde otros modelos no caben.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `micro_llama` (`MicroLlamaForCausalLM`), decoder causal estilo Llama con GQA, SwiGLU, RoPE y QK-Norm |
| Parametros totales | 9.853.376 (~9,85M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | No disponible (pesos publicados en `float16`; no se documentan variantes GGUF/INT8/INT4) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`float16`), con definicion de modelo personalizada en `modeling_microllama.py` |

Capas: 11. Tamano oculto: 256. Tamano intermedio FFN: 704. Cabezas de atencion: 8 (dimension por cabeza 32). Cabezas KV: 2. Vocabulario: 8.192. Embeddings atados. Precision: `float16`.

## Arquitectura y entrenamiento

Hilux-10M emplea un decoder causal de 11 capas con dimension oculta 256 y FFN SwiGLU de 704 unidades intermedias. La atencion usa Grouped-Query Attention con 8 cabezas de consulta y 2 de clave/valor, lo que reduce el coste de memoria del KV cache en un factor de 4 respecto a atencion multi-cabeza completa. Se aplica QK-Norm (RMSNorm con epsilon 1e-6) sobre las cabezas de consulta y clave para estabilizar el entrenamiento, RoPE con theta 100.000 para codificacion posicional y Pre-RMSNorm en el bloque. Los embeddings de entrada y la cabeza de salida estan atados.

El preentrenamiento se realizo desde cero sobre 2,2 mil millones de tokens en 33.569 pasos de optimizacion, con un batch efectivo de 65.536 tokens por paso (micro-batch 16, acumulacion de gradiente 8, secuencia 512). Se utilizo Fused AdamW (beta1 0,9, beta2 0,95, epsilon 1e-8, weight decay 0,1), un schedule Warmup-Stable-Decay con 3% de warmup lineal, LR pico constante de 1,0e-3 y 15% de decaimiento coseno hasta 1,0e-5. Como regularizacion se aplicaron gradient clipping a 1,0, Z-loss de 1e-4 y proyecciones residuales de salida escaladas por profundidad (0,02 / sqrt(2 * N_layers)). El entrenamiento se ejecuto en una NVIDIA Tesla T4 en precision mixta FP16.

Una innovacion destacable es el enmascaramiento causal consciente de documentos: durante el empaquetado de secuencias se aplica una mascara de atencion que impide el cruce de contexto entre documentos en los limites marcados por `<|endoftext|>`. Los datasets utilizados son `roneneldan/TinyStories`, `HuggingFaceFW/fineweb-edu` y `HuggingFaceTB/smollm-corpus`. No se documenta en la informacion disponible el uso de RLHF, DPO u otra fase de alineacion posterior al preentrenamiento, pese a que el nombre del repositorio incluye el sufijo `-Chat`.

## Capacidades

- Generacion de texto autoregresiva en ingles con prompts cortos y contexto de hasta 512 tokens.
- Razonamiento basico y continuacion de historias, especialmente en el dominio de narraciones simples (TinyStories).
- Capacidad limitada de respuesta a instrucciones: no se documenta una fase de instruccion o alineacion, por lo que el comportamiento conversacional puede ser debil.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles; no se documenta soporte para otros idiomas.
- Capacidades especiales: no se documenta modo de razonamiento explicito (etiquetas think), vision, audio ni otras modalidades.
- Tokenizador BPE personalizado con vocabulario de 8.192 tokens.

## Casos de uso

- Experimentacion arquitectonica a escala reducida: el modelo permite validar cambios en GQA, QK-Norm, RoPE o schedules de LR en una Tesla T4 en horas, sirviendo como banco de pruebas antes de escalar a modelos mayores.
- Generacion de historias cortas y texto creativo simple: entrenado parcialmente con TinyStories, puede producir continuaciones coherentes de narraciones infantiles en ingles con prompts como "Once upon a time,".
- Despliegue en dispositivos edge y microcontroladores con memoria limitada: con ~19,7 MB en FP16 y 9,85M de parametros, cabe en entornos con menos de 100 MB de RAM, lo que lo hace apto para demos locales y prototipos embebidos.
- Educacion e investigacion sobre LLM: su tamano permite inspeccionar pesos, activaciones y gradientes en un portatil, siendo util para cursos y talleres sobre entrenamiento de transformers.
- Generacion de texto en pipelines de bajo coste: puede integrarse como componente de autocompletado o continuacion en aplicaciones donde la latencia y el consumo energetico son criticos y la calidad exigida es moderada.
- Pruebas de infraestructura de inferencia: sirve para validar integraciones con `transformers` y `trust_remote_code=True`, o para comparar el rendimiento de kernels y backends antes de migrar a modelos mayores.
- Filtrado o preprocesado ligero de texto en ingles: puede usarse como modelo auxiliar para tareas de continuacion o puntuacion aproximada en conjuntos de datos, siempre con validacion humana.

## Benchmarks y rendimiento

La model card publica unicamente metricas de perdida y perplejidad de validacion durante el entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Paso | Tokens vistos | Learning rate | Perdida CE validacion | Perplejidad validacion |
|---|---|---|---|---|
| 18.000 | 1,180B | 1,00e-03 | 2,6493 | 14,14 |
| 19.000 | 1,245B | 1,00e-03 | 2,6356 | 13,95 |
| 29.000 | 1,901B | 9,79e-04 | 2,5864 | 13,28 |
| 33.000 | 2,163B | 3,95e-05 | 2,5009 | 12,19 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20 MB para los pesos en `float16`, mas el KV cache (11 capas, 2 cabezas KV, dimension 32, contexto 512: del orden de decenas de KB por secuencia) y overhead del runtime de PyTorch. En la practica, el consumo dominante es el del framework, no el del modelo.
- GPU recomendadas: cualquier GPU con soporte FP16, incluida la NVIDIA Tesla T4 empleada en el entrenamiento. Tambien funciona en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (RTX 4090, RTX 3060, GTX 1660, etc.) e incluso en iGPU y CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (unica via documentada). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y el formato `safetensors` con arquitectura personalizada complica la conversion directa a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han documentado comparativas oficiales en la informacion disponible. Como referencia contextual, otros modelos de escala ~10M de parametros orientados a experimentacion y edge incluyen variantes de GPT-2 small recortadas o modelos TinyStories de tamano similar; sin embargo, no se dispone de datos verificados de parametros, contexto, rendimiento o licencia para esos modelos en la informacion proporcionada, por lo que no se incluye una tabla comparativa.

## Limitaciones y advertencias

- Escala muy reducida: con 9,85M de parametros, la calidad del texto generado sera limitada y propensa a incoherencias, repeticiones y errores factuales.
- Riesgo de alucinacion alto: el modelo no tiene conocimiento factual fiable y puede inventar contenido sin senal de incertidumbre.
- Contexto corto: la ventana de 512 tokens restringe tareas que requieran contexto largo, como resumen de documentos extensos o conversaciones multi-turno largas.
- Solo ingles: no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Sin alineacion documentada: no se describe RLHF, DPO ni instruccion supervisada, por lo que el sufijo `-Chat` del repositorio no implica necesariamente un comportamiento conversacional robusto.
- Dependencia de codigo remoto: requiere `trust_remote_code=True` para cargar `modeling_microllama.py`, lo que implica ejecutar codigo del repositorio y debe revisarse antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar el cumplimiento de las licencias de los datasets de entrenamiento (TinyStories, FineWeb-Edu, SmolLM-Corpus) si se redistribuye el modelo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe validacion comunitaria ni evidencia de uso en produccion.
- No se documentan versiones cuantizadas ni soporte en runtimes de alto rendimiento, lo que limita el despliegue fuera de `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/SynaptixLab/Hilux-10M-Chat
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SmolLM-Corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
