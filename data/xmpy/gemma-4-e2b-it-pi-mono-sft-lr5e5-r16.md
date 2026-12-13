# xmpy/gemma-4-E2B-it-pi-mono-sft-lr5e5-r16

## Resumen

Este repositorio contiene un adaptador LoRA (Low-Rank Adaptation) entrenado mediante SFT (Supervised Fine-Tuning) sobre el modelo base google/gemma-4-E2B-it. Lo publica el usuario xmpy bajo el identificador xmpy/gemma-4-E2B-it-pi-mono-sft-lr5e5-r16. No se trata de un modelo completo, sino de un conjunto de pesos delta que deben cargarse junto con el modelo base para funcionar. El nombre del repositorio sugiere una tasa de aprendizaje de 5e-5 y un rango LoRA de 16.

La relevancia de esta ficha es limitada: el autor no ha documentado practicamente nada. La model card es la plantilla por defecto de Hugging Face sin rellenar, con todos los campos marcados como "More Information Needed". No hay informacion sobre el dataset de entrenamiento, el objetivo concreto, los hiperparametros completos ni los resultados obtenidos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

Dado que el modelo base es google/gemma-4-E2B-it, se trata de la variante instruct de la familia Gemma 4 de Google, con arquitectura transformer y un tamano que el sufijo "E2B" sugiere que ronda los 2.000 millones de parametros efectivos (probablemente una variante eficiente o MoE). No obstante, no se dispone de confirmacion oficial de estas especificaciones en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer google/gemma-4-E2B-it |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no se especifica en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion aplica al modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 16 (inferido del nombre del repositorio) |
| Tasa de aprendizaje | 5e-5 (inferida del nombre del repositorio) |
| Libreria | PEFT 0.22.0, TRL, Transformers |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. La tecnica LoRA congela los pesos del modelo base e inyecta matrices de baja dimension (rango 16, segun el nombre) en determinadas capas, lo que reduce drasticamente el numero de parametros entrenables. El entrenamiento se realizo con SFT (Supervised Fine-Tuning), presumiblemente mediante la libreria TRL, sobre el modelo google/gemma-4-E2B-it.

No se dispone de informacion sobre el dataset utilizado, el numero de tokens de entrenamiento, la composicion de los datos, si hubo RLHF/DPO adicional ni ninguna innovacion tecnica. El sufijo "pi-mono" del nombre podria sugerir un dataset o tarea especifica (posiblemente "pi" de razonamiento matematico o "mono" de monolingue), pero es una especulacion sin confirmar. La model card no aporta ningun detalle sobre el procedimiento de entrenamiento.

## Capacidades

- Generacion de texto conversacional: hereda las capacidades del modelo base gemma-4-E2B-it, aunque el ajuste fino puede haberlas modificado o especializado.
- Razonamiento y matematicas: potencialmente reforzadas si el dataset "pi-mono" esta orientado a problemas matematicos, pero no confirmado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

Advertencia: al ser un adaptador sin documentacion, no es posible afirmar que conserve intactas las capacidades del modelo base. El ajuste fino con SFT puede degradar habilidades no representadas en el dataset de entrenamiento.

## Casos de uso

- Experimentacion con fine-tuning: el adaptador sirve como ejemplo de como aplicar LoRA con rango 16 y lr 5e-5 sobre Gemma 4 E2B, util para quien quiera replicar la receta.
- Investigacion sobre ajuste fino monolingue: si el sufijo "mono" indica entrenamiento en un solo idioma, podria usarse para estudiar el efecto del SFT en el rendimiento multilingue del modelo base.
- Prototipado rapido de asistentes conversacionales especializados: cargando el adaptador sobre el modelo base se obtiene un modelo conversacional afinado, adecuado para pruebas de concepto en entornos con GPU de gama media.
- Evaluacion comparativa de adaptadores: util para comparar el efecto de distintos hiperparametros (rango, lr) sobre el modelo base en tareas concretas.
- Base para fine-tuning adicional: el adaptador puede servir como punto de partida para entrenamientos posteriores con mas datos o mayor rango.
- Docencia y formacion: ejemplo practico de pipeline PEFT + TRL para ensenar tecnicas de eficiencia en ajuste fino.

En todos los casos, el uso en produccion es arriesgado dada la ausencia total de documentacion y evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base google/gemma-4-E2B-it, no del adaptador (0,1 GB). Si el modelo base ronda los 2.000 millones de parametros, en fp16 necesitaria aproximadamente 4-5 GB de VRAM, y en cuantizacion de 4 bits unos 1,5-2 GB. Estas cifras son estimaciones basadas en el sufijo "E2B" y no estan confirmadas.
- GPU recomendadas: no disponible. Para un modelo de ese tamano, una RTX 4090 o RTX 3090 seria suficiente en fp16; una RTX 4060 Ti de 16 GB o similar podria albergarlo en cuantizacion.
- Cabe en consumer GPU: probablemente si, si el modelo base es de ~2B parametros, pero no confirmado.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base con Transformers + PEFT. Para servir en produccion habria que fusionar el adaptador (merge) y exportar a vLLM, TGI o llama.cpp (GGUF) segun convenga.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen adaptadores comparables publicados con la misma receta sobre gemma-4-E2B-it, y la falta de datos del modelo base impide una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| xmpy/gemma-4-E2B-it-pi-mono-sft-lr5e5-r16 | adaptador LoRA (r=16) | no disponible | no disponible | Hugging Face |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de ~2B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Documentacion inexistente: la model card es una plantilla sin rellenar; no hay informacion sobre datos, objetivos ni evaluacion.
- Riesgo de sobreajuste o degradacion: sin datos de validacion, no se puede descartar que el SFT haya deteriorado capacidades del modelo base.
- Sesgos conocidos: no disponible; heredaria los del modelo base, que no se documentan aqui.
- Riesgo de alucinacion: no evaluado; al ser un adaptador sin benchmarks, se desconoce su fiabilidad.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia para uso comercial: la licencia del adaptador es "no disponible"; ademas, el uso comercial esta sujeto a la licencia del modelo base google/gemma-4-E2B-it, que debe consultarse por separado.
- Caveat para produccion: no usar en produccion sin una evaluacion propia exhaustiva; el repositorio no ofrece garantias de calidad.
- Repositorio sin traccion (0 descargas, 0 likes): no hay evidencia de uso ni validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xmpy/gemma-4-E2B-it-pi-mono-sft-lr5e5-r16
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Paper de PEFT/LoRA referenciado en los tags (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
