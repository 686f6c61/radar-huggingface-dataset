# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (framework MLX) del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, desarrollado originalmente por NVIDIA. La cuantizacion la publica Xylolabs, que aplica cuantizacion afin de 8 bits con grupo de 64 y mantiene normas, escalas y sesgos en BF16. El modelo base pertenece a la familia Nemotron 3 en su variante Nano, con una arquitectura hibrida denominada nemotron_h y un total de 31.577.935.872 parametros (unos 31,6 mil millones).

El modelo resuelve el problema de desplegar un modelo de ~30 mil millones de parametros en equipos con memoria unificada de Apple Silicon, donde el peso en BF16 resultaria excesivamente grande. Gracias a la cuantizacion en 8 bits, el repositorio ocupa 33,6 GB y puede ejecutarse en MacBook Pro o Mac Studio con 48 GB de memoria unificada en adelante. La variante 8 bits mantiene una divergencia KL media de 0,016924 frente a la referencia BF16 en WikiText-2, con un 95,45 % de acuerdo en el token top-1, lo que la hace adecuada cuando se prioriza la fidelidad al modelo original sobre el ahorro de memoria.

Es relevante ahora porque permite a desarrolladores e investigadores ejecutar localmente un modelo de gran tamano en hardware de consumo profesional (Mac), sin depender de GPUs dedicadas ni de servicios en la nube, manteniendo una calidad muy cercana al original en BF16. La ficha se centra en la variante cuantizada MLX 8-bit, cuyos datos tecnicos proceden de la model card del autor de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (hibrida, segun tag del repositorio); detalles internos no disponibles |
| Parametros totales | 31.577.935.872 (~31,6 mil millones) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3 mil millones activos, pero no se confirma en la informacion) |
| Longitud de contexto | hasta 32K en configuraciones de 64 GB o mas; 8K en 48 GB (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 8-bit affine, grupo g=64, normas/escalas/sesgos en BF16; existe variante 4-bit OBS mixta (4/6/8 bits) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; consultar terminos de NVIDIA) |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base es nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, etiquetado con la arquitectura nemotron_h, que segun la nomenclatura del repositorio corresponde a una arquitectura hibrida propia de la familia Nemotron 3. No se dispone en la informacion proporcionada de detalles sobre la composicion exacta de capas (atencion, estado espacio-temporal u otras), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion publicada por Xylolabs aplica cuantizacion afin de 8 bits con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16. El autor menciona el uso de calibracion Hessian OBS en la variante 4-bit, pero para la variante 8-bit solo se documenta la configuracion afin. La evaluacion de fidelidad se realiza comparando la divergencia KL media y el acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada.

## Capacidades

- Generacion de texto y conversacion (pipeline text-generation, tag conversational).
- Razonamiento y respuesta multi-turno, segun el proposito declarado del modelo base.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking, vision o audio: no disponible en la informacion.
- Ejecucion local en Apple Silicon mediante MLX.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno en un MacBook Pro o Mac Studio con 48-64 GB de memoria unificada, sin conexion a servicios externos, lo que resulta util para prototipos y entornos con requisitos de privacidad.
- Evaluacion de modelos en investigacion: investigadores pueden comparar el comportamiento del modelo cuantizado frente al BF16 usando las metricas de divergencia KL y acuerdo top-1 publicadas, validando si la cuantizacion es aceptable para su tarea.
- Desarrollo y depuracion de pipelines MLX: al estar empaquetado para mlx_lm, sirve como banco de pruebas para integrar modelos de ~30B en aplicaciones nativas de macOS con el comando `mlx_lm.generate`.
- Generacion de texto offline en estaciones de trabajo Apple: redaccion, resumen y transformacion de documentos en entornos sin GPU dedicada, aprovechando la memoria unificada de los equipos Mac Studio.
- Despliegue en laboratorios con hardware Apple: equipos con 128 GB o 256 GB de memoria unificada pueden ejecutar el modelo con contexto de hasta 32K para tareas que requieran ventanas largas.
- Baseline para cuantizacion: la variante 8-bit sirve como referencia de alta fidelidad frente a la 4-bit OBS del mismo autor, permitiendo decidir el equilibrio entre 33,56 GB y 18,87 GB segun la memoria disponible.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16 normas/escalas/sesgos) | 33,56 GB | 0,016924 | 95,45 % | 0,008020 | 96,11 % |
| MLX 4-bit OBS (mixta 4/6/8 bits, affine g=64, BF16) | 18,87 GB | 0,029054 | 93,01 % | 0,030982 | 92,62 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 33,56 GB de pesos en 8 bits; se recomienda al menos 48 GB de memoria unificada para contexto de 8K.
- Configuraciones documentadas por el autor:
  - MacBook Pro / Mac mini con 48 GB: cabe, contexto 8K.
  - MacBook Pro / Mac Studio con 64 GB: cabe, contexto 32K.
  - Mac Studio con 128 GB: cabe, contexto 32K.
  - Mac Studio Ultra con 256 GB: cabe, contexto 32K.
- GPU: orientado a Apple Silicon (memoria unificada); no se documenta soporte para A100, H100 o RTX 4090 en esta variante MLX.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente (48 GB o mas); no aplica a GPUs discretas de consumo por el formato MLX.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit | ~31,6B | 8K-32K segun memoria | MLX safetensors 8-bit | other | Fidelidad alta (KL 0,0169 en WikiText-2) |
| Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit | ~31,6B | no disponible | MLX safetensors 4-bit OBS mixta | other | 18,87 GB, KL 0,0291 |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | ~31,6B | no disponible | safetensors BF16 | other | Referencia original, mayor peso |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a otras familias de modelos del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: 95,45 % de acuerdo top-1 en WikiText-2 y 96,11 % en prosa reservada, por debajo del 100 % del BF16.
- El contexto maximo practico depende de la memoria: 8K en 48 GB y 32K en 64 GB o mas; no se garantiza contexto completo en equipos con menos memoria.
- Idiomas soportados no declarados; el rendimiento en castellano no esta verificado.
- Licencia "other" heredada del modelo base; es imprescindible revisar los terminos de NVIDIA antes de uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se aplican los del modelo base.
- Formato MLX limita el despliegue a Apple Silicon; no es directamente portable a CUDA sin conversion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.
- No se documentan capacidades de tool calling, agentes, vision ni modo thinking para esta variante.

## Enlaces

- Hugging Face (variante 8-bit): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
