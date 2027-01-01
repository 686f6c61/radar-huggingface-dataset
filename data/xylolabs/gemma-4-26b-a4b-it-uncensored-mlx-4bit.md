# Xylolabs/gemma-4-26B-A4B-it-Uncensored-MLX-4bit

## Resumen

Gemma-4-26B-A4B-it-Uncensored-MLX-4bit es una adaptacion "uncensored" (abliterated) del modelo google/gemma-4-26B-A4B-it, publicada por Xylolabs en formato MLX cuantizado a 4 bits. Se trata de una arquitectura de mezcla de expertos (MoE) con 26B parametros totales y aproximadamente 4B parametros activos por token, derivada de la familia Gemma 4 de Google. El modelo esta orientado a generacion de texto conversacional y ha recibido tecnicas de abliteration para reducir los mecanismos de rechazo del modelo base.

La relevancia actual radica en que ofrece una alternativa de inferencia local en Apple Silicon (formato MLX, libreria mlx) con huella de memoria reducida gracias a la cuantizacion 4-bit, manteniendo la eficiencia computacional de un MoE con solo ~4B parametros activos. El repositorio ocupa 14,7 GB y cuenta con acceso restringido (gated) en Hugging Face, lo que exige aceptar condiciones antes de descargarlo.

Con 341 descargas y 0 likes, es un modelo de nicho, publicado el 18 de diciembre de 2026 y actualizado el 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Gemma 4; no se detallan mas caracteristicas |
| Parametros totales | 26B (segun el identificador del modelo; recuento sin verificar) |
| Parametros activos | ~4B (segun el identificador "A4B"; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es un derivado del base google/gemma-4-26B-A4B-it, por lo que hereda la arquitectura MoE de la familia Gemma 4, con 26B parametros totales y aproximadamente 4B activos. No se proporcionan detalles sobre numero de expertos, dimensiones de capas, atencion lineal u otras innovaciones especificas en la informacion disponible. El modelo esta etiquetado como "uncensored" y "abliterated", lo que indica que se ha aplicado un proceso de abliteration para atenuar las direcciones de representacion asociadas al rechazo en el modelo base; no se especifica la metodologia concreta ni el volumen de datos de calibracion.

No se dispone de informacion sobre el dataset de entrenamiento original (tokens, composicion), el proceso de alineacion (RLHF, DPO o similar) del modelo base, ni si se realizo un ajuste fino adicional tras la abliteration. Tampoco se detalla el procedimiento de cuantizacion 4-bit aplicado con MLX.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline text-generation, tag "conversational").
- Capacidades derivadas del modelo base Gemma-4-26B-A4B-it-it, no detalladas en la informacion disponible (razonamiento, codigo, matematicas, vision, tool calling, agentes).
- Comportamiento "uncensored": menor propension a rechazar peticiones gracias a la abliteration.
- Capacidades multilingues no disponibles.
- No se describe ningun modo especial de razonamiento (thinking mode) ni soporte de audio o vision en la informacion proporcionada.

## Casos de uso

- Investigacion sobre abliteration y alineacion: comparar el comportamiento del modelo uncensored frente al base google/gemma-4-26B-A4B-it para estudiar el efecto de la abliteration sobre utilidad, seguridad y coherencia.
- Generacion creativa sin restricciones de contenido: redaccion de ficcion o guiones con tematicas que el modelo base rechazaria, ejecutando la inferencia localmente en un Mac con Apple Silicon gracias al formato MLX.
- Prototipado conversacional en local: probar asistentes de chat en un entorno sin GPU dedicada, aprovechando la eficiencia del MoE (4B activos) y la cuantizacion 4-bit.
- Evaluacion de seguridad de sistemas: emplear el modelo como caso de estudio para medir riesgos de jailbreaks, contenido sensible y filtrado de salidas en despliegues propios.
- Experimentacion con cuantizacion MLX: servir como referencia para estudiar calidad y degradacion de un modelo 26B MoE cuantizado a 4-bit en Apple Silicon.
- Analisis de sesgos y robustez: comparar respuestas del modelo abliterated con el base para calibrar politicas de moderacion propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el repositorio ocupa 14,7 GB, lo que da una referencia del espacio en disco; no se proporciona una estimacion oficial de memoria de inferencia.
- Se requiere hardware Apple Silicon, dado que el modelo esta en formato MLX (libreria mlx).
- GPU recomendadas: no disponible. No hay datos para CUDA (A100, H100, RTX 4090) porque MLX esta orientado a Apple Silicon.
- Opciones de despliegue: MLX (libreria principal). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-Uncensored-MLX-4bit | 26B totales / ~4B activos | no disponible | no disponible | apache-2.0 | Hugging Face (gated), MLX 4-bit |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | no disponible | no disponible | apache-2.0 | Hugging Face (base del modelo) |
| Otros derivados uncensored de Gemma 4 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles, pero al derivar de una abliteration pueden aumentar las salidas sesgadas o inapropiadas.
- Riesgo de alucinacion: no disponible; la cuantizacion 4-bit puede degradar la calidad frente al modelo base en tareas complejas.
- Limitaciones de contexto o idioma: no se especifica longitud de contexto ni idiomas soportados.
- Licencia: apache-2.0 declarada, pero el acceso al repositorio es restringido (gated) y requiere aceptar condiciones en Hugging Face; revisar los terminos del modelo base y del acceso.
- Caveat de produccion: el caracter "uncensored" reduce las barreras de rechazo, por lo que no es recomendable en despliegues expuestos a usuarios sin moderacion adicional.
- Arq. MLX implica portabilidad limitada: no funciona directamente en GPUs NVIDIA/AMD sin conversion.
- Alcance del recuento de parametros sin verificar: los datos de 26B/4B activos proceden del identificador, no de verificacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper referenciado (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
