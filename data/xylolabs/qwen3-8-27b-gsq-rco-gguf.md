# Xylolabs/Qwen3.8-27B-GSQ-RCO-GGUF

## Resumen
Xylolabs/Qwen3.8-27B-GSQ-RCO-GGUF es una cuantizacion mixta de precision no uniforme, en formato GGUF, del modelo Qwen/Qwen3.8-27B. La publica Xylolabs y combina su metodo propietario GSQ-RCO (asignacion por tensor de precision mixta) con un proyector de vision en Q8_0. El modelo resultante conserva la naturaleza multimodal nativa del original, orientada a comprender imagenes y videos, y esta pensado para ejecutarse en llama.cpp.

Su relevancia ahora es practica: Qwen3.8-27B es un modelo denso de 27 mil millones de parametros que, gracias a cuantizaciones como IQ3_S (11,771 GB), cabe en una GPU de 16 GB con 32K de contexto. El modelo incluye un cabezal MTP propio, servido como un quant Q4_K_M independiente de 1,361 GB, que actua como drafter para decodificacion especulativa y ofrece entre 1,38x y 1,45x de aceleracion segun el ambito. La licencia Apache-2.0 heredada del modelo base facilita el uso comercial.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con codificador de vision (causal language model con vision encoder) |
| Parametros totales | 26.895.998.464 (aproximadamente 27B, segun metadatos del Hub) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 32K documentado para IQ3_S en GPU de 16 GB; 1M en la version alojada de Qwen Cloud por defecto |
| Tipos de cuantizacion | IQ3_S, IQ3_XXS, IQ2_S, IQ2_XS (GSQ-RCO mixta no uniforme); Q4_K_M para el drafter MTP |
| Idiomas soportados | no disponibles (ingles, coreano en benchmarks) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.8-27B) |
| Formato de pesos | GGUF (safetensors del modelo base como referencia) |

## Arquitectura y entrenamiento
El modelo base es un Qwen3.8-27B, un transformer causal denso con codificador de vision, de 27B de parametros, dimension oculta de 5120, embedding de tokens de 248.320 (con padding), 64 capas y un layout oculto que en la model card aparece truncado como "16 x (3 x (Gated DeltaNet", lo que sugiere una estructura hibrida con capas de estado lineal tipo Gated DeltaNet. Es un modelo vision-lenguaje nativo que comprende imagenes y videos, con control flexible del modo de pensamiento: va activado por defecto, se puede desactivar por peticion, ajustar la profundidad con reasoning_effort y conservar razonamiento historico con preserve_thinking.

La cuantizacion GSQ-RCO de Xylolabs es mixta con precision asignada por tensor y no uniforme. Emplea imatrix (calibracion de importancia) y reparte el presupuesto de bits segun la sensibilidad de cada tensor. El repo incluye las asignaciones por tensor en la carpeta tensor-allocation/. Los benchmarks de fidelidad se midieron frente a BF16 en NVIDIA H200 con llama.cpp (commit 59b7165, -ngl 99) sobre WikiText-2, chat y texto reservado.

## Capacidades
- Generacion de texto, razonamiento, codigo, matematicas y tareas profesionales y de investigacion.
- Comprension de imagenes y videos de forma nativa (documents, diagramas STEM, videos de hasta horas).
- Soporte de modo de pensamiento flexible: reasoning_effort, desactivacion por peticion y preserve_thinking.
- Capacidades de agente de largo horizonte: planificacion autonoma y gestion de retroalimentacion del entorno.
- Uso de herramientas y function calling (heredado del modelo base; interoperabilidad oficial con harnesses populares).
- Multilingue, con benchmarks de aceleracion del drafter en ingles y coreano.
- Decodificacion especulativa mediante cabezal MTP propio (draft-mtp), con aceleracion de 1,38x a 1,45x.

## Casos de uso
- Atencion al cliente multimodal: gestion de conversaciones multi-turno con contexto de 32K (o 1M en la version alojada) y entrada de imagenes, como capturas de facturas o pantallas, aprovechando el codificador de vision nativo.
- Asistente de codigo en produccion: integration via llama-server con --jinja y function calling para editores y pipelines CI/CD.
- Analisis de documentos y diagramas STEM: extraccion y razonamiento sobre figuras tecnicas y tablas mediante llama-mtmd-cli con el proyector de vision Q8_0.
- Agentes de largo horizonte: tareas de multiples pasos con planificacion autonoma y uso de herramientas en entornos con retroalimentacion.
- Investigacion asistida: sintesis de papers o videos largos (hasta horas) con modo de pensamiento controlado por reasoning_effort.
- Despliegue en hardware limitado: IQ3_S (11,77 GB) cabe en GPU de 16 GB, ideal para prototipos y entornos on-premise sin GPUs de datacenter.
- Aceleracion de servidores de inferencia: uso del drafter MTP para aumentar throughput en despliegues existentes.

## Benchmarks y rendimiento
Fidelidad frente a BF16 en NVIDIA H200 con llama.cpp (59b7165), medida como divergencia KL:

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL |
|---|---:|---:|---:|---:|---:|
| GSQ-RCO IQ3_S | 11,771 GB | 0,040198 | 0,048749 | 0,080825 | 0,056591 |
| GSQ-RCO IQ3_XXS | 10,094 GB | 0,074296 | 0,088190 | 0,158487 | 0,106991 |
| GSQ-RCO IQ2_S | 9,259 GB | 0,097694 | 0,118477 | 0,206293 | 0,140821 |
| GSQ-RCO IQ2_XS | 8,423 GB | 0,139696 | 0,145831 | 0,270117 | 0,185215 |

Rendimiento del drafter MTP con IQ3_S: 83 tokens por segundo base; con drafter, 1,38x en ingles, 1,45x en coreano, 1,44x en codigo y 1,45x en chat. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- IQ3_S (11,771 GB) cabe en GPU de 16 GB con contexto de 32K.
- IQ3_XXS (10,094 GB), IQ2_S (9,259 GB) e IQ2_XS (8,423 GB) para configuraciones de memoria mas restringidas.
- GPU recomendadas: se valido en NVIDIA H200; no se detallan equivalentes consumer, aunque IQ3_S es compatible con GPUs de 16 GB.
- Drafter MTP Q4_K_M (1,361 GB) adicional, requiere llama.cpp b13589 o posterior.
- Despliegue via llama.cpp (llama-cli, llama-server, llama-mtmd-cli), descarga con hf download y selector -hf.
- Throughput: 83 tokens/s base en H200 con IQ3_S; hasta 1,45x con decodificacion especulativa. Latencia no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Qwen/Qwen3.8-27B (base) | 27B | 1M (alojado) | safetensors | Apache-2.0 | Precisión completa; requiere mucha VRAM |
| Xylolabs Qwen3.8-27B GSQ-RCO IQ3_S | 27B | 32K en 16 GB | GGUF | Apache-2.0 | Cuantizado, cabe en 16 GB, multimodal |
| Xylolabs Qwen3.8-27B GSQ-RCO IQ2_XS | 27B | no disponible | GGUF | Apache-2.0 | Menor huella, mayor divergencia KL |
| Otros modelos 27B de la familia Qwen3.x | 27B | no disponible | safetensors/GGUF | Apache-2.0 | Generacion anterior, sin estas cuantizaciones |

No hay otras alternativas de 27B de terceros en la informacion disponible.

## Limitaciones y advertencias
- La decodificacion codiciosa con drafter puede diferir de la decodificacion plana porque los logits cambian con el tamano de lote.
- Las cuantizaciones por debajo de 4,5 bpw (todas las publicadas) tienen mayor divergencia KL; IQ3/IQ2 son para entornos limitados en memoria.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se dispone de datos de tasas.
- Idiomas soportados no documentados; benchmarks de drafter solo en ingles y coreano.
- El layout de arquitectura en la model card esta truncado ("16 x (3 x (Gated DeltaNet"), lo que impide una caracterizacion completa de las capas.
- Requiere llama.cpp reciente (b13589+ para el drafter) y proyector de vision Q8_0 para entrada multimodal.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el LICENSE y atribuciones del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Run guide: https://modelzoo.xylolabs.com/m/qwen3.8-27b-gsq-rco-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release llama.cpp b13589: https://github.com/ggml-org/llama.cpp/releases/tag/b13589
- Repo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Cloud (alojado): https://www.qwencloud.com/models/qwen3.8-27b
- Benchmarks: https://huggingface.co/Xylolabs/Qwen3.8-27B-GSQ-RCO-GGUF/resolve/main/BENCHMARKS.md
- CSV de precision: https://huggingface.co/Xylolabs/Qwen3.8-27B-GSQ-RCO-GGUF/resolve/main/accuracy-by-size.csv
