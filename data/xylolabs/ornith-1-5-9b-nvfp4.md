# Xylolabs/Ornith-1.5-9B-NVFP4

## Resumen

Ornith-1.5-9B-NVFP4 es una cuantizacion de precision reducida (NVFP4, formato FP4 E2M1 de ModelOpt) del modelo multimodal ornith-ai/Ornith-1.5-9B, publicada por Xylolabs. El modelo base es un transformer de tipo qwen3_5 con capacidad image-text-to-text (vision y texto) y 15 cabezas MTP (multi-token prediction), orientado a tareas conversacionales y de razonamiento multimodal. Esta version concreta reduce el peso total a 7,91 GB frente al checkpoint BF16 original, manteniendo en BF16 exacto el codificador visual completo (333 tensores), los embeddings, las proyecciones `linear_attn.in_proj_{a,b}` y los tensores MTP.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de ~9B de parametros en GPUs con soporte de FP4 (arquitecturas Blackwell y posteriores) con una perdida de fidelidad medida y documentada frente al BF16: KL media de 0,0405 en modo W4A16 y 0,1007 en W4A4 sobre WikiText-2, Chat y textos held-out. El autor publica ademas variantes GGUF, MLX en 8, 6, 4 y 3 bits y una build para Tenstorrent Tensix, lo que facilita el despliegue en distintos backends.

La cuantizacion se realizo con OBS/GPTQ sobre un corpus de calibracion bilingue, cuantizando las 200 proyecciones del decodificador de texto y `lm_head` a grupo uniforme de 16 en NVFP4, mientras que el resto de tensores se conserva en BF16. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5) multimodal image-text-to-text, con 15 cabezas MTP |
| Parametros totales | 9B (segun nombre del modelo base; alcance del recuento sin verificar) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupo 16, ModelOpt); variantes GGUF, MLX 8/6/4/3 bits y Tenstorrent Tensix publicadas aparte |
| Idiomas soportados | no disponible (corpus de calibracion bilingue) |
| Licencia | MIT |
| Formato de pesos | safetensors (2 shards, 7.907.964.400 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia qwen3_5 con pipeline image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. Incluye un codificador visual (`model.visual`, 333 tensores), un decodificador de texto con 200 proyecciones lineales y 15 cabezas MTP (multi-token prediction), lo que sugiere decodificacion especulativa o prediccion multi-token como innovacion de inferencia. Tambien contiene proyecciones `linear_attn.in_proj_{a,b}`, lo que apunta a mecanismos de atencion lineal o hibrida en parte del decodificador.

El entrenamiento del modelo base no esta documentado en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO, etc.). Lo que si se documenta es el proceso de cuantizacion: OBS/GPTQ sobre un corpus de calibracion bilingue, con cuantizacion uniforme grupo-16 NVFP4 de las 200 proyecciones del decodificador y de `lm_head` (calibrado sobre la Hessiana del decodificador cuantizado tras la normalizacion final). El codificador visual, `embed_tokens`, `linear_attn.in_proj_{a,b}` y los 15 tensores MTP permanecen en BF16 exacto.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento multimodal image-text-to-text: procesa imagenes junto con texto de entrada.
- Prediccion multi-token (15 cabezas MTP), potencialmente util para decodificacion especulativa.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (corpus de calibracion bilingue, pero sin lista de idiomas).
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente multimodal en produccion sobre GPU Blackwell: el modelo acepta imagenes y texto y puede servir como backend de un asistente que responde preguntas sobre capturas, documentos o fotos. La cuantizacion NVFP4 reduce el peso a 7,91 GB, lo que permite desplegarlo en una sola GPU con soporte FP4.
- Analisis de documentos con imagenes: extraccion de informacion de capturas de pantalla, formularios o graficos combinando el codificador visual en BF16 exacto con el decodificador cuantizado, manteniendo la fidelidad del pipeline de vision.
- Chat conversacional de proposito general: uso como modelo de chat en un endpoint compatible con la API de vLLM (`vllm serve ... --quantization modelopt_fp4`), con la ventaja de un footprint de memoria reducido.
- Prototipado rapido de aplicaciones vision-lenguaje: la disponibilidad de variantes GGUF, MLX (8/6/4/3 bits) y Tenstorrent Tensix permite probar el mismo modelo en portatiles Apple, CPUs y aceleradores Tenstorrent antes de fijar el despliegue en produccion.
- Evaluacion de cuantizacion en pipelines propios: el autor publica metricas KL y top-1 frente al BF16 en tres conjuntos (WikiText-2, Chat, Held-out), lo que permite usar esta build como referencia reproducible al comparar esquemas de cuantizacion alternativos.
- Despliegue en entornos con restricciones de memoria: con 7,91 GB de pesos, el modelo cabe en GPUs de 16 GB o menos si se anade el overhead de KV cache y activaciones, aunque la informacion disponible no detalla el consumo real de VRAM en inferencia.
- Integracion en flujos de decodificacion especulativa: las 15 cabezas MTP conservadas en BF16 exacto permiten explorar tecnicas de prediccion multi-token sin perder precision en esas cabezas.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al checkpoint BF16 (posiciones 256..510) sobre WikiText-2, Chat y textos held-out:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 7,91 GB | 0,054187 | 90,35% | 0,022467 | 94,34% | 0,044970 | 91,27% | 0,040541 | 6/7 |
| Xylolabs NVFP4 (W4A4) | 7,91 GB | 0,124456 | 84,61% | 0,066961 | 90,33% | 0,110759 | 85,79% | 0,100726 | 6/7 |
| RTN NVFP4 mismo tamano (W4A16) | 7,91 GB | 0,114000 | 85,32% | 0,061199 | 90,49% | 0,095199 | 85,85% | 0,090133 | - |
| RTN NVFP4 mismo tamano (W4A4) | 7,91 GB | 0,181258 | 81,39% | 0,102968 | 87,05% | 0,166126 | 81,74% | 0,150117 | - |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Tamano de pesos: 7,91 GB en safetensors NVFP4 (2 shards). El consumo real de VRAM en inferencia no esta disponible, pero debe sumar pesos, KV cache y activaciones.
- GPU recomendadas: GPUs con soporte nativo de FP4 (Blackwell y posteriores) para aprovechar el formato NVFP4; el autor indica ejecucion con `vllm serve --quantization modelopt_fp4`.
- Cabe en consumer GPU: no disponible de forma explicita; con 7,91 GB de pesos es plausible en GPUs consumer con 16 GB o mas si el backend soporta NVFP4, pero la informacion no lo confirma.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4`; variantes alternativas publicadas por el autor en GGUF (llama.cpp/Ollama), MLX (8/6/4/3 bits para Apple Silicon) y Tenstorrent Tensix.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ornith-1.5-9B-NVFP4 | 9B (base) | no disponible | NVFP4 safetensors | MIT | Hugging Face |
| ornith-ai/Ornith-1.5-9B (BF16) | 9B | no disponible | BF16 safetensors | MIT | Hugging Face |
| Xylolabs/Ornith-1.5-9B-GGUF | 9B (base) | no disponible | GGUF | MIT | Hugging Face |
| Xylolabs/Ornith-1.5-9B-MLX-8bit | 9B (base) | no disponible | MLX 8-bit | MIT | Hugging Face |

La comparativa con modelos de otros autores de la misma categoria no esta disponible en la informacion proporcionada. Las alternativas listadas son variantes de cuantizacion del mismo modelo base publicadas por el mismo autor.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de fidelidad frente al BF16: KL media de 0,0405 en W4A16 y 0,1007 en W4A4, con top-1 de 90,35% y 84,61% respectivamente en WikiText-2. En W4A4 la degradacion es notablemente mayor.
- El modelo base es de 9B parametros; el riesgo de alucinacion es el propio de un modelo de ese tamano y no esta cuantificado en la informacion disponible.
- La longitud de contexto no esta documentada, lo que limita la planificacion de cargas con ventanas largas.
- Los idiomas soportados no estan listados; el corpus de calibracion es bilingue, pero no se especifica cuales son esos idiomas.
- El soporte de tool calling, agentes y modo thinking no esta confirmado en la informacion disponible.
- La licencia MIT permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` del repositorio, ya que la build modifica el checkpoint upstream.
- El recuento de parametros de 9B proviene del nombre del modelo base y el autor advierte que el recuento no esta verificado; no debe inferirse VRAM a partir de el.
- El despliegue optimizado con NVFP4 requiere backends y GPUs que soporten `modelopt_fp4`; en hardware sin soporte FP4 habria que recurrir a las variantes GGUF o MLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-NVFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Revision upstream: https://huggingface.co/ornith-ai/Ornith-1.5-9B/tree/489cb97981b8654bcfcf30ce1f94ed1b62e07b53
- Variante GGUF: https://huggingface.co/Xylolabs/Ornith-1.5-9B-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit
- Variante Tenstorrent Tensix: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix
- Repositorio de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks y CSV de precision: archivos `BENCHMARKS.md` y `accuracy-by-size.csv` en el repositorio del modelo.
