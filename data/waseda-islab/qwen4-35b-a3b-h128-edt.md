# waseda-islab/Qwen4-35B-A3B-H128-EDT

## Resumen

Qwen4-35B-A3B-H128-EDT es un checkpoint cuantizado a aproximadamente 2,28 bits por peso del modelo base Qwen/Qwen4-35B-A3B, desarrollado por el laboratorio waseda-islab. La compresion se realiza mediante la tecnica H128-LDLQ-EDT, que combina cuantizacion ternaria con inicializacion de bajo rango HSVD y una epoca de destilacion KL Top-256. El objetivo es hacer desplegable un modelo MoE de 38.500 millones de parametros en GPUs de consumo con 16 GB de VRAM, manteniendo una degradacion de perplejidad contenida (incremento de en torno al 8-9 % en WikiText-2).

El modelo conserva la arquitectura MoE del base, pero introduce una innovacion clave: el `ngram_embedding` de 20.480 millones de parametros (denominado Engram, una tabla de lookup) se mantiene en BF16 y se fija en memoria RAM del host, de modo que solo el decodificador MoE comprimido y el adaptador HSVD-LoRA ocupan VRAM (~12,2 GB). Esto reduce drasticamente los requisitos de memoria en GPU a costa de requerir al menos 64 GB de RAM de sistema.

Es relevante ahora porque demuestra que la cuantizacion extrema (por debajo de 3 bits) aplicada a modelos MoE con destilacion de recuperacion permite ejecutar modelos de la clase 35B en hardware asequible (RTX 4060 Ti 16GB, RTX 4080, RTX 4090, T4, L4), un caso de uso hasta hace poco reservado a GPUs de datacenter. La ficha se basa unicamente en la informacion publicada en el repositorio de Hugging Face; muchos metadatos (licencia, idiomas, benchmarks completos) no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe_text) con decodificador comprimido y ngram_embedding tipo Engram en BF16 |
| Parametros totales | 38.484.798.595 (~38,5B) |
| Parametros activos | no disponible (el modelo base se denomina 35B-A3B; el numero exacto de activos no se detalla) |
| Longitud de contexto | no disponible (evaluado a 512 y 2048 tokens en WikiText-2, sin confirmar contexto maximo) |
| Tipos de cuantizacion | Ternaria (~2,28 bpw) via H128-LDLQ-EDT; pesos BF16 para ngram_embedding y adaptador HSVD-LoRA |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers; requiere el paquete `h128-edt`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE). Sobre el se aplica H128-LDLQ-EDT, un esquema de cuantizacion ternaria (~2,28 bits por peso) que utiliza inicializacion de bajo rango HSVD (descomposicion de valores singulares jerarquica) para arrancar el proceso de cuantizacion con una aproximacion de bajo rango de los pesos originales, seguida de una epoca de destilacion KL Top-256 desde el modelo BF16. El resultado es un decodificador MoE comprimido mas un adaptador HSVD-LoRA que corrige el error de cuantizacion.

Una particularidad estructural es la separacion del `ngram_embedding` (Engram) de 20.480 millones de parametros: se mantiene en BF16 (~41 GB) y se fija en memoria del host mediante la clase `H128EDTForCausalLM`, con un coste de PCIe despreciable (~4 KB de lookup por token). El resto del modelo (decodificador comprimido + LoRA) ocupa ~12,2 GB de VRAM. No se especifican en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF/DPO en el base; la destilacion adicional descrita es la unica fase de entrenamiento documentada para este checkpoint.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base Qwen4-35B-A3B (evaluado en 7 tareas zero-shot con un promedio del 72,70 %).
- Capacidad multilingue: no confirmada en la informacion disponible; depende del modelo base y de la preservacion durante la cuantizacion.
- Tool calling / function calling: no documentado explicitamente en la model card; probablemente presente en el base, pero no verificado tras la compresion.
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades especiales (vision, audio, thinking mode): no documentadas; el tag `qwen4_moe_text` sugiere un modelo exclusivamente de texto.
- Ejecucion en hardware de consumo gracias a la separacion VRAM/RAM del Engram.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo: el modelo cabe en una RTX 4060 Ti 16GB o RTX 4080 con ~12,2 GB de VRAM para el decodificador y ~3,5 GB para cache KV y buffers, lo que permite servir un MoE de 38,5B en un equipo personal con 64 GB de RAM.
- Prototipado e investigacion en cuantizacion extrema: sirve como referencia para estudiar la degradacion de un MoE a ~2,28 bpw y validar tecnicas LDLQ/HSVD/EDT frente al baseline BF16.
- Inferencia por lotes en GPUs de datacenter de gama baja (T4, L4): al requerir solo 16 GB de VRAM, permite ejecutar el modelo en instancias economicas de cloud para tareas de generacion offline.
- Evaluacion comparativa de tecnicas de compresion: util para medir retencion de perplejidad (1,08x a 512 de contexto, 1,09x a 2048) y precision zero-shot (72,70 % en 7 tareas) frente a otros esquemas de cuantizacion.
- Generacion de texto de larga duracion en entornos con RAM abundante: el Engram en host permite mantener el modelo cargado de forma persistente sin saturar la GPU, adecuado para pipelines de generacion por lotes.
- Educacion y demostraciones: permite mostrar en un portatil con GPU de 16 GB el comportamiento de un MoE de gran tamano, con la advertencia de que la latencia dependera del ancho de banda PCIe y de la RAM.

## Benchmarks y rendimiento

Datos publicados en la model card (comparacion BF16 vs. H128-EDT):

| Metrica | BF16 baseline | H128-EDT (~2,28 bpw) | Ratio |
|---|---|---|---|
| WikiText-2 PPL (contexto 512) | 9,65 | 10,43 | 1,08x |
| WikiText-2 PPL (contexto 2048) | 7,54 | 8,25 | 1,09x |
| Promedio zero-shot en 7 tareas | no disponible | 72,70 % | no disponible |

No se han publicado en la informacion disponible resultados desglosados por tarea (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con otros esquemas de cuantizacion.

## Requisitos de hardware

- VRAM estimada: ≥ 16 GB. El decodificador MoE comprimido + HSVD-LoRA ocupa ~12,2 GB; quedan ~3,5 GB para cache KV y buffers transitorios de descompresion.
- RAM de sistema: ≥ 64 GB recomendados, debido al `ngram_embedding` de 20,48B en BF16 (~41 GB) fijado en host.
- GPUs compatibles segun la model card: RTX 4060 Ti 16GB, RTX 4080, RTX 4090, T4, L4.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas de VRAM.
- Opciones de despliegue: la model card solo documenta el paquete `h128-edt` (instalable via `pip install git+https://github.com/waseda-islab/h128-edt.git`) y la clase `H128EDTForCausalLM`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI; dada la cuantizacion ternaria personalizada, es probable que no esten soportadas de forma nativa, pero no se confirma.
- Latencia y throughput: no disponibles. El coste de PCIe por lookup del Engram se describe como despreciable (~4 KB por token), pero no se aportan cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables (mismo tamano, misma tarea o mismo esquema de cuantizacion). La model card unicamente compara contra el propio baseline BF16 de Qwen4-35B-A3B, cuyos resultados se recogen en la seccion de benchmarks. No se han publicado comparaciones con otros checkpoints cuantizados del mismo modelo base ni con alternativas MoE de tamano similar.

## Limitaciones y advertencias

- Degradacion medible frente al BF16: incremento de perplejidad de ~8-9 % en WikiText-2; el impacto en tareas generativas, codigo o matematicas no se detalla.
- Requiere 64 GB de RAM de sistema por el Engram en host; en equipos con menos memoria el modelo no podra cargarse.
- Dependencia de un paquete no estandar (`h128-edt`) para la carga e inferencia; no es compatible con el flujo habitual de transformers sin ese paquete, lo que limita la portabilidad a vLLM, TGI, llama.cpp u Ollama.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base Qwen4-35B-A3B antes de cualquier despliegue en produccion.
- Idiomas soportados no disponibles: el rendimiento multilingue tras la cuantizacion no esta verificado.
- Riesgo de alusionacion inherente al modelo base, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; se trata de un checkpoint reciente (creado el 2026-12-05) sin validacion comunitaria.
- Los benchmarks publicados se limitan a perplejidad y un promedio zero-shot agregado; no hay desglose por tarea que permita evaluar capacidades especificas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/waseda-islab/Qwen4-35B-A3B-H128-EDT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del paquete de inferencia: https://github.com/waseda-islab/h128-edt
- Paper, blog o demo: no disponibles en la informacion proporcionada.
