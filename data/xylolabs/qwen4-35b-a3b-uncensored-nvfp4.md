# Xylolabs/Qwen4-35B-A3B-Uncensored-NVFP4

## Resumen

Xylolabs/Qwen4-35B-A3B-Uncensored-NVFP4 es una cuantizacion en NVFP4 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Xylolabs. El modelo base es un transformer MoE (la ficha emplea la arquitectura `qwen4_moe`) de 35.000 millones de parametros totales y 3.000 millones activos, disenado para tareas de image-text-to-text y de generacion de texto con capacidades multimodales. Esta variante ha sido cuantizada en FP4 (NVFP4, formato de 4 bits de NVIDIA via ModelOpt) y ademas sometida a un proceso de "uncensored / abliterated" que elimina los mecanismos de rechazo del modelo base.

El modelo resulta relevante para investigadores que necesitan un modelo de ~35B totales con solo 3B activos por token, lo que reduce drasticamente el coste de inferencia, combinado con una ventana de contexto larga y soporte multimodal, en un formato de cuantizacion de 4 bits optimizado para GPUs NVIDIA de ultima generacion (Blackwell). La ficha indica acceso restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`) |
| Parametros totales | 35.000 millones (según nombre del modelo) |
| Parametros activos | 3.000 millones (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4, 4 bits) con ModelOpt; etiquetado como 8-bit en metadatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca tags: transformers, safetensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un modelo Qwen de cuarta generacion con arquitectura Mixture-of-Experts: 35.000 millones de parametros totales y 3.000 millones activos por token, lo que permite un coste de calculo por paso comparable a un modelo denso de 3B. La variante aqui descrita es una cuantizacion NVFP4 realizada con NVIDIA ModelOpt (etiquetas `nvfp4`, `fp4`, `modelopt`, `quantized`), que reduce los pesos a 4 bits con escalado por bloque para mantener precision.

Sobre el modelo cuantizado se aplica un proceso de "abliteration / uncensored" que elimina las direcciones de activacion responsables de los rechazos. No se proporciona informacion sobre el dataset de entrenamiento, numero de tokens, uso de RLHF/DPO ni estrategia de alineacion. La cuantizacion NVFP4 esta disenada para aceleracion nativa en GPUs NVIDIA Blackwell (B100/B200/RTX 50xx), y puede requerir kernels y herramientas especificas (ModelOpt, TensorRT-LLM).

## Capacidades

- Generacion de texto y razonamiento en el modelo base.
- Soporte multimodal de entrada (image-text-to-text): el modelo acepta imagenes ademas de texto.
- Generacion de codigo y matematicas (capacidades estandar de la familia Qwen, no verificadas en esta variante).
- Tool calling / function calling segun las capacidades del modelo base (no confirmado en la ficha).
- Multiples idiomas segun el modelo base (no documentado en esta ficha).
- Modo "uncensored": sin rechazos por politicas de seguridad integradas, lo que permite generar contenido que el modelo base rechazaria.
- Cuantizacion NVFP4 para alto rendimiento en GPUs NVIDIA Blackwell.

## Casos de uso

- Investigacion en seguridad y alineacion: el modelo, al estar "abliterated", permite estudiar directamente los comportamientos que el modelo base suprime, sirviendo como referencia para investigar mecanismos de rechazo y jailbreaks.
- Despliegue en GPUs Blackwell: al estar en NVFP4, puede aprovechar los tensor cores de 4 bits de B100/B200/RTX 50xx para obtener mayor throughput que en BF16.
- Servicio multimodal en produccion: el pipeline image-text-to-text permite procesar capturas, diagramas o documentos escaneados junto con texto en un unico endpoint.
- Asistente de codigo autoalojado: con 3B activos, se puede desplegar en un servidor modesto para generacion de codigo y explicaciones, reduciendo el coste frente a modelos densos.
- Chat de atencion al cliente sin filtros restrictivos: el proceso uncensored puede ser util en dominios sensibles (salud, legal, seguridad) donde los rechazos automaticos interfieren con la utilidad.
- Evaluacion comparativa de cuantizacion: sirve para medir la perdida de calidad al pasar de BF16 a NVFP4 en un MoE de 35B, comparando respuestas frente al modelo base Qwen/Qwen4-35B-A3B.
- Generacion de datos sinteticos en dominios restringidos: modelos sin censura permiten crear datasets sobre temas que el modelo base rechaza, con supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 46,9 GB, por lo que la inferencia en NVFP4 requiere al menos ~48 GB de VRAM para cargar todos los pesos en memoria; el tamaño del repo incluye posibles pesos adicionales y no se confirma el tamaño exacto de los pesos de inferencia.
- GPU recomendadas: NVIDIA Blackwell (B100, B200) para NVFP4 nativo; RTX 50xx con soporte FP4; en GPUs Ampere/Hopper (A100, H100, RTX 4090) el formato NVFP4 puede requerir descompresion a FP8/BF16 con penalizacion de rendimiento o no estar soportado.
- En consumer GPU: un modelo de 35B en 4 bits (~18 GB solo pesos) podria caber en RTX 4090 (24 GB) o RTX 5090 (32 GB), pero el soporte de NVFP4 en Ada no es nativo y el formato puede degradar el rendimiento.
- Opciones de despliegue: TensorRT-LLM (recomendado para NVFP4), vLLM (soporte variable para FP4), transformers (carga directa). llama.cpp/Ollama no soportan NVFP4 de forma estandar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-Uncensored-NVFP4 | 35B totales / 3B activos | no disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Publico |
| Otros MoE ~30B de Qwen3/Qwen4 | no disponible | no disponible | Apache 2.0 | Publico |

No hay informacion sobre benchmarks comparativos ni sobre otras variantes cuantizadas de Qwen4-35B-A3B publicadas en la informacion proporcionada, por lo que la comparativa se limita a la relacion modelo base vs. variante cuantizada/abliterated.

## Limitaciones y advertencias

- Modelo "abliterated": se han eliminado los mecanismos de rechazo, por lo que puede generar contenido danino, ofensivo o ilegal. No es apto para aplicaciones orientadas al usuario sin filtros adicionales.
- Los sesgos del modelo base estan intactos o amplificados al eliminar las capas de moderacion.
- Riesgo elevado de alucinacion, especialmente en el modelo cuantizado a 4 bits y sin alineacion.
- La cuantizacion NVFP4 puede introducir degradacion de calidad frente al modelo base en BF16, especialmente en razonamiento complejo y matematicas.
- La longitud de contexto y los idiomas soportados no estan documentados en la ficha; no se debe asumir el contexto del anuncio del modelo base.
- El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face y puede no estar disponible para uso inmediato o automatizado.
- Requiere GPU NVIDIA Blackwell para aprovechar NVFP4; en otras arquitecturas el rendimiento o el soporte pueden ser limitados.
- Licencia Apache 2.0: permite uso comercial, pero redistribuyendo el modelo se debe mantener la misma licencia y no se garantiza su idoneidad para entornos regulados.
- La model card no detalla el proceso exacto de abliteration ni las evaluaciones de calidad tras la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
