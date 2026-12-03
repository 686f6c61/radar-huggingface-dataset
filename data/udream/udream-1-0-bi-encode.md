# UDream/UDream-1.0-Bi-Encode

## Resumen

UDream 1.0 Bi-Encode es un codificador de texto bidireccional de tipo Mixture-of-Experts (MoE) disperso, desarrollado por UDream y publicado bajo licencia Apache 2.0. Se trata de un modelo encoder-only adaptado a partir de UDream/UDream-1.0-Base (preentrenado con 63,73B de tokens) y orientado especificamente a la condicion de modelos de texto-a-imagen (DiT / Flow Matching) y a la obtencion de representaciones semanticas bilingues ucraniano-ingles. Cuenta con 4.197.420.040 parametros totales (4,14B) y 1,44B activos, con una dimension de modelo (`d_model`) de 2048.

El modelo resuelve un problema concreto: la mayoria de codificadores de texto de 4B disponibles (Qwen, Gemma) son causales, lo que limita su capacidad de representacion bidireccional, y ademas estan poco optimizados para el ucraniano, con tokenizaciones ineficientes. UDream 1.0 Bi-Encode combina atencion bidireccional hibrida con un tokenizador BPE de 64k vocabulario que reduce el numero de tokens necesarios para prompts en ucraniano (20,9 tok/prompt frente a 26,1 de Gemma 4 o 27,4 de Qwen 3.5).

Es relevante ahora porque demuestra que un codificador bidireccional MoE de 4B puede superar a alternativas causales y a codificadores establecidos como T5Gemma-2-4B en tareas de condicionamiento para difusion, con un consumo de VRAM contenido (~8,6 GB en `bf16`) y una latencia de aproximadamente 1,8 ms por prompt en una RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-only bidireccional con MoE disperso (`UDreamBiEncoderModel`, `is_causal=False`); 26 capas: 4 densas + 22 MoE, 32 expertos enrutados con `top_k=6` + 1 compartido |
| Parametros totales | 4.197.420.040 (4,14B) |
| Parametros activos | 1,44B |
| Longitud de contexto | No disponible (atencion local con ventana deslizante de 512 + 4 capas globales NoPE; `max_length` de ejemplo 128) |
| Tipos de cuantizacion | No disponible (el modelo se publica y evalua en `bf16`) |
| Idiomas soportados | Ucraniano (uk), ingles (en), ruso (ru), polaco (pl), checo (cs), bielorruso (be) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-only bidireccional con mezcla de expertos dispersa. El backbone tiene `d_model=2048` y 26 capas: 4 capas densas y 22 capas MoE con 32 expertos enrutados (`top_k=6`) mas un experto compartido por capa. La atencion es hibrida: 22 capas usan atencion local con ventana deslizante de 512 y RoPE con base 10k, mientras que 4 capas globales (indices 5, 11, 17 y 23) emplean atencion sin codificacion posicional (NoPE). El tokenizador es `udream-64k`, un ByteLevel BPE con `vocab_size=64.128`.

El proceso de adaptacion bidireccional consistio en 3.000 pasos sobre una unica RTX 5090 (aproximadamente 1,7 horas), actualizando 744M parametros de rango completo en FP32 (todas las 26 capas de atencion, 4 FFN densas, 22 expertos compartidos, 22 routers MoE y RMSNorm/FiLM), mientras que los 3,46B de parametros de expertos enrutados y los embeddings de tokens se mantuvieron congelados en `bf16` para preservar el conocimiento mundial y ucraniano del modelo base. Los objetivos de adaptacion fueron una combinacion de Span-MLM (65%) y MNTP (35%), con un 25% de spans geometricos de longitud 1 a 4, sobre 49,2M de tokens de prosa en ingles, prosa en ucraniano y pies de foto visuales, junto con un objetivo InfoNCE simetrico EN ↔ UA sobre 144k pares paralelos aplicado tanto a las capas `(-4,-3,-2)` como a `-1`.

## Capacidades

- Extraccion de caracteristicas y representaciones semanticas a nivel de token y de frase (pipeline `feature-extraction`).
- Condicionamiento de modelos de difusion texto-a-imagen (DiT / Flow Matching) mediante estados ocultos promediados de las capas finales normalizadas.
- Representaciones semanticas bilingues ucraniano ↔ ingles con entrenamiento contrastivo simetrico (InfoNCE).
- Recuperacion cross-lingue (retrieval) EN ↔ UA con precision Top-1 del 100% en la evaluacion reportada.
- Procesamiento multilingue en ucraniano, ingles, ruso, polaco, checo y bielorruso.
- Invariancia exacta al padding (`fp32 cos=1.000000`), lo que permite batching sin degradacion de representaciones.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Condicionamiento de pipelines de texto-a-imagen: el modelo genera estados ocultos por token (promedio de capas `(-4,-3,-2)`) que alimentan directamente un DiT o modelo de Flow Matching, con un coste de ~8,6 GB de VRAM y ~1,8 ms por prompt en una RTX 5090, lo que lo hace viable en inferencia interactiva.
- Generacion de imagenes con prompts en ucraniano: gracias a su tokenizador de 64k y a su entrenamiento ucraniano-first, reduce el numero de tokens por prompt un 25% frente a Gemma 4 y Qwen 3.5, lo que se traduce en menor coste computacional en el codificador y mejor cobertura del vocabulario ucraniano.
- Busqueda semantica cross-lingue EN ↔ UA: las embeddings de frase (pooling medio sobre la capa `-1`) permiten construir indices vectoriales que recuperan documentos en ucraniano a partir de consultas en ingles y viceversa, con margenes de similitud reportados de +0,72 a +0,79.
- Sistemas de moderacion o clasificacion de contenido multilingue: el modelo sirve como extractor de caracteristicas congelado para clasificadores ligeros sobre textos en las seis lenguas soportadas, aprovechando su capacidad bidireccional para capturar contexto completo de la frase.
- Investigacion en codificadores de texto para difusion: sirve como referencia reproducible (Apache 2.0, receta de adaptacion documentada de 3.000 pasos) para estudiar el efecto de la bidireccionalidad y del enrutamiento MoE en el condicionamiento de modelos generativos.
- Alineacion de espacios semanticos entre lenguas eslavas: los pares paralelos EN ↔ UA y la similitud coseno reportada permiten usar el modelo para tareas de traduccion asistida por recuperacion o para evaluar la calidad de traducciones automaticas mediante similitud semantica.

## Benchmarks y rendimiento

Resultados del "Text Encoder X-Ray" sobre 16 pares paralelos EN ↔ UA de escenas visuales, en `bf16`:

| Encoder | Licencia | `dim` | VRAM (GB) | UA tok/prompt | `top1_energy` ↓ | `raw_ua_en_top1` ↑ | `z_ua_en_pair_cos` ↑ | `z_ua_en_margin` ↑ | `z_ua_en_top1` ↑ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| UDream-1.0-Bi-Encode (`-4,-3,-2`) | Apache 2.0 | 2048 | 8,60 | 20,9 | 2,60% | 100,0% | +0,7095 | +0,7767 | 100,0% |
| UDream-1.0-Bi-Encode (`-1`) | Apache 2.0 | 2048 | 8,60 | 20,9 | 3,99% | 100,0% | +0,7242 | +0,7880 | 100,0% |
| UDream-1.0-Base (causal) | Apache 2.0 | 2048 | 8,60 | 20,9 | 7,61% | 93,8% | +0,4783 | +0,5919 | 100,0% |
| T5Gemma-2-4B (`-1`, bidirectional) | Gemma ToU | 2560 | 8,17 | 26,1 | 34,46% | 96,9% | +0,3075 | +0,5230 | 100,0% |
| Qwen3.5-4B-Base | Apache 2.0 | 2560 | 9,89 | 27,4 | 9,31% | 56,3% | +0,0010 | +0,3150 | 100,0% |
| Gemma-4-E2B (Base) | Apache 2.0 | 1536 | 9,62 | 26,1 | 55,55% | 28,1% | -0,0772 | +0,2710 | 100,0% |
| Gemma-4-E4B (Base) | Apache 2.0 | 2560 | 15,44 | 26,1 | 13,70% | 21,9% | -0,2542 | +0,2234 | 100,0% |
| Qwen3-4B | Apache 2.0 | 2560 | 8,65 | 36,8 | 87,20% | 6,3% | — | +0,2180 | 75,0% |
| Gemma-4-E4B-it | Apache 2.0 | 2560 | 15,43 | 26,1 | 89,95% | 21,9% | -0,2130 | +0,1041 | 53,1% |

La model card menciona ademas un "Downstream Text-to-Image DiT Shootout" con 8.000 pasos sobre Photon-Small 433M, 100k MONET EN + 1k de datos de rotulacion ucraniana, en el que el modelo habria superado a los otros seis encoders (incluidos Qwen3.5-4B-Base, Gemma-4-E4B Base/it, UDream-1.0-Base y UDream-1.0-SFT) en validacion pura en ingles (`val_cond`, `cond_gain`, `cond_gain85`) y habria alcanzado el primer puesto en transferencia zero-shot UA → EN (`ua_en_img_cos = 0.8245`). Los valores numericos completos de esa tabla no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: ~8,6 GB en `bf16` (dato reportado por el autor).
- Latencia: ~1,8 ms por prompt en una RTX 5090.
- GPU recomendadas: RTX 5090 (referencia de las mediciones); cualquier GPU con al menos 10-12 GB de VRAM para `bf16`.
- Cabe en GPU de consumo: si, en RTX 5090 y en tarjetas con 12 GB o mas (RTX 4070 Ti, RTX 4080, RTX 4090). En GPUs de 8 GB requeriria cuantizacion, no documentada por el autor.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unico metodo documentado en la model card). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no disponible mas alla de la latencia por prompt citada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM `bf16` | UA tok/prompt | `top1_energy` ↓ | `raw_ua_en_top1` ↑ | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| UDream-1.0-Bi-Encode | 4,14B totales / 1,44B activos | No disponible (ventana local 512) | 8,60 GB | 20,9 | 2,60% | 100,0% | Apache 2.0 |
| T5Gemma-2-4B | 4B (no disponible el desglose activo) | No disponible | 8,17 GB | 26,1 | 34,46% | 96,9% | Gemma ToU |
| Qwen3.5-4B-Base | 4B | No disponible | 9,89 GB | 27,4 | 9,31% | 56,3% | Apache 2.0 |
| Gemma-4-E4B (Base) | 4B (MoE, activos no disponibles) | No disponible | 15,44 GB | 26,1 | 13,70% | 21,9% | Apache 2.0 |

Frente a los tres alternativas, UDream-1.0-Bi-Encode ofrece el menor consumo de VRAM de la comparativa (junto con T5Gemma-2-4B), el menor numero de tokens por prompt en ucraniano y los mejores valores en las metricas de alineacion EN ↔ UA reportadas por el autor. La comparativa se basa exclusivamente en los datos publicados en la model card; no se dispone de evaluaciones independientes.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni respuestas; su uso esta limitado a extraccion de caracteristicas y embeddings.
- No se documentan sesgos especificos, pero al estar entrenado principalmente con prosa EN/UA y pies de foto, puede infrarrepresentar dominios tecnicos, juridicos o de jerga.
- Riesgo de alucinacion no aplicable en sentido estricto (no genera texto), pero las representaciones pueden no capturar matices en dominios fuera de la distribucion de entrenamiento.
- El contexto maximo no esta documentado; los ejemplos usan `max_length=128` y la atencion local tiene ventana de 512, lo que sugiere limitaciones para documentos muy largos.
- La adaptacion se hizo sobre una unica GPU durante 3.000 pasos con la mayoria de parametros congelados; el conocimiento del mundo procede del checkpoint base y no se ha reforzado durante la adaptacion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar el codigo antes de usarlo en produccion.
- Los benchmarks son internos del autor, con un unico conjunto de evaluacion (16 pares EN ↔ UA y un shootout con Photon-Small 433M); no hay validacion independiente ni resultados en tareas estandar como MMLU o HumanEval (no aplicables a un encoder).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base UDream-1.0-Base debe verificarse por si tuviera condiciones adicionales.
- El soporte de las lenguas ru, pl, cs y be esta declarado en los metadatos, pero no se aportan metricas especificas para ellas.

## Enlaces

- Hugging Face: https://huggingface.co/UDream/UDream-1.0-Bi-Encode
- Modelo base: https://huggingface.co/UDream/UDream-1.0-Base
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales.
