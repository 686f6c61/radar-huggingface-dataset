# Xylolabs/Llama-3.1-8B-NVFP4

## Resumen

Llama-3.1-8B-NVFP4 es una version cuantizada en NVFP4 (formato de punto flotante de 4 bits de NVIDIA) del checkpoint meta-llama/Llama-3.1-8B, publicada por Xylolabs. El modelo conserva la arquitectura y los pesos del Llama 3.1 8B original (transformer autorregresivo con Grouped-Query Attention), pero comprime los pesos a 4 bits para reducir el espacio ocupado a 6,03 GB, lo que facilita su despliegue en GPUs con memoria limitada y en hardware Blackwell de NVIDIA.

La cuantizacion es de tipo W4A16 (pesos en 4 bits, activaciones en 16 bits): segun la model card, el archivo solo redondea los pesos, sin escalas de activacion. La precision se evalua mediante divergencia KL y acuerdo top-1 frente al modelo BF16 original, con una media de KL de 0,03447 y un 91,25 % de acuerdo top-1 sobre ventanas de 512 tokens. El modelo se sirve en vLLM con el backend `modelopt_fp4` y esta pensado para text-generation en entornos de produccion o investigacion.

Es relevante porque demuestra una via practica de cuantizacion NVFP4 compatible con vLLM 0.35.0rc1.dev1031, con actualizaciones recientes (diciembre de 2026) que corrigen la gestion de escalas compartidas entre capas fusionadas, y porque mantiene la licencia Llama 3.1 Community License del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con Grouped-Query Attention (GQA), heredada de Llama 3.1 8B |
| Parametros totales | 8B (modelo base); tamano de repo 6,0 GB en NVFP4 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128k en el modelo base; la model card usa `--max-model-len 32768` en el ejemplo de vLLM |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos 4 bits, activaciones 16 bits); etiqueta adicional "8-bit" en los tags de Hugging Face |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai (segun el modelo base Llama 3.1) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (libreria transformers; compatible con text-generation-inference y endpoints) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama 3.1 8B: transformer autorregresivo con Grouped-Query Attention, entrenado sobre una mezcla nueva de datos publicos en linea con mas de 15 billones de tokens y corte de conocimiento en diciembre de 2023. Las versiones instruction-tuned del modelo base usan SFT y RLHF para alinear el comportamiento con preferencias humanas de utilidad y seguridad.

Sobre esa base, Xylolabs aplica cuantizacion NVFP4 con el flujo de ModelOpt (tag `modelopt`). Segun la model card, el archivo resultante redondea unicamente los pesos y no incluye escalas de activacion; las capas que vLLM fusiona comparten una unica escala. La actualizacion del 23 de diciembre de 2026 sustituyo los pesos para aplicar esta correccion, por lo que versiones anteriores deben descargarse de nuevo. El modelo se sirve en vLLM con `--quantization modelopt_fp4`.

## Capacidades

- Generacion de texto y conversacion multi-turno en ocho idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y thai).
- Generacion de codigo y texto tecnico, heredada del modelo base Llama 3.1.
- Razonamiento y matematicas basicas, con el nivel esperable de un modelo de 8B.
- Soporte de tool calling y function calling segun las capacidades del modelo base Llama 3.1 instruction-tuned.
- Capacidades de agente y razonamiento multi-paso, con contexto de hasta 128k tokens en el modelo base.
- Modo de cuantizacion W4A16 optimizado para inferencia en vLLM con backend `modelopt_fp4`.
- No dispone de vision ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 128k tokens en el base) y en varios idiomas, con un coste de memoria reducido gracias a los pesos en 4 bits.
- Generacion de codigo en produccion: hereda la capacidad de codigo de Llama 3.1 8B y puede integrarse en pipelines de CI/CD o asistentes de desarrollo mediante tool calling.
- Despliegue en hardware Blackwell o DGX Spark: la cuantizacion NVFP4 esta pensada para GPUs NVIDIA con soporte de punto flotante de 4 bits, permitiendo servir el modelo en un unico dispositivo con memoria compartida entre CPU y GPU.
- Prototipado y evaluacion de cuantizacion: util para investigadores que comparan precision de NVFP4 frente a BF16 usando las metricas de KL y top-1 publicadas.
- Asistentes de documentacion y resumen: con ventanas de contexto amplias y bajo consumo de VRAM, es adecuado para resumir documentos largos en entornos con recursos limitados.
- Chat multilingue en produccion: soporta ocho idiomas del modelo base, lo que permite atender usuarios en espanol, frances, aleman, italiano, portugues, hindi, thai e ingles con un solo checkpoint.
- Razonamiento multi-paso con agentes: el modelo puede encadenar llamadas a herramientas y mantener estado en conversaciones largas, aunque con las limitaciones propias de un modelo de 8B.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente al modelo BF16 sobre 80 ventanas de WikiText-2, 38 de chat y 40 ventanas held-out de 512 tokens, usando las escalas de peso que aplica vLLM.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 6,03 GB | 0,04148 | 0,02723 | 0,03472 | 0,03447 | 91,25 % |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 10,1 | 11,5 |
| BF16, NVIDIA DGX Spark | - | 9,7 | 11,2 |

La model card indica que, si se usan tambien activaciones de 4 bits, la perplejidad en DGX Spark pasa a 10,7 y 12,2 en lugar de 10,1 y 11,5. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 6,0 GB en NVFP4; con overhead de KV cache y activaciones, se recomienda al menos 8-10 GB de VRAM para contextos moderados.
- GPU recomendadas: NVIDIA DGX Spark (probado en la model card); GPUs NVIDIA con soporte NVFP4 (familia Blackwell) para el backend `modelopt_fp4` de vLLM.
- Cabe en GPU consumer: si, en GPUs con 8-12 GB o mas, siempre que el runtime soporte el formato NVFP4; no se especifican modelos consumer concretos en la informacion disponible.
- Opciones de despliegue: vLLM 0.35.0rc1.dev1031 con `--quantization modelopt_fp4`; compatible con text-generation-inference y endpoints segun los tags.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Ejemplo de arranque: `vllm serve Xylolabs/Llama-3.1-8B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8` (la ultima opcion deja memoria para la CPU en DGX Spark).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento / notas |
|---|---|---:|---|---|---|
| Xylolabs/Llama-3.1-8B-NVFP4 | 8B | 128k (base); 32k en ejemplo vLLM | NVFP4 (6,03 GB) | Llama 3.1 Community License | Mean KL 0,03447; top-1 91,25 % frente a BF16 |
| meta-llama/Llama-3.1-8B | 8B | 128k | BF16 | Llama 3.1 Community License | Referencia de precision; mayor huella de memoria |
| Otras cuantizaciones de Llama 3.1 8B (p. ej. GGUF, AWQ, GPTQ) | 8B | 128k | GGUF / AWQ / GPTQ | Llama 3.1 Community License | No disponibles datos comparativos en la informacion proporcionada |

No se dispone de datos de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de precision frente a BF16: perplejidad 10,1 frente a 9,7 en WikiText-2 y 11,5 frente a 11,2 en held-out, con un 91,25 % de acuerdo top-1.
- El archivo solo redondea pesos; si se anaden activaciones de 4 bits, la perplejidad empeora (10,7 y 12,2).
- La version anterior a la actualizacion del 23 de diciembre de 2026 puede tener escalas incorrectas en capas fusionadas por vLLM; es necesario descargar los pesos actualizados.
- El backend `modelopt_fp4` requiere versiones concretas de vLLM (probado en 0.35.0rc1.dev1031) y GPUs con soporte NVFP4; en otras GPUs puede no ser compatible.
- Riesgo de alucinacion y sesgos inherentes al modelo base Llama 3.1 8B, entrenado sobre datos publicos en linea con corte en diciembre de 2023.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta.
- El contexto maximo practico depende de la configuracion de vLLM; el ejemplo de la model card limita a 32.768 tokens aunque el base soporte 128k.
- El recuento de parametros de Hugging Face no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-NVFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- README de Llama 3: https://github.com/meta-llama/llama3
- Recetas de Llama: https://github.com/meta-llama/llama-recipes
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Llama-3.1-8B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Llama-3.1-8B-NVFP4/blob/main/accuracy-by-size.csv
- Paper referenciado en tags (arXiv:2204.05149): https://arxiv.org/abs/2204.05149
