# prithivMLmods/IteraCoder-4B-Adaptive-GGUF

## Resumen

IteraCoder-4B-Adaptive-GGUF es la distribucion en formato GGUF del modelo IteraCoder-4B-Adaptive, desarrollado por IteraCompute y cuantizado por prithivMLmods. Se trata de un modelo multimodal de 4.000 millones de parametros orientado a generacion de codigo, ingenieria de software (agentes SWE) y uso estructurado de herramientas, afinado a partir de Qwen/Qwen3.5-4B (`Qwen3_5ForConditionalGeneration`). La relevancia de esta version GGUF radica en que habilita la ejecucion local del modelo en llama.cpp, llama-cli y Ollama con un abanico amplio de cuantizaciones (desde IQ3_XXS de 2,08 GB hasta BF16 de 8,67 GB), ademas de integrar decodificacion especulativa mediante Multi-Token Prediction (MTP) en los propios pesos.

El modelo conserva la arquitectura multimodal del base: 200 proyecciones lineales del backbone de lenguaje, 297 tensores de vision (`model.visual.*`, ViT de 24 bloques) y 15 tensores `mtp.*` de decodificacion especulativa, para un total de 738 tensores y 8,68 GiB en BF16. El entrenamiento se realizo en dos fases sobre el dataset `IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO` (1.199 ventanas SFT y 505 pares contrastivos de eficiencia de longitud), combinando LoRA supervisado (`r=32, alpha=64`) con ORPO monolitico. La licencia Apache 2.0 y el soporte de tool calling y razonamiento adaptativo lo posicionan como una opcion practica para pipelines de agentes de codigo en produccion y entornos de desarrollo local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration) con backbone de lenguaje, ViT de 24 bloques y cabezas Multi-Token Prediction (MTP) |
| Parametros totales | 4B (segun nombre del modelo; recuento de parametros sin verificar en la informacion proporcionada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (nota del autor: los XL GGUF rinden mejor con contextos minimos) |
| Tipos de cuantizacion | BF16, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q4_0, Q4_1, Q4_K_M, Q4_K_S, entre otras del catalogo GGUF |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria transformers; tambien BF16, NVFP4 y OCP MXFP4 en el modelo base) |

## Arquitectura y entrenamiento

IteraCoder-4B-Adaptive parte de Qwen/Qwen3.5-4B y mantiene su estructura multimodal: un backbone de lenguaje con 200 proyecciones lineales, un codificador visual ViT de 24 bloques (297 tensores `model.visual.*`) y 15 tensores `mtp.*` para decodificacion especulativa. El afinado se realizo con LoRA (`r=32, alpha=64`) en dos fases: primero SFT supervisado y despues ORPO monolitico (Odds Ratio Preference Optimization) sobre `IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO`, que contiene 1.199 ventanas SFT y 505 pares contrastivos de eficiencia de longitud. Los deltas LoRA se fusionaron directamente sobre los shards Safetensors originales, preservando intactos los tensores de vision y de MTP (738 tensores, 8,68 GiB).

La innovacion principal es el razonamiento adaptativo: el modelo aprende a cerrar la etiqueta think de forma temprana en invocaciones de herramientas de un solo paso no ambiguas. Segun el autor, esto reduce un 32,6% los tokens de razonamiento en tareas de nivel `fast`, eleva la precision de ese nivel del 57,1% al 85,7% y mejora el Pass@1 global en un benchmark determinista de 36 tareas del 41,7% al 52,8% (+11,1 puntos porcentuales), manteniendo un 100% de precision en uso estructurado de herramientas. La version GGUF anade MTP integrado en los pesos para acelerar la inferencia local sin necesidad de un modelo borrador separado.

## Capacidades

- Generacion de texto y codigo en ingles y chino.
- Razonamiento adaptativo con etiquetas think: el modelo decide cuando razonar en profundidad y cuando responder directamente.
- Uso estructurado de herramientas (tool calling / function calling) con precision reportada del 100% en el benchmark del autor.
- Comportamiento de agente SWE (software engineering agent) y razonamiento multi-paso.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`, ViT de 24 bloques).
- Decodificacion especulativa mediante Multi-Token Prediction (MTP) integrada en los pesos GGUF.
- Compatibilidad con text-generation-inference, vLLM (`--tool-call-parser qwen3_xml --reasoning-parser qwen3`), llama.cpp y llama-cli.
- Cuantizacion calibrada con imatrix para preservar calidad en tamanos reducidos.

## Casos de uso

- Agentes de codigo en local: el modelo puede ejecutar tareas SWE multi-paso con tool calling estructurado en entornos sin GPU de datacenter, usando cuantizaciones Q4_K_M o IQ4_XS de unos 2,7-2,8 GB.
- Asistentes de programacion integrados en IDE: con 4B de parametros y razonamiento adaptativo, responde rapido en consultas de un solo paso (nivel `fast`, 85,7% de precision) sin gastar tokens innecesarios en razonamiento.
- Pipelines de CI/CD con function calling: la precision del 100% en uso estructurado de herramientas permite invocar acciones de build, test o despliegue de forma fiable desde el modelo.
- Analisis de capturas y diagramas de arquitectura: las capacidades imagen-texto permiten describir diagramas, revisar interfaces o extraer informacion de imagenes tecnicas.
- Despliegue en servidores con vLLM: los parsers `qwen3_xml` y `qwen3` habilitan tool calling y razonamiento en produccion con throughput alto.
- Prototipado en portatiles y equipos de gama media: las variantes IQ3 (2,08-2,32 GB) permiten ejecutar el modelo en maquinas con poca RAM.
- Evaluacion de tecnicas de decodificacion especulativa: los tensores MTP integrados sirven para medir aceleracion de inferencia local frente a decodificacion estandar.

## Benchmarks y rendimiento

Datos reportados por el autor en un benchmark determinista de 36 tareas (no se detallan los benchmarks estandar como MMLU o HumanEval):

| Metrica | Antes del afinado | Despues del afinado |
|---|---|---|
| Pass@1 global (36 tareas) | 41,7% | 52,8% (+11,1 pp) |
| Precision nivel `fast` | 57,1% | 85,7% |
| Tokens de razonamiento en nivel `fast` | referencia | -32,6% |
| Precision en uso estructurado de herramientas | no disponible | 100% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 2,1-2,3 GB en IQ3_XXS/IQ3_S, 2,6-2,8 GB en Q4_K_M/IQ4_XS/IQ4_NL, y 8,67 GB en BF16 (mas overhead de contexto y KV cache).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cualquier GPU consumer con 4-8 GB de VRAM es suficiente en cuantizaciones 4-bit.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas en cuantizaciones Q4/IQ4; en 8 GB o mas incluso en BF16.
- Opciones de despliegue: llama.cpp, llama-cli, Ollama (formato GGUF), vLLM con `--tool-call-parser qwen3_xml --reasoning-parser qwen3`, y text-generation-inference.
- Latencia y throughput estimados: no disponibles; el autor indica que los XL GGUF estan calibrados para rendir mejor con contextos minimos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-4B-Adaptive-GGUF | 4B | no disponible | Codigo, agentes SWE, tool use, multimodal | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-4B (modelo base) | 4B | no disponible | Multimodal generalista | no disponible | Hugging Face |
| IteraCoder-4B-Adaptive (BF16/NVFP4/MXFP4) | 4B | no disponible | Igual que la version GGUF | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay soporte declarado de castellano.
- Los XL GGUF estan calibrados para rendir mejor con contextos minimos; el rendimiento puede degradarse con ventanas largas.
- El recuento de parametros de 4B proviene del nombre del modelo y no esta verificado.
- Los benchmarks reportados son un benchmark determinista propio de 36 tareas, no estandares publicos; la comparabilidad con otros modelos es limitada.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de codigo complejas fuera del dominio de entrenamiento.
- Las cuantizaciones de 3 bits (IQ3_XXS, Q3_K_S) reducen la calidad; el autor recomienda IQ4_NL, IQ4_XS o Q4_K_M.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B.
- El modelo esta especializado en codigo y agentes; su rendimiento en conversacion general puede ser inferior al de modelos generalistas del mismo tamano.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/IteraCoder-4B-Adaptive-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-4B-Adaptive
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.5-4B
