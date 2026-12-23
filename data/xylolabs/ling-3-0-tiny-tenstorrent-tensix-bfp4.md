# Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix-BFP4

## Resumen

Ling-3.0-tiny-Tenstorrent-Tensix-BFP4 es una version cuantizada en bloque de punto flotante (block floating point, formato `bfloat4_b`) del modelo base inclusionAI/Ling-3.0-tiny, publicada por Xylolabs para su ejecucion sobre las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo conserva la arquitectura hibrida `bailing_hybrid` del original —con atencion KDA y MLA combinadas con capas de mezcla de expertos— y se distribuye en un unico paquete de pesos de 4,794 GB empaquetados (frente a los 15,8 GB del repositorio completo).

La cuantizacion afecta a KDA, MLA, MLP denso, expertos y LM head en `bfloat4_b`, mientras que el resto de tensores permanece en bf16 o float32. El autor reporta una divergencia media de KL de 0,0903 frente al modelo BF16 sobre 16.276 posiciones de texto en ingles y coreano (WikiText-2 y Wikipedia en coreano), dentro de un limite de 1,5 veces la referencia Q4_K_M. La relevancia actual radica en que permite ejecutar un modelo de lenguaje moderno sobre hardware de inferencia no-GPU con un presupuesto de 38,3 W y 2,102 J/token en decodificacion.

La licencia es MIT, heredada del modelo original, y el proyecto se declara independiente de Tenstorrent Inc. El paquete incluye scripts de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`) y requiere el codigo de modelado original con `trust_remote_code=True`, Transformers 4.57.1 y flash-linear-attention 0.4.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido `bailing_hybrid` (atencion KDA y MLA, MLP denso y mezcla de expertos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point `bfloat4_b` (BFP4) en KDA, MLA, MLP denso, expertos y LM head; bf16/float32 en el resto |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | MIT (modelo original); codigo de modelado original bajo Apache-2.0 |
| Formato de pesos | safetensors empaquetados para Tensix (`bfp4/`), 4,794 GB empaquetados |
| Tamano del repositorio | 15,8 GB |
| Modelo base | inclusionAI/Ling-3.0-tiny |
| Libreria | transformers (con `trust_remote_code=True`) |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) via tt-metal, ttnn, tt-forge |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del base inclusionAI/Ling-3.0-tiny, que emplea la arquitectura `bailing_hybrid`: combina mecanismos de atencion lineal KDA (kernel-based linear attention) y MLA (multi-head latent attention) con bloques de MLP denso y capas de mezcla de expertos. La cuantizacion BFP4 se aplica de forma selectiva: KDA, MLA, MLP denso, expertos y LM head pasan a `bfloat4_b` (bloques de punto flotante de 4 bits con exponente compartido), mientras que el resto de tensores se mantiene en bf16 o float32 para preservar precision numerica.

El proceso de cuantizacion se describe en el repositorio `XylolabsInc/tensix-bfp-gptq` y requiere un reempaquetado especifico de pesos: en las capas 3, 7, 11, 15, 19 y 23, las proyecciones `q_b_proj` y `kv_a_proj_with_mqa` mantienen sus primeras 128 y 512 filas respectivamente y reordenan las ultimas 64 filas en indices pares seguidos de impares, de modo que los pares rotatorios se alineen con el formato de empaquetado Tensix. El autor no publica detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde al modelo base y no esta disponible en esta ficha.

## Capacidades

- Generacion de texto autoregresiva en modo base y con plantilla de chat (la evaluacion KL cubre ambos formatos).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Ling-3.0-tiny (no se detallan en la model card).
- Capacidades multilingues: la evaluacion de cuantizacion incluye ingles y coreano; el conjunto completo de idiomas no esta disponible.
- Ejecucion sobre NPU Tensix: soporte nativo para Wormhole y Blackhole mediante tt-metal, ttnn y tt-forge.
- Inferencia con atencion lineal (KDA) y MLA, lo que reduce el coste de memoria de la cache KV frente a atencion cuadratica clasica.
- Soporte de tool calling, function calling, agentes y modo de razonamiento: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Inferencia de bajo consumo en edge: el modelo se ejecuta en un chip Blackhole p300c con un limite de 180 W y un consumo medio de 38,3 W durante la decodificacion, lo que lo hace adecuado para despliegues en entornos con restricciones termicas o electricas donde no hay GPU disponible.
- Servidores de inferencia sobre NPU Tenstorrent: integracion en nodos TT-QuietBox 2 o similares mediante `tensix-runner`, con un throughput de 18,04 tok/s en tg128 y 285,93 tok/s en prefill pp512 sobre un solo chip.
- Prototipado de modelos hibridos con atencion lineal: util para investigadores que quieran evaluar el comportamiento de KDA y MLA en hardware no-GPU y comparar la divergencia numerica frente al modelo BF16.
- Despliegue con presupuesto de memoria reducido: el paquete empaquetado de 4,794 GB permite cargar el modelo en dispositivos con memoria limitada, frente a los 15,8 GB del repositorio completo.
- Evaluacion de tecnicas de cuantizacion BFP4: el modelo sirve como referencia reproducible para medir el impacto de `bfloat4_b` con una KL media de 0,0903 sobre 16.276 posiciones.
- Chat multilingue en ingles y coreano: la evaluacion del autor cubre ambos idiomas en modo plantilla de chat, por lo que es un caso de uso validado numericamente.
- Investigacion sobre reempaquetado de pesos para aceleradores: los scripts `pack_tensix.py` y `verify_grid.py` documentan el flujo de conversion de proyecciones con sufijo rotatorio.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, limite de 180 W), `tensix-runner` commit `9321318`, ttnn 0.83.0, un usuario, decodificacion sin trazar, media de 3 ejecuciones. Potencia y energia corresponden al chip sobre una decodificacion de 512 tokens.

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4/` | 1 | 285,93 | 18,04 | 18,25 | 18,22 | 38,3 | 2,102 |

Calidad de cuantizacion:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---:|---:|
| `bfp4/` | BFP4 (`bfloat4_b`) | 4,794 | 0,0903 |

La KL media se calcula sobre 16.276 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en modo plano y con plantilla de chat, con un limite de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica directamente; el modelo esta cuantizado para NPU Tensix. El paquete empaquetado ocupa 4,794 GB en disco y el repositorio completo 15,8 GB.
- GPU recomendadas: no disponible para GPU; el modelo esta orientado a Tenstorrent Wormhole y Blackhole. La quickstart requiere dependencias CUDA/FLA del codigo original, pero no se documentan requisitos de GPU.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) sobre tt-metal, ttnn 0.83.0 y tt-forge; Transformers 4.57.1 con `trust_remote_code=True` y flash-linear-attention 0.4.2 para el flujo de referencia.
- Latencia y throughput: 18,04 tok/s en tg128 con contexto 0, 18,25 tok/s con contexto 4096 y 18,22 tok/s en tg512; prefill pp512 a 285,93 tok/s; 38,3 W y 2,102 J/tok en decodificacion de 512 tokens sobre un Blackhole p300c.
- Flujo de preparacion: descarga con `hf download ... --include "bfp4/*"`, seguida de `pack_tensix.py` y `verify_grid.py`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Tenstorrent-Tensix-BFP4 | no disponible | no disponible | BFP4 para Tensix (Wormhole, Blackhole) | MIT | Hugging Face, 51 descargas |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | no disponible | BF16, GPU/CPU | MIT | Hugging Face |
| Referencia Q4_K_M del autor | no disponible | no disponible | Q4_K_M (GGUF) | no disponible | no disponible |

La comparativa se limita al modelo base y a la referencia Q4_K_M citada en la model card, ya que no se proporcionan datos de parametros, contexto ni rendimiento de alternativas de la misma categoria. No disponible para modelos comparables adicionales.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de KL de 0,0903 frente al modelo BF16; en tareas sensibles a precision numerica puede degradar la calidad respecto al original.
- El modelo requiere reempaquetado especifico de `q_b_proj` y `kv_a_proj_with_mqa` en las capas 3, 7, 11, 15, 19 y 23; una implementacion que no respete el orden de pares rotatorios producira resultados incorrectos.
- Depende de codigo de modelado personalizado (`trust_remote_code=True`), Transformers 4.57.1 y flash-linear-attention 0.4.2; versiones distintas pueden romper la compatibilidad.
- La evaluacion de calidad solo cubre ingles y coreano; el comportamiento en otros idiomas no esta verificado.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto en la informacion disponible.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La licencia MIT se hereda del modelo original; el codigo de modelado original conserva su cabecera Apache-2.0 y los scripts de Xylolabs tienen su propia licencia en `LICENSE-CODE`.
- El recuento de parametros no esta verificado y no debe inferirse el tamano ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner: https://github.com/XylolabsInc/tensix-runner
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.0-tiny-tenstorrent-tensix/
- Benchmarks del repositorio: ./BENCHMARKS.md
