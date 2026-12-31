# Pearcenator/DeepSeek-V4.1-Flash-1214-IQR-V4-1.83bpw-RAD

## Resumen

DeepSeek-V4.1-Flash-1214 IQR-V4 1.83 bpw RAD es una cuantizacion mixta de muy baja precision (1,83 bits por peso) del checkpoint multimodal DeepSeek-V4.1-Flash-1214, publicada por el usuario Pearcenator dentro del ecosistema Radiance (formato `.rad`) y orientada a hardware AMD RDNA4, en concreto las Radeon AI PRO R9700 de 32 GiB. Incluye el tronco del modelo comprimido con IQR-V4 y una cabeza draft nativa MXFP4 (DSpark) para decodificacion especulativa, junto con torre de vision en BF16, MLA en INT8 rotado y tabla Engram en IQ4_NL.

El paquete ocupa 236,20 GiB en un unico contenedor `.rad`, lo que permite ejecutar el modelo con 4x 32 GiB de VRAM y 256 GiB de RAM (contexto de 512K) o con 2x 32 GiB de VRAM y 128 GiB de RAM (contexto de 128K), sin derrame de expertos a NVMe. Es relevante porque demuestra inferencia de un modelo multimodal de gran escala en GPUs de consumo profesional RDNA4 con licencia MIT y sin dependencia de CUDA.

No obstante, la propia model card marca la release como **deprecated** y no recomendada para produccion: la KLD nativa de referencia completa medida es 0,2244 de media (86,54 % de Top-1), muy por encima del umbral de calidad de 0,035 que fija el autor. La tabla de `0,011615` de KLD que aparece en la card mide solo el delta de cuantizacion de la tabla Engram, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con MLA, expertos compartidos, tabla Engram y drafter especulativo DSpark; cuantizacion mixta IQR-V4 |
| Parametros totales | No disponible (el repo ocupa 253,6 GB en contenedor `.rad` de 236,20 GiB; la card no declara el recuento de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 512K con 4x 32 GiB R9700 y 256 GiB de RAM; 128K verificado con 2x 32 GiB R9700 y 128 GiB de RAM |
| Tipos de cuantizacion | Tronco IQR-V4 de tasa mixta a 1,83 bpw; drafter nativo MXFP4; MLA y expertos compartidos INT8 rotado (`i8a8h`); cabeza LM `IQ8R`; tabla Engram `IQ4_NL`; torre de vision BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor Radiance `.rad` (`deepseek-v4.1-flash-1214-tp4-phaseb-b5-mxfp4.rad`, 236,20 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de DeepSeek (DeepSeek-V4.1-Flash-1214) con atencion multi-head latente (MLA), arquitectura de mezcla de expertos con expertos compartidos, una tabla de memoria Engram y una torre de vision. Sobre ese checkpoint, Pearcenator aplica una cuantizacion por capas con asignacion de tasas ponderada por trafico: el tronco (`blk.0..39`) usa IQR-V4 de tasa mixta a 1,83 bpw, mientras que el drafter DSpark (`blk.40..42`, 3 capas) se mantiene en MXFP4 nativo sin perdida. MLA y expertos compartidos se guardan en INT8 rotado (`i8a8h`), la cabeza LM en `IQ8R`, la tabla Engram en `IQ4_NL` y la torre de vision completa en BF16.

La parte especulativa se apoya en DSpark con una cabeza de confianza estatica entrenada (`dspark-conf.bin`, 537.616 bytes) que decide la profundidad de verificacion por token. Ademas se incluye un perfil de enrutamiento de expertos por capa (`ds41-1214-live-expert-profile-43l.json`) para fijar expertos calientes en VRAM. No hay informacion publicada en la card sobre tokens de entrenamiento del modelo base, composicion del dataset ni ajustes por RLHF/DPO; el trabajo descrito corresponde integramente a cuantizacion, empaquetado y optimizacion de inferencia sobre el checkpoint original.

## Capacidades

- Generacion de texto multilingue y conversacion multi-turno con plantilla de chat minja incrustada en el contenedor.
- Comprension de imagenes y texto (`image-text-to-text`), con torre de vision en BF16 sin cuantizar.
- Razonamiento de varios pasos y ventanas de contexto muy largas (hasta 512K tokens segun configuracion).
- Ejecucion de codigo y tareas de edicion de ficheros dentro de un pipeline de evaluacion BetterBench (categorias `code`, `file_edit`, `json`, `math`, `reasoning`, `summarization`, `chat`, `prose`).
- Decodificacion especulativa acelerada mediante el drafter DSpark con cabeza de confianza adaptativa.
- Ejecucion en paralelo de grados variables (TP2 y TP4) con caché KV en FP8 y 16 secuencias simultaneas en la configuracion de 512K.
- No se declaran capacidades de audio, tool calling explicito ni modos de "thinking"; la card menciona que la cuantizacion `u1` agresiva incrementa el numero de tokens de razonamiento.

## Casos de uso

- Inferencia multimodal en local sobre RDNA4: ejecutar el modelo en 2x o 4x Radeon AI PRO R9700 sin CUDA ni tarjetas NVIDIA, usando `configs/tp2-2x32gb-128gib-128k.yaml` o `configs/tp4-ds41-256gib.yaml` como punto de partida.
- Procesado de documentos largos con imagenes: los 128K tokens de contexto en la configuracion TP2 permiten enviar contratos, articulos o informes escaneados junto con texto largo en una sola peticion, manteniendo la torre de vision a precision completa.
- Evaluacion comparativa de cuantizaciones: los ficheros de `benchmarks/` (BetterBench 26.12.2.2 en pasadas multiples y KLD Engram de 16K) sirven como linea base para medir otras recetas de cuantizacion sobre el mismo checkpoint.
- Servidor de desarrollo con concurrencia moderada: la configuracion TP4 reporta 214,1 tok/s a concurrencia 4 y 232,4 tok/s a concurrencia 8, adecuado para pruebas de carga de hasta 16 secuencias.
- Prototipos de investigacion sobre decodificacion especulativa: el drafter DSpark es independiente del tronco, por lo que permite experimentar con profundidades de verificacion adaptativas sin cambiar los pesos cuantizados.
- Analisis de codigo y edicion automatizada en entornos internos: la card incluye resultados de categorias `code` (60,8 tok/s en TP2) y `file_edit` (69,4 tok/s), aunque el uso en produccion esta desaconsejado por la KLD alta.
- Replicacion academica de la receta: el fichero `ds41-phaseb-tp4-mxfp4-draft.recipe` y la matriz de 20 celdas en `configs/matrix/` permiten reproducir el proceso de cuantizacion y ajustar el presupuesto de VRAM/RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar como MMLU, HumanEval o GSM8K. La card reporta metricas de calidad de cuantizacion y de rendimiento de inferencia:

| Metrica de cuantizacion | Valor |
|---|---|
| KLD nativa de referencia completa (`--kld-top 0`, 149.229 tokens) | 0,2244 media |
| Top-1 nativa de referencia completa | 86,54 % |
| Umbral de calidad fijado por el autor | 0,035 |
| Delta KLD solo de la tabla Engram `IQ4_NL` vs E4M3 (16.812 posiciones, 13 documentos) | 0,011615 media / 0,089795 p99 |
| Acuerdo Top-1 del delta Engram | 94,71 % |
| Perplejidad del delta Engram | 6,0148 (0,99789x frente a E4M3) |
| KLD reportada previamente (V2 vs V1, cuantizado contra cuantizado) | 0,073 |

| Configuracion | Metricas de inferencia |
|---|---|
| 4x R9700, 128 GiB VRAM, 256 GiB RAM, Radiance v2.13.0 + TP4-Lab | Decode combinado 130,2 tok/s; concurrencia c=4/c=8: 214,1 / 232,4 tok/s; prefill en frio 64K: 7.613-7.710 tok/s; 5 pasadas: 127,7 tok/s decode, p99 27,5 ms, TTFT 91,6 ms; 20 pasadas: 121,9 tok/s decode, p99 26,8 ms, TTFT 91,2 ms |
| 2x R9700, 64 GiB VRAM, 128 GiB RAM, 5 pasadas/categoria, 120/120 ok | Decode combinado 58,3 tok/s (59,4 tok/s con page cache v2.12.1); prefill 16K/32K/64K: 3.127 / 3.569 / 3.629 tok/s; por categoria: `math` 70,6, `file_edit` 69,4, `json` 69,2, `summarization` 63,1, `code` 60,8, `reasoning` 48,0, `chat` 46,3, `prose` 45,7 tok/s |

## Requisitos de hardware

- VRAM minima verificada: 64 GiB en 2x Radeon AI PRO R9700 de 32 GiB, con 128 GiB de RAM del sistema, contexto de 128K, 4 secuencias y cero derrame de expertos a NVMe.
- Configuracion recomendada por el autor: 128 GiB en 4x R9700, 256 GiB de RAM, contexto de 512K, 16 secuencias y tabla Engram residente en RAM. No cabe en GPUs de consumo de escritorio: se necesita hardware profesional de 32 GiB por unidad como minimo.
- Requisito de memoria del sistema: al menos 128 GiB de RAM para TP2; 256 GiB para TP4 segun la configuracion publicada. El repo completo ocupa 253,6 GB en disco.
- Software de despliegue: stack Radiance v2.13.0 con TP4-Lab (ABI 53), imagen Docker `ghcr.io/pearcenator/radiance-tp4-lab:latest`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el contenedor `.rad` es propio de Radiance.
- Requisitos de red: PCIe 4.0 x16 con `tp-wire: exact` para el transporte entre GPUs.
- Rendimiento de referencia: 130,2 tok/s de decode con TP4 y 58,3 tok/s con TP2; 7,6K tok/s de prefill a 64K con TP4 y 3,6K tok/s con TP2.
- Limite termico usado en todas las pruebas: 210 W estrictos con -70 mV. No se especifican velocidades fuera de ese limite.

## Comparativa con modelos similares

No hay datos en la informacion proporcionada sobre cuantizaciones alternativas del mismo checkpoint (por ejemplo, la V1 a 2,08 bpw mencionada en la card) ni sobre otros checkpoints comparables. Los unicos puntos de referencia disponibles dentro de la propia card son:

| Version | Bits por peso | Tamano | KLD nativa completa | Estado |
|---|---|---|---|---|
| V1 IQR-V4 | 2,08 bpw | 15,74 GiB mayor que V2 | No disponible frente a nativa; 0,073 frente a V2 | Sustituida |
| V2 IQR-V4 (esta release) | 1,83 bpw | 236,20 GiB | 0,2244 | Deprecated, no recomendada para produccion |
| V3 IQ3R-4R (en preparacion) | ~3,19 bpw | No disponible | Objetivo <= 0,035 | Anunciada por el autor |

## Limitaciones y advertencias

- Estado **deprecated**: la card desaconseja explicitamente su uso en produccion. La KLD nativa de referencia completa es 0,2244, mas de seis veces por encima del umbral de 0,035 fijado por el autor.
- La cuantizacion `u1` agresiva infla el numero de tokens de razonamiento generados, lo que aumenta el coste y la latencia en tareas de razonamiento.
- Las cifras de KLD de la seccion Engram (`0,011615`) no son una medida de calidad del modelo completo y no deben interpretarse como tal.
- La tabla de rendimiento TP2 proviene de versiones anteriores del stack (`v2.12.0`/`v2.12.1`) con page cache; no refleja la build v2.13.0 usada en TP4.
- La gestion de expertos fuera de VRAM puede provocar derrames a NVMe si la configuracion no esta bien dimensionada; las configs publicadas se prueban para cero derrames, pero solo con los grados TP2 y TP4 documentados.
- La direccion de control de GLP v3 (`hc_fold_pre_engram`) en v2.13.0 exige `num-speculative-tokens: 0` y no puede convivir con DSpark.
- Se requiere recompilar los plugins out-of-tree contra ABI 53; un desajuste de ABI puede impedir la carga del contenedor.
- La ficha no proporciona datos de sesgos, cobertura de idiomas ni comportamiento fuera de las categorias evaluadas en BetterBench, por lo que el modelo debe tratarse con cautela en tareas de dominio o idioma no verificados.
- La licencia MIT afecta al artefacto cuantizado publicado; conviene revisar los terminos del checkpoint base DeepSeek-V4.1-Flash-1214 antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-IQR-V4-1.83bpw-RAD
- Checkpoint base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio RadianceTP4-Lab: https://github.com/Pearcenator/RadianceTP4-Lab
- Imagen Docker del stack: ghcr.io/pearcenator/radiance-tp4-lab:latest
