# Xylolabs/Llama-3.1-8B-MLX-6bit

## Resumen
Llama-3.1-8B-MLX-6bit es una version cuantizada a 6 bits en formato MLX del modelo meta-llama/Llama-3.1-8B, publicada por Xylolabs. Esta pensada para ejecutar el modelo base de 8 000 millones de parametros en hardware de Apple Silicon usando mlx-lm como libreria de inferencia. El repositorio ocupa 6,9 GB en safetensors.

El modelo base, desarrollado por Meta, es un transformer auto-regresivo con Grouped-Query Attention, ventana de contexto de 128 000 tokens y entrenamiento sobre mas de 15 billones de tokens en ocho idiomas. La variante cuantizada reduce el footprint de memoria sin salir del ecosistema MLX, lo que permite despliegue local en Mac.

Es relevante para desarrolladores que necesitan un modelo de 8B ejecutable en portatiles Apple con calidad cercana a BF16: la tabla de fidelidad del autor indica un 97,12 % de acuerdo top-1 en WikiText-2 y una KL de 0,002927 frente a la referencia BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer auto-regresivo con Grouped-Query Attention (GQA), cuantizado a 6 bits en formato MLX |
| Parametros totales | 8 000 millones (modelo base Llama 3.1 8B; el recuento del repo esta marcado como no verificado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 128 000 tokens |
| Tipos de cuantizacion | 6-bit MLX (variantes hermanas 3-bit, 4-bit y 8-bit publicadas por el mismo autor) |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes (segun model card del modelo base) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Llama 3.1: transformer auto-regresivo con GQA para mejorar la escalabilidad de la inferencia y contexto de 128 000 tokens. La cuantizacion a 6 bits afecta unicamente a los pesos lineales; la estructura de capas y la atencion no se modifican.

Segun la model card del modelo base, el entrenamiento emplea una mezcla renovada de datos publicos en linea, con mas de 15 billones de tokens y corte de conocimiento en diciembre de 2023. Las versiones instruidas usan SFT y RLHF. La conversion y cuantizacion MLX la realiza Xylolabs, que publica mediciones de fidelidad frente a BF16 (KL y acuerdo top-1) para varias precisiones. No se han publicado detalles adicionales de la receta de cuantizacion (grupos, calibracion) en la informacion disponible.

## Capacidades
- Generacion de texto multilingue en los ocho idiomas listados en la model card.
- Razonamiento, matematicas y generacion de codigo (capacidades heredadas del modelo base).
- Conversacion de tipo asistente en versiones instruidas; el checkpoint base es apto para ajuste fino.
- Soporte de tool calling y function calling heredado de Llama 3.1 instruido (no verificado en esta cuantizacion concreta).
- Integracion directa con mlx-lm mediante `mlx_lm.generate` y `mlx_lm.server`.
- Ejecucion local en Apple Silicon sin GPU dedicada.

## Casos de uso
- Asistente local en Mac: ejecutar `mlx_lm.generate` o levantar un servidor compatible con OpenAI con `mlx_lm.server` para prototipar aplicaciones de chat en un portatil Apple sin nube.
- Generacion de codigo en herramientas de desarrollo: el modelo puede integrarse en asistentes IDE locales en Apple Silicon, manteniendo el codigo fuera de servidores externos.
- Analisis de documentos largos: los 128 000 tokens de contexto permiten resumir o consultar repositorios y contratos extensos en sesiones locales.
- Prototipado de agentes con tool calling: el formato Llama 3.1 permite construir agentes de varios pasos en entornos de desarrollo limitados a Mac.
- Aplicaciones multilingues para mercados hispanohablantes: el espanol esta entre los idiomas oficialmente soportados, util para atencion al cliente o generacion de contenido local.
- Evaluacion de drift de cuantizacion: la tabla KL/top-1 publicada por el autor facilita comparar el impacto de 6-bit frente a BF16 en pipelines internos de validacion.
- Formacion e investigacion academica: un checkpoint 8B de 6,9 GB ejecutable en portatiles permite experimentos de fine-tuning con LoRA y evaluacion reproducibles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publican metricas de fidelidad de cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---|---|---|---|---|---|---|
| MLX 6-bit (este modelo) | 6,90 GB | 0,002927 | 97,12 % | 0,001657 | 97,94 % | 0,002140 | 97,20 % |
| MLX 8-bit | 8,54 GB | 0,000621 | 98,10 % | 0,000415 | 98,69 % | 0,000571 | 98,10 % |
| MLX 4-bit | 4,64 GB | 0,038611 | 90,68 % | 0,024559 | 92,86 % | 0,027745 | 90,04 % |
| MLX 3-bit | 4,164 GB | 0,129544 | 85,14 % | 0,075244 | 88,33 % | 0,102968 | 83,92 % |

## Requisitos de hardware
- Repositorio de 6,9 GB en disco; la memoria unificada necesaria depende del contexto cargado y del overhead de MLX.
- Orientado a Apple Silicon (M1, M2, M3, M4 en sus variantes Pro, Max y Ultra).
- No esta disenado para GPU NVIDIA: la libreria MLX solo opera en la arquitectura de Apple.
- Despliegue con `pip install -U mlx-lm`, usando `mlx_lm.generate` o `mlx_lm.server`.
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Tamano pesos |
|---|---|---|---|---|---|
| Llama-3.1-8B-MLX-6bit | 8B | 128k | MLX 6-bit / mlx-lm | Llama 3.1 | 6,90 GB |
| Llama-3.1-8B-MLX-8bit (Xylolabs) | 8B | 128k | MLX 8-bit / mlx-lm | Llama 3.1 | 8,54 GB |
| Llama-3.1-8B-MLX-4bit (Xylolabs) | 8B | 128k | MLX 4-bit / mlx-lm | Llama 3.1 | 4,64 GB |
| meta-llama/Llama-3.1-8B (BF16) | 8B | 128k | safetensors / PyTorch | Llama 3.1 | no disponible en la informacion |

No se dispone de comparativas con modelos GGUF equivalentes (por ejemplo, variantes de llama.cpp) en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion a 6 bits introduce perdida de fidelidad medida (KL 0,002927 en WikiText-2) frente a BF16; no es identica al modelo original.
- Riesgo de alucinacion y sesgos heredados de Llama 3.1: la model card indica que es un modelo estatico entrenado con corte de conocimiento en diciembre de 2023.
- El checkpoint es el modelo base no instruido: no incluye el ajuste SFT/RLHF del checkpoint instruct, por lo que su comportamiento conversacional sera limitado salvo fine-tuning.
- Licencia Llama 3.1 Community con politica de uso aceptable (USE_POLICY.md); restricciones para uso comercial en el sector de >700 millones de usuarios activos mensuales y obligaciones de atribucion ("Built with Llama").
- Solo funciona en Apple Silicon: no es portable a CUDA ni a entornos x86 sin reconversion.
- La longitud de contexto real puede variar segun la memoria disponible del dispositivo.
- El propietario del repo marca el recuento de parametros como no verificado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-6bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Variante 8-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-3bit
- Guia de uso (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.1-8b-mlx-6bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Repositorio Meta Llama: https://github.com/meta-llama/llama3
- Llama recipes: https://github.com/meta-llama/llama-recipes
