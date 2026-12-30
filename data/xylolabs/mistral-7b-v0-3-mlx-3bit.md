# Xylolabs/Mistral-7B-v0.3-MLX-3bit

## Resumen

Mistral-7B-v0.3-MLX-3bit es una versión cuantizada a 3 bits en formato MLX del modelo base mistralai/Mistral-7B-v0.3, publicada por Xylolabs. Se distribuye empaquetada para ejecutarse con mlx-lm, la librería de inferencia de Apple Silicon (MLX), y ocupa 3,53 GB en disco, lo que permite levantar un modelo de 7B parámetros en equipos con memoria unificada limitada.

El modelo resuelve el problema de memoria en inferencia local: al reducir el peso medio por parámetro por debajo de 4,5 bits, la huella se recorta respecto a las variantes 4-bit (4,20 GB), 6-bit (6,07 GB) y 8-bit (7,70 GB) del mismo autor. La contrapartida es una pérdida medible de fidelidad frente a la referencia BF16, documentada por el autor con divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out.

Es relevante ahora porque el ecosistema MLX está creciendo como alternativa de inferencia en Mac, y este release ofrece una variante de bajo consumo con métricas de degradación publicadas y comparables entre cuantizaciones, algo poco habitual en repos cuantizados de terceros. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral-7B-v0.3); no se detalla en la ficha del cuantizado |
| Parametros totales | No disponible en la informacion proporcionada (el recuento del hub no esta verificado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 3-bit MLX (peso medio por debajo de 4,5 bits); el autor publica tambien variantes 4-bit, 6-bit y 8-bit |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

La ficha no describe la arquitectura interna del cuantizado: es una conversión del checkpoint mistralai/Mistral-7B-v0.3 (revision caa1feb0e54d) mediante cuantización a 3 bits para MLX. Del modelo base, la model card original indica que Mistral-7B-v0.3 amplía el vocabulario a 32768 tokens respecto a Mistral-7B-v0.2; no se aportan en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO.

La innovación destacable de este release es la metodología de evaluación de la cuantización: el autor mide divergencia KL y acuerdo top-1 frente a la referencia BF16 en tres conjuntos (WikiText-2, chat y held-out), lo que permite cuantificar el coste de bajar a 3 bits. No se mencionan técnicas de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto autoregresiva (pipeline text-generation).
- Modelo base, no ajustado a instrucciones: no incluye plantilla de chat ni modo de razonamiento.
- Ejecución local en Apple Silicon mediante mlx-lm.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling y uso como agente: no disponibles en la información proporcionada.
- Visión y audio: no disponibles (modelo solo de texto).
- Thinking mode: no disponible.

## Casos de uso

- Prototipado en Mac con memoria unificada de 8-16 GB: el modelo ocupa 3,53 GB, por lo que deja margen para el contexto y el sistema en equipos donde una variante 8-bit (7,70 GB) no cabría con holgura.
- Generación de texto offline en portátiles: inferencia local sin conexión con mlx-lm, útil para entornos sin acceso a API ni GPU dedicada.
- Experimentación académica con cuantización: las métricas KL y top-1 publicadas permiten estudiar el impacto de 3 bits frente a 4, 6 y 8 bits usando el mismo modelo base y los mismos conjuntos de evaluación.
- Completado de texto en pipelines de datos: al ser un modelo base, encaja en tareas de continuación y generación masiva de borradores donde no se requiere ajuste a instrucciones.
- Base para fine-tuning ligero en local: punto de partida de bajo peso para adaptaciones con LoRA en Apple Silicon, aunque la cuantización a 3 bits limita la fidelidad respecto al original.
- Evaluación comparativa de runtimes: referencia para medir latencia y consumo de memoria de mlx-lm en distintas configuraciones de hardware Apple.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval, que no están disponibles en la información proporcionada):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 3,53 GB | 0,057627 | 89,64% | 0,044853 | 90,94% | 0,040110 | 90,55% |
| Xylolabs MLX 4-bit | 4,20 GB | 0,017594 | 93,20% | 0,012895 | 94,82% | 0,016213 | 93,12% |
| Xylolabs MLX 6-bit | 6,07 GB | 0,001082 | 98,26% | 0,000843 | 98,76% | 0,000899 | 98,35% |
| Xylolabs MLX 8-bit | 7,70 GB | 0,000534 | 98,74% | 0,000475 | 99,06% | 0,000659 | 98,86% |

Lectura de los datos: la variante 3-bit pierde unos 3,5-4 puntos de acuerdo top-1 frente a 4-bit y unos 8-9 puntos frente a 8-bit, con una KL entre 30 y 100 veces mayor que 4-bit. El autor la recomienda expresamente para uso con memoria limitada.

## Requisitos de hardware

- Huella en disco: 3,53 GB en formato MLX safetensors; la memoria en inferencia será superior al añadir el contexto y los buffers de ejecución.
- Hardware objetivo: Apple Silicon (MLX); no hay soporte documentado para CUDA en esta ficha.
- GPU recomendadas: no disponible en la información proporcionada; por diseño, ejecución en chips Apple M-series con memoria unificada.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para 3,53 GB de pesos más contexto; no hay datos para GPUs NVIDIA consumer.
- Opciones de despliegue: mlx-lm (único runtime documentado: `mlx_lm.generate --model Xylolabs/Mistral-7B-v0.3-MLX-3bit`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Formato | Metricas publicadas | Licencia |
|---|---:|---|---|---|
| Xylolabs MLX 3-bit (este) | 3,53 GB | MLX safetensors | WikiText-2 KL 0,0576 / top-1 89,64% | apache-2.0 |
| Xylolabs MLX 4-bit | 4,20 GB | MLX safetensors | WikiText-2 KL 0,0176 / top-1 93,20% | apache-2.0 |
| Xylolabs MLX 6-bit | 6,07 GB | MLX safetensors | WikiText-2 KL 0,0011 / top-1 98,26% | apache-2.0 |
| mistralai/Mistral-7B-v0.3 | No disponible | safetensors BF16 | referencia BF16 | apache-2.0 |

Otras alternativas de cuantización para 7B fuera de MLX (GGUF, AWQ) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Degradación de calidad: frente a BF16, el acuerdo top-1 cae a 89,64% en WikiText-2 y 90,94% en el conjunto de chat; no es equivalente al modelo original.
- Modelo base: no está ajustado a instrucciones; las respuestas a promesas conversacionales serán completados, no diálogo.
- Sin mecanismos de moderación ni guardrails (advertencia heredada de la model card de Mistral).
- Riesgo de alucinación: propio de un LM base de 7B y agravado por la cuantización a 3 bits.
- Idiomas y contexto: no disponibles; no se puede garantizar comportamiento multilingüe ni ventana contexto de forma documentada en esta ficha.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de la licencia (incluir aviso de copyright y licencia).
- Sesgos: no documentados en la información disponible.
- Compatibilidad: solo MLX/mlx-lm; no sirve para runtimes CUDA sin conversión adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Variante 8-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-6bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
