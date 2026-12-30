# Xylolabs/gemma-4-E4B-MLX-6bit

## Resumen

Gemma-4-E4B-MLX-6bit es una cuantizacion en 6 bits de los pesos del modelo google/gemma-4-E4B de Google DeepMind, realizada por Xylolabs mediante GPTQ con el formato MLX de Apple. El resultado es un checkpoint de 6,4 GB orientado a la generacion de texto en Apple Silicon, que reduce el espacio de almacenamiento respecto al modelo BF16 de referencia manteniendo una divergencia KL de 0,008834 en WikiText-2 y una coincidencia top-1 del 95,50% frente a la referencia.

El modelo base, Gemma 4 E4B, pertenece a la familia Gemma 4, que combina arquitecturas densas y Mixture-of-Experts, soporta multimodalidad (texto, imagen, video y audio en los modelos E2B, E4B y 12B) y ofrece una ventana de contexto de 128K en los modelos pequenos. La cuantizacion 6 bits de Xylolabs conserva los embeddings y las proyecciones de atencion en 8 bits y comprime las proyecciones MLP a 6 bits, lo que equilibra tamano y fidelidad para despliegue local en portatiles y dispositivos Apple.

Es relevante ahora porque permite ejecutar localmente un modelo multimodal de la familia Gemma 4 con soporte de razonamiento configurable, function calling y agentes, en equipos de consumo con memoria unificada, sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), cuantizacion GPTQ/MLX |
| Parametros totales | no disponible (nombre E4B; el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (segun la documentacion de Gemma 4 para modelos pequenos) |
| Tipos de cuantizacion | 6 bits affine (group_size=64), con capas selectivas en 8 bits y pesos de normalizacion en BF16 |
| Idiomas soportados | mas de 140 (segun la familia Gemma 4); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano de repo 6,4 GB |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E4B es un transformer multimodal disenado para ejecucion en dispositivo. Procesa texto, imagen con soporte de relacion de aspecto y resolucion variable, video y, en los modelos E2B, E4B y 12B, audio de forma nativa. Incluye una ventana de contexto de 128K para los modelos pequenos, soporte nativo del rol `system` en las conversaciones y modos de razonamiento configurables (etiquetas think).

La cuantizacion de Xylolabs aplica GPTQ sobre los pesos de google/gemma-4-E4B con MLX. El mapa de precision mantiene `embed_tokens` y `lm_head` (con pesos compartidos) en 8 bits affine con group_size=64; `embed_tokens_per_layer` en 6 bits con clipping L2-MSE y ALS; las proyecciones `q,j,v,o` de atencion y las proyecciones `per_layer_model_projection`, `per_layer_input_gate` y `per_layer_projection` en 8 bits; las proyecciones MLP (`gate`, `up`, `down`) en 6 bits; y las normalizaciones RMSNorm y `layer_scalar` en BF16. No se detallan en la informacion disponible los datos de entrenamiento del modelo base ni procesos de RLHF o DPO.

## Capacidades

- Generacion de texto con razonamiento configurable mediante modos de pensamiento (etiquetas think).
- Procesamiento multimodal: texto, imagen, video y audio (audio nativo en la variante E4B).
- Soporte de function calling nativo y capacidades agenticas para razonamiento multi-paso.
- Soporte nativo del rol `system` para instrucciones de sistema.
- Multilingue en mas de 140 idiomas segun la documentacion de Gemma 4.
- Ejecucion local en Apple Silicon mediante la libreria mlx-lm.

## Casos de uso

- Asistentes locales en Mac: ejecutar un modelo multimodal de 6 bits en un portatil Apple Silicon para tareas de chat, analisis de imagenes y respuestas multilingues sin conexion a la nube.
- Generacion de codigo asistida en el entorno de desarrollo: usar el soporte de function calling y modo de razonamiento para autocompletado, explicaciones de codigo y refactorizaciones locales.
- Agentes autonomos en dispositivo: construir flujos con llamadas a herramientas y razonamiento multi-paso aprovechando las capacidades agenticas de Gemma 4.
- Analisis de documentos con imagenes: extraer informacion de capturas, graficos o documentos escaneados gracias al soporte multimodal de imagen con resolucion variable.
- Chat multi-turno con contexto largo: mantener conversaciones extensas usando la ventana de 128K tokens del modelo base para resumen de documentos o historiales.
- Transcripcion y comprension de audio en local: procesar audio en la variante E4B para tareas de dictado, analisis de reuniones o descripcion de clips.
- Prototipado de investigacion con presupuesto de memoria reducido: usar los 6,4 GB del checkpoint frente a pesos BF16 para experimentos reproducibles en equipos de consumo.

## Benchmarks y rendimiento

Los datos publicados comparan la cuantizacion de Xylolabs con la referencia BF16 (`bos=2`) en mlx-lm sobre WikiText-2 (80x512) y prosa reservada (40x512). La comprobacion de completado en modo greedy alcanza 7/7 con BF16.

| Cuantizacion | Tamano (GB) | KL WikiText-2 | top-1 | KL held-out | top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,400 | 0,008834 | 95,50% | 0,007882 | 95,87% |
| Xylolabs MLX 8-bit | 7,930 | 0,007998 | 95,64% | 0,007503 | 95,92% |
| Xylolabs MLX 4-bit | 5,282 | 0,029642 | 92,34% | 0,023972 | 93,23% |
| Xylolabs MLX 3-bit | 3,715 | 0,126246 | 84,71% | 0,106294 | 85,57% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 6,4 GB; se recomienda al menos 8 GB de memoria unificada libre en Apple Silicon para cargar los pesos y el overhead de inferencia.
- GPU recomendadas: Apple Silicon (series M), ya que el formato MLX solo es compatible con Mac; no es compatible con CUDA.
- Cabe en GPU de consumo Apple: cualquier Mac con 8 GB o mas de memoria unificada; 16 GB o mas recomendable para contexto largo.
- Opciones de despliegue: mlx-lm 0.32.2 como libreria principal; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.
- Tamano relativo: la variante 6-bit reduce el repo a 6,4 GB frente a 7,93 GB (8-bit) y 5,28 GB (4-bit), con una perdida de fidelidad muy inferior a la de 4 bits.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Perdida KL WikiText-2 | top-1 | Licencia |
|---|---|---:|---:|---:|---|
| Xylolabs gemma-4-E4B MLX 6-bit | MLX safetensors | 6,400 GB | 0,008834 | 95,50% | Apache 2.0 |
| Xylolabs gemma-4-E4B MLX 8-bit | MLX safetensors | 7,930 GB | 0,007998 | 95,64% | Apache 2.0 |
| Xylolabs gemma-4-E4B MLX 4-bit | MLX safetensors | 5,282 GB | 0,029642 | 92,34% | Apache 2.0 |
| Xylolabs gemma-4-E4B MLX 3-bit | MLX safetensors | 3,715 GB | 0,126246 | 84,71% | Apache 2.0 |

No hay datos publicados de comparativa con cuantizaciones de otros autores ni con modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Compatibilidad restringida: el formato MLX solidamente solo se ejecuta en Apple Silicon; no sirve para GPUs NVIDIA ni para despliegues en servidores Linux con CUDA.
- Fidelidad reducida respecto a BF16: la cuantizacion 6 bits introduce una divergencia KL de 0,008834 y una coincidencia top-1 del 95,50%, aceptable pero no identica a la referencia.
- Carece de resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo que dificulta comparar capacidades mas alla de la perplejidad.
- No se detallan sesgos ni limitaciones idiomaticas concretas de la variante cuantizada; aplican las del modelo base Gemma 4 E4B.
- Riesgo de alucinacion y de degradacion en contexto muy largo no documentado para esta cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero los avisos y terminos del modelo base deben conservarse.
- El recuento de parametros no esta verificado; no debe inferirse el tamano del modelo a partir del nombre E4B.
- El modelo base incluye audio y vision, pero la model card de la cuantizacion no detalla si todos los modulos multimodales estan cuantizados o si se conservan integros; verificar antes de usarlo en produccion multimodal.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/gemma-4-e4b-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-3bit
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub Google Gemma: https://github.com/google-gemma
- Launch Blog: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Technical Report: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
