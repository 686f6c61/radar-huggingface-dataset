# Xylolabs/gemma-4-E4B-Tenstorrent-Tensix

## Resumen

Gemma 4 E4B es un modelo de la familia Gemma 4 desarrollada por Google DeepMind, publicado como modelo base (pretrained) con pipeline any-to-any. Esta ficha concreta, Xylolabs/gemma-4-E4B-Tenstorrent-Tensix, no es un modelo nuevo sino una cuantizacion del modelo base google/gemma-4-E4B orientada especificamente a las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole), empleando formatos de bloque en coma flotante (block floating point, BFP) bfloat4_b y bfloat8_b.

La relevancia de esta publicacion reside en que traslada un modelo de pesos abiertos a hardware de inferencia alternativo al ecosistema CUDA, con cuatro variantes de pesos (BFP4 y BFP8, cada una en version sin empaquetar y empaquetada como tiles de Tensix) y con metricas de divergencia KL frente a BF16 publicadas por el autor. El repositorio ocupa 33,1 GB e incluye scripts de empaquetado y verificacion (pack_tensix.py, verify_grid.py) bajo licencia Apache 2.0.

La model card indica explicitamente que se trata del modelo preentrenado: continua texto y no incorpora plantilla de chat. Los idiomas soportados no estan declarados en los metadatos del repositorio; la evaluacion de KL del autor cubre texto en ingles y coreano. El contexto, el numero de parametros y los detalles de arquitectura del modelo base no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-E4B; cuantizacion para NPU Tensix) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16); versiones empaquetadas como tiles de Tensix |
| Idiomas soportados | no disponible (evaluacion KL sobre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp8/) y tiles de Tensix empaquetados (bfp4-packed/, bfp8-packed/) |

Detalle de las variantes publicadas:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|---|
| bfp4/ | Atencion y MLP en bfloat4_b; resto bf16 | 9,365 | 0,05101 |
| bfp4-packed/ | Mismos valores que bfp4/, almacenados como tiles de Tensix | 11,775 | 0,05101 |
| bfp8/ | Atencion y MLP en bfloat8_b; resto bf16 | 11,337 | 0,00186 |
| bfp8-packed/ | Mismos valores que bfp8/, almacenados como tiles de Tensix | 13,720 | 0,00186 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base google/gemma-4-E4B (tipo de transformer, numero de capas, dimensiones ocultas, regimen denso o MoE), ni los datos de entrenamiento, el numero de tokens, la composicion del dataset o las fases de alineacion (RLHF/DPO). Tampoco se detalla el proceso de destilacion o preentrenamiento del modelo original.

Lo que si documenta el autor es el proceso de cuantizacion post-entrenamiento: se aplican formatos de bloque en coma flotante propios del hardware Tensix (bfloat4_b y bfloat8_b) a las matrices de atencion y MLP, manteniendo el resto de tensores en bf16. La evaluacion de calidad se realiza mediante divergencia KL frente a la referencia BF16 sobre 8.176 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL media fijado en 1,5 veces la referencia Q4_K_M. Las versiones empaquetadas conservan valores identicos a las carpetas sin empaquetar, salvo el signo del cero (-0,0 se carga como +0,0), por lo que heredan sus cifras de precision. Se incluyen utilidades de empaquetado y verificacion tensor a tensor.

## Capacidades

- Generacion de texto y continuacion de secuencias: al ser un modelo preentrenado, su funcion principal es la continuacion de texto, no el dialogo instruido.
- Pipeline declarado any-to-any en los metadatos del repositorio, aunque la model card solo documenta uso de lenguaje (AutoModelForCausalLM y AutoTokenizer).
- Ejecucion en NPU Tensix mediante ttnn, con conversion directa de tensores a formatos bfloat4_b y bfloat8_b en memoria DRAM del dispositivo.
- Verificacion de precision: scripts para comprobar la identidad tensor a tensor entre pesos empaquetados y sin empaquetar.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no declaradas; la evaluacion de KL cubre ingles y coreano.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar las carpetas bfp8/ o bfp8-packed/ en NPU Wormhole o Blackhole para servir generacion de texto fuera del ecosistema CUDA, aprovechando el soporte nativo de bfloat8_b en ttnn.
- Prototipado con requisitos de memoria reducidos: la variante bfp4/ ocupa 9,365 GB empaquetada, lo que permite alojar el modelo en dispositivos con DRAM limitada a costa de una KL media de 0,05101 frente a BF16.
- Validacion de pipelines de cuantizacion: usar verify_grid.py y pack_tensix.py para comprobar que los pesos empaquetados coinciden con los publicados antes de integrarlos en un flujo de produccion.
- Investigacion en formatos de bloque en coma flotante: comparar el impacto de BFP4 y BFP8 sobre la distribucion de salida del modelo midiendo KL sobre corpus bilingues (ingles y coreano).
- Generacion de texto en lote sobre aceleradores de bajo consumo: emplear bfp8/ (KL media 0,00186) cuando la fidelidad frente a BF16 sea prioritaria y el presupuesto de memoria lo permita.
- Benchmarking de hardware alternativo: utilizar el modelo como carga de referencia para medir throughput y latencia de las NPU Tensix frente a GPU en tareas de continuacion de texto.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de divergencia KL del autor frente a la referencia BF16, sobre 8.176 posiciones de texto en ingles y coreano:

| Variante | KL media frente a BF16 | Limite de referencia (1,5 x Q4_K_M) |
|---|---|---|
| bfp4/ y bfp4-packed/ | 0,05101 | dentro del limite, segun el autor |
| bfp8/ y bfp8-packed/ | 0,00186 | dentro del limite, segun el autor |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, mediante la libreria ttnn y el stack tt-metal / tt-forge.
- Memoria: las carpetas empaquetadas ocupan 11,775 GB (bfp4-packed) y 13,720 GB (bfp8-packed) en disco; el modelo debe residir en la DRAM del dispositivo Tensix para inferencia nativa.
- Ejecucion en GPU/CPU: la model card muestra un ejemplo con transformers (AutoModelForCausalLM en bfloat16 y device_map="auto"), por lo que las carpetas sin empaquetar pueden cargarse en hardware convencional, aunque la cuantizacion BFP solo se materializa en Tensix.
- Despliegue: ttnn.open_device y ttnn.as_tensor con layout TILE_LAYOUT; empaquetado con pack_tensix.py y verificacion con verify_grid.py (tensix-runner 1cd8d64 o posterior para las carpetas -packed).
- VRAM estimada en GPU: no disponible.
- GPU recomendadas, latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-Tenstorrent-Tensix | no disponible | no disponible | BFP4 / BFP8 (bfloat4_b, bfloat8_b) | Apache 2.0 | NPU Tensix (Wormhole, Blackhole) |
| google/gemma-4-E4B | no disponible | no disponible | BF16 original | Apache 2.0 (segun la model card) | GPU/CPU generico |
| Referencia Q4_K_M citada por el autor | no disponible | no disponible | Q4_K_M | no disponible | GPU/CPU generico |

No se dispone de datos de rendimiento ni de especificaciones detalladas de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo preentrenado: no incluye plantilla de chat ni ajuste por instrucciones, por lo que no es adecuado para dialogos directos sin un post-entrenamiento adicional.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,05101 frente a BF16, notablemente superior a la de BFP8 (0,00186); para tareas sensibles a la fidelidad conviene usar BFP8.
- La evaluacion de calidad se limita a 8.176 posiciones de ingles y coreano, por lo que no hay garantias documentadas para otros idiomas ni dominios.
- La inferencia nativa requiere hardware Tenstorrent; fuera de Tensix, las ventajas de la cuantizacion BFP no se aprovechan.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto del modelo base en la informacion disponible.
- Licencia Apache 2.0 segun la model card, con los cambios listados en NOTICE; conviene revisar los terminos del modelo base google/gemma-4-E4B antes de uso comercial.
- El repositorio tiene 171 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Codigo de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de Tensix: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico de Gemma 4 (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Comparativa completa de benchmarks: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix/blob/main/LICENSE
