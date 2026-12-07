# Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit

## Resumen

Qwen3-VL-4B-Instruct-MLX-4bit es una cuantizacion en 4 bits del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo base resuelve tareas de generacion de texto y comprension de imagenes con un tamano de 4.022 millones de parametros, lo que lo situa en el rango de modelos pequenos desplegables en hardware de consumo. Esta version cuantizada reduce el peso del repositorio a 2,3 GB, frente a los 4,27 GB de la variante de 8 bits del mismo autor.

La relevancia de esta publicacion reside en la combinacion de cuantizacion mixta afin con calibracion Hessian OBS y evaluacion de divergencia KL frente a la referencia BF16, lo que permite estimar la perdida de fidelidad de forma cuantitativa antes de desplegar. El autor reporta una concordancia top-1 del 87,96% en WikiText-2 y del 89,54% en prosa reservada, con una divergencia KL media de aproximadamente 0,057 y 0,052 respectivamente.

La licencia Apache 2.0 del modelo base se mantiene, y el formato de pesos es safetensors en el ecosistema MLX. El modelo esta pensado para inferencia local en Mac con memoria unificada desde 16 GB, con una ventana de contexto declarada de 32K tokens en la tabla de hardware del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3-VL); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens segun la tabla de hardware del autor |
| Tipos de cuantizacion | 4 bits mixta (4/6/8 bits, affine con grupo g=64, normas/escalas/sesgos en BF16); existe variante de 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct pertenece a la familia Qwen3-VL, orientada a generacion de texto y comprension visual. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si se aplicaron fases de RLHF o DPO; estos datos deben consultarse en la model card del modelo base. La arquitectura interna (atencion, capas, estrategia multimodal) tampoco se describe en la informacion disponible.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: se aplica una calibracion Hessian OBS (Optimal Brain Surgeon) con precision mixta de 4, 6 y 8 bits y cuantizacion afin por grupos de 64, manteniendo normas, escalas y sesgos en BF16. El autor evalua la fidelidad mediante divergencia KL y concordancia top-1 contra la referencia BF16 sobre WikiText-2 y un corpus de prosa reservado, lo que permite cuantificar la degradacion introducida por la cuantizacion.

## Capacidades

- Generacion de texto conversacional en formato instruct, segun el pipeline declarado (text-generation).
- Comprension de imagenes y texto, heredada del modelo base Qwen3-VL (vision-lenguaje).
- Razonamiento multi-turno en conversaciones, con ventana de contexto de 32K tokens.
- Capacidades multilingues: no disponible el detalle de idiomas en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno con hasta 32K tokens de contexto, adecuado para prototipos y uso personal en equipos con 16 GB o mas de memoria unificada.
- Descripcion y analisis de imagenes en local: al heredar la naturaleza vision-lenguaje del modelo base, permite tareas de captioning o respuesta a preguntas sobre imagenes sin enviar datos a la nube.
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir o extraer informacion de textos extensos en un unico pase.
- Desarrollo y pruebas de aplicaciones MLX: sirve como modelo de referencia para validar pipelines de inferencia en Apple Silicon antes de escalar a variantes de mayor precision.
- Educacion y prototipado: su tamano de 2,3 GB y su licencia Apache 2.0 facilitan su uso en entornos academicos y demos sin coste de licencia.
- Evaluacion de cuantizacion: util para investigadores que quieran reproducir las metricas de divergencia KL y concordancia top-1 reportadas y comparar estrategias de cuantizacion.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval):

| Metrica | MLX 4-bit | MLX 8-bit |
|---|---:|---:|
| Tamano | 2,32 GB | 4,27 GB |
| WikiText-2 KL | 0,057746 | 0,001803 |
| WikiText-2 top-1 | 87,96% | 97,83% |
| Held-out KL | 0,051659 | 0,001875 |
| Held-out top-1 | 89,54% | 98,05% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB en MacBook Air o Mac mini para la variante de 4 bits con 32K de contexto.
- Equipos soportados segun el autor: MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra con 24, 36, 48, 64, 128 o 256 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta orientado a Apple Silicon.
- Despliegue: libreria MLX, con el comando `mlx_lm.generate --model Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit --prompt "Hello"`.
- vLLM, llama.cpp, Ollama o TGI: no disponibles para este formato segun la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Formato |
|---|---|---:|---:|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit | 4B | 32K | 2,32 GB | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit | 4B | 32K | 4,27 GB | Apache 2.0 | MLX safetensors |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4B | no disponible | no disponible | Apache 2.0 | safetensors |

La comparativa se limita a las variantes del mismo autor y al modelo base; no se dispone de datos de rendimiento de tareas para comparar con otras familias.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce degradacion medible: concordancia top-1 del 87,96% en WikiText-2 frente al 97,83% de la variante de 8 bits.
- El modelo esta empaquetado exclusivamente para MLX; no es directamente utilizable en ecosistemas CUDA, vLLM o llama.cpp sin conversion adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en la informacion proporcionada.
- Sesgos conocidos: no disponibles en la informacion proporcionada; deben consultarse en la model card del modelo base.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue mas alla de lo que declare Qwen.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- La fecha de creacion del repositorio (2026-12-03) y el bajo numero de descargas (71) sugieren poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Variante de 8 bits: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio del autor (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit/blob/main/BENCHMARKS.md
