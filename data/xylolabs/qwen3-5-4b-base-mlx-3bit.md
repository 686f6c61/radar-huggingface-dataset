# Xylolabs/Qwen3.5-4B-Base-MLX-3bit

## Resumen

Qwen3.5-4B-Base-MLX-3bit es una cuantizacion en formato MLX de 3 bits del modelo preentrenado Qwen/Qwen3.5-4B-Base, publicada por Xylolabs. El modelo se distribuye como pesos safetensors cuantizados en MLX (biblioteca orientada a Apple Silicon) y ocupa aproximadamente 2,0 GB en el repositorio, lo que lo hace viable en equipos de memoria unificada modesta.

Se trata de una variante cuantizada con GPTQ/OBS y un mapa de precision mixto: capas de atencion y MLP en 3 bits, proyecciones concretas de GatedDeltaNet en 8 bits y pesos de embeddings en 4 bits. El modelo base Qwen3.5-4B-Base es un modelo multimodal (image-text-to-text) con arquitectura hibrida Gated Delta Net + Mixture-of-Experts, entrenado por Qwen (Alibaba).

Su relevancia actual radica en que permite ejecutar un modelo base multimodal de Qwen3.5 en Macs con Apple Silicon usando mlx-lm y oMLX, con decodificacion especulativa MTP opcional, manteniendo una fidelidad frente a la referencia BF16 de alrededor del 82-83% de top-1 en WikiText-2, segun las metricas publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated Delta Network + Mixture-of-Experts (modelo base Qwen3.5) |
| Parametros totales | No disponible con verificacion (la model card no confirma el recuento; el nombre indica 4B pero el conteo de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 3-bit (mapa de precision mixto: 3-bit group_size=64 y 128, 8-bit group_size=64, 4-bit group_size=128; normas en BF16/FP32) |
| Idiomas soportados | No disponible en esta ficha; el modelo base Qwen3.5 declara cobertura de 201 idiomas y dialectos |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); archivo MTP adicional `model-mtp.safetensors` de 140 MB |
| Tamano del repositorio | 2.0 GB |
| Libreria | mlx |
| Modelo base | Qwen/Qwen3.5-4B-Base (revision `1001bb4d826a`) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base emplea una arquitectura hibrida que combina Gated Delta Networks (una forma de atencion lineal con estado recurrente) con capas de Mixture-of-Experts disperso. Segun la model card del base, esta combinacion busca alto throughput con baja latencia y coste. Qwen3.5 introduce fusion temprana multimodal (early fusion) durante el preentrenamiento, de modo que el modelo base puede procesar texto e imagen de forma conjunta.

El entrenamiento del base incluye escalado de RL sobre entornos con hasta un millon de agentes y distribuciones de tarea progresivamente complejas, ademas de una infraestructura de entrenamiento multimodal con eficiencia cercana al 100% respecto al entrenamiento solo de texto. La model card del base menciona que los tokens de control (`<|im_start|>`, `<|im_end|>`) se entrenaron para permitir LoRA/PEFT eficiente con la plantilla de chat oficial, mitigando la necesidad de reentrenar embeddings dado el mayor vocabulario de Qwen3.5.

La variante MLX-3bit de Xylolabs aplica cuantizacion OBS/GPTQ por capas: `embed_tokens` (con lm_head atado) en 4 bits con group_size=128; `in_proj_a` e `in_proj_b` de `linear_attn` en 8 bits con group_size=64; el resto de `self_attn` y `linear_attn` (`in_proj_qkv`, `in_proj_z`, `out_proj`) en 3 bits con group_size=64; y las proyecciones `gate/up/down` del MLP en 3 bits con group_size=128. Las normas y los parametros `A_log`, `dt_bias` y `conv1d` de GatedDeltaNet permanecen en BF16/FP32. La publicacion incluye un drafter MTP de 8 bits (140 MB, 29 tensores `language_model.mtp.*`) para decodificacion especulativa en oMLX.

## Capacidades

- Generacion de texto y modelo base preentrenado (no ajustado por instrucciones: la model card del base indica que su uso previsto es fine-tuning, in-context learning e investigacion, no interaccion directa).
- Procesamiento multimodal image-text-to-text segun el pipeline declarado y el entrenamiento early fusion del base.
- Capacidad de razonamiento, codigo y comprension visual heredada del base Qwen3.5 (paridad con Qwen3 y superioridad declarada frente a Qwen3-VL en reasoning, coding, agents y visual understanding, segun la model card del base).
- Soporte de agentes y RL escalado a entornos multi-agente en el entrenamiento del base.
- Capacidad multilingue: el base declara 201 idiomas y dialectos.
- Compatibilidad con LoRA/PEFT mediante tokens de control entrenados (`<|im_start|>`, `<|im_end|>`).
- Decodificacion especulativa MTP opcional (`mtp_enabled = true` en oMLX >= 0.8.6rc1).
- No se documentan tool calling, function calling ni modo de razonamiento explicito en la informacion disponible para esta cuantizacion.

## Casos de uso

- Fine-tuning ligero en Apple Silicon: el modelo base entrenado con tokens de control permite LoRA/PEFT eficiente con la plantilla de chat oficial, util para experimentos de adaptacion en Macs con memoria unificada de 8-16 GB gracias a los ~2 GB de pesos en 3 bits.
- Investigacion de mecanismos de cuantizacion: la publicacion compara 3, 4, 6 y 8 bits frente a la referencia BF16 en WikiText-2 y prosa retenida, sirviendo como caso de estudio reproducible de cuantizacion de precision mixta en modelos hibridos.
- Despliegue local de un modelo multimodal de Qwen3.5 en Mac: con mlx-lm u oMLX, el modelo puede ejecutarse en equipos Apple Silicon con memoria unificada limitada para tareas de generacion y comprension de imagen-texto.
- Prototipado de agentes en local: la combinacion de modelo base con RL de agentes y la decodificacion especulativa MTP permite experimentos de agentes multi-paso en hardware de sobremesa Apple sin GPU dedicada.
- Experimentos de in-context learning: el comportamiento fiel a la referencia BF16 en top-1 (82,93% en WikiText-2) permite evaluar tecnicas de prompting y few-shot con un coste de memoria reducido.
- Evaluacion comparativa de fidelidad: el par MTP de 8 bits y las metricas KL publicadas permiten medir el efecto de la cuantizacion sobre decodificacion especulativa y generacion greedy en pipelines de investigacion.
- Laboratorio de cuantizacion con tabla de precision por capas: la tabla de mapa de precision permite reproducir y analizar el impacto de asignar 8 bits a proyecciones sensibles de GatedDeltaNet frente a 3 bits en el resto.

## Benchmarks y rendimiento

Metricas de fidelidad de cuantizacion publicadas por el autor frente a la referencia PyTorch BF16 (evaluada en fp16) en WikiText-2 (80x512) y prosa retenida (40x512), decodificacion greedy en mlx-lm:

| Variante | Tamano (GB) | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 3-bit (esta ficha) | 1,973 | 0,110838 | 82,93% | 0,118319 | 82,63% |
| MLX 8-bit | 4,610 | 0,000744 | 97,96% | 0,000733 | 98,17% |
| MLX 6-bit | 3,559 | 0,002718 | 96,88% | 0,002808 | 96,92% |
| MLX 4-bit | 2,508 | 0,033138 | 89,56% | 0,035189 | 89,90% |

Comprobaciones de completado greedy: BF16 = 7/7. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; los datos anteriores son de fidelidad de cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 2,0 GB de pesos en 3 bits; con el MTP de 8 bits (140 MB) y overhead de contexto, se puede estimar una necesidad practica de 3-4 GB de memoria total en Apple Silicon, aunque no hay una estimacion oficial publicada.
- GPU recomendadas: Apple Silicon (M-series) es el objetivo de MLX; no se documenta soporte para A100, H100 ni RTX 4090 en esta cuantizacion.
- Cabe en consumer GPU?: no en GPU NVIDIA por el formato MLX; en Mac con Apple Silicon de 8 GB o mas en memoria unificada, segun la estimacion practica.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Qwen3.5-4B-Base-MLX-3bit --prompt "Hello"`), oMLX (>= 0.8.6rc1) con `omlx serve --model-dir ./models` y MTP opcional, descarga con `hf download`. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI para esta cuantizacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano (GB) | Tipos de cuantizacion | Top-1 WikiText-2 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Xylolabs MLX 3-bit | 1,973 | 3-bit mixto | 82,93% | apache-2.0 | Hugging Face (436 descargas, 0 likes) |
| Xylolabs MLX 4-bit | 2,508 | 4-bit mixto | 89,56% | apache-2.0 | Hugging Face |
| Xylolabs MLX 6-bit | 3,559 | 6-bit mixto | 96,88% | apache-2.0 | Hugging Face |
| Xylolabs MLX 8-bit | 4,610 | 8-bit mixto | 97,96% | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base (BF16) | No disponible | No cuantizado | Referencia (7/7 greedy) | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un modelo base preentrenado, no un chat model: la model card del base indica que su uso previsto es fine-tuning e investigacion, no interaccion directa; el rendimiento en conversacion sin ajuste puede ser limitado.
- La cuantizacion a 3 bits degrada notablemente la fidelidad: top-1 de 82,93% en WikiText-2 frente al 97,96% de 8 bits; el autor la describe como "for memory-limited use" (uso limitado por memoria). Riesgo elevado de alucinacion y errores en tareas que exigen precision.
- El formato es MLX, dependiente de Apple Silicon; no es directamente desplegable en CUDA vLLM, SGLang, llama.cpp u Ollama sin reconversion.
- El recuento de parametros no esta verificado y no debe inferirse del nombre; el tamano de pesos y el VRAM no deben deducirse del conteo de parametros.
- El conjunto de datos de entrenamiento del base y la composicion del dataset no estan detallados en la informacion disponible.
- La longitud de contexto no esta documentada en la informacion proporcionada.
- Los sesgos del modelo base (entrenado con datos web) no se describen en la model card; deben considerarse al usar en produccion.
- La licencia apache-2.0 permite uso comercial, pero al tratarse de un modelo base preentrenado conviene revisar los terminos del modelo base Qwen3.5.
- 436 descargas y 0 likes indican adopcion muy baja; el soporte de la comunidad es minimo.
- Los datos de fidelidad son autoinformados por el autor y no validados por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-4bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Benchmark completo: ./BENCHMARKS.md (en el repositorio de Hugging Face)
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Grafico KL: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-3bit/resolve/main/accuracy-mean-kl-dark.png
- Grafico top-1: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-3bit/resolve/main/accuracy-top1-dark.png
