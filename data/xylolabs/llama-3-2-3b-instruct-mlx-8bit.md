# Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit

## Resumen
Llama-3.2-3B-Instruct-MLX-8bit es una cuantizacion a 8 bits de los pesos oficiales de Llama 3.2 3B Instruct publicada por Xylolabs, lista para la libreria `mlx-lm` en Apple Silicon. El modelo base, desarrollado por Meta, pertenece a la familia Llama 3.2 Instruct, un transformer denso de 3B parametros orientado a generacion de texto y conversacion con capacidad de seguimiento de instrucciones. Xylolabs no reentrena el modelo: convierte y cuantiza los pesos en formato MLX con 8 bits de precision por peso.

El problema que resuelve es ejecutar un modelo instructivo de 3B en equipos Mac con memoria unificada, manteniendo un alto grado de fidelidad respecto a BF16. Segun la model card, los pesos ocupan 3.414 GB y caben junto con una ventana de 32K tokens en 16 GB de memoria unificada. La cuantizacion a 8 bits alcanza una concordancia media Top-1 del 98,2% con BF16 y una divergencia KL media de 0,0015 en WikiText-2, chat y prosa reservada.

Es relevante para desarrolladores que quieran desplegar en local, sobre hardware Apple, un modelo conversacional pequeno (pipeline `text-generation`) sin depender de GPU dedicadas, con la opcion de bajar a variantes de 6, 4 o 3 bits de la misma familia cuando la memoria sea escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Llama 3.2), pesos convertidos a MLX |
| Parametros totales | 3B (según el modelo base Llama 3.2 3B Instruct; el recuento de la ficha no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K tokens (indicado para la configuracion que cabe en 16 GB) |
| Tipos de cuantizacion | 8 bits (esta ficha); familia Xylolabs tambien ofrece 6, 4 y 3 bits |
| Idiomas soportados | No disponibles (heredados del modelo base) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors en layout MLX (repositorio de 3.4 GB; fichero de pesos de 3.414 GB) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion post-entrenamiento de Llama 3.2 3B Instruct, un transformer denso decoder-only con atencion causal estandar de la familia Llama 3.2. Xylolabs aplica conversion a MLX y cuantizacion a 8 bits de los pesos sobre el checkpoint oficial `meta-llama/Llama-3.2-3B-Instruct`; no se documenta reentrenamiento, ajuste fino ni cambios en los datos de entrenamiento originales. La model card no detalla el numero de tokens vistos durante el preentrenamiento ni la composicion del dataset del modelo base, como tampoco si se emplearon RLHF o DPO.

La innovacion practica de esta version es la fidelidad de la cuantizacion medida frente a BF16. La model card reporta 98,2% de concordancia media Top-1 y una KL media de 0,0015, frente al 97,4% y 0,0025 de la variante 6 bits, 89,5% y 0,0433 de la 4 bits y 84,8% y 0,1044 de la 3 bits. Las diferencias se evaluan generando un token distinto en aproximadamente 1 de cada 55 pasos respecto al modelo BF16. Las cifras se miden sobre WikiText-2, datos de chat y prosa reservada.

## Capacidades
- Generacion de texto y conversacion multi-turno con seguimiento de instrucciones (variante Instruct del modelo base).
- Razonamiento, matematicas y generacion de codigo basicos propios de un modelo de 3B; no hay evaluaciones publicadas especificas en la informacion disponible.
- Capacidad de completar tareas orientadas a chat gracias al ajuste instructivo de Llama 3.2.
- Multilingue segun las capacidades del modelo base de Meta; la model card de esta cuantizacion no lista idiomas concretos.
- Sin soporte documentado de vision, audio, tool calling ni capacidades de agente en la informacion disponible.
- Ejecucion nativa en Apple Silicon mediante `mlx-lm` (libreria MLX).

## Casos de uso
- Asistente local en Mac: ejecutar un chatbot instructivo en equipos con 16 GB de memoria unificada usando 3.4 GB para pesos y espacio restante para la ventana de 32K, sin GPU dedicada.
- Prototipado de aplicaciones conversacionales en desarrollo: validar prompts y flujos de chat en local con `mlx_lm.generate` antes de desplegar en infraestructura mayor.
- Clasificacion y resumen de documentos largos en local: la ventana de 32K permite procesar articulos, informes o hilos completos en una sola peticion.
- Redaccion asistida offline: generar borradores de correos, notas o documentacion tecnica en entornos sin conexion, priorizando privacidad al no salir los datos del equipo.
- Base para ajuste fino incremental (LoRA/QLoRA) en MLX: usar los pesos a 8 bits como punto de partida para adaptar el modelo a un dominio concreto en hardware Apple.
- Evaluacion de cuantizacion: comparar la calidad a 3, 4, 6 y 8 bits de la misma familia para elegir el equilibrio entre memoria y fidelidad en una aplicacion dada.
- Inferencia de bajo consumo en portatiles: desplegar un modelo generativo en MacBook para tareas de autocompletado o asistencia ligera sin depender de servicios en la nube.

## Benchmarks y rendimiento
La model card publica metricas de fidelidad de cuantizacion frente a BF16 (KL media y concordancia Top-1), no benchmarks de tarea como MMLU o HumanEval.

| Variante | Tamano (GB) | KL media | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs 3-bit | 1,680 | 0,1044 | 84,8% |
| Xylolabs 4-bit | 1,850 | 0,0433 | 89,5% |
| Xylolabs 6-bit | 2,766 | 0,0025 | 97,4% |
| Xylolabs 8-bit | 3,414 | 0,0015 | 98,2% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- Memoria: los pesos de 8 bits ocupan 3.414 GB; la model card indica que caben con 32K de contexto en 16 GB de memoria unificada.
- Hardware: disenado para Apple Silicon con `mlx-lm`; no se especifican GPU NVIDIA ni AMD.
- Cabe en equipos Apple con 16 GB o mas de memoria unificada; no hay datos sobre ejecucion en tarjetas graficas de consumo tipo RTX 4090 con este formato.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit --prompt "Hello"`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión / tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct-MLX-8bit | 3B | 32K | 8 bits, 3.414 GB | Llama 3.2 Community License | Hugging Face, MLX |
| Xylolabs Llama-3.2-3B-Instruct-MLX-4bit | 3B | No disponible | 4 bits, 1.850 GB | Llama 3.2 Community License | Hugging Face, MLX |
| Xylolabs Llama-3.2-3B-Instruct-MLX-3bit | 3B | No disponible | 3 bits, 1.680 GB | Llama 3.2 Community License | Hugging Face, MLX |
| meta-llama/Llama-3.2-3B-Instruct | 3B | Segun model card oficial | BF16 | Llama 3.2 Community License | Hugging Face |

La comparativa fundamental es entre las propias variantes de Xylolabs y el modelo BF16 original: a costa de 1.7–2.8 GB de memoria se reduce la fidelidad; la 8 bits es la mas cercana al checkpoint original (98,2% Top-1). No hay datos de benchmarks de tarea para comparar contra modelos de otros desarrolladores.

## Limitaciones y advertencias
- La cuantizacion a 8 bits introduce una divergencia de aproximadamente 0,0015 de KL media respecto a BF16, con un 1,8% de tokens distintos en generacion; puede afectar a tareas sensibles a la precision.
- Riesgo de alucinacion y sesgo propio del modelo base Llama 3.2 3B; no se documenta mitigacion adicional en esta cuantizacion.
- La model card no detalla los idiomas soportados ni el comportamiento fuera del ingles; la calidad multilingue de un 3B es limitada.
- Uso comercial permitido sujeto a la Llama 3.2 Community License y a la Acceptable Use Policy de Meta, con los requisitos de atribucion y las restricciones que impone licencia.
- Este repositorio es especifico para Apple Silicon y `mlx-lm`; no es directamente utilizable en ecosistemas basados en CUDA, GGUF o transformers sin conversion.
- El recuento de parametros de la ficha de Hugging Face esta sin verificar; no debe usarse para estimar VRAM o tamano de pesos.
- La informacion publicada no incluye latencia, throughput ni resultados de benchmarks de tarea, por lo que el rendimiento real en produccion debe medirse.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-mlx-8bit/
- Variante 3-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit
- Repositorio de codigo Xylolabs Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
