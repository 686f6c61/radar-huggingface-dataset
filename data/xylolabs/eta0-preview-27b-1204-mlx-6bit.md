# Xylolabs/ETA0-preview-27B-1204-MLX-6bit

## Resumen

ETA0-preview-27B-1204-MLX-6bit es la cuantizacion MLX en 6 bits, realizada por Xylolabs, del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204. Se trata de un modelo de generacion de texto a partir de imagen y texto (pipeline `image-text-to-text`), derivado de Qwen3.8-27B mediante un proceso de entrenamiento continuado, y distribuido en el formato nativo de MLX para ejecucion eficiente en hardware de Apple y, segun el autor, tambien mediante la compilacion CUDA de MLX en GPU NVIDIA.

El valor de esta variante concreta esta en la cuantizacion: Xylolabs aplico OBS/GPTQ para reducir los pesos a 6 bits, manteniendo las 333 decenas de la torre de vision `qwen3_5_vision` (27 capas) en BF16 sin perdida. El resultado ocupa 23,419 GB en disco, frente a los pesos BF16 originales, y segun la evaluacion del autor conserva un 97,98 % de acuerdo top-1 con la referencia BF16 en WikiText-2 y un 96,24 % en un conjunto de chat, con una divergencia KL media muy baja (0,001779 y 0,057379 respectivamente).

Es relevante ahora porque el modelo base incorpora un contexto configurado de 262.144 tokens, capacidades de tool calling en XML y entrenamiento adicional especifico para ese proposito (1.575 pasos sobre el checkpoint step6000 original), lo que lo orienta a casos de uso de agentes y conversaciones largas. La ficha describe tanto la variante cuantizada como las caracteristicas heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal condicional (`Qwen3_5ForConditionalGeneration`); torre de vision `qwen3_5_vision` de 27 capas |
| Parametros totales | 27B (según el nombre del modelo; recuento sin verificar, no inferir tamano de pesos del mismo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (limite configurado; no evaluado en todas las longitudes) |
| Tipos de cuantizacion | MLX 6-bit (pesos OBS/GPTQ); vision `qwen3_5_vision` en BF16 sin perdida |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (repo de 23,4 GB; 23,419 GB según el informe de precision del autor) |

## Arquitectura y entrenamiento

El modelo es una exportacion BF16 completa del checkpoint `hf-step-0001575`, que continua el entrenamiento del checkpoint `step6000` del modelo ETA0-preview-27B durante 1.575 pasos adicionales con datos de entrenamiento de tool calling en XML. Estructuralmente es un modelo condicional de generacion de texto a partir de imagen y texto, con configuracion `Qwen3_5ForConditionalGeneration` registrada con Transformers 5.12.1 y una torre de vision con 27 capas (`qwen3_5_vision`). El modelo base declara ser un derivado fine-tuneado de Qwen3.8-27B a traves de ETA0-preview-27B, con los pesos modificados mediante el entrenamiento adicional.

La version aqui descrita es una cuantizacion MLX de 6 bits producida por Xylolabs mediante pesos cuantizados OBS/GPTQ. La innovacion tecnica diferencial no esta en la arquitectura, sino en la conservacion selectiva: todas las 333 decenas de la torre de vision se mantienen en BF16 sin perdida (lossless), de modo que la cuantizacion afecta solo a las capas de lenguaje. El autor publica tablas de precision comparando contra la referencia BF16 mediante divergencia KL y acuerdo top-1, confirmando que el quiantizado 6-bit es practicamente apto para reproduccion de comportamiento. No se dispone de informacion sobre la composicion del dataset de entrenamiento (tamano en tokens, mezcla de datos, etapas de RLHF o DPO) mas alla de la mencion del entrenamiento adicional con datos de tool calling en XML.

## Capacidades

- Generacion de texto y conversacion multi-turno (`conversational`) a partir de entradas de imagen y texto.
- Razonamiento multimodal: la torre `qwen3_5_vision` permite procesar imagenes junto con instrucciones textuales.
- Tool calling / function calling en formato XML, reforzado especificamente mediante 1.575 pasos de entrenamiento adicional con datos de tool calling.
- Modo "thinking": el autor indica que "the model thinks before it answers", por lo que requiere `--max-tokens` explicito en `mlx-lm` (sin el, se limita a 100 tokens).
- Capacidades de agente y razonamiento multi-paso, segun el entrenamiento de tool calling y el contexto de 262.144 tokens.
- Capacidades multilingues: no disponible (el campo de idiomas no esta especificado).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un contexto configurado de hasta 262.144 tokens, lo que permite mantener el historial completo de una sesion y consultar imagenes enviadas por el usuario (capturas de pantalla, recibos, formularios).
- Agentes que invocan herramientas: el entrenamiento adicional especifico en tool calling en XML lo hace adecuado para agentes que deban formatear llamadas a funciones de forma estructurada, por ejemplo en orquestadores de herramientas o integraciones con APIs.
- Extraccion de informacion de documentos e imagenes: al aceptar imagen y texto, sirve para tareas de lectura de capturas, formularios y documentos visuales combinados con preguntas en lenguaje natural.
- Generacion de codigo asistida por contexto visual: pueden incluirse diagramas de arquitectura o capturas de errores junto con el prompt para que el modelo proponga codigo o correcciones.
- Razonamiento matematico: el modo "thinking" y el entrenamiento base permiten resolver problemas aritmeticos paso a paso (el inicio rapido del autor incluye un problema de calculo de tiempo de viaje).
- Asistente local en Apple Silicon: al ser MLX 6-bit, el modelo puede ejecutarse en Mac mediante `mlx-lm`, permitiendo despliegue local para prototipos y privacidad de datos sin servidor externo.
- Pipelines conversacionales de investigacion: el acuerdo top-1 del 97,98 % con BF16 en WikiText-2 y del 96,24 % en chat permite sustituir la referencia BF16 por una version de menor huella en estudios donde la fidelidad aproximada es aceptable.

## Benchmarks y rendimiento

Resultados de precision medidos por el autor contra la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 6-bit (esta) | 23.419 GB | 0.001779 | 97.98 % | 0.057379 | 96.24 % | 0.002524 | 98.19 % | 33/33, 6/7 | XML tool-call OK |
| MLX 3-bit | 14.573 GB | 0.060999 | 89.34 % | 0.409673 | 85.56 % | 0.093208 | 88.63 % | 32/33, 7/7 | por debajo de 4,5 bits por peso; para uso con memoria limitada |
| MLX 4-bit | 17.382 GB | 0.016096 | 94.54 % | 0.216285 | 91.34 % | 0.027406 | 93.90 % | 32/33, 7/7 | - |
| MLX 8-bit | 29.704 GB | 0.000521 | 98.47 % | 0.033274 | 97.48 % | 0.000532 | 98.68 % | 33/33, 6/7 | - |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Tamano de pesos: 23,419 GB en disco para la version 6-bit (el repo ocupa 23,4 GB). La version BF16 original es mas grande y no se especifica su tamano exacto en la informacion disponible.
- VRAM estimada para inferencia: el autor no indica una cifra concreta; como referencia de minimo seria necesario albergar los 23,419 GB de pesos mas el KV cache, que con 262.144 tokens de contexto es significativo (no disponible el valor exacto).
- GPU recomendadas: el autor indica que la version 3-bit se ejecuto con la compilacion CUDA de MLX 0.33.0 sobre una NVIDIA H200. No se especifican pruebas de la version 6-bit en GPU concretas.
- Cabe en GPU de consumo: no disponible. No se indica compatibilidad ni pruebas con RTX 4090 ni modelos equivalentes; por el tamano de pesos, la 6-bit necesitaria al menos ~24 GB de memoria sin contar el KV cache.
- Despliegue: `mlx-lm` (puesto a prueba con 0.32.2 segun el inicio rapido); MLX con backend CUDA 0.33.0 en NVIDIA. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles. El autor advierte que sin `--max-tokens`, `mlx-lm` detiene la generacion en 100 tokens; el inicio rapido usa 2048.

## Comparativa con modelos similares

Comparativa con las otras cuantizaciones del mismo modelo base (datos del propio autor):

| Modelo | Tamano | WikiText-2 top-1 | Chat top-1 | Held-out top-1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| ETA0-preview-27B-1204 MLX 6-bit | 23.419 GB | 97.98 % | 96.24 % | 98.19 % | Apache-2.0 | Hugging Face y Model Zoo |
| ETA0-preview-27B-1204 MLX 4-bit | 17.382 GB | 94.54 % | 91.34 % | 93.90 % | Apache-2.0 | Hugging Face |
| ETA0-preview-27B-1204 MLX 8-bit | 29.704 GB | 98.47 % | 97.48 % | 98.68 % | Apache-2.0 | Hugging Face |
| ETA0-preview-27B-1204 MLX 3-bit | 14.573 GB | 89.34 % | 85.56 % | 88.63 % | Apache-2.0 | Hugging Face |
| ETA0-preview-27B-1204 (BF16, base) | no disponible | referencia | referencia | referencia | Apache-2.0 | Hugging Face |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. No se documentan sesgos en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; el autor no publica evaluaciones de veracidad.
- La cuantizacion introduce perdida de precision respecto al BF16: 6-bit queda en un 97,98 % de acuerdo top-1 en WikiText-2 y 96,24 % en chat, aunque el tool calling XML se mantuan correcto.
- Las 333 decenas de la torre de vision `qwen3_5_vision` se conservan en BF16, por lo que el ahorro de memoria proviene solo de las capas de lenguaje; esto implica que la vision no se cuantiza.
- El limite de contexto de 262.144 tokens es solo una configuracion; el autor advierte explicitamente que no constituye una evaluacion del comportamiento a todas las longitudes y que la capacidad real depende del runtime, la memoria disponible y los ajustes de despliegue.
- Es un modelo de entrenamiento continuado: el autor advierte que las puntuaciones del checkpoint step6000 original no deben atribuirse a este checkpoint sin una evaluacion separada.
- Requiere usar la plantilla de chat y la configuracion de procesador suministradas para formatear las peticiones.
- El modelo "piensa antes de responder", lo que consume tokens adicionales; sin configurar `--max-tokens`, `mlx-lm` corta a los 100 tokens.
- Licencia Apache-2.0 con aviso de que los pesos han sido modificados mediante entrenamiento adicional; se incluye el `LICENSE` heredado.
- El campo de idiomas no esta especificado, por lo que el soporte multilingue no esta verificado.
- El modelo es una vista previa ("preview") y no una version final.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-6bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- Modelo original step6000: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-3bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/eta0-preview-27b-1204-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe de benchmarks: ./BENCHMARKS.md (dentro del repositorio)
