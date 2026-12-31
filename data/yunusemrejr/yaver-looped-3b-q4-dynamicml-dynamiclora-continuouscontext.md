# yunusemrejr/YAVER-Looped-3B-Q4-DynamicML-DynamicLoRA-ContinuousContext

## Resumen

YAVER-Looped-3B es una variante experimental del modelo SmolLM3-3B de HuggingFaceTB, publicada por el usuario yunusemrejr, que introduce tres modificaciones sobre el backbone original: un nucleo recurrente con repeticion de capas ("looped transformer") en las capas 14 a 19, cuatro adaptadores LoRA dinamicos en paralelo acompanados de motores neuronales de meta-cognicion, y un anillo KV continuo de memoria constante (O(1)) con attention sinks para conversaciones de duracion indefinida.

El modelo se distribuye empaquetado en un formato binario propio (`.yvr` v1) con cuantizacion mixta Q4_0/Q8_0 orientada a CPU x86-64 con AVX2/FMA/F16C, con un runtime en C++20 que no requiere GPU. El contexto por defecto es de 4096 tokens con 64 tokens de sink, y la arquitectura mantiene la configuracion de SmolLM3-3B: 36 capas, hidden size 2048, GQA 4:1, vocab de 128256 y patron RoPE/NoPE 3:1.

Es relevante para desarrolladores que necesitan inferencia offline-first en hardware de consumo (portatiles con Ryzen, por ejemplo) con memoria acotada independientemente de la longitud de la conversacion, y para investigadores interesados en tecnicas de profundidad recurrente y fusion de adaptadores dinamicos. La licencia es MIT para el codigo y las extensiones del autor, mientras que los pesos base derivan de SmolLM3-3B bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de SmolLM3-3B con nucleo recurrente ("looped") en capas 14–19, GQA 4:1 y patron RoPE/NoPE 3:1 |
| Parametros totales | 3B (tamano nominal del backbone SmolLM3-3B; el numero exacto no se detalla en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens por defecto (anillo KV FIFO) + 64 tokens de attention sinks; ventana efectiva continua en conversaciones de duracion indefinida |
| Tipos de cuantizacion | Q4_0 (grupo 32, 18 bytes/bloque), Q8_0 (grupo 32, 34 bytes/bloque), F16, F32; asignacion mixta: embeddings/lm_head en Q8_0, proyecciones de las 36 capas en Q4_0 |
| Idiomas soportados | Ingles, turco, aleman, frances, espanol |
| Licencia | MIT (codigo, runtime, formato binario y adaptadores del autor); pesos base SmolLM3-3B bajo Apache 2.0 |
| Formato de pesos | `.yvr` v1 (formato binario propio, little-endian, alineacion a 64 bytes) y `.ylora` v1 para adaptadores; no se publica safetensors ni GGUF |

Detalles adicionales del backbone: `vocab_size` 128256 (embeddings atados con `lm_head`), `hidden_size` 2048, `intermediate_size` 11008, `num_layers` 36, `num_heads` 16, `num_kv_heads` 4, `head_dim` 128, `rms_norm_eps` 1e-6, `rope_theta` 5000000.0. Tokens especiales: `bos=128000`, `im_start=128011`, `im_end=128012`, `think_start=128002`, `think_end=128003`, `tool_call_start=128015`, `tool_call_end=128016`, `tool_resp_start=128013`, `tool_resp_end=128014`.

## Arquitectura y entrenamiento

El backbone reproduce la configuracion de SmolLM3-3B (36 capas, atencion GQA 4:1 con 4 cabezas KV, alternancia RoPE/NoPE en proporcion 3:1, `rope_theta` de 5e6). Sobre esa base se anaden tres piezas propias descritas en la model card:

- **Looped Recurrent Core (capas 14–19):** el bloque de capas 14 a 19 se ejecuta una vez (`T=1`) por defecto y dos veces (`T=2`) cuando un controlador de bucle lo decide. La segunda pasada usa un slot KV independiente del primero y una conexion residual con cuello de botella (`bridge_down` de 2048 a 256, activacion SiLU, `bridge_up` de 256 a 2048, normalizado con `bridge_norm`) mas un `step_embed` especifico por paso. La fusion final es una gated residual: `h_out = h_0 + tanh(gate_alpha) * (h_1 - h_0)`, inicializada con `gate_alpha` a cero para que el modelo sea identidad al arranque. En inferencia, la segunda pasada se activa si el `LoopControllerEngine` supera umbral 0.5, si el `ChaosAnomalyDetector` dispara `escalate_loop`, o si se fuerza con `/loop 2`.
- **Dynamic LoRA y motores de meta-cognicion:** la model card menciona cuatro adaptadores LoRA dinamicos en paralelo y tres motores neuronales de meta-cognicion integrados, aunque solo se detallan por nombre (`LoopControllerEngine`, `ChaosAnomalyDetector`) y no se documenta el resto de componentes ni sus hiperparametros.
- **Continuous KV Ring:** estructura de memoria constante con 64 tokens de sink nunca evictados mas un anillo FIFO de 4096 posiciones. Las capas con bucle mantienen dos slots KV independientes. El almacenamiento es pre-RoPE y, al evictar entradas, se aplica una reindexacion con RoPE relativa que preserva las distancias relativas entre claves activas y consultas. El estado del anillo se puede serializar y restaurar mediante un snapshot `YKVMETA1`.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, la procedencia concreta del ajuste fino ni si hubo etapas de RLHF/DPO. Las inicializaciones documentadas (Kaiming uniform para `bridge_down`, ceros para `bridge_up` y `gate_alpha`) sugieren un diseno conservador, pero no se indica el regimen de entrenamiento de estas extensiones.

## Capacidades

- Generacion de texto autoregresiva en cinco idiomas (ingles, turco, aleman, frances y espanol).
- Razonamiento extenso mediante el token especial think (`think_start=128002`, `think_end=128003`), heredado del formato de SmolLM3.
- Soporte de tool calling con tokens dedicados (`tool_call_start/end`, `tool_resp_start/end`), lo que permite function calling estructurado.
- Ejecucion en profundidad adaptativa: el bucle de las capas 14–19 se puede escalar a dos pasadas cuando los motores de control lo consideran necesario, anadiendo capacidad de computo sin cambiar el peso del modelo.
- Conversaciones de duracion indefinida con memoria acotada gracias al anillo KV con attention sinks y reindexacion RoPE relativa.
- Persistencia de estado conversacional mediante snapshots `YKVMETA1` del anillo KV.
- Inferencia offline en CPU x86-64 con SIMD AVX2/FMA/F16C y un maximo de 6 hilos, sin dependencia de GPU.
- No se documentan capacidades de vision, audio ni generacion de imagenes.

## Casos de uso

- **Asistentes offline en portatiles x86:** el runtime en C++20 con cuantizacion Q4_0 permite ejecutar el modelo en un Ryzen 5 7530U con 4 hilos o menos y sin GPU, lo que lo hace adecuado para escenarios sin conectividad o con requisitos de privacidad estrictos.
- **Atencion al cliente de sesion larga:** el anillo KV de 4096 posiciones con 64 sinks evicta las entradas mas antiguas sin perder los tokens de anclaje, manteniendo uso constante de RAM durante conversaciones que superen el limite nominal.
- **Agentes con function calling:** los tokens `tool_call`/`tool_resp` integrados en el vocabulario permiten integrar el modelo en flujos de agentes que llaman a APIs externas y consumen resultados estructurados.
- **Telemetria de entorno local:** los motores de control expresados en la model card (`LoopControllerEngine`, `ChaosAnomalyDetector`) pueden consumir senales de unida de ejecucion local para modular el numero de pasadas del bucle; no obstante, las interfaces concretas no estan documentadas.
- **Investigacion sobre profundidad recurrente:** el diseno de las capas 14–19 con gate inicializado a cero y `bridge` de cuello de botella de 256 dimensiones permite estudiar como evoluciona la precision de la segunda pasada y que distribucion de rutas de profundidad surge.
- **Procesado multilingue de documentos tecnicos:** el vocabulario de 128256 tokens en Q8_0, con soporte declarado de cinco idiomas, admite tareas de extraccion y resumen sobre textos en ingles, turco, aleman, frances o espanol.
- **Despliegue en entornos con memoria limitada:** el repo ocupa 2.6 GB; con Q4_0 para las 36 capas el peso en memoria es inferior al de un checkpoint en F16, adecuado para dispositivos con 4–8 GB de RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM/RAM estimada en inferencia:** no se proporciona un desglose exacto de bytes por tensor. El repositorio ocupa 2.6 GB, lo que es una cota superior razonable para el peso en disco; con Q4_0 en proyecciones y Q8_0 en embeddings, el pico de memoria en ejecucion sera del orden de varios GB, pero el autor no publica la cifra exacta.
- **GPU recomendadas:** el diseno apunta explicitamente a CPU x86-64 con AVX2/FMA/F16C; no se recomiendan ni documentan GPU concretas (A100, H100, RTX 4090) porque el runtime publicado no usa CUDA.
- **Compatible con GPU de consumo:** no disponible; el modelo no esta pensado para ejecutarse en GPU de consumo con el runtime publicado.
- **Opciones de despliegue:** el runtime propio en C++20 del repositorio GitHub (`src/model/engine.cpp`, `kv_ring.cpp`, `yvr_format.hpp`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.yvr` y `.ylora` es propio y no coincide con GGUF ni safetensors.
- **Latencia y throughput:** no disponibles. Solo se indica un limite operativo de 6 hilos en el CPU de referencia (AMD Ryzen 5 7530U).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| YAVER-Looped-3B | 3B nominales | 4096 + 64 sinks, ventana continua via anillo KV | MIT (extensiones) + Apache 2.0 (base) | `.yvr`, `.ylora` propios | Looped layers 14–19, LoRA dinamico, runtime CPU C++20 |
| SmolLM3-3B | 3B | Definido por el backbone (no se detalla en esta ficha) | Apache 2.0 | Safetensors, GGUF (en el proyecto original) | Modelo base del que derivan los pesos y los tokens especiales |
| Otros modelos de 3B con atencion de ventana arbitraria | no disponible | no disponible | no disponible | no disponible | Se indica "no disponible" porque no se han identificado comparables concretos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo se publica el 27 de diciembre de 2026, con 0 descargas y 0 likes, y sin datos de benchmarks; no hay evidencia externa de su rendimiento respecto a SmolLM3-3B.
- No se documentan datos de entrenamiento, procedencia del ajuste fino, ni si las extensiones (looped core, LoRA dinamicos, motores de meta-cognicion) han pasado por validacion independiente; la inicializacion conservadora sugiere que a priori la segunda pasada no altera la salida hasta ser entrenada, pero no se indica si lo fue.
- Riesgo de alucinacion estandar en modelos de 3B; no se han publicado evaluaciones de fidelidad ni de tasas de error en tool calling.
- Ventana nominal de 4096 tokens: el anillo KV evita el crecimiento de memoria, pero las entradas evictadas solo son recuperables a traves de los 64 tokens de sink y la reindexacion RoPE relativa; la recuperacion exacta de contenido antiguo no esta garantizada.
- El idioma espanol esta listado entre los cinco soportados, pero no hay evaluaciones especificas por idioma.
- El formato binario `.yvr`/`.ylora` es propio y no es compatible con ecosistemas de inferencia habituales (vLLM, llama.cpp, TGI), lo que limita la portabilidad.
- La licencia MIT cubre el codigo y las extensiones; los pesos base heredan Apache 2.0 de SmolLM3-3B, por lo que conviene revisar el archivo `NOTICE` antes de redistribuir.
- Los tokens especiales declarados (`tool_call`, `think`) siguen la convencion de SmolLM3, pero el comportamiento real de esos modos no se ha verificado publicamente.
- El runtime esta afinado para CPU x86-64 con AVX2; en ARM o sin esas instrucciones no se indica si compila o funciona correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/yunusemrejr/YAVER-Looped-3B-Q4-DynamicML-DynamicLoRA-ContinuousContext
- GitHub: https://github.com/yunusemrejr/yaver
- ModelScope: https://www.modelscope.ai/models/yunusemrejr/YAVER-Looped-3B-Q4-DynamicML-DynamicLoRA-ContinuousContext
- Especificacion del formato binario: `YVR_FORMAT.md` (referenciado en la model card del repositorio)
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
