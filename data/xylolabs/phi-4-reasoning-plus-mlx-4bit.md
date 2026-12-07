# Xylolabs/Phi-4-reasoning-plus-MLX-4bit

## Resumen

Phi-4-reasoning-plus-MLX-4bit es una cuantizacion en 4 bits del modelo microsoft/Phi-4-reasoning-plus, publicada por Xylolabs y optimizada para ejecutarse sobre Apple Silicon mediante la libreria MLX. Se trata de un modelo de lenguaje de 14.659.507.200 parametros (aproximadamente 14,7 mil millones) orientado a generacion de texto y razonamiento, con arquitectura basada en la familia Phi-3 (tag `phi3` en Hugging Face) y licencia MIT. La cuantizacion reduce el peso del repositorio a 8,6 GB, lo que permite desplegar el modelo en equipos con memoria unificada de 16 GB en adelante.

El interes de esta publicacion reside en que aplica una tecnica de cuantizacion mixta con calibracion Hessiana OBS (4-bit/6-bit/8-bit con grupos afines de tamano 64 y normas, escalas y sesgos en BF16), en lugar de un esquema uniforme de 4 bits. Segun la model card, esto mantiene una divergencia KL media de 0,019656 frente a la referencia BF16 en WikiText-2, con un 93,26% de acuerdo en top-1, lo que la situa como una opcion practica para inferencia local en Mac con perdida de calidad moderada.

El modelo hereda las capacidades de razonamiento de Phi-4-reasoning-plus, que emplea etiquetas think para el razonamiento explicito antes de emitir la respuesta final. Esta version cuantizada esta pensada para desarrolladores que quieren probar o desplegar un modelo de razonamiento de tamano medio en hardware de consumo Apple, sin GPU dedicada ni infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Phi-3, tag `phi3`) |
| Parametros totales | 14.659.507.200 (aproximadamente 14,7 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32K tokens segun memoria unificada (8K en equipos de 16 GB) |
| Tipos de cuantizacion | 4-bit mixta (4/6/8-bit) con calibracion Hessiana OBS, grupos afines g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Phi-3, con 14,7 mil millones de parametros en el modelo base microsoft/Phi-4-reasoning-plus. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento original, el numero de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no se reproducen en la informacion disponible.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion. Xylolabs aplica una cuantizacion mixta que combina precisiones de 4, 6 y 8 bits por capa o por bloque, calibrada mediante el metodo Hessian OBS (Optimal Brain Surgeon) para minimizar la perturbacion en la salida. Las normas, escalas y sesgos se mantienen en BF16, y los grupos de cuantizacion tienen tamano 64. El resultado se evalua con divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que permite cuantificar la perdida de fidelidad respecto al modelo original.

## Capacidades

- Generacion de texto y razonamiento explicito mediante etiquetas think antes de la respuesta final, heredado de Phi-4-reasoning-plus.
- Razonamiento multi-paso, adecuado para problemas que requieren descomposicion y verificacion intermedia.
- Generacion de codigo y resolucion de problemas matematicos, capacidades propias de la familia Phi-4-reasoning.
- Conversacion multi-turno (tag `conversational` en Hugging Face).
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para esta cuantizacion; depende de las capacidades del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Razonamiento local en Mac: ejecutar el modelo con `mlx_lm.generate` en un MacBook con 24 GB o mas para resolver problemas de logica o matematicas sin conexion a la nube, aprovechando la ventana de hasta 32K tokens.
- Prototipado de agentes de razonamiento: usar las etiquetas think para inspeccionar la cadena de razonamiento en tareas de planificacion y depuracion de pipelines, con la ventaja de que el modelo cabe en memoria unificada de consumo.
- Asistencia a la programacion en local: generar y explicar fragmentos de codigo en un entorno de desarrollo sobre Apple Silicon, manteniendo el codigo y los datos en la maquina.
- Analisis de documentos largos: procesar contratos, informes o articulos de hasta 32K tokens en equipos con 24 GB o mas de memoria unificada, resumiendo o extrayendo informacion.
- Educacion y tutoria automatizada: desplegar un tutor que muestre su razonamiento paso a paso, util para entornos sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: servir como referencia para medir el impacto de la cuantizacion 4-bit frente a la version 8-bit del mismo autor en tareas de razonamiento, usando las metricas KL y top-1 publicadas.
- Investigacion sobre fidelidad de cuantizacion: emplear el par 4-bit/8-bit de Xylolabs para estudiar como degrada la precision en tareas de razonamiento largo frente a generacion corta.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1 frente a BF16), no resultados de benchmarks de tareas como MMLU, HumanEval o GSM8K.

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 8,57 GB | 0,019656 | 93,26% | 0,011268 | 95,00% |
| Xylolabs MLX 8-bit | 15,58 GB | 0,000669 | 98,35% | 0,000452 | 98,73% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 8,6 GB; la model card indica que cabe en equipos con 16 GB de memoria unificada con contexto de 8K, y en equipos de 24 GB o mas con contexto de hasta 32K.
- GPU recomendadas: no aplica GPU dedicada; esta pensado para Apple Silicon (M-series) mediante MLX. La model card lista MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra.
- Cabe en GPU de consumo: no en el sentido tradicional (CUDA); esta orientado a memoria unificada de Apple. Para CUDA habria que buscar otra cuantizacion del modelo base.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---:|---|---|---|---|
| Xylolabs/Phi-4-reasoning-plus-MLX-4bit | 14,7 B | hasta 32K | 4-bit mixta OBS | MIT | MLX safetensors |
| Xylolabs/Phi-4-reasoning-plus-MLX-8bit | 14,7 B | hasta 32K | 8-bit | MIT | MLX safetensors |
| microsoft/Phi-4-reasoning-plus (base) | 14,7 B | no disponible | BF16 | MIT | safetensors |

No se dispone de datos de rendimiento en tareas para comparar con otras familias de modelos del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad respecto a BF16: la divergencia KL de 0,019656 y el 93,26% de acuerdo top-1 en WikiText-2 implican que aproximadamente 1 de cada 15 tokens predichos difiere del modelo original, lo que puede acumularse en cadenas de razonamiento largas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; el razonamiento explicito con etiquetas think no garantiza correccion factual.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan del modelo base.
- Limitaciones de contexto: en equipos de 16 GB el contexto se reduce a 8K tokens; el maximo de 32K requiere 24 GB o mas de memoria unificada.
- Idiomas soportados: no especificados; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero conviene revisar las condiciones del modelo base microsoft/Phi-4-reasoning-plus.
- Dependencia de plataforma: solo funciona con MLX sobre Apple Silicon; no es portable a CUDA sin reconvertir los pesos.
- Modelo con pocas descargas (64) y sin likes: no hay validacion comunitaria extensa de su calidad.
- No se confirma soporte de tool calling ni de agentes multi-paso en esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-8bit
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-4bit/blob/main/BENCHMARKS.md
