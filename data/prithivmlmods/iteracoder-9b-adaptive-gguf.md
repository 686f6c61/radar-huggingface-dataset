# prithivMLmods/IteraCoder-9B-Adaptive-GGUF

## Resumen

IteraCoder-9B-Adaptive-GGUF es la distribucion en formato GGUF del modelo IteraCoder-9B-Adaptive, publicado por IteraCompute el 11 de diciembre de 2026 y empaquetado por el usuario prithivMLmods. Se trata de un modelo multimodal de 9B parametros derivado de Qwen/Qwen3.5-9B (`Qwen3_5ForConditionalGeneration`), afinado mediante un pipeline de dos etapas con LoRA (`r=32, alpha=64`) y ORPO sobre el dataset `IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO`. El objetivo declarado es el de un modelo especializado en generacion de codigo, uso de herramientas (tool calling) y agentes SWE con razonamiento adaptativo.

La relevancia de esta variante GGUF radica en que ofrece cuantizaciones de 3 y 4 bits (IQ3, IQ4, Q3_K, Q4_K, Q5_K) junto con el peso completo en BF16, ademas de cabezales de Multi-Token Prediction (MTP) integrados para decodificacion especulativa sin necesidad de un modelo borrador independiente. El modelo conserva los tensores de vision (bloque ViT de 27 capas) y los 15 tensores MTP del modelo base, y se distribuye bajo licencia Apache 2.0 para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con bloque visual ViT de 27 capas y cabezales MTP |
| Parametros totales | 9B (segun denominacion del modelo; recuento no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q4_K_XL, Q5_K_M |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien BF16 safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B y se afina en dos fases: primero una SFT supervisada con LoRA (`r=32, alpha=64`) y despues una optimizacion ORPO (Odds Ratio Preference Optimization) monolitica. El dataset de entrenamiento, `IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO`, contiene 1.199 ventanas SFT y 505 pares contrastivos de eficiencia de longitud, alcanzando un 98.8% de precision de preferencia ORPO. Los deltas LoRA se fusionan directamente sobre los shards de safetensors en las 200 proyecciones lineales del backbone de lenguaje, preservando intactos los 333 tensores `model.visual.*` (vision) y los 15 tensores `mtp.*` (Multi-Token Prediction), para un total de 775 tensores y 17.98 GiB en BF16.

La innovacion tecnica principal es la integracion de cabezales MTP en el propio archivo GGUF, lo que permite decodificacion especulativa acelerada sin modelo borrador externo. Segun la model card, los GGUF de tipo XL estan calibrados para funcionar mejor con longitudes de contexto minimas.

## Capacidades

- Generacion de texto y codigo, con especializacion declarada en tareas de programacion y agentes SWE.
- Soporte de tool calling y function calling (parser `qwen3_xml` en vLLM).
- Razonamiento adaptativo (adaptive reasoning) y modo de razonamiento (parser `qwen3` en vLLM).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`, ViT de 27 bloques).
- Decodificacion especulativa mediante MTP integrado.
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con Transformers, vLLM, SGLang y Docker Model Runner.

## Casos de uso

- Generacion de codigo asistida en IDE: el modelo puede completar y revisar codigo en ingles o chino con soporte de tool calling, integrándose en extensiones de editor que invocan herramientas externas.
- Agentes SWE automatizados: gracias a sus capacidades de razonamiento adaptativo y uso de herramientas, es adecuado para resolver issues de repositorios mediante pasos multiples.
- Pipelines de CI/CD con function calling: puede invocar funciones estructuradas (parseo `qwen3_xml`) para automatizar tareas de revision o despliegue.
- Asistente multimodal de documentacion tecnica: al conservar el bloque ViT, puede procesar capturas de pantalla o diagramas junto con texto para explicar codigo o errores.
- Despliegue local en estaciones de trabajo: las cuantizaciones IQ4_XS (5.52 GB) o Q4_K_M (5.83 GB) permiten ejecucion en GPU de consumo con llama.cpp u Ollama.
- Servicio de inferencia acelerada: los cabezales MTP permiten reducir latencia en entornos vLLM/SGLang sin desplegar un modelo borrador adicional.
- Traduccion tecnica ingles-chino de documentacion de codigo, aprovechando el soporte bilingue declarado.

## Benchmarks y rendimiento

La model card reporta dos metricas agregadas del modelo base afinado:

| Metrica | Valor |
|---|---|
| Precision de preferencia ORPO | 98.8% |
| Precision de tool-use estructurado | 100.0% |
| Pass@1 global (benchmark determinista de 36 tareas) | 47.2% |

No se han publicado resultados detallados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: BF16 ~18.4 GB; Q5_K_M ~6.67 GB; Q4_K_M ~5.83 GB; IQ4_XS ~5.52 GB; IQ3_M ~4.73 GB; IQ3_XXS ~4.27 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: A100/H100 para BF16 y contextos largos; RTX 4090 (24 GB) para BF16 con contexto moderado o cuantizaciones de 4-5 bits con contexto amplio.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con cuantizaciones IQ3/IQ4; en 6 GB con IQ3_XXS o Q3_K_S en contextos cortos.
- Opciones de despliegue: llama.cpp, llama-cli, Ollama, vLLM (`--tool-call-parser qwen3_xml --reasoning-parser qwen3`), SGLang, Docker Model Runner, Transformers.
- Latencia y throughput: no disponibles; la model card indica que los GGUF XL estan calibrados para contexto minimo, lo que sugiere mejor rendimiento en ventanas cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| IteraCoder-9B-Adaptive-GGUF | 9B | No disponible | Apache 2.0 | GGUF | Multimodal, MTP, tool-use 100% |
| Qwen3.5-9B (base) | 9B | No disponible | No disponible | Safetensors | Modelo base del que deriva |
| IteraCoder-9B-Adaptive (base) | 9B | No disponible | Apache 2.0 | Safetensors BF16 | Version sin cuantizar |

No se dispone de datos comparativos de rendimiento frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado principalmente en ingles y chino, el rendimiento en castellano puede ser inferior.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; el Pass@1 global de 47.2% en el benchmark de 36 tareas indica margen de mejora en tareas complejas.
- Limitaciones de contexto: los GGUF XL estan calibrados para longitudes de contexto minimas, por lo que el rendimiento puede degradarse con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B.
- Caveat de produccion: el recuento de parametros no esta verificado; el tamano del repo (141 GB) incluye todas las cuantizaciones, no un unico archivo.
- El modelo solo declara soporte para ingles y chino; no se garantiza calidad en otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/IteraCoder-9B-Adaptive-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive
- Dataset: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
