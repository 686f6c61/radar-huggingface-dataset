# WarlaxZ/Qwen4-35B-A3B-UD-Q4_K_XL-NInfer-3090

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por el equipo Qwen (Alibaba). Cuenta con 35 mil millones de parametros totales, de los cuales solo 3 mil millones estan activos por token, lo que le permite ofrecer una capacidad cercana a modelos densos mucho mayores con un coste computacional de inferencia reducido. La ficha que nos ocupa no es el modelo original, sino una conversion del cuantizado dinamico `UD-Q4_K_XL` de Unsloth a un contenedor propietario `.ninfer` realizada por el usuario WarlaxZ, pensada especificamente para el fork de motor de inferencia `ninfer-3090`.

El artefacto empaqueta los pesos de texto (40 capas, 256 expertos enrutados con 8 activos), el drafter MTP (bloque NextN de la capa 40) y una tabla n-gram por capa ("engram") de 160 millones de filas IQ4_NL, todo en dos ficheros: el modelo de 25,3 GB y el volumen n-gram de 11,7 GB. El objetivo declarado es ejecutar el modelo en una unica RTX 3090 de 24 GB manteniendo la mayoria de los expertos residentes en VRAM y el resto fijados en RAM del host, con 32 GB de RAM de sistema.

Es relevante ahora porque demuestra una via practica para servir un MoE de 35B en hardware de consumo (una sola GPU de 24 GB) con decodificacion especulativa MTP y una cache KV INT8 de 32.768 tokens, algo que los checkpoints estandar en safetensors o GGUF no permiten sin offloading agresivo. No obstante, es un artefacto muy especializado: no es un checkpoint de Transformers, ni safetensors, ni GGUF, y requiere los ejecutables de un fork concreto del motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 256 expertos enrutados, 8 activos) con drafter MTP (bloque NextN, capa 40) |
| Parametros totales | 35B (aproximado, segun nombre del modelo base) |
| Parametros activos | 3B (aproximado, segun nombre del modelo base) |
| Longitud de contexto | 32.768 tokens (cache KV INT8 empleada en las mediciones) |
| Tipos de cuantizacion | Pesos enrutados a ~5,3 bits de media (mezcla Q4_K/Q5_K/Q6_K por capa); proyecciones densas y expertos compartidos Q8_0; cabeza de salida Q6_K; embedding en Q8_0 (convertido desde IQ4_NL); tensores BF16 redondeados a FP32 y luego a BF16; tabla n-gram en IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.ninfer` (dos ficheros: modelo de 25.322.546.944 bytes y volumen n-gram de 11.703.123.968 bytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de 40 capas con 256 expertos enrutados por capa y 8 activos por token, mas expertos compartidos y proyecciones densas. Incluye un bloque MTP (Multi-Token Prediction, capa 40) que actua como drafter para decodificacion especulativa, y una tabla n-gram "engram" por capa que se lee en cada prompt. La conversion preserva los bloques GGML byte a byte para los tensores de texto (Q4_K, Q5_K, Q6_K, Q8_0), de modo que los productos escalares Q4_K y Q5_K se calculan con la misma aritmetica entera exacta en GPU y CPU, garantizando que un experto servido desde CPU coincide bit a bit con uno servido desde GPU.

La model card no detalla el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esa informacion no esta disponible en la documentacion proporcionada. La innovacion tecnica destacable de este artefacto es el empaquetado: cada capa agrupa sus 256 expertos en un unico banco `ggml_expert_record_v1`, con un registro por experto que contiene gate, up y down, de forma que un experto se mueve entre RAM del host y GPU como un unico rango de bytes. Ademas, el embedding se reescribe de IQ4_NL a Q8_0 sin cambiar los valores (los indices del codebook pasan a int8), y 333.515.091 valores en 302 tensores de texto mas 50.111.709 valores del drafter se redondean a BF16 con error relativo maximo de 2^-8. El artefacto esta vinculado al id del volumen n-gram y el servidor rechaza cualquier otro.

## Capacidades

- Generacion de texto conversacional y de historia, con modo "thinking" activado en las mediciones.
- Generacion de codigo (el prompt de referencia "code" se usa en las pruebas de rendimiento).
- Razonamiento multi-paso mediante el modo thinking y decodificacion especulativa MTP.
- Decodificacion especulativa con drafter MTP integrado (1 a 7 borradores configurables).
- Soporte de cache KV INT8 y contexto de hasta 32.768 tokens.
- Capacidad de ejecucion hibrida GPU/CPU con offloading parcial de expertos (`--partial-ram-residency`).
- Soporte de cache de prefijo de 4 GiB (ajustable por el servidor).
- Sin torre de vision: la conversion se hizo sin `mmproj`, por lo que el modelo es solo texto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat conversacional en una unica RTX 3090: el modelo cabe con 8.117 de 10.240 expertos enrutados residentes en VRAM (17,4 GiB) y el resto fijado en RAM, lo que permite atender conversaciones multi-turno con 32.768 tokens de contexto en hardware de consumo.
- Generacion de codigo asistida en local: el prompt de referencia "code" alcanza 197 tokens/s con MTP y 2 borradores, adecuado para autocompletado o generacion de funciones en un IDE sin depender de la nube.
- Prototipado de agentes con razonamiento multi-paso: el modo thinking y el drafter MTP permiten cadenas de razonamiento largas con throughput sostenido (142-197 tokens/s segun numero de borradores).
- Investigacion sobre decodificacion especulativa: el artefacto permite medir el impacto del numero de borradores MTP (2 a 7) en throughput sobre una arquitectura MoE real, con resultados reproducibles documentados.
- Evaluacion de estrategias de offloading de expertos: la separacion entre expertos residentes en GPU y expertos en RAM del host, con coincidencia bit a bit entre ambos, sirve para estudiar el equilibrio VRAM/RAM en MoE.
- Despliegue de bajo coste en estaciones de trabajo con 32 GB de RAM y una RTX 3090: alternativa a servir un modelo denso equivalente en varias GPU, con un consumo de disco de 37 GB (modelo mas volumen n-gram, este ultimo en SSD).
- Experimentacion con tablas n-gram "engram" por capa: el volumen de 11,7 GB leido en cada prompt permite estudiar el efecto de esta memoria asociativa en la calidad de generacion.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos (MMLU, HumanEval, GSM8K). Si incluye mediciones de velocidad de inferencia en una RTX 3090 (limite de 315 W), WSL2 Ubuntu, una peticion a la vez, contexto de 32.768 tokens, KV INT8, `--partial-ram-residency`, decodificacion greedy con thinking, 600 tokens generados y prompt corto. Cada celda es la mediana de tres ejecuciones (tokens/s):

| Prompt | Sin MTP | MTP, 2 borradores | MTP, 3 borradores | MTP, 4 borradores | MTP, 5 borradores | MTP, 7 borradores |
|---|---:|---:|---:|---:|---:|---:|
| code | no disponible | 197,0 | 180,5 | 171,4 | 161,0 | 142,5 |
| story | no disponible | 177,9 | 165,2 | 153,3 | 143,4 | 127,0 |

El numero de borradores MTP mas alto reduce el throughput; el mejor resultado medido es con 2 borradores. No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 24 GB en una RTX 3090, con 17,4 GiB de expertos enrutados residentes (8.117 de 10.240, 79,3%) mas 3,65 GiB de pesos densos en la configuracion con MTP y contexto de 32.768 tokens; en una ejecucion a 8.192 tokens se retuvieron 8.545 expertos (83,4%).
- RAM del sistema: 32 GB; el resto de expertos (unos 5,0 GiB) se fijan en RAM del host, mas una cache de prefijo de 4 GiB que el servidor reduce si no puede reservarla. Arrancado en una maquina de 32 GB con 27,8 GiB disponibles.
- Memoria bloqueada: en Linux y WSL el servidor fija la RAM y rechaza el arranque si el limite es bajo; el `ulimit -l` por defecto (64 MB) es insuficiente y hay que subirlo (`ulimit -l unlimited` o `LimitMEMLOCK=infinity`).
- Disco: 37,0 GB (modelo de 25,3 GB mas volumen n-gram de 11,7 GB); se recomienda mantener el volumen n-gram en SSD.
- GPU recomendadas: RTX 3090 (24 GB) es el objetivo declarado; no se documentan otras GPU. No cabe en GPU de consumo con menos de 24 GB sin aumentar el offloading a RAM.
- Opciones de despliegue: exclusivamente el fork `ashalliants/ninfer-3090` del motor NInfer, con sus ejecutables; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 197,0 tokens/s con prompt de codigo y MTP de 2 borradores; 177,9 tokens/s con prompt de historia y MTP de 2 borradores; el throughput baja a 142,5 y 127,0 tokens/s respectivamente con 7 borradores.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WarlaxZ/Qwen4-35B-A3B-UD-Q4_K_XL-NInfer-3090 | 35B | 3B | 32.768 | `.ninfer` (propietario) | Apache 2.0 | Repo de 37 GB, requiere fork NInfer |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | safetensors | Apache 2.0 | Hugging Face oficial |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_XL) | 35B | 3B | no disponible | GGUF | Apache 2.0 | Hugging Face, compatible con llama.cpp |

La comparativa de rendimiento con alternativas no esta disponible: la model card solo aporta mediciones de velocidad de este artefacto en una RTX 3090, sin datos de calidad ni de otros motores.

## Limitaciones y advertencias

- Artefacto no estandar: no es un checkpoint de Transformers, ni safetensors, ni GGUF; solo funciona con los ejecutables del fork `ashalliants/ninfer-3090`.
- Vinculacion al volumen n-gram: el artefacto esta atado al id de su volumen n-gram y el servidor rechaza cualquier otro, lo que limita la portabilidad.
- Sin vision: la conversion se hizo sin `mmproj`, por lo que no admite entrada de imagenes.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingue mas alla del comportamiento del modelo base.
- Sin datos de calidad: no hay benchmarks academicos publicados en la informacion disponible; el rendimiento en tareas reales no esta verificado.
- Riesgo de alucinacion y sesgos: no documentados en la model card; deben asumirse los del modelo base Qwen4-35B-A3B.
- Requisitos de sistema estrictos: memoria bloqueada elevada en Linux/WSL, 32 GB de RAM y SSD para el volumen n-gram; el servidor advierte que `--allow-unlocked-host-memory` es probablemente muy lento.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 4 de diciembre de 2026; sin garantias de mantenimiento.
- Licencia Apache 2.0 permite uso comercial, pero el formato propietario y la dependencia del fork condicionan el despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WarlaxZ/Qwen4-35B-A3B-UD-Q4_K_XL-NInfer-3090
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor y fork NInfer para RTX 3090: https://github.com/ashalliants/ninfer-3090
