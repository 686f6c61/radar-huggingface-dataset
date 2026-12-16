# small-mamay/mamaylm-gemma3-4b-hqq-w4a16

## Resumen

MamayLM 4B · HQQ W4A16 es un checkpoint cuantizado del modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de lenguaje de 4.000 millones de parametros derivado de la familia Gemma 3 de Google y especializado en ucraniano. Lo publica el usuario small-mamay, y segun la model card lo desarrolla Zero Cycles para un curso de IA de la Ukrainian Catholic University, dentro del proyecto small-LLM de comparacion de metodos de compresion para generacion de texto en ucraniano.

La relevancia de este checkpoint es practica: reduce la huella del modelo de 8.600 MB a 3.787 MB (un 56 % menos) mediante cuantizacion HQQ de 4 bits en pesos con computo en BF16 en las capas cuantizadas (W4A16), a cambio de una perdida moderada de calidad en tres benchmarks en ucraniano. Es un artefacto experimental orientado a evaluar el compromiso entre compresion y rendimiento, no un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 3, segun el tag gemma3; detalles internos no disponibles) |
| Parametros totales | 4B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HQQ W4A16: pesos en 4 bits, computo en BF16 en las capas cuantizadas, group size 128 en axis 1 |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | `hqq_weights.pt` (estado de capas HQQ + pesos regulares); no se distribuye en safetensors ni GGUF |
| Tamano del repo | 3,9 GB |
| Huella del modelo | 3.787 MB (decimal) frente a 8.600 MB del original |
| Modelo base | INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 |

## Arquitectura y entrenamiento

El checkpoint parte de MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4.000 millones de parametros basado en la arquitectura Gemma 3 y ajustado para instrucciones en ucraniano. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base o en el ajuste.

La innovacion tecnica de este artefacto es la cuantizacion post-entrenamiento con HQQ (Half-Quadratic Quantization): se cuantizan capas lineales seleccionadas a 4 bits con group size 128 a lo largo del eje 1, manteniendo el computo en BF16 en las capas cuantizadas (esquema W4A16). El checkpoint almacena el estado de las capas HQQ y los pesos regulares en un unico fichero `hqq_weights.pt`, que debe restaurarse con el loader del proyecto small-LLM (`scripts.model_utils.load_hqq_checkpoint`) en un entorno CUDA con PyTorch, Transformers, Accelerate y la libreria hqq.

## Capacidades

- Generacion de texto en ucraniano, con ajuste a instrucciones (modelo -IT).
- Resumen de texto: evaluado en XL-Sum en ucraniano.
- Respuesta a preguntas de opcion multiple: evaluado en MMLU-ukr en regimen 5-shot.
- Seguimiento de instrucciones: evaluado en IFEval-ukr con prompt strict.
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Generacion determinista con `do_sample=False` en el ejemplo oficial.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido; no disponibles.

## Casos de uso

- Resumen de articulos en ucraniano: el modelo obtiene 0.1017 de ROUGE-L en XL-Sum, por lo que es adecuado para resumen extractivo/abstractivo de noticias y documentos en ucraniano cuando se prioriza el ahorro de memoria sobre la maxima calidad.
- Evaluacion academica de metodos de compresion: sirve como punto de comparacion reproducible frente al modelo original de 8.600 MB en un curso o estudio sobre cuantizacion HQQ, con protocolo y metricas publicados en el repositorio small-LLM.
- Despliegue en GPU de gama media o consumer: con 3.787 MB de huella, cabe en GPUs con 8 GB de VRAM o menos, lo que permite ejecutar un modelo de 4B en ucraniano en equipos donde el original de 8.600 MB no cabria con holgura.
- Preguntas de opcion multiple en ucraniano: con 50.10 % de exactitud en MMLU-ukr (5-shot), puede usarse en entornos educativos o de evaluacion interna donde no se requiera el maximo rendimiento.
- Asistente conversacional en ucraniano para prototipos: la plantilla de chat y el ajuste a instrucciones permiten integrarlo en demos de atencion al cliente o tutoria en ucraniano, siempre que se acepte la perdida de ~1-3 puntos frente al original.
- Investigacion sobre cuantizacion W4A16: el checkpoint permite medir el impacto de HQQ con group size 128 en un modelo multilingue de 4B y comparar con otras tecnicas del proyecto small-LLM.

## Benchmarks y rendimiento

| Checkpoint | Huella (MB) | XL-Sum ROUGE-L | MMLU-ukr exact (5-shot) | IFEval-ukr prompt strict |
|---|---:|---:|---:|---:|
| MamayLM 4B original | 8.600 | 0.1068 | 53.35 % | 50.88 % |
| Este checkpoint (HQQ W4A16) | 3.787 | 0.1017 | 50.10 % | 49.71 % |

La evaluacion cubre 500 articulos de XL-Sum, 2.000 preguntas de MMLU y 509 prompts de IFEval. La huella se reporta en MB decimales. La caida es de 0.0051 en ROUGE-L, 3.25 puntos en MMLU-ukr y 1.17 puntos en IFEval-ukr. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB para los pesos en BF16 en las capas no cuantizadas y 4 bits en las cuantizadas, mas overhead de activaciones y cache KV; el repo ocupa 3,9 GB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos 6-8 GB de VRAM; el ejemplo oficial usa `cuda:0` con `torch.bfloat16`.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; en GPUs de 8 GB el margen es ajustado.
- Opciones de despliegue: el loader oficial del proyecto small-LLM con PyTorch, Transformers, Accelerate y hqq. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `hqq_weights.pt` no es GGUF ni safetensors estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ucraniano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM 4B · HQQ W4A16 (este) | 4B | no disponible | XL-Sum 0.1017; MMLU-ukr 50.10 %; IFEval-ukr 49.71 % | Gemma Terms of Use | Hugging Face, formato HQQ |
| MamayLM-Gemma-3-4B-IT-v1.0 (original) | 4B | no disponible | XL-Sum 0.1068; MMLU-ukr 53.35 %; IFEval-ukr 50.88 % | Gemma Terms of Use | Hugging Face, 8.600 MB |
| Otros modelos de 4B en ucraniano | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos es frente al modelo base sin cuantizar: este checkpoint ocupa un 56 % menos de memoria a costa de entre 1,17 y 3,25 puntos en los tres benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Gemma 3 y de un ajuste en ucraniano, hereda los sesgos del modelo base, no evaluados en la model card.
- Riesgo de alucinacion: no evaluado especificamente; la caida de 3,25 puntos en MMLU-ukr sugiere mayor probabilidad de errores factuales que el original.
- Limitaciones de idioma: el modelo esta orientado exclusivamente al ucraniano (tag `uk`); el rendimiento en castellano u otros idiomas no esta documentado.
- Restricciones de licencia: los pesos se distribuyen bajo Gemma Terms of Use, con las obligaciones y restricciones de uso comercial que establece dicho acuerdo; revisar antes de uso en produccion.
- Formato no estandar: el checkpoint requiere el loader del proyecto small-LLM y la libreria hqq; no es directamente compatible con ecosistemas como llama.cpp, Ollama o vLLM.
- Caracter experimental: la model card lo declara un checkpoint experimental para comparar metodos de compresion, no para uso en produccion.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Repositorio con muy poca traccion (7 descargas, 0 likes en el momento de la consulta), lo que limita el soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/small-mamay/mamaylm-gemma3-4b-hqq-w4a16
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Proyecto small-LLM: https://github.com/luftboud/small-LLM
- Notebook del experimento HQQ: https://github.com/luftboud/small-LLM/blob/HEAD/notebooks/07-quantization-hqq.ipynb
- Resultados completos: https://github.com/luftboud/small-LLM/blob/HEAD/results/evaluation/metrics.csv
- Protocolo de evaluacion: https://github.com/luftboud/small-LLM/blob/HEAD/docs/evaluation.md
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
