# ProprietaryLegal/dsv41-dspark-drafter-tp2-nvlink

## Resumen

DeepSeek-V4.1-Flash TP2 DSpark drafter es un componente de decodificacion especulativa (drafter) publicado por PLI Labs, el brazo de investigacion abierta de Proprietary Legal Intelligence, para acelerar la inferencia de DeepSeek-V4.1-Flash en configuraciones de dos nodos DGX Spark (GB10). El artefacto no es un modelo de lenguaje completo, sino el estado de un worker remoto de DSpark que reparte el drafter entre dos RTX 3090 unidas por un puente NVLink (NV4), manteniendo el mismo contrato de comunicacion (CONTRACT v1.8) y el mismo puerto que la version de una sola tarjeta.

El objetivo es reducir el tiempo de drafting dentro de una ronda de decodificacion del modelo objetivo: al partir la cabeza, la atencion y los expertos enrutados entre dos GPUs, el worker remoto tarda menos, aunque solo ocupa una parte de la ronda. La ganancia medida se completa con un proxy de proceso asincrono que solapa el resto del ciclo. El repositorio es de codigo abierto bajo Apache 2.0 y esta orientado a un escenario muy concreto: offload de un modelo grande en x86 con dos DGX Spark como objetivo.

La ficha corresponde a un snapshot fechado el 23 de octubre de 2026 que reemplazo en produccion al worker de una sola RTX 3090. PLI Labs declaro retirado DGX sPLIce para DeepSeek-V4.1-Flash-1017 el 5 de noviembre de 2026 y redirige a la variante de dos DGX Spark con cuantizacion EXL3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa (DSpark) para DeepSeek-V4.1-Flash, con sharding tensor-parallel de grado 2 sobre cache de expertos EXL3 |
| Parametros totales | No disponible (no publicado en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el drafter opera sobre la ventana del modelo objetivo) |
| Tipos de cuantizacion | EXL3 2.75 bpw en el banco de expertos enrutados del modelo objetivo; el drafter usa los mismos tensores verificados que el worker de una tarjeta |
| Idiomas soportados | No disponibles (etiqueta `legal-ai` y `source-code` en los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensores PyTorch/exllamav3 verificados por receipt; extension CUDA precompilada para collectives |

## Arquitectura y entrenamiento

El worker ejecuta un unico proceso que controla las dos tarjetas con `--tp 2` y reparte el drafter de forma analoga al modelo objetivo: cabeza y Markov particionados por vocabulario con intercambio de argmax en cada paso de Markov; `wq_b` y atencion con head-split; `wo_a` con group-split; `wo_b` en paralelo por filas; expertos enrutados con channel-split (el banco EXL3 a `tp_size` 2) y experto compartido partido en columnas y filas. Permanecen replicados el embedding, el mHC, las normas, `wq_a`, `wkv`, el anillo KV, el enrutamiento y la confianza.

Las colectivas usan una extension CUDA propia (`code/dspark/worker/p2p/`) con envio one-shot sobre NVLink, flags de epoca, doble buffering y una palabra de error pegajosa con timeout. Las sumas parciales son fp32 y la suma es conmutativa, de modo que ambos rangos mantienen bits identicos. Cada rango captura sus CUDA graphs por separado y los reproduce en lockstep. El estado de peer se asigna fuera del allocator de segmentos expandibles de Torch, los fallos se replican y un contexto CUDA envenenado rechaza la reutilizacion. No se han publicado datos de entrenamiento: el artefacto es un snapshot de despliegue, no un modelo entrenado de cero.

## Capacidades

- Aceleracion de decodificacion especulativa del modelo objetivo DeepSeek-V4.1-Flash-1017 en configuracion de dos nodos GB10.
- Drafting remoto en modo capacidad con el cliente Spark de DeepSeek-V4.1-Flash.
- Offload repartido a un host x86 con dos RTX 3090 comunicadas por NVLink.
- Intercambio de argmax por paso de Markov entre rangos TP2.
- Captura y reproduccion de CUDA graphs por rango en lockstep.
- Manejo de errores pegajosos y recuperacion ante fallos de peer.
- Compatibilidad de contrato en el cable (CONTRACT v1.8) con el cliente Spark sin cambiar el overlay del objetivo.
- Contexto de uso: cadenas legales con revision por abogado y trabajo de codigo fuente (etiquetas `legal-ai` y `source-code`).

## Casos de uso

- Acelerar la atencion legal asistida por IA en un despliegue on-premise: el drafter reduce el tiempo de ronda cuando el modelo objetivo esta en dos DGX Spark y se dispone de dos RTX 3090 libres, sin modificar el cliente.
- Inferencia de codigo fuente en el mismo entorno offload: el worker mantiene el contrato remoto y permite servir un modelo grande con KV expandido sobre hardware consumer offload.
- Recuperacion de capacidad en un nodo replica: al sustituir la unidad de worker por el par NVLinked, el motor se reconecta sin tocar el proceso de servicio.
- Experimentacion con decodificacion especulativa en investigacion abierta: permite medir la ganancia de TP2 frente a una sola tarjeta en el mismo contrato.
- Evaluacion de collectives propios sobre NVLink: el codigo del p2p puede servir de base para otros sistemas de tensor-parallel de grado 2.
- Pruebas de recuperacion ante fallos de peer y contexto CUDA envenenado mediante los drills publicados.
- Solo para escenarios con dos GPU dedicadas a la tarea; no es una solucion generalista de chat o generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona gains de worker y de motor medidos, pero no incluye cifras concretas en el fragmento disponible.

## Requisitos de hardware

- Dos RTX 3090 con puente NV4 y acceso peer entre ellas.
- Dos nodos DGX Spark (GB10) como objetivo del offload y host x86 para el worker.
- Memoria a dimensionar con las observaciones por tarjeta, no con el tamano del checkpoint empaquetado.
- PyTorch, CUDA y exllamav3 en el entorno exacto probado, con la extension precompilada que elimina la compilacion en arranque.
- No se ha validado el rendimiento sobre PCIe-only: requiere NVLink o no esta cualificado.
- No se ha publicado VRAM estimada ni throughput en el fragmento disponible.
- Opciones de despliegue: worker remoto DSpark con el cliente Spark de DeepSeek-V4.1-Flash, complementado con el proxy de proceso asincrono.

## Comparativa con modelos similares

| Aspecto | dsv41-dspark-drafter-tp2-nvlink | dsv41-remote-dspark-drafter-3090 (una tarjeta) | DGX Megaspeed Honeypot (2xDGX Spark) |
|---|---|---|---|
| Funcion | Drafter remoto repartido en dos RTX 3090 | Drafter remoto en una RTX 3090 | Modelo objetivo EXL3 2.75 bpw en 2 DGX Spark |
| Grado de paralelismo | TP2 en worker | TP1 en worker | TP2 en objetivo |
| Interfaz | Mismo contrato v1.8 | Mismo contrato v1.8 | Cliente Spark compatible |
| Licencia | Apache 2.0 | No disponible en la informacion | No disponible en la informacion |
| Estado | Snapshot 23-10-2026 | Predecesor en produccion | Alternativa de dos nodos |

## Limitaciones y advertencias

- Snapshot retirado el 5 de noviembre de 2026 para DeepSeek-V4.1-Flash-1017; se recomienda la variante de DeepSeek-V4.1-Flash-1214.
- No es un modelo de lenguaje completo: solo sirve como drafter para el modelo objetivo concreto.
- Requiere dos GPU dedicadas; si se necesita la segunda para otra carga, pierde sentido.
- Exige acceso peer y un puente NVLink; el rendimiento por PCIe no esta cualificado.
- Un test de CPU correcto no valida el orden de las operaciones peer, la reproduccion de graphs ni los fallos pegajosos en hardware real.
- Riesgo de propagar errores de alucinacion del modelo objetivo; el drafter no los mitiga.
- No hay datos sobre sesgos, idiomas ni benchmarks en la informacion disponible.
- No se ha publicado latencia ni throughput medidos.
- Para uso legal exige revision por abogado y validacion propia, segun la intencion del autor.

## Enlaces

- [Hugging Face: ProprietaryLegal/dsv41-dspark-drafter-tp2-nvlink](https://huggingface.co/ProprietaryLegal/dsv41-dspark-drafter-tp2-nvlink)
- [Coleccion completa](https://huggingface.co/collections/ProprietaryLegal/deepseek-v41-flash-on-two-dgx-sparks)
- [Spark client](https://github.com/ProprietaryLegal/dsv41-remote-dspark-drafter-3090)
- [DGX sPLIce](https://github.com/ProprietaryLegal/DGX-sPLIce-DeepSeek-V4.1-Flash-2xDGX-Spark-2xRTX3090-drafter-x86-offload)
- [DGX Megaspeed Honeypot](https://github.com/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2)
- [Pesos DGX Megaspeed Honeypot](https://huggingface.co/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2)
- [Archivo fuente de octubre](https://github.com/ProprietaryLegal/dsv41-offload)
- [Measurement harness](https://github.com/ProprietaryLegal/dsv41-window-harness)
- [Sampled drafting](https://github.com/ProprietaryLegal/dsv41-sampled-drafting)
- [Informe de proyecto 27-10-2026](https://github.com/ProprietaryLegal/pli-labs/blob/main/research/dgx-spark-offload/2026-10-27-status-and-code.md)
- [PLI Labs](https://proprietarylegal.ai/labs.html)
- [Proprietary Legal Intelligence](https://proprietarylegal.ai)
- [EXL3 2.75 bpw LegalWeighted DGX Spark](https://huggingface.co/ProprietaryLegal/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-LegalWeighted-DGX-Spark)
