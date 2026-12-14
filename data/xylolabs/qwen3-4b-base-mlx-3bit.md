# Xylolabs/Qwen3-4B-Base-MLX-3bit

## Resumen

Xylolabs/Qwen3-4B-Base-MLX-3bit es una cuantizacion de 3 bits del modelo base Qwen3-4B-Base de Alibaba Qwen, empaquetada en formato MLX para su ejecucion en hardware Apple Silicon. La cuantizacion emplea las tecnicas OBS/GPTQ sobre los pesos originales en BF16, con un mapa de precision mixta que mantiene las proyecciones de atencion y MLP en 3 bits y los embeddings en 4 bits, mientras conserva las normas en BF16 para preservar estabilidad numerica. El resultado ocupa 1,713 GB en disco, lo que lo hace apto para equipos con memoria unificada limitada.

El modelo subyacente es un transformer causal denso de 4.000 millones de parametros (3.600 millones sin embeddings), 36 capas, atencion con GQA (32 cabezas de consulta y 8 de clave-valor) y una ventana de contexto de 32.768 tokens. Qwen3-4B-Base fue preentrenado sobre 36 billones de tokens en 119 idiomas, con un pipeline de tres etapas que prioriza conocimiento general, razonamiento STEM y codigo, y finalmente comprension de contexto largo.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de 4B en Macs con 8-16 GB de memoria unificada, a costa de una degradacion medible en calidad: la divergencia KL frente a la referencia BF16 se situa en 0,219 sobre WikiText-2 y la coincidencia top-1 cae al 76,92 %, muy por debajo de las variantes de 4, 6 y 8 bits del mismo autor. Es, por tanto, una opcion de compromiso para escenarios con restricciones severas de memoria, no un sustituto general del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), con qk layernorm y GQA |
| Parametros totales | 4.000 millones (3.600 millones sin embeddings) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 3 bits con mapa de precision mixta (OBS/GPTQ); embeddings en 4 bits, proyecciones en 3 bits, normas en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base declara 119 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Capas | 36 |
| Cabezas de atencion | 32 para Q, 8 para KV (GQA) |
| Tamano del repositorio | 1,7 GB |
| Libreria | mlx |
| Modelo base | Qwen/Qwen3-4B-Base (commit 906bfd4b4dc7) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Base: un transformer causal denso con 36 capas, normalizacion RMSNorm, qk layernorm en todas las capas y atencion con query-key grouping (32 cabezas de consulta frente a 8 de clave-valor). El preentrenamiento se realizo en tres etapas sobre 36 billones de tokens en 119 idiomas: la primera orientada a modelado de lenguaje general y conocimiento, la segunda a razonamiento STEM, codigo y logica, y la tercera a extension de contexto hasta 32k tokens. Los hiperparametros se ajustaron mediante estudios de scaling law especificos para modelos densos y MoE.

Sobre esa base, Xylolabs aplica una cuantizacion post-entrenamiento con OBS/GPTQ en formato MLX. El mapa de precision es mixto: `embed_tokens` (con lm_head atado) se mantiene en 4 bits afines con group_size=128; las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) se cuantizan a 3 bits con group_size=64; las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`) a 3 bits con group_size=128; y todos los pesos de normalizacion (layernorm, q_norm, k_norm, norm) permanecen en BF16. El autor declara que el archivo queda por debajo de 4,5 bits por peso, lo que justifica su uso en entornos con memoria muy limitada. No se especifica si hubo etapas de RLHF o DPO adicionales sobre el modelo base, mas alla del preentrenamiento descrito.

## Capacidades

- Generacion de texto autoregresiva en modo completado, sin ajuste de instrucciones (es un modelo base, no instruct).
- Razonamiento y conocimiento general derivados del preentrenamiento en 36 billones de tokens.
- Capacidad de codigo y matematicas por la segunda etapa de preentrenamiento del modelo Qwen3 original.
- Comprension de contexto largo hasta 32.768 tokens.
- Capacidades multilingues heredadas del modelo base (119 idiomas declarados por Qwen), aunque la cuantizacion puede degradar idiomas de baja representacion.
- No dispone de tool calling ni function calling nativo por ser un modelo base sin post-entrenamiento de instrucciones.
- No dispone de modo thinking explicito, vision ni audio.
- No se han publicado evaluaciones de capacidades especificas para esta cuantizacion mas alla de las metricas de fidelidad frente a BF16.

## Casos de uso

- Prototipado local en Mac: ejecutar generacion de texto en un portatil Apple Silicon con 8-16 GB de memoria unificada usando `mlx_lm.generate`, sin necesidad de GPU dedicada ni servicios en la nube.
- Completado de codigo en editor: al ser un modelo base, encaja en tareas de continuacion de fragmentos (fill-in-the-middle aproximado) mas que en instrucciones conversacionales, con contexto suficiente para incluir varios archivos.
- Generacion de texto de relleno y datos sinteticos: util para producir corpus de prueba o aumentacion de datos en pipelines de desarrollo donde la calidad exacta no es critica y prima el coste cero de inferencia local.
- Experimentacion academica con cuantizacion: sirve como referencia para estudiar la degradacion de un modelo de 4B a 3 bits, comparando sus metricas KL y top-1 con las variantes de 4, 6 y 8 bits del mismo autor.
- Clasificacion y etiquetado por perplejidad: usar el modelo para puntuar la verosimilitud de textos (deteccion de anomalias, filtrado de calidad) en entornos con memoria restringida.
- Base para fine-tuning ligero: al estar en formato MLX y safetensors, puede servir como punto de partida para LoRA o adaptaciones de bajo rango en hardware Apple, aunque la precision de 3 bits limita la estabilidad del ajuste.
- Educacion y demos offline: desplegar un chatbot o generador de texto en entornos sin conectividad, aceptando la perdida de calidad respecto al modelo completo.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son metricas de fidelidad frente a la referencia PyTorch BF16 (8 bits evaluado en fp16), medidas sobre WikiText-2 (80x512) y prosa reservada (40x512), con decodificacion greedy.

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 3-bit | 1,713 | 0,219173 | 76,92 % | 0,173488 | 78,52 % | 7/7 |
| Xylolabs MLX 4-bit | 2,482 | 0,027769 | 91,50 % | 0,020365 | 92,55 % | 7/7 |
| Xylolabs MLX 6-bit | 3,366 | 0,004360 | 96,69 % | 0,003641 | 97,08 % | 7/7 |
| Xylolabs MLX 8-bit | 4,274 | 0,002198 | 97,20 % | 0,002210 | 97,24 % | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta cuantizacion.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 1,7 GB para los pesos en 3 bits, mas overhead de activaciones y cache KV. Con contexto de 32k tokens, la cache KV puede anadir varios cientos de MB, por lo que se recomienda al menos 4-6 GB de memoria unificada libre.
- GPU recomendadas: no aplica en el sentido tradicional; el formato MLX esta disenado para Apple Silicon (series M1, M2, M3, M4 y superiores). No es compatible de forma nativa con CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon y 8 GB o mas de memoria unificada. En GPUs NVIDIA no se puede ejecutar directamente con MLX.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`), y por extension el ecosistema MLX para Apple. No se distribuye en GGUF ni en formatos compatibles con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dependen del chip Apple concreto y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-MLX-3bit | 4,0B | 32.768 | 3 bits (mixta) | Apache 2.0 | safetensors MLX | Hugging Face |
| Xylolabs/Qwen3-4B-Base-MLX-4bit | 4,0B | 32.768 | 4 bits | Apache 2.0 | safetensors MLX | Hugging Face |
| Xylolabs/Qwen3-4B-Base-MLX-8bit | 4,0B | 32.768 | 8 bits | Apache 2.0 | safetensors MLX | Hugging Face |
| Qwen/Qwen3-4B-Base | 4,0B | 32.768 | BF16 | Apache 2.0 | safetensors | Hugging Face |

La comparativa relevante es interna a la familia de cuantizaciones del mismo autor: la variante de 3 bits ocupa un 31 % menos de disco que la de 4 bits, pero su KL se multiplica por casi ocho y su top-1 cae unos 15 puntos porcentuales. Frente al modelo original en BF16, la perdida de fidelidad es sustancial. No se dispone de comparaciones con cuantizaciones GGUF de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de calidad notable: KL de 0,219 y top-1 del 76,92 % frente a BF16, muy lejos de las variantes de 4 bits o superiores. No es recomendable para tareas que exijan alta fidelidad.
- Modelo base sin ajuste de instrucciones: no sigue instrucciones de forma fiable ni mantiene formato conversacional; requiere prompts de completado.
- Sin soporte de tool calling ni function calling nativo.
- Riesgo de alucinacion inherente al modelo base, agravado por la cuantizacion agresiva.
- Idiomas: la model card de la cuantizacion no declara idiomas; la cobertura multilingue del modelo base puede degradarse de forma desigual, especialmente en lenguas de baja representacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-4B-Base, tambien Apache 2.0.
- Compatibilidad limitada: solo MLX y Apple Silicon; no se puede desplegar en CUDA, llama.cpp, Ollama, vLLM ni TGI sin conversion adicional.
- Sin datos de latencia ni throughput publicados; el rendimiento real depende del chip y del contexto.
- El recuento de parametros no esta verificado por la plataforma y no debe usarse para inferir VRAM a partir del tamano de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-3bit/blob/main/BENCHMARKS.md
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
