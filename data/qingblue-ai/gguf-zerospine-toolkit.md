# qingblue-ai/gguf-zerospine-toolkit

## Resumen

`gguf-zerospine-toolkit` es un conjunto de herramientas de sistemas y utilidades neuro-simbólicas publicado por QingBlue (`qingblue-ai`) como complemento para el modelo phare `qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K`, un modelo de 35.000 millones de parámetros (38,86 GB en pesos) con arquitectura Mixture-of-Experts y una ventana de contexto de 512.000 tokens. El paquete agrupa cuatro piezas: un exoesqueleto central `Cortex-Lite` (`qb_cortex_lite.py`), un parcheador de pesos GGUF v3 que promueve matrices Spine a `Q8_0`, un acelerador de lectura NVMe basado en `LD_PRELOAD` (`gguf_ple_thp_preload.c`) y un autoajustador de lanzamiento (`qb_zerospine.py`), junto con un saneador de duplicados para datasets (`cleanroom_dataset_sanitizer.py`).

El problema que aborda es el coste de ejecutar modelos MoE de gran contexto en hardware convencional: la carga de expertos desde NVMe, la deriva de razonamiento en cadenas de pensamiento largas y la sobrecarga de adaptadores LoRA en tiempo de ejecución. Las ganancias declaradas por el autor incluyen una reducción del 95 % en lecturas NVMe (20,0x), `100,28 tok/s` sin coste LoRA y mejoras en evaluación matemática (`96,88 %` frente a `87,50 %`).

La versión actual es la 1.3.0 (actualizada el 24 de diciembre de 2026), distribuida bajo licencia Apache-2.0 en inglés. Su relevancia ahora radica en que documenta técnicas de ingeniería de despliegue (hugepages, readahead selectivo, poda de cuantización selectiva) aplicables a cualquier inferencia de modelos MoE de gran tamaño con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Toolkit de sistemas para inferencia GGUF (no es un modelo con pesos propios); el modelo objetivo es un MoE Qwen4-35B-A3B |
| Parametros totales | No disponible (el modelo objetivo tiene 35B; los componentes del toolkit son código C y Python) |
| Parametros activos | No disponible (el modelo objetivo se denomina A3B, lo que sugiere 3B activos, no confirmado en la información proporcionada) |
| Longitud de contexto | 512k tokens (objetivo del `qb_zerospine.py`) |
| Tipos de cuantizacion | GGUF `Q8_0` (Spine, 74 matrices) e `IQ3_S` (expertos, 256 matrices) |
| Idiomas soportados | English (etiqueta `en`; el toolkit incluye README en ingles y en chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (herramientas de parcheo en streaming O(1) de RAM) |

## Arquitectura y entrenamiento

El repositorio no es un modelo entrenado, sino un conjunto de utilidades de sistemas. `qb_cortex_lite.py` (2.029 LOC, v1.3.1) implementa un exoesqueleto neuro-simbólico de dependencia cero con un `PinnedSlotArbiter` LIFO, una técnica de inserción AST para aritmética con `bwrap` en token 198, un arnés de humo con paridad 49/49 y una reparación de cadena de pensamiento de un salto (1-hop), lo que reduce la deriva en razonamiento de contexto largo. El documento citado menciona etiquetas think y problemas como `id_slot=-1` y desincronización en SSE dividido.

`gguf_ple_thp_preload.c` se engancha mediante `LD_PRELOAD` para aplicar `MADV_RANDOM` sobre los VMAs `ngram-` y `MADV_HUGEPAGE` de 2 MiB sobre las arenas de cómputo, con guardas estrictas de UID y permisos (`022`). `gguf_q8_spine_patcher.py` promueve en streaming las 74 matrices Spine a `Q8_0` (+462,75 MiB) dejando intactos 256 expertos `IQ3_S`, lo que elimina el adaptador LoRA en tiempo de ejecución. `qb_zerospine.py` automatiza el perfilado de GPU/VRAM/SO, el autoarreglo de symlinks Split-2, un supervisor con seis reintentos y un guardia de PIN LAN de al menos 72 bits. `cleanroom_dataset_sanitizer.py` elimina duplicados con ventanas de 13 gramos y cuarentena de secretos por entropía de Shannon.

No consta información sobre datos de entrenamiento del modelo objetivo más allá de las cifras de rendimiento declaradas; los datos disponibles son de ingeniería de inferencia, no de preentrenamiento.

## Capacidades

- El toolkit exporta su funcionalidad sobre el modelo objetivo; las capacidades listadas se refieren a los benchmarks declarados por el autor sobre `Qwen4-35B-A3B-ZeroSpine-512K`.
- Razonamiento matemático con reparación de cadena de pensamiento: `96,88 %` frente al `87,50 %` de referencia.
- Evaluación de código tipo HumanEval (`HE+ 93,29 %`) y LiveCodeBench v6 (`LCBv6 61,22 %`, con `Easy 100,0 %`).
- Evaluación de contexto largo: RULER al `100,0 %` con velocidad de `509,60x`.
- Carga selectiva de expertos (Spine / Expert) mediante GGUF `Q8_0`/`IQ3_S`.
- Aceleración de lectura NVMe con `LD_PRELOAD` y hugepages THP.
- Arranque automatizado de `llama-server` con contexto de 512k y supervisión con `--with-cortex`.
- Guardia de PIN LAN para endpoints y generación de una orden de lanzamiento para Ollama.

## Casos de uso

- Despliegue de un modelo MoE de 35B con contexto de 512k en un servidor único: `qb_zerospine.py` perfila GPU, VRAM y sistema operativo y lanza `llama-server` con los 12 parámetros necesarios sin configuración manual.
- Servicio de razonamiento matemático de producción: el exoesqueleto `qb_cortex_lite.py` aplica la inserción AST con `bwrap` y la reparación 1-hop, con una mejora declarada de casi diez puntos sobre evaluación matemática de referencia.
- Inferencia con experto en NVMe: el acelerador `gguf_ple_thp_preload.c` reduce las lecturas NVMe de `24.678,72 MiB` a `1.234,30 MiB` (95 % menos) sin modificar el cliente de inferencia.
- Eliminación de adaptadores LoRA en inferencia: el parcheador `gguf_q8_spine_patcher.py` convierte las matrices Spine a `Q8_0` para recuperar `100,28 tok/s` frente a la pérdida de `10-14 tok/s` del uso dual `--lora`.
- Limpieza de datasets de evaluación: `cleanroom_dataset_sanitizer.py` detecta solapamiento de 13 gramos (`0,00 %` sobre `371.529+` gramos) y pone en cuarentena secretos por entropía de Shannon antes de publicar un dataset.
- Auditoría de fugas OPSEC en repositorios: el filtro del saneador evita la exposición accidental de credenciales y rangos RFC1918 en dataset o artefactos de entrenamiento.
- Arranque de instancia Ollama replicada: la orden de lanzamiento de `qb_zerospine.py` genera el comando de Ollama con el contexto y las banderas del toolkit ya configuradas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente en esta ficha):

| Evaluación | Con toolkit (v1.3.x) | Referencia / base | Mejora declarada |
|---|---|---|---|
| Matemáticas (no especificado) | 96,88 % | 87,50 % | +9,38 p.p. |
| HumanEval (`HE+`) | 93,29 % | no disponible | no disponible |
| LiveCodeBench v6 | 61,22 % (Easy 100,0 %) | no disponible | no disponible |
| RULER | 100,0 % (`509,60x`) | no disponible | no disponible |
| Lectura NVMe (MiB) | 1.234,30 MiB | 24.678,72 MiB | -95,00 % / 20,0x |
| Acierto de caché NVMe | 97,14 % | 42,62 % | +54,52 p.p. |
| Velocidad de decodificación | 100,28 tok/s | coste LoRA de -10 a -14 tok/s | sin coste LoRA |
| Acierto Tier-1 OEC | 84,78 | no disponible | no disponible |
| Solapamiento 13-gramos | 0,00 % | no disponible | no disponible |

No hay comparación con modelos de terceros ni datos de MMLU o GSM8K en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no especificada en la model card; el modelo objetivo ocupa 38,86 GB en pesos, y el parche `Q8_0` añade 462,75 MiB.
- GPU recomendadas: no disponibles (el toolkit perfila automáticamente GPU y VRAM, pero no lista modelos concretos).
- Cabe en GPU de consumo: no confirmado; con 38,86 GB de pesos, un único GPU de 24 GB no es suficiente sin descarga a NVMe, que es precisamente lo que el toolkit acelera.
- Opciones de despliegue: `llama.cpp` (`llama-server` con 12 banderas gestionadas por `qb_zerospine.py`), integración con Ollama mediante órdenes generadas, y `LD_PRELOAD` del acelerador PLE/THP.
- Requisitos del sistema: Linux, permisos de usuario para `MADV_HUGEPAGE` y THP, NVMe para el almacenamiento del experto.
- Latencia y throughput: `100,28 tok/s` (por el autor); lecturas NVMe reducidas de 24.678,72 MiB a 1.234,30 MiB; hit de caché de `97,14 %`.
- El script de instalación remoto (`curl -fsSL https://qing.blue/assets/install.sh | bash`) descarga y ejecuta código del autor; conviene auditar antes de ejecutar en producción.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con modelos o toolkits de terceros. El único punto de comparación interna es la variante base del propio modelo `qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K` frente al resultado con el toolkit (matemáticas `87,50 %` frente a `96,88 %`, y `78,13 %` de deriva de arrastre descrita).

## Limitaciones y advertencias

- No es un modelo con pesos: el repositorio del toolkit no contiene checkpoints; el ID de etiqueta apunta a `Qwen4-35B-A3B-ZeroSpine-512K` alojado en ModelScope y Hugging Face. Si estos no son accesibles, el toolkit no sirve por sí solo.
- Descargas y likes en Hugging Face: 0 en la fecha de la ficha; revisión comunitaria muy limitada del código C y de los scripts de instalación.
- Ejecución de instalación remota por `curl | bash` desde un dominio del autor (`qing.blue`): riesgo de cadena de suministro y dependencia de disponibilidad del dominio.
- Los benchmarks (`96,88 %` en matemáticas, `HE+ 93,29 %`, `LCBv6 61,22 %`, `RULER 100 %`) son afirmaciones del autor no verificadas de forma independiente y sin especificación del conjunto de evaluación.
- Sesgos conocidos: no documentados en la información disponible; el idioma declarado es solo inglés (`en`), por lo que no hay garantía de rendimiento multilingüe.
- Riesgo de alucinación: no documentado para el modelo objetivo; el exoesqueleto incluye una reparación 1-hop que puede enmascarar errores, pero no los elimina en dominios ajenos a los evaluados.
- Limitaciones de licencia: Apache-2.0 permite uso comercial, pero se aplica únicamente al código del toolkit; los pesos del modelo objetivo tienen su propia licencia, no especificada en la información disponible.
- La dependencia de `LD_PRELOAD` y `MADV_HUGEPAGE` hace que el comportamiento varíe por distribución y kernel de Linux; no hay soporte declarado para Windows o macOS.
- Las técnicas de parcheo de GGUF modifican archivos de pesos de forma irreversible sin copia de seguridad; conviene preservar la versión original.

## Enlaces

- Hugging Face del toolkit: https://huggingface.co/qingblue-ai/gguf-zerospine-toolkit
- Modelo objetivo en Hugging Face: https://huggingface.co/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K
- Modelo objetivo en ModelScope: https://modelscope.cn/models/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K
- Repositorio GitHub del modelo: https://github.com/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K
- Perfil del autor en GitHub: https://github.com/qingblue-ai
- Sitio del autor: https://qing.blue
- Monografía M09 (Cortex-Lite KV-splice): https://github.com/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K/blob/main/docs/en/M09-cortex-lite-kv-splice-exoskeleton.md (enlace relativo de la model card)
- Índice de monografías (EN): https://github.com/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K/blob/main/docs/en/INDEX.md (enlace relativo)
- Índice de monografías (ZH): https://github.com/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K/blob/main/docs/zh/INDEX.md (enlace relativo)
- Suite web 1+14: https://qing.blue/blog/monographs/
- Script de instalación remoto: https://qing.blue/assets/install.sh
