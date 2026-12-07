# Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit

## Resumen

Sophon-Realtime-4B-Flash-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo adventists-ai/Sophon-Realtime-4B-Flash, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo base es un transformer de tipo Qwen3 con 4.022.468.096 parametros (aproximadamente 4B), orientado a generacion de texto conversacional y despliegue en tiempo real. Esta version concreta no es un modelo nuevo, sino una conversion de pesos a 8 bits afines con escalas y sesgos en BF16, pensada para mantener la fidelidad numerica respecto al original en BF16.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 4B en equipos con memoria unificada de 16 GB o superior, con una ventana de contexto de 32K, manteniendo una divergencia KL muy baja frente al modelo de referencia. El autor reporta una divergencia KL media de 0,001425 en WikiText-2 y un 97,81% de coincidencia top-1, lo que la situa como una opcion de cuantizacion de alta fidelidad frente a la variante de 4 bits del mismo autor.

El modelo hereda la licencia Apache 2.0 del modelo base y se distribuye en formato safetensors con la libreria MLX. Esta pensado para desarrolladores que trabajan en macOS y necesitan un modelo conversacional de tamano medio, con contexto largo y buen compromiso entre calidad y consumo de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags del modelo base) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine con grupo g=64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3 con aproximadamente 4B parametros, segun los tags de Hugging Face. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El nombre "Realtime" y "Flash" sugiere un enfoque hacia inferencia de baja latencia, pero no se documentan detalles tecnicos al respecto.

Esta version concreta es una cuantizacion realizada por Xylolabs mediante un esquema de 8 bits afines con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16. La model card menciona que la calibracion de la variante de 4 bits del mismo autor emplea OBS basado en Hessiano, pero no especifica si la variante de 8 bits usa el mismo metodo de calibracion o una cuantizacion directa. El proceso de evaluacion compara la divergencia KL y la coincidencia top-1 frente a la referencia en BF16 sobre WikiText-2 y prosa reservada.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el pipeline declarado (text-generation) y la etiqueta conversational.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3, aunque no se detallan en la informacion disponible.
- Ventana de contexto de 32K tokens, adecuada para conversaciones largas y documentos extensos.
- Ejecucion optimizada en Apple Silicon mediante MLX, con soporte para generacion por linea de comandos con mlx_lm.generate.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas soportados.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede gestionar dialogos multi-turno con hasta 32K tokens de contexto en equipos con 16 GB de memoria unificada, lo que permite mantener historiales largos sin salir del dispositivo.
- Prototipado de aplicaciones de texto en Apple Silicon: gracias a MLX y a la cuantizacion de 8 bits, un desarrollador puede iterar rapidamente en un MacBook sin necesidad de GPU dedicada.
- Procesamiento de documentos largos: con 32K de contexto, es adecuado para resumir o extraer informacion de articulos, informes o transcripciones que no caben en modelos con ventanas de 4K u 8K.
- Generacion de texto en herramientas de escritorio: integrable en editores o asistentes de escritura nativos de macOS mediante la libreria MLX.
- Evaluacion comparativa de cuantizaciones: sirve como referencia de alta fidelidad (8 bits) frente a la variante de 4 bits, util para estudiar el impacto de la cuantizacion en la calidad.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente en el dispositivo, evita enviar datos a servicios en la nube, adecuado para borradores confidenciales o contenido interno.
- Base para ajuste fino o destilacion: al ser Apache 2.0 y estar en safetensors, puede servir como punto de partida para experimentos posteriores, aunque no se documenta soporte oficial de entrenamiento.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos disponibles:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,27 GB | 0,001425 | 97,81% | 0,001437 | 98,25% |
| Xylolabs MLX 4-bit (OBS) | 2,32 GB | 0,05029713 | 88,89% | 0,05597717 | 89,49% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: aproximadamente 4,27 GB para los pesos en 8 bits; en la practica, la model card indica que cabe en equipos con 16 GB de memoria unificada con contexto de 32K.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada de 16 GB o superior. La model card lista MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 y 256 GB.
- Cabe en GPU consumer: si, en equipos Apple Silicon de gama consumer con al menos 16 GB de memoria unificada. No se documenta soporte para GPU NVIDIA o AMD en esta version (formato MLX).
- Opciones de despliegue: MLX (mlx_lm.generate). No se mencionan vLLM, llama.cpp, Ollama o TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sophon-Realtime-4B-Flash-MLX-8bit | ~4B | 32K | 8-bit MLX | Apache 2.0 | Hugging Face |
| Sophon-Realtime-4B-Flash-MLX-4bit | ~4B | 32K | 4-bit MLX (OBS) | Apache 2.0 | Hugging Face |
| Sophon-Realtime-4B-Flash (base) | ~4B | no disponible | BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de informacion sobre modelos alternativos de la misma categoria en la documentacion proporcionada. No se dispone de datos de rendimiento en tareas que permitan comparar con otras familias de 4B.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; se recomienda evaluar el comportamiento en dominios sensibles antes de usarlo en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo generativo de 4B, es esperable un riesgo no despreciable en tareas factuales.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento adecuado fuera del ingles o de los idiomas vistos durante el entrenamiento del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir correctamente; conviene revisar la licencia del modelo base por si hubiera terminos adicionales.
- Dependencia de Apple Silicon: el formato MLX limita el despliegue a hardware Apple; no es directamente portable a CUDA sin conversion.
- La cuantizacion de 8 bits introduce una divergencia pequena pero no nula (KL ~0,0014); para aplicaciones de altisima precision puede ser preferible el modelo en BF16.
- No se documentan tecnicas de seguridad, filtros de contenido ni moderacion; el desarrollador debe implementarlas por su cuenta.
- El modelo base tiene solo 4B parametros; para tareas de razonamiento complejo o codigo de alta dificultad puede quedar por debajo de modelos de mayor tamano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Variante de 4 bits del mismo autor: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md
