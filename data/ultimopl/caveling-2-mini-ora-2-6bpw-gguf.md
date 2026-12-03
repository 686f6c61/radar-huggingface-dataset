# ultimopl/Caveling-2-Mini-Ora-2.6bpw-GGUF

## Resumen

Caveling-2-Mini-Ora-2.6bpw es una cuantizacion GGUF hibrida publicada por el usuario ultimopl que combina el cuerpo MoE ultracompacto de `oracomputing/Inkling-2-Mini-Ora-GGUF` con los pesos de atencion "Caveman-thinking" de `caveman-so/caveling-2-mini`, aplicados con un factor de interpolacion α=2.0. El resultado es un unico fichero de 8,0 GB (2,6 bits por peso) que preserva el cuerpo de expertos sin recuantizar y sustituye las capas de atencion por las del modelo donante.

El modelo subyacente es `thinkingmachines/Inkling-2-Mini`, un transformer con mezcla de expertos (MoE) y atencion de tipo looped-transformer, publicado bajo licencia Apache-2.0. Esta variante esta pensada para hardware de 12-16 GB de VRAM o memoria unificada, y el autor la ha probado en una AMD BC-250 con 16 GiB GDDR6 UMA usando Vulkan RADV.

La relevancia de esta ficha es practica: demuestra que es posible ejecutar un modelo de 26.070.386.048 parametros totales en GPUs de gama consumer y en iGPUs con memoria unificada, manteniendo cifras cercanas a BF16 en GSM8K (96,0 %) y mejorando en el subconjunto STEM de MMLU-Pro (85,6 %), con velocidades de 36-44 tokens por segundo gracias a decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion looped-transformer (hibrido de dos modelos) |
| Parametros totales | 26.070.386.048 |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (configuracion recomendada por el autor) |
| Tipos de cuantizacion | GGUF 2,6 bpw (2,6 bits por peso) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un merge de pesos, no un entrenamiento desde cero. La receta consiste en copiar byte a byte el cuerpo MoE, los embeddings y las normas del cuantizado `oracomputing/Inkling-2-Mini-Ora-GGUF` (2,6 bpw), e injertar las capas de atencion (`blk.*.attn_*`) del modelo `caveman-so/caveling-2-mini` con un factor α=2.0. Segun el autor, esto se hace con cero perdida de recuantizacion en los expertos MoE, es decir, los expertos no se vuelven a cuantizar durante el merge.

La arquitectura de partida es un transformer con mezcla de expertos y atencion de tipo looped-transformer, segun las etiquetas del repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta variante es el propio proceso de merge selectivo: sustituir solo las capas de atencion manteniendo intacto el cuerpo MoE permite cambiar el comportamiento de razonamiento sin degradar la representacion de los expertos. Ademas, el autor documenta el uso de decodificacion especulativa con el draft model `DFlash2` y un parametro `--spec-draft-n-max 3` optimizado para GPUs de baja potencia de computo.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico: 96,0 % en un subconjunto de 100 preguntas de GSM8K.
- Razonamiento STEM: 85,6 % en un subconjunto de 90 preguntas de MMLU-Pro (Biologia, Quimica, Informatica, Matematicas, Fisica e Ingenieria).
- Generacion de codigo: 91,7 % en una prueba propia de 12 tareas de compilacion y ejecucion en C, Raylib C y Python.
- Modo de razonamiento "Caveman-thinking" heredado del modelo donante de atencion.
- Compatibilidad con `llama-server` y el formato de plantilla Jinja (`--jinja`).
- Soporte de decodificacion especulativa mediante draft model externo (DFlash2).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Asistencia de programacion en local: el modelo resuelve tareas de compilacion y ejecucion en C, Raylib C y Python con un 91,7 % de exito en la prueba del autor, por lo que puede integrarse en un flujo de generacion y validacion de codigo en una estacion de trabajo con 12-16 GB de VRAM.
- Razonamiento matematico en entornos con recursos limitados: con 96,0 % en GSM8K, es adecuado para tutoria o resolucion de problemas paso a paso en portatiles con GPU consumer, sin depender de la nube.
- Analisis STEM en cuadernos de investigacion: el desglose por materias (Biologia 93,3 %, Quimica 93,3 %, Informatica 86,7 %, Matematicas 86,7 %, Fisica 80,0 %, Ingenieria 73,3 %) permite usarlo como asistente de consulta tecnica en un portatil con memoria unificada.
- Despliegue en iGPU o memoria unificada: el autor lo ha validado en una AMD BC-250 de 16 GiB, por lo que sirve para prototipos en mini-PCs y placas con memoria compartida.
- Servicio de inferencia local con `llama-server`: la configuracion recomendada (`-ngl 99 -fa on -c 16384 -ctk q8_0 -ctv q4_0 --jinja`) permite levantar un endpoint compatible con la API de OpenAI en hardware modesto.
- Aceleracion con decodificacion especulativa: combinado con el draft model DFlash2 de 513 MB, alcanza 36-44 t/s en la BC-250, util para generar respuestas interactivas en un asistente personal.
- Experimentacion con merges de modelos: dado que el repositorio incluye el toolkit `cavemanify`, sirve como caso de estudio para investigadores que quieran reproducir el injerto de capas de atencion sobre un cuerpo MoE cuantizado.

## Benchmarks y rendimiento

Evaluado por el autor en una AMD BC-250 de 16 GiB UMA con Vulkan RADV y `llama-server` (`--spec-type draft-dflash2 --spec-draft-n-max 3`, `temp=0.0`). Las cifras de referencia BF16 provienen de la model card de `caveman-so/caveling-2-mini` y cubren subconjuntos distintos, por lo que la comparacion es orientativa.

| Benchmark | Inkling-2-Mini BF16 | Caveling-2-Mini BF16 | Caveling-2-Mini-Ora-2.6bpw | Velocidad |
|---|---:|---:|---:|---:|
| GSM8K | 96,4 % (n=1.319) | 96,4 % (n=1.319) | 96,0 % (96/100) | 38,1 t/s |
| MMLU-Pro STEM | 81,3 % (n=840) | 81,8 % (n=840) | 85,6 % (77/90) | 36,3 t/s |
| C / Raylib C / Python (12 tareas) | no disponible | no disponible | 91,7 % (11/12) | 43,7 t/s |

Desglose de MMLU-Pro STEM (n=90, 15 por materia):

| Materia | Aciertos | Precision |
|---|---:|---:|
| Biologia | 14/15 | 93,3 % |
| Quimica | 14/15 | 93,3 % |
| Informatica | 13/15 | 86,7 % |
| Matematicas | 13/15 | 86,7 % |
| Fisica | 12/15 | 80,0 % |
| Ingenieria | 11/15 | 73,3 % |

## Requisitos de hardware

- VRAM estimada: 8,0 GB para los pesos en 2,6 bpw, mas la cache KV. Con `-c 16384 -ctk q8_0 -ctv q4_0` el autor apunta a un total que encaja en 12-16 GB.
- GPU validadas: AMD BC-250 con 16 GiB GDDR6 UMA (Vulkan RADV). No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU consumer: cabe en tarjetas de 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080) y en equipos con memoria unificada de 16 GB, siempre que se ajuste la ventana de contexto y la cuantizacion de la cache KV.
- Opciones de despliegue: `llama.cpp` (`llama-server`), con soporte de `--jinja`, `-fa on`, cuantizacion de cache KV (`-ctk`, `-ctv`) y decodificacion especulativa (`--spec-type draft-dflash2`). No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Decodificacion especulativa opcional: draft model `maternion/Inkling-2-Mini-DFlash2-GGUF` (`Inkling-2-Mini-DFlash2-Draft-Q8_0.gguf`, 513 MB) con `--spec-draft-n-max 3`, que segun el autor rinde mejor que `n_max=7` y que `dspark` en GPUs de bajo computo.
- Throughput medido: 36,3-43,7 t/s en la BC-250 con decodificacion especulativa activada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MMLU-Pro STEM | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Caveling-2-Mini-Ora-2.6bpw | 26,07 B (MoE) | 16.384 (recomendado) | 96,0 % (subconjunto) | 85,6 % (subconjunto) | Apache-2.0 | GGUF 2,6 bpw |
| Inkling-2-Mini (BF16) | no disponible | no disponible | 96,4 % (n=1.319) | 81,3 % (n=840) | Apache-2.0 | safetensors |
| Caveling-2-Mini (BF16) | no disponible | no disponible | 96,4 % (n=1.319) | 81,8 % (n=840) | Apache-2.0 | safetensors |
| Inkling-2-Mini-Ora-GGUF | no disponible | no disponible | no disponible | no disponible | Apache-2.0 | GGUF |

La comparacion con los modelos BF16 no es equivalente: los subconjuntos de evaluacion difieren en tamano y composicion. El dato diferencial de esta variante es el tamano en disco (8,0 GB) frente a los pesos BF16 de los modelos de origen, cuyo tamano no se detalla en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta cobertura multilingue.
- Las evaluaciones se hicieron sobre subconjuntos reducidos (100 preguntas en GSM8K, 90 en MMLU-Pro), por lo que las cifras tienen alta varianza y no son directamente comparables con las de los modelos BF16.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni robustez frente a entradas adversarias.
- El modelo es un merge experimental de pesos, no un entrenamiento validado; su comportamiento fuera de los benchmarks reportados puede degradarse.
- La cuantizacion a 2,6 bpw puede introducir perdidas en tareas distintas de las evaluadas, aunque el autor afirma cero perdida de recuantizacion en los expertos MoE.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran function calling.
- La licencia Apache-2.0 se hereda de `thinkingmachines/Inkling-2-Mini`, que mantiene su propio `LICENSE`, `NOTICE` y politica de uso aceptable; conviene revisarlos antes de un despliegue comercial.
- El repositorio tiene muy poca traccion (607 descargas, 1 like) y un unico autor, sin proceso de revision independiente.
- No se dispone de informacion sobre el numero de parametros activos del MoE, lo que impide estimar con precision el coste de computo por token.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ultimopl/Caveling-2-Mini-Ora-2.6bpw-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizado MoE de origen: https://huggingface.co/oracomputing/Inkling-2-Mini-Ora-GGUF
- Donante de atencion: https://huggingface.co/caveman-so/caveling-2-mini
- Donante de atencion en GGUF: https://huggingface.co/caveman-so/caveling-2-mini-GGUF
- Draft model para decodificacion especulativa: https://huggingface.co/maternion/Inkling-2-Mini-DFlash2-GGUF
- Toolkit y scripts de evaluacion: https://github.com/ultimopl/cavemanify
