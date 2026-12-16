# small-mamay/mamaylm-gemma3-4b-gptq-w4a16

## Resumen

MamayLM 4B · GPTQ W4A16 es un checkpoint cuantizado mediante GPTQ del modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo multimodal de 4.000 millones de parametros basado en la arquitectura Gemma 3 de Google y especializado en ucraniano. Lo publica el usuario small-mamay (Zero Cycles) como material para un curso de IA de la Universidad Catolica Ucraniana, dentro del proyecto small-LLM, que compara metodos de compresion para generacion de texto en ucraniano.

La cuantizacion aplica pesos de 4 bits y activaciones de 16 bits en las capas lineales seleccionadas, dejando la cabeza del modelo de lenguaje sin cuantizar. Segun la model card, esta reduccion lleva el tamano del checkpoint de 8.600 MB a 3.837 MB manteniendo las metricas muy cerca del modelo original en tres benchmarks de texto en ucraniano (resumen, preguntas de opcion multiple y seguimiento de instrucciones). Es relevante para desarrolladores que necesitan desplegar un modelo ucraniano en hardware con poca memoria, aunque se trata de un checkpoint experimental con muy poca traccion (9 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Gemma 3 (clase Gemma3ForConditionalGeneration) |
| Parametros totales | 4B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GPTQ W4A16 (pesos 4 bits, activaciones 16 bits en capas lineales seleccionadas; cabeza LM sin cuantizar) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (compressed-tensors), 3.9 GB de repo |

## Arquitectura y entrenamiento

El modelo base es MamayLM-Gemma-3-4B-IT-v1.0, un fine-tuning instruccional de Gemma 3 4B con capacidad image-text-to-text, es decir, acepta imagenes y texto como entrada. Este checkpoint concreto no reentrena el modelo: aplica cuantizacion post-entrenamiento con GPTQ sobre capas lineales seleccionadas, manteniendo la cabeza del modelo de lenguaje en precision completa.

La calibracion de GPTQ utiliza prompts procedentes de cuatro conjuntos en ucraniano: XL-Sum, Wiki Instruction Dialogs, MMLU-ukr e IFEval-ukr. La evaluacion compartida excluye los prompts de calibracion de IFEval registrados, para evitar contaminacion. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset original ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ucraniano con formato conversacional (chat template de Gemma 3).
- Comprension de imagenes y texto (pipeline image-text-to-text heredado del modelo base).
- Resumen de documentos: evaluado con XL-Sum en ucraniano.
- Respuesta a preguntas de opcion multiple: evaluado con MMLU-ukr en configuracion 5-shot.
- Seguimiento de instrucciones: evaluado con IFEval-ukr.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ucraniano segun los metadatos del modelo.
- Modo de razonamiento o thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Resumen de noticias y articulos en ucraniano: el modelo obtiene 0.1051 de ROUGE-L en XL-Sum, practicamente identico al modelo sin cuantizar (0.1068), por lo que es adecuado para pipelines de resumen donde la memoria es limitada.
- Asistente conversacional en ucraniano para entornos con GPU de gama media: el footprint de 3.837 MB permite cargar el modelo en tarjetas consumer de 8 GB o menos, algo inviable con el checkpoint original de 8.600 MB.
- Evaluacion academica de metodos de compresion: el checkpoint forma parte del proyecto small-LLM de la Universidad Catolica Ucraniana y sirve como referencia reproducible para comparar GPTQ frente a otras tecnicas.
- Clasificacion y respuesta a preguntas de opcion multiple en ucraniano: con un 51,30% exacto en MMLU-ukr (5-shot), es util para tareas de evaluacion interna o generacion de respuestas estructuradas en dominios acotados.
- Generacion guiada por instrucciones en ucraniano: con un 48,72% en IFEval-ukr (prompt strict), puede emplearse en prototipos de asistentes que siguen formatos y restricciones explicitas.
- Investigacion sobre modelos multimodales ligeros en ucraniano: al conservar la clase Gemma3ForConditionalGeneration, permite experimentar con entradas image-text-to-text en un entorno de memoria reducido.
- Despliegue con text-generation-inference o endpoints compatibles: los tags del repositorio indican compatibilidad con TGI y endpoints, lo que facilita integrarlo en infraestructura de inferencia estandar.

## Benchmarks y rendimiento

| Checkpoint | Footprint (MB) | XL-Sum ROUGE-L | MMLU-ukr exact (5-shot) | IFEval-ukr prompt strict |
|---|---:|---:|---:|---:|
| MamayLM 4B original | 8.600 | 0.1068 | 53,35% | 50,88% |
| Este checkpoint GPTQ | 3.837 | 0.1051 | 51,30% | 48,72% |

La evaluacion cubre 500 articulos de XL-Sum, 2.000 preguntas de MMLU y 509 prompts de IFEval. El footprint se reporta en MB decimales. La caida de rendimiento es de 0,0017 puntos en ROUGE-L, 2,05 puntos en MMLU-ukr y 2,16 puntos en IFEval-ukr, a cambio de una reduccion del 55,4% en el tamano del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB o algo mas para los pesos en 4 bits, mas overhead de activaciones y KV cache; con 8 GB de VRAM se puede operar con comodidad en contexto moderado.
- GPU recomendadas: cualquier GPU CUDA con al menos 6-8 GB de VRAM; el modelo base de 8,6 GB requiere tarjetas de 12-16 GB o mas.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 8 GB o superiores. No se recomienda en GPUs sin CUDA, ya que el checkpoint usa kernels GPTQ/compressed-tensors.
- Opciones de despliegue: Transformers con Accelerate (ejemplo oficial de la model card), text-generation-inference (tag endpoints_compatible) y, en principio, cualquier runtime que soporte el formato compressed-tensors GPTQ. No se menciona soporte de llama.cpp u Ollama para este formato.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ucraniano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM 4B GPTQ W4A16 (este) | 4B (4 bits) | No disponible | XL-Sum 0.1051; MMLU-ukr 51,30%; IFEval-ukr 48,72% | Gemma Terms of Use | Hugging Face (9 descargas) |
| MamayLM-Gemma-3-4B-IT-v1.0 (original) | 4B | No disponible | XL-Sum 0.1068; MMLU-ukr 53,35%; IFEval-ukr 50,88% | Gemma Terms of Use | Hugging Face |
| Otras alternativas en ucraniano | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de otros modelos ucranianos comparables.

## Limitaciones y advertencias

- Checkpoint experimental orientado a la comparacion de metodos de compresion; la model card lo indica explicitamente como uso previsto y no como modelo de produccion.
- La cuantizacion introduce una perdida medible de 2,05 puntos en MMLU-ukr y 2,16 puntos en IFEval-ukr frente al original; en tareas sensibles a la precision puede ser relevante.
- Idiomas: solo ucraniano; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero es inherente a un modelo de 4B con evaluacion limitada a tres benchmarks.
- Licencia: Gemma Terms of Use, con las restricciones de uso comercial y de redistribucion que establece dicho acuerdo.
- Requiere entorno CUDA y las librerias torch, transformers, accelerate y compressed-tensors; no se documenta soporte para CPU.
- La evaluacion excluye los prompts de calibracion de IFEval, pero no se detalla el protocolo completo de descontaminacion para el resto de conjuntos.
- Traccion muy baja en Hugging Face (9 descargas, 0 likes), lo que reduce la validacion comunitaria del checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/small-mamay/mamaylm-gemma3-4b-gptq-w4a16
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Proyecto small-LLM: https://github.com/luftboud/small-LLM
- Notebook de cuantizacion: https://github.com/luftboud/small-LLM/blob/HEAD/notebooks/06-quantization.ipynb
- Resultados completos: https://github.com/luftboud/small-LLM/blob/HEAD/results/evaluation/metrics.csv
- Protocolo de evaluacion: https://github.com/luftboud/small-LLM/blob/HEAD/docs/evaluation.md
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
