# prithivMLmods/IteraCoder-2B-Adaptive-GGUF

## Resumen

IteraCoder-2B-Adaptive-GGUF es la distribucion en formato GGUF del modelo IteraCoder-2B-Adaptive, un modelo multimodal de 2.000 millones de parametros orientado a generacion de codigo y uso de herramientas (tool calling), desarrollado por IteraCompute y cuantizado por el usuario prithivMLmods. Parte de Qwen/Qwen3.5-2B como modelo base y se afina mediante un pipeline de dos etapas: ajuste supervisado con LoRA y posteriormente ORPO (Odds Ratio Preference Optimization) sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO.

La relevancia de esta publicacion radica en que incluye variantes GGUF con soporte de Multi-Token Prediction (MTP), una extension del formato que integra decodificacion especulativa directamente en los pesos del modelo, acelerando la inferencia local sin necesidad de un modelo borrador separado. Ademas, el autor ha publicado variantes de 4 bits NVFP4 (Blackwell) y MXFP4 (OCP), y la cuantizacion GGUF cubre desde BF16 completo (3,9 GB) hasta IQ3_XXS (1,01 GB), lo que permite desplegar el modelo en hardware muy modesto.

El modelo esta liberado bajo licencia Apache 2.0 y soporta los idiomas ingles y chino. Su pipeline declarado es image-text-to-text, por lo que conserva capacidad multimodal (vision) heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3.5-2B, con cabezas MTP de decodificacion especulativa |
| Parametros totales | 2B (segun nombre del modelo; no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q4_0, Q4_1, Q4_K_M, Q4_K_S, Q4_K_XL (y variantes NVFP4 y MXFP4 en el modelo base) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-2B, un transformer multimodal con 297 tensores de vision (`model.visual.*`) y 15 tensores de Multi-Token Prediction (`mtp.*`), que suman 632 tensores y 4,24 GiB en total. El ajuste se realizo en dos etapas: primero un LoRA con rango 16 y alpha 32 sobre las 150 proyecciones del backbone de lenguaje, y despues un ORPO monolitico sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, compuesto por 1.199 ventanas de SFT y 505 pares contrastivos de eficiencia de longitud.

La innovacion principal del ajuste consiste en fusionar los deltas LoRA directamente sobre los shards de safetensors, preservando bit a bit tanto los tensores de vision como los de MTP. El objetivo del entrenamiento es que el modelo cierre rapidamente la etiqueta think en invocaciones de herramientas de un solo paso: segun la model card, se reduce un 1,1% el numero de tokens think en tareas de nivel fast, manteniendo un 91,7% de precision en uso estructurado de herramientas y un 38,9% de Pass@1 global en un benchmark determinista de 36 tareas.

## Capacidades

- Generacion de texto y codigo en ingles y chino.
- Razonamiento adaptativo con etiquetas think, con cierre rapido en tareas de un solo paso.
- Tool calling y function calling estructurado (precision reportada del 91,7%).
- Soporte de agentes SWE (swe-agent) y razonamiento multi-paso.
- Capacidad multimodal de entrada image-text-to-text (vision) heredada del modelo base.
- Decodificacion especulativa integrada mediante cabezas MTP.
- Compatible con llama.cpp, llama-cli y servidores compatibles con GGUF.
- En el modelo base (safetensors) se indica compatibilidad con Transformers y vLLM usando `--tool-call-parser qwen3_xml --reasoning-parser qwen3`.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, tickets) gracias a su soporte de function calling estructurado.
- Generacion de codigo asistida en local: al caber en GPUs de consumo en cuantizacion Q4_K_M (1,32 GB), permite autocompletado y generacion de codigo en estaciones de trabajo sin conexion.
- Agentes de resolucion de incidencias (SWE-agent): el ajuste especifico en tareas de agente y su Pass@1 del 38,9% en el benchmark de 36 tareas lo hacen adecuado para pipelines de reparacion automatica de issues.
- Clasificacion y extraccion multimodal: su pipeline image-text-to-text permite procesar capturas, diagramas o imagenes junto con texto para extraer informacion estructurada.
- Asistente de documentacion tecnica bilingue: con soporte de ingles y chino, puede traducir y resumir documentacion tecnica en ambos idiomas.
- Prototipado rapido en entornos con poca VRAM: las variantes IQ3 (1,01-1,13 GB) permiten ejecutar el modelo en portatiles o CPUs con RAM limitada.
- Evaluacion de inferencia especulativa: las cabezas MTP integradas permiten medir y comparar aceleraciones de decodificacion especulativa sin modelo borrador externo.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del benchmark determinista de 36 tareas del modelo base:

| Metrica | Valor |
|---|---|
| Pass@1 global (36 tareas) | 38,9% |
| Precision en uso estructurado de herramientas | 91,7% |
| Reduccion de tokens think en tareas fast | -1,1% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB en cuantizaciones de 3-4 bits (IQ3_XXS a Q4_K_XL), y unos 4 GB en BF16.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; las variantes NVFP4 requieren NVIDIA Blackwell y las MXFP4 son compatibles con hardware OCP.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores en cuantizacion Q4; en GPUs integradas o portatiles con 1-2 GB dedicados solo en cuantizaciones IQ3.
- Opciones de despliegue: llama.cpp, llama-cli, Ollama (formato GGUF), y en el modelo base Transformers y vLLM.
- Latencia y throughput estimados: no disponibles; el autor indica que los XL GGUFs estan calibrados para rendir mejor con longitudes de contexto minimas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| IteraCoder-2B-Adaptive-GGUF | 2B | No disponible | Apache 2.0 | Multimodal, MTP, tool calling, en/zh |
| Qwen3.5-2B (base) | 2B | No disponible | Apache 2.0 | Modelo base sin ajuste de agente |
| Alternativas de 2B para codigo | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo solo soporta ingles y chino; no hay soporte declarado de castellano.
- Riesgo de alucinacion inherente a modelos de 2B parametros, especialmente en tareas de razonamiento complejo.
- El Pass@1 global del 38,9% en el benchmark de 36 tareas indica un rendimiento moderado en tareas de agente.
- Los XL GGUFs estan calibrados para contexto minimo; usar contextos largos puede degradar la calidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- El tamano del repositorio (37,5 GB) incluye todas las variantes de cuantizacion; descargar solo el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/IteraCoder-2B-Adaptive-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-2B-Adaptive
- Dataset: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Modelo origen (Qwen3.5-2B): https://huggingface.co/Qwen/Qwen3.5-2B
