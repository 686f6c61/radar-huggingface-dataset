# praex/Velox-IV-GGUF

## Resumen

Velox-IV-GGUF es la distribucion cuantizada en formato GGUF del modelo Velox-IV, un modelo de lenguaje multimodal (texto e imagen) orientado a agentes de programacion, desarrollado por Praex. Se construye sobre el modelo base Qwen/Qwen4-35B-A3B mediante SFT y GRPO, y se publica bajo licencia Apache-2.0. El modelo esta pensado para ejecucion local en Ollama, llama.cpp y LM Studio, e incluye un proyector de vision (`mmproj-F16.gguf`) para entrada de imagenes.

La arquitectura es un MoE (mixture of experts) de 35B parametros totales con 3B activos por token, atencion hibrida (lineal + dispersa), embeddings PLE de n-gramas y decodificacion especulativa MTP. El contexto nativo alcanza hasta 1M tokens (131k en el servicio alojado de Praex). El repositorio proporciona tres cuantizaciones verificadas (Q4_K_M, Q6_K y Q8_0) con evaluacion ejecutada de codigo sobre HumanEval-164.

Su relevancia actual radica en que ofrece un modelo de codigo y agentes de 35B MoE con licencia permisiva, verificado cuantizacion a cuantizacion, y desplegable en hardware local sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4-35B-A3B: MoE con atencion hibrida (lineal + dispersa), embeddings PLE de n-gramas y decodificacion especulativa MTP |
| Parametros totales | 35B (56.376.690.560 parametros en los pesos completos segun metadatos del Hub) |
| Parametros activos | 3B por token |
| Longitud de contexto | Hasta 1M nativo; 131k en el servicio alojado de Praex |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF); proyector de vision mmproj-F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con shards para Q6_K y Q8_0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE de 35B parametros totales y 3B activos por token. Incorpora atencion hibrida que combina mecanismos lineales y dispersos, embeddings PLE de n-gramas y decodificacion especulativa basada en MTP (multi-token prediction). El ajuste se realizo mediante SFT y GRPO sobre el modelo base.

La version GGUF se obtiene de un merge BF16 con acumulacion exacta en FP32 de 40 capas LoRA de atencion (`r=64`, `lora_alpha=128`, proyecciones `q/k/v/o_proj`) procedentes de praex/Velox-IV, seguido de cuantizacion. Cada cuantizacion publicada paso una verificacion con ejecucion real de codigo sobre los 164 problemas Python de openai/openai_humaneval en `llama-server` (temperatura 0, modo sin razonamiento), con el objetivo de detectar regresiones de cuantizacion antes de la publicacion.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento activable (etiquetas think) y modo sin razonamiento.
- Generacion y edicion de codigo, con verificacion ejecutada sobre HumanEval-164.
- Entrada multimodal de imagen y texto mediante el proyector `mmproj-F16.gguf` en `llama-server` y LM Studio.
- Soporte de agentes de programacion y razonamiento multi-paso (etiquetas `coding` y `agent`).
- Integracion con tool calling a traves de la API compatible con OpenAI expuesta por `llama-server` y Ollama.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Compatibilidad con la CLI de Praex y con configuraciones de proveedor local via `baseURL`.

## Casos de uso

- Asistente de programacion local: el modelo puede generar y corregir codigo en un entorno de desarrollo sin conexion, usando `llama-server` o Ollama como backend y la CLI de Praex como interfaz. Adecuado por su verificacion sobre HumanEval-164 y su licencia Apache-2.0.
- Agente de codigo multi-paso: con soporte de tool calling y razonamiento multi-paso, puede encadenar lecturas de ficheros, ediciones y ejecucion de tests dentro de pipelines de desarrollo.
- Revision de codigo asistida por imagen: gracias al proyector de vision, puede analizar capturas de pantalla de errores, diagramas o interfaces junto con texto para diagnosticar problemas.
- Atencion al cliente tecnica: el contexto de hasta 1M tokens permite gestionar conversaciones largas y documentos extensos de referencia en un mismo prompt.
- Generacion de codigo en produccion: puede integrarse en pipelines de CI/CD como servicio local compatible con la API de OpenAI, reduciendo coste y dependencia de terceros.
- Despliegue en VPC europea: Praex documenta guias de autoalojamiento y despliegue en VPC europea, lo que permite ejecutar el modelo dentro de infraestructura controlada.
- Prototipado de agentes con la CLI de Praex: configurando un proveedor local en `praex.json` se puede usar el modelo como backend de un flujo de agente de programacion.

## Benchmarks y rendimiento

Resultados de HumanEval-164 con ejecucion real de codigo (temperatura 0, modo sin razonamiento):

| Modelo / cuantizacion | HumanEval-164 (ejecutado, sin razonamiento) | Errores de sintaxis |
|---|---|---|
| Velox-IV Q4_K_M (36,08 GB) | 148/164 (90,24%) | 0 |
| Velox-IV Q6_K (51,31 GB, 2 shards) | 151/164 (92,07%) | 0 |
| Velox-IV Q8_0 (59,99 GB, 2 shards) | 149/164 (90,85%) | 0 |
| Referencia FP8 + LoRA sin fusionar (praex/Velox-IV) | 152/164 (92,68%) sin razonamiento / 154/164 (93,90%) con razonamiento | 0 |

No se han publicado resultados de otros benchmarks (MMLU, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 36 GB para Q4_K_M, 51 GB para Q6_K y 60 GB para Q8_0, mas el proyector de vision (0,90 GB) si se usa entrada de imagen.
- GPU recomendadas: A100 80 GB o H100 para Q6_K y Q8_0; Q4_K_M puede ejecutarse en GPUs de 40-48 GB.
- GPU de consumo: Q4_K_M no cabe en una RTX 4090 de 24 GB en su totalidad; requeriria descarga parcial a CPU o cuantizaciones menores no publicadas en este repositorio.
- Opciones de despliegue: Ollama (`ollama run hf.co/praex/Velox-IV-GGUF:Q4_K_M`), llama.cpp (`llama-server -hf praex/Velox-IV-GGUF:Q4_K_M --jinja -c 32768 --flash-attn on`), LM Studio y la CLI de Praex.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base Qwen/Qwen4-35B-A3B comparte arquitectura MoE de 35B/3B activos, pero no se han facilitado cifras comparativas de rendimiento ni de licencia para otros modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; como modelo de codigo, conviene validar las salidas con ejecucion de tests.
- Limitaciones de contexto o idioma: el contexto nativo es de 1M tokens, pero el servicio alojado de Praex limita a 131k; no se especifican idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen4-35B-A3B, cuyas condiciones deben verificarse por separado.
- Caveats para produccion: las cuantizaciones Q6_K y Q8_0 se distribuyen en dos shards; el soporte de imagen requiere pasar `-mmproj mmproj-F16.gguf` en `llama-server`. El repositorio ocupa 148,3 GB, por lo que conviene descargar solo la cuantizacion necesaria.
- El modelo se publica como adaptacion de terceros (praex) sobre un modelo base ajeno; la calidad final depende tanto del base como del ajuste.

## Enlaces

- Repositorio GGUF: https://huggingface.co/praex/Velox-IV-GGUF
- Modelo base y adaptador LoRA: https://huggingface.co/praex/Velox-IV
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Articulo tecnico Gen 3: https://praex.ai/blog/gen-3-faber-iii-velox-iv
- Coleccion de modelos abiertos de codigo de Praex: https://huggingface.co/collections/praex/praex-open-coding-models
- CLI de Praex (MIT): https://github.com/ailucius/praex-cli
- Guia de autoalojamiento y despliegue en VPC europea: https://praex.ai/self-hosted
- Descarga de Praex CLI y Desktop: https://praex.ai/download
- Comparativa de Praex CLI con otras herramientas: https://praex.ai/compare
- Post-entrenamiento de agentes de pesos abiertos para VPC: https://praex.ai/tune
- Servicio alojado: https://praex.ai
