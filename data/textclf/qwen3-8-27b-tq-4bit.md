# textclf/Qwen3.8-27B-TQ-4bit

## Resumen

Qwen3.8-27B-TQ-4bit es una cuantización a 4 bits del modelo multimodal Qwen3.8-27B de Alibaba Qwen, publicada por el usuario textclf mediante la técnica CQ (Calibration-free Quantization) de ThousandML. El modelo original es un transformer multimodal de aproximadamente 27.000 millones de parámetros que procesa texto e imágenes, y esta versión reduce el peso de las capas lineales a 4 bits sin necesidad de datos de calibración, manteniendo embeddings, normalizaciones, capa de salida y codificador visual en 16 bits.

La relevancia de esta ficha radica en que permite desplegar un modelo de 27B multimillonario en hardware mucho más modesto que la versión completa en fp16, con un repositorio de 18 GB y un pipeline image-text-to-text declarado. El autor verifica cada matriz tras la cuantización y conserva en 16 bits aquellas cuyo error supera el umbral de -22 dB (NMSE), lo que mitiga parte de la degradación típica de las cuantizaciones agresivas.

Conviene señalar una discrepancia importante: el Hub reporta 2.589.119.216 parámetros reales en safetensors, pero el propio autor aclara que esa cifra cuenta los tensores empaquetados en 4 bits y no los pesos originales; el modelo base real es de 27B. Esta ficha trata el dato del Hub como referencia de almacenamiento, no como tamaño efectivo del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen), familia Qwen3.5 segun tags del Hub |
| Parametros totales | 27B (modelo base); 2.589.119.216 contados en safetensors (tensores empaquetados en 4 bits) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CQ 4-bit en capas lineales; embeddings, norms, capa de salida y codificador visual en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal que acepta entradas de texto e imagen (pipeline image-text-to-text). Esta versión cuantizada aplica CQ, una técnica de cuantización a 4 bits que no requiere datos de calibración, sobre las capas lineales. El autor indica que tras cuantizar cada matriz se comprueba el error y, si supera -22 dB de NMSE, la matriz se mantiene en 16 bits y se carga automáticamente. El codificador visual, los embeddings, las normalizaciones y la capa de salida permanecen en 16 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esos datos corresponden a la model card original de Qwen/Qwen3.8-27B, no incluida en la información proporcionada. La innovación técnica destacable de esta publicación es el propio esquema CQ sin calibración y el soporte de adaptadores GCMP (alternativa a LoRA de ThousandML) sobre la base cuantizada, con entrenamiento de muy pocos parámetros y base congelada en 4 bits.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen3.8-27B.
- Procesamiento de imágenes: pipeline image-text-to-text, con codificador visual en 16 bits.
- Cuantización CQ 4-bit con verificación de error por matriz y fallback automático a 16 bits.
- Fine-tuning con adaptadores GCMP sobre la base cuantizada, con base congelada.
- Servicio multi-adaptador: un único servidor vLLM puede atender varios adaptadores GCMP seleccionables por nombre en cada petición.
- API compatible con OpenAI a través de vLLM.
- Capacidades de tool calling, agentes o thinking mode: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un modelo multimodal de 27B en una sola GPU: gracias a la cuantización 4-bit y al repositorio de 18 GB, se puede servir con vLLM en hardware de una sola tarjeta de gama alta, algo inviable con los pesos en fp16.
- Análisis de documentos con imágenes: al aceptar entradas image-text-to-text, sirve para extraer información de capturas, diagramas o páginas escaneadas combinando texto e imagen en la misma petición.
- Fine-tuning ligero por dominio: con adaptadores GCMP se puede especializar el modelo en un dominio concreto (soporte, legal, código interno) entrenando muy pocos parámetros y manteniendo la base en 4 bits.
- Servicio multi-tenant con adaptadores: un único servidor vLLM con `CQ_GCMP_ADAPTERS` permite atender varios clientes o casos de uso, cada uno con su adaptador, seleccionándolo por nombre en la petición.
- Prototipado rápido con API OpenAI-compatible: el endpoint `/v1/chat/completions` permite integrar el modelo en aplicaciones existentes sin cambiar el cliente.
- Evaluación de cuantizaciones: útil para investigadores que quieran medir la degradación de CQ 4-bit frente al modelo completo en tareas multimodales, dado el mecanismo de verificación por matriz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 18 GB, por lo que la inferencia en 4 bits requiere al menos ~20 GB de VRAM contando overhead de contexto y activaciones; el modelo base en fp16 requeriría del orden de 54 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para la versión 4-bit; una RTX 4090 es el límite práctico para consumer.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en GPUs de 24 GB o más; en 16-20 GB el margen es muy ajustado.
- Despliegue: vLLM con el plugin CQ (imagen Docker `thousandml/cq:4bit-main` o Training Factory instalado). En Windows con WSL2 se recomienda `VLLM_WSL2_ENABLE_PIN_MEMORY=1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-TQ-4bit (esta ficha) | 27B (4-bit CQ) | no disponible | Apache 2.0 | Hugging Face, vLLM con plugin CQ |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Apache 2.0 | Hugging Face, transformers/vLLM |
| Otras cuantizaciones 4-bit del mismo base (GGUF/AWQ/GPTQ) | 27B | no disponible | Apache 2.0 | no disponible en la información proporcionada |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización 4-bit introduce degradación respecto al modelo en fp16; aunque el autor verifica el error por matriz, no se publican métricas de calidad downstream.
- El recuento de parámetros del Hub (2.589.119.216) no refleja el tamaño real del modelo (27B); no debe usarse para estimar requisitos de cómputo.
- El despliegue requiere el plugin CQ de ThousandML; no es un checkpoint estándar de transformers ni GGUF, lo que limita la portabilidad a otros runtimes.
- Los kernels nativos requieren una comprobación de licencia de ThousandML, gratuita durante el acceso anticipado pero con condiciones que pueden cambiar.
- La licencia Apache 2.0 cubre los pesos, pero Training Factory y sus componentes compilados tienen su propia licencia separada.
- No se dispone de información sobre sesgos, idiomas soportados, riesgo de alucinación ni límites de contexto; deben consultarse en la model card del modelo base.
- Solo 515 descargas y 1 like en el momento de la consulta: ecosistema pequeño, poca validación comunitaria.
- Uso comercial: permitido por Apache 2.0 para los pesos, pero revisar la licencia de Training Factory si se usa el stack de ThousandML en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/textclf/Qwen3.8-27B-TQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio Training Factory: https://github.com/thousandml/training-factory
- Licencia de Training Factory: https://github.com/thousandml/training-factory/blob/main/LICENSE.md
- Issues de soporte: https://github.com/thousandml/training-factory/issues
- Contacto: contact@thousandml.com
