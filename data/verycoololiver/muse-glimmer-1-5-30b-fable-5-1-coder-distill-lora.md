# verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA

## Resumen

Muse Glimmer 1.5 30B · Fable 5.1 Coder Distill (v2, checkpoint Step 84) es un adaptador LoRA publicado por el usuario verycoololiver sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. Su objetivo es especializar el modelo base en generacion de codigo, depuracion y razonamiento agentico mediante destilacion a partir de trazas de razonamiento y de codigo atribuidas a Claude Fable 5.1 Max, combinadas con trazas multi-lenguaje de depuracion.

El adaptador se distribuye como artefacto PEFT (formato safetensors) de aproximadamente 0,9 GB, con rango r=16 y alpha=32, y se aplica sobre el backbone en texto del modelo base sin tocar el codificador de vision, de modo que las capacidades multimodales del modelo original se conservan. No publica pesos fusionados en este repositorio: para inferencia hay que cargar primero el modelo base de 30B y despues el adaptador.

Su relevancia practica radica en que permite obtener ganancias medibles de rendimiento en tareas de codigo (EvalPlus pass@1 del 87,5 % al 89,6 %) y trazas de razonamiento mas cortas (un 13,1 % de media) cargando apenas unos cientos de megabytes adicionales sobre el modelo base, sin necesidad de reentrenar ni de sustituir el checkpoint completo. El repositorio tiene 341 descargas y 6 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (QLoRA en entrenamiento) sobre transformer del modelo base Muse-Glimmer-1.5-30B; 52 capas x 8 proyecciones lineales |
| Parametros totales | 104,8 M de parametros entrenables en el adaptador (r=16, alpha=32, 832 tensores LoRA); parametros del modelo base: no disponible |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (max_seq_len de entrenamiento: 2560) |
| Tipos de cuantizacion | El adaptador se entrena con QLoRA 4-bit NF4; el autor publica variantes GGUF Q4_K_M, IQ4_XS, IQ3_M, Q5_K_M, Q6_K y Q8_0 en el repositorio fusionado |
| Idiomas soportados | Ingles (etiqueta language: en); no disponibles otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT adapter); existe tambien un adaptador llama.cpp --lora de 200 MB en GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha igual a 32 y dropout de 0,05, aplicado a las ocho proyecciones lineales de cada una de las 52 capas del backbone de texto del modelo base: q, k, v, o y attn_gate de la parte de atencion, y gate, up y down del bloque MLP. En total 832 tensores LoRA y 104,8 M de parametros entrenables. El entrenamiento usa QLoRA con cuantizacion NF4 en 4 bits del backbone de texto; el codificador de vision no se modifica, por lo que el adaptador sigue siendo compatible con el uso multimodal del modelo base.

El entrenamiento se reanudo desde el step 36 (eval_loss 0,4012) hasta el step 84 (eval_loss 0,3619), con batch efectivo de 16, longitud maxima de secuencia 2560, decaimiento coseno y dos GPU NVIDIA Tesla T4. Los datos proceden de dos conjuntos: MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x (licencia Apache-2.0, 429 trayectorias de codigo agentico) y DSFFGFG456/fable-5-coding-and-debugging-traces (licencia CC-BY-4.0, 339 trazas de codigo y depuracion en Python, TypeScript, Go, Rust, Java, C/C++, C# y Bash). El autor indica que los 540 prompts de HumanEval+ y MBPP+ se filtraron del conjunto de entrenamiento antes del mismo para evitar contaminacion. El objetivo declarado de la destilacion es imitar trazas de razonamiento de Claude Fable 5.1 Max manteniendo una "cierre de razonamiento limpio" (etiquetas `to=self`, segun la model card).

## Capacidades

- Generacion de codigo en multiples lenguajes (Python, TypeScript, Go, Rust, Java, C/C++, C#, Bash segun los datos de entrenamiento).
- Depuracion de codigo y generacion de trazas de razonamiento mas breves que el modelo base (reduccion de aproximadamente el 13,1 % de tokens en EvalPlus).
- Razonamiento agentico y encadenado, heredado del modelo base y reforzado por trazas agenticas de destilacion.
- Generacion de texto conversacional con plantilla de chat (`apply_chat_template`).
- Capacidad multimodal de vision heredada del modelo base, ya que el codificador de vision no se modifica; el autor publica un `mmproj` junto a las variantes GGUF.
- Modo de razonamiento configurable mediante el parametro `reasoning_effort` en las evaluaciones (valor usado: medium).
- Soporte de tool calling / function calling: el autor declara entrenamiento agentico y ofrece guia en su pagina, pero no detalla limitaciones ni garantias en la informacion disponible.

## Casos de uso

- Asistente de codigo en IDE: cargando el modelo base 30B con el adaptador en local o en servidor, el modelo completa funciones y corrige errores con trazas de razonamiento acortadas un 13 % de media, lo que reduce el numero de tokens generados por respuesta y el coste por peticion.
- Pipeline de generacion de pruebas unitarias y depuracion automatica: el adaptador eleva el pass@1 en MBPP+ al 87,5 % (frente al 83,3 % del base) y mantiene HumanEval+ en el 91,7 %, por lo que es util para generar y validar parches en CI/CD sobre un conjunto de pruebas de ejecucion.
- Agente de refactorizacion multi-paso: las 429 trayectorias agenticas de entrenamiento y las trazas multi-lenguaje permiten aplicar el modelo a tareas de inspeccion de repositorio, reescritura y ejecucion de comandos con llamadas a herramientas.
- Analisis de imagenes de codigo o diagramas: al conservar el codificador de vision del modelo base y publicar variantes con `mmproj`, el modelo puede recibir capturas de errores o diagramas de arquitectura como entrada multimodal.
- Evaluacion comparativa interna de modelos de codigo: la configuracion de evaluacion (`do_sample=False`, `max_new_tokens=2048`, 4-bit NF4) esta documentada, lo que permite reproducir la comparacion base frente a adaptador en entornos con dos GPU T4.
- Despliegue en hardware modesto: gracias a las cuantizaciones publicadas (IQ3_M, Q4_K_M, IQ4_XS) y a un adaptador llama.cpp de 200 MB, el 30B puede ejecutarse con cuantizacion reducida en tarjetas consumer de gama alta o en dos GPU T4, como se uso para entrenar.

## Benchmarks y rendimiento

Evaluacion del autor con decodificacion greedy determinista (`do_sample=False`, `reasoning_effort=medium`, `max_new_tokens=2048`, base en 4-bit NF4), contra las suites de ejecucion EvalPlus:

| Metrica | Base Muse-Glimmer-1.5-30B | v2 Step 84 LoRA | Delta |
|---|---:|---:|---:|
| Perdida en trazas de codigo Fable 5.1 (64 filas) | 0,6053 | 0,3619 | -0,2434 (-40,2 %) |
| HumanEval+ pass@1 (24 tareas) | 22/24 (91,7 %) | 22/24 (91,7 %) | 789 vs 897 tokens (-12,1 %) |
| MBPP+ pass@1 (24 tareas) | 20/24 (83,3 %) | 21/24 (87,5 %) | +4,2 pp, -14,3 % tokens |
| EvalPlus pass@1 combinado (48 tareas) | 42/48 (87,5 %) | 43/48 (89,6 %) | +2,1 pp, -13,1 % de tokens medios |
| Cierre de razonamiento `to=self` limpio | 100,0 % | 100,0 % | Preservado (`gate_passed: true`) |

Nota: las cifras de HumanEval+ y MBPP+ se basan en subconjuntos de 24 tareas cada uno, no en las suites completas; los datos de benchmark son los publicados por el autor y no se han replicado de forma independiente en la informacion disponible.

## Requisitos de hardware

- Modelo base de 30B: la VRAM estimada depende de la cuantizacion; el entrenamiento del adaptador se realizo con QLoRA 4-bit NF4 sobre dos NVIDIA Tesla T4, y las evaluaciones se hicieron asimismo con base en 4-bit NF4.
- Variantes GGUF publicadas: Q4_K_M, IQ4_XS, IQ3_M, Q5_K_M, Q6_K y Q8_0, lo que cubre un rango amplio de memoria disponible; para IQ3_M y Q4_K_M se recomienda al menos una GPU consumer de gama alta (por ejemplo, RTX 4090 24 GB) o dos GPU T4, en linea con el entorno de entrenamiento.
- Si cabe en GPU consumer: si, con cuantizaciones reducidas (IQ3_M, IQ4_XS) en tarjetas de 16-24 GB; con Q6_K o Q8_0 se requiere mayor capacidad o descarga a CPU/RAM.
- Opciones de despliegue: `transformers>=5.27.1` con soporte nativo de `muse_glimmer` mas `peft` para cargar el adaptador; llama.cpp con el adaptador `--lora` (200 MB) o con las variantes GGUF fusionadas; el autor menciona LM Studio y Ollama para el release GGUF fusionado. No se menciona soporte especifico de vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; se conocen unicamente los recuentos de tokens de salida en evaluacion (789 frente a 897 tokens en HumanEval+, 14,3 % menos en MBPP+).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA v2 | 104,8 M entrenables sobre base 30B | No disponible | EvalPlus 89,6 % pass@1 (48 tareas) | Apache-2.0 | Repositorio HF, 341 descargas |
| Muse-Glimmer-1.5-30B (base) | No disponible | No disponible | EvalPlus 87,5 % pass@1 (48 tareas) | No disponible en la informacion | Modelo base de meta-models |
| Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF (fusionado del mismo autor) | Base 30B fusionado | No disponible | Los cuantizados no tienen benchmark propio publicado | Apache-2.0 | Repositorio HF del autor |
| Otros modelos de codigo de 30B | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Los benchmarks publicados proceden del propio autor y usan subconjuntos de 24 tareas por suite; no deben tomarse como resultados comparables con evaluaciones sobre las suites completas de HumanEval+ y MBPP+.
- El adaptador solo se ha entrenado y evaluado en ingles; no hay informacion sobre degradacion en otros idiomas.
- La ventana de contexto del modelo base no se especifica en la informacion disponible; el entrenamiento se hizo con secuencias maximas de 2560 tokens, por lo que el comportamiento mas alla de esa longitud no esta validado.
- La destilacion a partir de trazas atribuidas a Claude Fable 5.1 Max puede introducir sesgos o estilos del modelo profesor, y no se documentan auditorias de sesgo.
- Riesgo de alucinacion: no se aportan metricas de veracidad ni de tasa de respuestas incorrectas en codigo fuera de EvalPlus; el modelo puede generar codigo sintacticamente valido pero semanticamente equivocado.
- La licencia Apache-2.0 del adaptador no exime de comprobar la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B, que no aparece detallada en la informacion proporcionada, ni de cumplir la licencia CC-BY-4.0 de uno de los conjuntos de entrenamiento.
- Los datos de trayectorias de destilacion y la perdida reportada dependen de un conjunto filtrado de 64 filas; la magnitud de la mejora en bajada de perdida (-40,2 %) es sobre ese conjunto reducido.
- El repositorio contiene unicamente el adaptador (0,9 GB); un despliegue en produccion necesita el modelo base de 30B completo, lo que condiciona memoria y almacenamiento.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA
- Hugging Face (release GGUF fusionado): https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF
- Hugging Face (adaptador GGUF para llama.cpp): https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA-GGUF
- Modelo base: meta-models/Muse-Glimmer-1.5-30B
- Dataset de razonamiento: https://huggingface.co/datasets/MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x
- Dataset de trazas de codigo: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Guia y cuantizaciones: https://obstudio.org/models/muse-glimmer-1.5-30b/
- Listado de modelos del autor: https://obstudio.org/models/
