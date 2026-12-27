# Xylolabs/Qwen3-4B-Base-MLX-8bit

## Resumen

Xylolabs/Qwen3-4B-Base-MLX-8bit es una cuantizacion en 8 bits, en formato MLX, del modelo base Qwen/Qwen3-4B-Base. La publica el usuario Xylolabs y esta pensada para ejecutarse con la libreria `mlx-lm` sobre el framework MLX de Apple, orientado a hardware Apple silicon con memoria unificada. El modelo conserva la licencia Apache-2.0 del original y se distribuye como pesos safetensors cuantizados.

El modelo resuelve el problema de ejecutar un transformer de 4.000 millones de parametros en equipos Apple sin GPU dedicada, manteniendo una fidelidad numerica muy alta respecto a la referencia BF16: la divergencia KL en WikiText-2 es de 0,001638 y la coincidencia top-1 es del 97,18 %. Frente a la variante de 4 bits del mismo autor (2,48 GB), la de 8 bits ocupa 4,27 GB pero reduce la perdida de fidelidad en mas de un orden de magnitud.

Es relevante ahora porque permite desplegar generacion de texto local en Mac con contexto de hasta 32.000 tokens, con una degradacion minima respecto al modelo original y sin necesidad de infraestructura cloud. Al tratarse de un modelo base, no incorpora ajuste por instrucciones ni formato conversacional nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3) |
| Parametros totales | aproximadamente 4.000 millones (modelo base Qwen3-4B-Base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.000 tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cuantizados para MLX) |

Datos adicionales del repositorio: tamano de 4,3 GB, libreria `mlx`, pipeline `text-generation`, 306 descargas y 0 likes en el momento de la consulta. El autor indica que el recuento de parametros no esta verificado y que no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Arquitectura y entrenamiento

El modelo es una cuantizacion a 8 bits de Qwen/Qwen3-4B-Base, un transformer de aproximadamente 4.000 millones de parametros. La cuantizacion se ha realizado con herramientas del ecosistema MLX para su ejecucion en Apple silicon, y los pesos resultantes se cargan con `mlx-lm`. La model card no detalla el metodo exacto de cuantizacion (por ejemplo, si se aplica cuantizacion por grupos o solo de pesos lineales), ni el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original Qwen3-4B-Base y no se reproducen en esta ficha porque no aparecen en la informacion proporcionada.

La innovacion destacable es la fidelidad de la cuantizacion: frente a la referencia BF16, la variante de 8 bits alcanza una coincidencia top-1 del 97,18 % en WikiText-2 y del 97,52 % en un conjunto held-out, con una KL de 0,001638 y 0,001325 respectivamente. La variante de 4 bits del mismo autor baja al 91,70 % y 93,04 % de top-1, lo que muestra que la cuantizacion a 8 bits es la opcion recomendada cuando se prioriza la precision. La model card incluye un CSV completo (`accuracy-by-size.csv`) y un `BENCHMARKS.md` con comparativas frente a rivales, aunque los resultados de esos rivales no se detallan en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva sin ajuste por instrucciones (modelo base): completa textos, responde a continuaciones y sirve de punto de partida para fine-tuning.
- Contexto de 32.000 tokens, adecuado para documentos largos y tareas de few-shot con muchos ejemplos.
- Capacidades multilingues: no disponibles en la informacion proporcionada (los idiomas del modelo no se listan).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada; al ser un modelo base, no incluye plantillas de chat ni entrenamiento especifico para agentes.
- Razonamiento y codigo: no se documentan capacidades especificas en la model card; dependen del modelo base Qwen3-4B-Base.
- Modo thinking y etiquetas think: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles (modelo solo de texto).

## Casos de uso

- Inferencia local en Mac: ejecutar generacion de texto directamente con `mlx-lm` en equipos Apple silicon con memoria unificada, sin GPU dedicada ni servicios cloud, gracias a los 4,3 GB de pesos en 8 bits.
- Fine-tuning posterior: usar los pesos cuantizados como base para adaptaciones especificas de dominio (por ejemplo, clasificacion de tickets o generacion de resumenes) cuando se necesita un punto de partida ligero y con licencia permisiva.
- Procesamiento de documentos largos: aprovechar la ventana de 32.000 tokens para tareas de extraccion, resumen o continuacion sobre contratos, informes o articulos extensos en un solo paso.
- Prototipado de aplicaciones de texto: validar pipelines de generacion en local antes de migrar a un modelo ajustado por instrucciones o a un despliegue en servidor, con la ventaja de que la fidelidad respecto al BF16 es superior al 97 % en top-1.
- Investigacion en cuantizacion: emplear la variante de 8 bits como referencia de alta fidelidad frente a la de 4 bits del mismo autor, con las metricas KL y top-1 ya publicadas en la model card.
- Generacion asistida de codigo o texto tecnico como modelo base: completar fragmentos o continuar secuencias en entornos controlados, siempre que se proporcione el contexto y el formato adecuados, ya que no hay ajuste por instrucciones.
- Evaluacion comparativa de hardware Apple: medir throughput y latencia en distintos chip de Apple silicon usando los tamanos y contextos documentados en la tabla de hardware.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,27 GB | 0,001638 | 97,18 % | 0,001325 | 97,52 % |
| Xylolabs MLX 4-bit | 2,48 GB | 0,024561 | 91,70 % | 0,019352 | 93,04 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a `BENCHMARKS.md` y a `accuracy-by-size.csv` para comparativas ampliadas, pero su contenido no se incluye en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan 4,27 GB en 8 bits; con la cache KV para 32.000 tokens la memoria total sera mayor, pero el valor exacto no esta disponible en la informacion proporcionada.
- Hardware objetivo: Apple silicon con memoria unificada. La model card lista configuraciones de 128 GB, 256 GB y 512 GB de memoria unificada, todas ejecutando la variante de 8 bits con contexto de 32K.
- Compatibilidad con consumer GPU: no disponible; el formato MLX esta orientado a Apple silicon y no se documenta soporte para GPU NVIDIA o AMD.
- Opciones de despliegue: `mlx-lm` (libreria oficial indicada en la model card). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-MLX-8bit | aproximadamente 4.000 millones | 32K | MLX, 8 bits, safetensors | Apache-2.0 | Hugging Face, 306 descargas |
| Xylolabs/Qwen3-4B-Base-MLX-4bit | aproximadamente 4.000 millones | no disponible en la informacion | MLX, 4 bits | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base | aproximadamente 4.000 millones | no disponible en la informacion | BF16 (original) | Apache-2.0 | Hugging Face |

La variante de 8 bits se posiciona entre el modelo original en BF16 (mayor fidelidad y mayor tamano) y la variante de 4 bits (menor tamano, 2,48 GB, pero con top-1 del 91,70 % frente al 97,18 % de la de 8 bits). No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no esta ajustado por instrucciones ni incluye plantilla de chat, por lo que puede no seguir ordenes de forma fiable sin fine-tuning o prompting adecuado.
- Riesgo de alucinacion: al ser un modelo de 4.000 millones de parametros sin ajuste conversacional, la generacion de hechos puede ser imprecisa; no se han publicado evaluaciones de factualidad.
- Restriccion de plataforma: los pesos estan en formato MLX y requieren Apple silicon y `mlx-lm`; no se documenta su uso en GPU NVIDIA u otras plataformas.
- Idiomas: la informacion proporcionada no lista los idiomas soportados, por lo que no puede garantizarse cobertura multilingue fuera de los idiomas del modelo base.
- Cuantizacion: aunque la fidelidad es alta (top-1 superior al 97 %), existe una perdida residual frente al BF16 que puede afectar a tareas sensibles a la precision numerica.
- Licencia: Apache-2.0 permite uso comercial, pero deben respetarse las condiciones de atribucion; los cambios respecto al modelo base se listan en el fichero `NOTICE` del repositorio.
- Recuento de parametros no verificado: el autor advierte de que no debe inferirse el tamano de pesos ni la VRAM a partir del recuento de parametros del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante de 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-base-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de metricas citados en la model card: `accuracy-by-size.csv` y `BENCHMARKS.md` (en el repositorio del modelo)
