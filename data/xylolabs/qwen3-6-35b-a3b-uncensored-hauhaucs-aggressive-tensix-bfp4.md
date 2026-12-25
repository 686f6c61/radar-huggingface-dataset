# Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4 es una cuantizacion en block-floating-point de 4 bits (`bfloat4_b`) del modelo HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, a su vez derivado de Qwen/Qwen3.6-35B-A3B. El modelo esta orientado a la inferencia en las NPU Tensix de Tenstorrent (Wormhole/Blackhole) mediante la pila `tt-metal`/`ttnn`, y se distribuye como variante solo de texto: no incluye torre de vision ni capa MTP.

La arquitectura es un transformer MoE de la familia Qwen3.6 con 35B parametros totales y 3B activos, cuantizado a partir del checkpoint upstream `Q8_K_P` tomado como referencia. Las proyecciones de atencion, Gated DeltaNet, expertos enrutados y expertos compartidos estan en `bfloat4_b`, mientras que las puertas de expertos compartidos, `lm_head`, embeddings y normalizaciones se mantienen en `bf16`.

Es relevante porque expone una via de ejecucion de LLMs MoE de gran tamano en hardware no-GPU de Tenstorrent con un modelo de pesos reducido (20,991 GB la variante BFP4) y preservando en torno al 90% de acuerdo top-1 frente al checkpoint de referencia `Q8_K_P`, con perdidas modestas de rendimiento respecto al modelo base sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen3_5_moe`) con atencion, Gated DeltaNet y expertos enrutados/compartidos |
| Parametros totales | 35B (denominacion del modelo; recuento no verificado) |
| Parametros activos | 3B (denominacion del modelo; recuento no verificado) |
| Longitud de contexto | no disponible (evaluaciones realizadas con `max_length=8192`) |
| Tipos de cuantizacion | Block-floating-point `bfloat4_b` (atención, Gated DeltaNet, expertos enrutados y compartidos); `bf16` en embeddings, `lm_head`, norms y puertas de expertos compartidos |
| Idiomas soportados | no disponible (la evaluacion de fidelidad usa texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 69,3 GB; checkpoint BFP4 indicado con 20,991 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen3.6-35B-A3B con 35B parametros totales y 3B activos, e incorpora atencion clasica, Gated DeltaNet y una mezcla de expertos enrutados y compartidos. Xylolabs no reentrena los pesos: parte del checkpoint `Q8_K_P` de HauhauCS (referencia `f12a584f`) y aplica una cuantizacion block-floating-point `bfloat4_b` a las proyecciones de atencion, Gated DeltaNet y expertos, dejando embeddings, `lm_head`, norms y puertas de expertos compartidos en `bf16`, segun el mapa por proyeccion de `quant4.json`. La variante es solo de texto: elimina la torre de vision y la capa MTP del modelo base.

El ajuste sin censura (variante "Aggressive" de HauhauCS) se aplica sobre la base Qwen3.6-35B-A3B antes de la cuantizacion; la model card no detalla el dataset, el numero de tokens ni si hubo RLHF/DPO en ese ajuste. La evaluacion de fidelidad de la cuantizacion se hizo sobre 8.188 tokens de texto en ingles y coreano, comparando contra el checkpoint `Q8_K_P` de referencia con KL divergence media de 0,04970 y acuerdo top-1 del 89,90%.

## Capacidades

- Generacion de texto conversacional y de un solo turno con plantilla de chat (aplicable via `apply_chat_template`).
- Razonamiento y conocimiento general medidos en MMLU (80,90% en la variante sin censura), GSM8K (85,90%), ARC-Challenge y HellaSwag.
- Seguimiento de instrucciones evaluado en IFEval (83,18% prompt strict / 88,85% inst strict).
- Capacidades matematicas de aritmetica y problemas verbales via GSM8K.
- Modo de pensamiento (thinking): las evaluaciones se hicieron con thinking desactivado; la model card no detalla el formato de activacion pero el modelo base Qwen3.6 soporta etiquetas think.
- No incluye vision (torre de vision eliminada) ni audio.
- No se documenta en la model card soporte explicito de tool calling ni de agentes.
- Capacidades multilingues: no documentadas; la evaluacion de fidelidad cubre ingles y coreano.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el formato `bfloat4_b` y la pila `tt-metal`/`ttnn` estan pensados para ejecutar el modelo en NPU Tensix (Wormhole/Blackhole) de forma nativa, lo que permite inferencia de un MoE 35B/3B activos sin GPU NVIDIA.
- Servicio conversacional de texto: el modelo se carga con `AutoModelForCausalLM` y `device_map="auto"` y admite plantilla de chat multi-turno, adecuado para backends de chat en streaming sobre hardware Tenstorrent.
- Evaluacion de cuantizacion BFP4 en entornos de investigacion: util para medir el trade-off entre tamano (20,991 GB en BFP4) y calidad (KL 0,04970, top-1 89,90%) frente a otros esquemas como Q8_K_P o BF16.
- Generacion de texto en dominios con pocas restricciones de contenido: la variante "uncensored" esta pensada para tareas de generacion creativa, datos sinteticos y evaluacion de modelos sin filtros de rechazo excesivos.
- Prototipado de pipelines de inferencia en `transformers` con backend Tensix: sirve para validar integraciones antes de pasar a despliegue en produccion sobre `tt-metal`.
- Razonamiento y resolucion de problemas verbales en lote: los resultados de GSM8K (85,90% strict) permiten usarlo en tareas de matematicas escolares y generacion de explicaciones.
- Generacion de texto en ingles y coreano: la evaluacion de fidelidad cubre ambos idiomas, lo que lo hace apto para contenidos bilingues en esos idiomas.

## Benchmarks y rendimiento

Evaluacion en BF16 con vLLM, decodificacion greedy (`temperature=0`), thinking desactivado y `max_length=8192`. Comparativa base `Qwen/Qwen3.6-35B-A3B` vs variante sin censura (`Q8_K_P` dequantizado):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,36% | 80,90% | -1,46 pp |
| GSM8K (5-shot) | Strict / Flex | 86,88% / 88,78% | 85,90% / 87,19% | -0,99 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,27% | 72,10% | -0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,78% | 82,64% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 84,10% / 88,97% | 83,18% / 88,85% | -0,92 / -0,12 pp |

Fidelidad de la cuantizacion BFP4 frente al checkpoint `Q8_K_P` de referencia (8.188 tokens en ingles y coreano):

| Cuantizacion | Tamano | Mean KL | Top-1 |
|---|---:|---:|---:|
| BFP4 | 20,991 GB | 0,04970 | 89,90% |

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial. Los pesos BFP4 ocupan 20,991 GB segun la model card; el run de quickstart usa `dtype="bfloat16"` con `device_map="auto"`, lo que sugiere carga en BF16 cuando el backend no aplica descompresion nativa.
- GPU recomendadas: no disponible. El modelo esta disenado para NPU Tensix de Tenstorrent (Wormhole/Blackhole) mediante `tt-metal`/`ttnn`, no para GPU NVIDIA.
- Cabe en consumer GPU: no disponible como dato directamente verificado; con 20,991 GB de pesos BFP4 requeriria GPU de al menos 24-32 GB si el backend soportara el formato, dato no confirmado en la informacion.
- Opciones de despliegue: `transformers` (quickstart en la model card), `vLLM` (usado en los benchmarks de la variante sin censura), y el stack Tensix (`tt-metal`/`ttnn`) para el que esta optimizado.
- Latencia y throughput: no disponible; no se publican cifras de tokens/segundo ni latencia en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4 | 35B totales / 3B activos (no verificado) | no disponible | Apache 2.0 | Hugging Face, 1.187 descargas | Cuantizacion BFP4 para Tensix |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 35B / 3B (no verificado) | no disponible | no disponible | Hugging Face | Checkpoint sin censura del que deriva |
| Qwen/Qwen3.6-35B-A3B | 35B / 3B (no verificado) | no disponible | no disponible | Hugging Face | Modelo base original con torre de vision |
| Checkpoint `Q8_K_P` de referencia (`f12a584f`) | 35B / 3B (no verificado) | no disponible | no disponible | Referencia de evaluacion | Usa KL 0,04970 / top-1 89,90% como base de fidelidad |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos particulares en la model card. Al proceder de un ajuste sin censura ("Aggressive"), puede producir contenido sensible o inapropiado sin rechazos, lo que exige filtros adicionales en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como cualquier LLM de este tamano, es esperable en tareas de conocimiento abierto.
- Limitaciones de contexto o idioma: la longitud de contexto oficial no esta publicada; las evaluaciones usan `max_length=8192`. Los idiomas soportados no estan listados; solo hay evidencia de evaluacion en ingles y coreano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.; el proyecto es comunitario y no esta afiliado ni patrocinado por Tenstorrent.
- La variante es solo de texto: no hay torre de vision ni capa MTP; si se necesitan capacidades multimodales o decodificacion especulativa MTP hay que acudir al modelo base o a la variante sin censura completa.
- Caveat para produccion: el formato `bfloat4_b` solo es utilizable en backends que lo soporten de forma nativa (Tensix); en GPU o CPU habria que descomprimir a BF16/FP16, aumentando el requisito de memoria por encima de los 20,991 GB del checkpoint.
- La model card del quickstart apunta a un repositorio distinto (`hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix`) al del modelo; conviene verificar la ruta antes de desplegar.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4
- Modelo base sin censura: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio del quickstart citado en la model card: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix
