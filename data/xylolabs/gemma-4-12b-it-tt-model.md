# Xylolabs/gemma-4-12B-it-tt-model

## Resumen

Gemma-4-12B-it-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs que permite ejecutar el modelo denso google/gemma-4-12B-it sobre aceleradores Tenstorrent Blackhole, en concreto sobre una tarjeta P150 (un chip) o una configuracion P300 (dos chips en tensor parallelism). No se trata de un modelo nuevo entrenado desde cero, sino de una adaptacion de inferencia: los pesos se cargan desde el repositorio Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix (commit 64fc328c87c6) y el bundle aporta los scripts, el servidor compatible con la API de OpenAI y la cache de kernels TT-NN necesaria para arrancar el modelo en hardware Tenstorrent.

La relevancia de esta ficha es practica: demuestra que un modelo de 12.000 millones de parametros de la familia Gemma 4 puede servirse en silicio no-GPU (Blackhole de Tenstorrent) con cuantizacion bfp4 y una pila software basada en ttnn 0.83.0, tensix-runner y tensix-kernels. El bundle se distribuye con licencia Apache-2.0, igual que los pesos upstream, y esta pensado para entornos Linux x86_64 con TT-KMD >= 2.11.

El contexto por defecto es de 4.352 tokens y el servicio esta limitado a un unico usuario concurrente (max_num_seqs: 1). El rendimiento medido en hardware Blackhole p300c (TT-QuietBox 2) alcanza 44,48 tok/s de decodificacion en P150 y 57,71 tok/s en P300 con batch 1, con un TTFT de 206,7 ms y 162,4 ms respectivamente para ISL 512 y OSL 128.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4, segun modelo base google/gemma-4-12B-it) |
| Parametros totales | 12B (segun nombre del modelo base; no se detalla en la model card) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.352 tokens por defecto en este bundle |
| Tipos de cuantizacion | bfp4 (bfp4-packed) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y servidor); pesos con licencia upstream apache-2.0 |
| Formato de pesos | Pesos cargados desde Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix; no se almacenan copias en este repo; formato concreto no disponible |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-4-12B-it, un transformer denso de la familia Gemma 4 con 12.000 millones de parametros y ajuste por instrucciones. La model card de este bundle no aporta detalles sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos deben consultarse en la ficha original de Google. Lo que si documenta el bundle es la ruta de inferencia: los pesos se ejecutan en formato bfp4-packed sobre ttnn 0.83.0, con kernels compilados por tensix-runner y tensix-kernels, y decodificacion trazada (plain traced decode) con MTP desactivado.

La innovacion tecnica destacable no esta en el modelo sino en el stack de despliegue: un servidor HTTP compatible con la API de OpenAI que expone el modelo en hardware Tenstorrent, con soporte de tensor parallelism a dos chips (P300 TP2) y compilacion JIT de kernels TT-NN en cache para nuevas longitudes de prompt. El arranque inicial compila los kernels y las longitudes de prompt nuevas se compilan una sola vez, lo que introduce una latencia de calentamiento en el primer uso de cada longitud.

## Capacidades

- Generacion de texto en modo conversacional (modelo -it, ajustado por instrucciones).
- Soporte de tool calling / function calling, verificado con el comando `tt-model check --tools`.
- Servicio mediante API compatible con OpenAI a traves del servidor del bundle.
- Decodificacion greedy en dispositivo por defecto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no habilitados en este bundle (servicio solo texto).
- Razonamiento multi-paso y agentes: no documentado explicitamente en la model card; las capacidades dependen del modelo base Gemma 4.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal es servir Gemma 4 12B en una tarjeta Blackhole P150 o en una configuracion P300 de dos chips, evitando GPUs NVIDIA o AMD y aprovechando la pila tt-model para arrancar el servicio con `tt-model serve`.
- Laboratorios de investigacion con silicio alternativo: permite evaluar el rendimiento real de un LLM de 12B en aceleradores Tenstorrent con metricas de energia por token (1,605 J/tok en P150 y 2,050 J/tok en P300), utiles para estudios de eficiencia energetica.
- Prototipos de asistentes conversacionales de un solo usuario: con max_num_seqs: 1 y 4.352 tokens de contexto, encaja en demos internas o entornos de desarrollo donde no se requiere concurrencia.
- Integracion en pipelines con interfaz OpenAI: al exponer una API compatible, herramientas existentes que apuntan a OpenAI pueden redirigirse al endpoint local del bundle sin cambios de codigo.
- Pruebas de tool calling en produccion controlada: el comando `tt-model check --tools` permite validar el soporte de function calling antes de integrarlo en un agente.
- Benchmarking de cuantizacion bfp4: util para comparar la calidad y velocidad de bfp4 frente a otras cuantizaciones sobre el mismo modelo base en hardware Tenstorrent.
- Evaluacion de tensor parallelism en dos chips: la configuracion P300 con `-- --chips 2` sirve para medir el escalado de throughput (de 44,48 a 57,71 tok/s) y el coste energetico asociado.

## Benchmarks y rendimiento

La model card no incluye benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Si incluye metricas de rendimiento de inferencia medidas en hardware Blackhole p300c (TT-QuietBox 2, TDP 125 W por chip), batch 1, decodificacion trazada sin MTP, ttnn 0.83.0 y telemetria de potencia a 4 Hz:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prefill (tok/s) | Decode (tok/s/usuario) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 (1 chip) | 512 | 128 | 1 | 206,7 | 2.476,6 | 44,48 | 73,3 | 1,605 |
| p300 (2 chips TP2) | 512 | 128 | 1 | 162,4 | 3.155,7 | 57,71 | 121,0 | 2,050 |

Notas de la model card: en P150, decode estable en tg512 de 45,70 tok/s y 43,36 tok/s en d4096; en P300, 59,03 tok/s en tg512 y 55,32 tok/s en d4096.

## Requisitos de hardware

- Acelerador: al menos un chip Tenstorrent Blackhole (P150); configuracion P300 con dos chips para tensor parallelism.
- Sistema operativo: Linux x86_64.
- Driver: TT-KMD >= 2.11.
- Toolchain: SFPI 7.96.0, que el instalador aprovisiona automaticamente en el venv del bundle si la toolchain del host difiere.
- Software: ttnn 0.83.0, tensix-runner y tensix-kernels, gestionados mediante tt-model (tt-model-manager).
- VRAM: no aplica en el sentido de GPU; la memoria es la del chip Blackhole. No se especifica el consumo de memoria del modelo en la informacion disponible.
- GPU consumer: no aplica; este bundle esta disenado exclusivamente para hardware Tenstorrent Blackhole, no para GPUs NVIDIA, AMD ni Apple.
- Opciones de despliegue: `tt-model pull`, `tt-model serve`, `tt-model check` y `tt-model stop`; servidor HTTP compatible con OpenAI en el puerto configurado (ejemplo: 20000).
- Throughput y latencia: ver tabla de benchmarks (44,48-57,71 tok/s de decodificacion; TTFT de 162,4-206,7 ms para ISL 512).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad del modelo base en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas de despliegue.

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-tt-model | 12B (denso) | 4.352 tokens (bundle) | Apache-2.0 | Tenstorrent Blackhole P150/P300 | Bundle de inferencia bfp4 con API OpenAI; sin benchmarks de calidad publicados |
| google/gemma-4-12B-it | 12B (denso) | no disponible en esta ficha | Apache-2.0 (upstream) | GPU convencionales | Modelo base original; contexto y cuantizaciones dependen del runtime |
| Alternativas de 12B en hardware no-GPU | no disponible | no disponible | no disponible | no disponible | No se han identificado en la informacion proporcionada |

## Limitaciones y advertencias

- Servicio solo texto: las entradas de imagen y audio no estan habilitadas en este bundle.
- Concurrencia limitada a un unico usuario (max_num_seqs: 1), lo que descarta cargas de produccion multiusuario.
- Contexto por defecto de 4.352 tokens, muy inferior al de otros despliegues del mismo modelo base.
- Decodificacion greedy por defecto en dispositivo, sin muestreo configurable documentado.
- Primera ejecucion lenta: los kernels TT-NN se compilan en la cache del bundle y cada nueva longitud de prompt se compila una vez.
- Dependencia estricta de hardware: requiere Linux x86_64, al menos un chip Blackhole y TT-KMD >= 2.11; no es portable a GPU.
- Sin datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la model card, por lo que no se puede evaluar la degradacion introducida por bfp4.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en esta ficha; deben consultarse en la model card de google/gemma-4-12B-it.
- Idiomas soportados no especificados en la informacion disponible.
- Licencia Apache-2.0 para scripts y servidor; los pesos mantienen la licencia upstream apache-2.0, pero conviene verificar los terminos de uso comercial de Gemma 4 en la ficha original de Google.
- El repositorio no almacena los pesos: depende de la disponibilidad del repositorio Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix (commit 64fc328c87c6).

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/gemma-4-12B-it-tt-model
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio de pesos Tenstorrent: https://huggingface.co/Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/4643e3a330d8e5e4f9b9e2ecf6ba9015f36c9fa6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/d402c27338b8f267a45f9dcf790f3bef5800e62b
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
