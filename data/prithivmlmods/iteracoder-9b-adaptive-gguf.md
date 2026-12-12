# prithivMLmods/IteraCoder-9B-Adaptive-GGUF

## Resumen

IteraCoder-9B-Adaptive-GGUF es la distribucion en formato GGUF del modelo IteraCoder-9B-Adaptive, desarrollado por IteraCompute y publicado el 11 de diciembre de 2026. Se trata de un modelo de 9.197.093.888 parametros (aproximadamente 9B) afinado a partir de Qwen/Qwen3.5-9B mediante un pipeline en dos etapas: un ajuste supervisado con LoRA (r=32, alpha=64) y una optimizacion de preferencias ORPO sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO. Esta orientado a generacion de codigo, uso de herramientas, function calling y razonamiento adaptativo, con soporte multimodal de imagen-texto.

El modelo conserva la arquitectura multimodal del Qwen3.5 base, incluyendo un ViT de 27 bloques para vision y cabezas de prediccion multi-token (MTP) que permiten decodificacion especulativa integrada en los propios pesos. La ficha que nos ocupa es la cuantizacion GGUF realizada por prithivMLmods, que ofrece un abanico amplio de niveles de cuantizacion (desde IQ3_XXS de 4,27 GB hasta BF16 de 18,4 GB), pensados para despliegue local con llama.cpp y llama-cli.

Su relevancia actual radica en que combina capacidades de agente de codigo (tool-use estructurado, SWE-agent) con decodificacion especulativa integrada y licencia Apache 2.0, lo que facilita su uso comercial y su ejecucion en hardware de consumo. El modelo base se publica tambien en BF16, NVFP4 y OCP MXFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5 (Qwen3_5ForConditionalGeneration) con ViT de 27 bloques y cabezas MTP |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q4_K_XL, Q5_K_S, Q5_K_M (y superiores en el repo) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo principal); safetensors en el modelo base BF16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal que combina un backbone de lenguaje con un codificador visual ViT de 27 bloques. El afinado se realizo en dos etapas: primero un ajuste supervisado con LoRA (r=32, alpha=64) sobre 1.199 ventanas SFT, y despues una optimizacion de preferencias ORPO monolitica con 505 pares contrastivos de eficiencia en longitud, alcanzando un 98,8% de precision en preferencias ORPO. Los deltas LoRA se fusionaron directamente sobre los shards de safetensors en las 200 proyecciones lineales del backbone de lenguaje, preservando intactos los 333 tensores de vision (`model.visual.*`) y los 15 tensores de prediccion multi-token (`mtp.*`), para un total de 775 tensores y 17,98 GiB.

La innovacion tecnica mas destacable es la integracion de MTP (Multi-Token Prediction) en formato GGUF: en lugar de requerir un modelo borrador separado para decodificacion especulativa, el propio archivo GGUF incluye cabezas adicionales que predicen varios tokens futuros en una sola pasada, acelerando la inferencia local. Ademas, el modelo base se distribuye tambien en variantes de 4 bits NVFP4 (8,73 GiB, 20,470 dB SQNR) y OCP MXFP4 (8,53 GiB, 18,935 dB SQNR), orientadas a hardware NVIDIA Blackwell y a despliegues multiplataforma.

## Capacidades

- Generacion de texto y razonamiento adaptativo (adaptive-reasoning), con modo de razonamiento configurable.
- Generacion y comprension de codigo orientada a tareas de ingenieria de software (SWE-agent).
- Uso estructurado de herramientas y function calling, con un 100,0% de precision en tool-use estructurado segun la model card.
- Razonamiento multi-paso y comportamiento de agente.
- Capacidades multimodales de imagen-texto (pipeline image-text-to-text) gracias al ViT de 27 bloques.
- Decodificacion especulativa integrada mediante cabezas MTP.
- Soporte de etiquetas think para modos de razonamiento explicito.
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Agentes de codigo autonomos: el modelo puede resolver tareas de modificacion de repositorios (estilo SWE-agent) combinando tool calling estructurado con razonamiento multi-paso, adecuado para pipelines de integracion continua que requieran parchear codigo automaticamente.
- Asistentes de programacion en IDE local: con cuantizaciones IQ4_XS o Q4_K_M (5,5-5,8 GB) cabe en GPUs de consumo y ofrece baja latencia gracias a la decodificacion especulativa MTP integrada.
- Automatizacion de function calling en produccion: su 100% de precision en tool-use estructurado lo hace apto para orquestar APIs externas, consultas a bases de datos o flujos de negocio con llamadas a herramientas.
- Analisis de capturas y diagramas tecnicos: al conservar el ViT completo, puede procesar imagenes junto con texto, por ejemplo para interpretar diagramas de arquitectura o errores en pantalla y proponer correcciones de codigo.
- Razonamiento adaptativo en tareas de matematicas y logica: el modo adaptive-reasoning permite ajustar el esfuerzo de razonamiento segun la dificultad de la consulta, util en entornos con presupuesto de computo limitado.
- Despliegue en entornos con hardware restringido: las variantes IQ3 (4,27-4,73 GB) permiten ejecutar el modelo en equipos con 8 GB de RAM o VRAM, habilitando asistentes de codigo en portatiles.
- Procesamiento de documentacion tecnica bilingue (ingles-chino): util para equipos que trabajen con documentacion en ambos idiomas.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Pass@1 global (36 tareas deterministicas) | 47,2% |
| Precision en tool-use estructurado | 100,0% |
| Precision de preferencias ORPO | 98,8% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con cuantizaciones Q4_K_M o IQ4_XS; 4,3-4,7 GB con IQ3; 18,4 GB con BF16.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones 4-bit; A100 o H100 para BF16 y despliegues de alta concurrencia.
- Cabe en GPU de consumo: si, desde GPUs de 8 GB con cuantizaciones IQ3, y de forma holgada en GPUs de 12-16 GB con Q4/IQ4.
- Opciones de despliegue: llama.cpp y llama-cli (formato nativo GGUF), vLLM (con `--tool-call-parser qwen3_xml --reasoning-parser qwen3`), SGLang, Docker Model Runner y Transformers.
- Latencia y throughput estimados: no disponible; la decodificacion especulativa MTP deberia reducir la latencia frente a un GGUF equivalente sin MTP, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (36 tareas) | Licencia | Formato |
|---|---|---|---|---|---|
| IteraCoder-9B-Adaptive-GGUF | 9,2B | no disponible | 47,2% | Apache 2.0 | GGUF, safetensors |
| Qwen3.5-9B (base) | ~9B | no disponible | no disponible | no disponible | safetensors |
| Alternativas de codigo de ~7-9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa queda limitada al modelo base.

## Limitaciones y advertencias

- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en generacion de codigo y llamadas a herramientas con APIs poco comunes.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide garantizar ventanas largas en produccion.
- El Pass@1 global del 47,2% en el benchmark de 36 tareas indica que algo menos de la mitad de las tareas se resuelven correctamente; no es adecuado para sustitucion total de revision humana en codigo critico.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.5 y de los datasets de entrenamiento antes de uso comercial.
- El pipeline multimodal image-text-to-text requiere gestionar los tensores de vision; algunas herramientas de cuantizacion o despliegue podrian no soportar completamente la parte visual en GGUF.
- El rendimiento de la decodificacion especulativa MTP depende del soporte del runtime (llama.cpp actualizado); runtimes antiguos pueden ignorar las cabezas MTP.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prithivMLmods/IteraCoder-9B-Adaptive-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Modelo Qwen3.5-9B de referencia: https://huggingface.co/Qwen/Qwen3.5-9B
