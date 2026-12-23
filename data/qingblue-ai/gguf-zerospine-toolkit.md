# qingblue-ai/gguf-zerospine-toolkit

## Resumen

`gguf-zerospine-toolkit` es un conjunto de herramientas de sistemas y utilidades neuro-simbolicas publicado por qingblue-ai bajo licencia Apache-2.0. No es un modelo de lenguaje en si mismo, sino un toolkit complementario para el modelo `qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K`, un modelo MoE de 35B parametros totales con ventana de contexto de 512K tokens. El paquete incluye un exoesqueleto de "Central-Brain" (`qb_cortex_lite.py`), un parcheador de pesos GGUF (`gguf_q8_spine_patcher.py`), un acelerador de lectura NVMe mediante `LD_PRELOAD` (`gguf_ple_thp_preload.c`), un saneador de datasets (`cleanroom_dataset_sanitizer.py`) y un auto-configurador (`qb_zerospine.py`).

El toolkit aborda problemas concretos de despliegue en produccion de modelos GGUF de gran contexto: la deriva en cadenas de razonamiento largas, el coste de lectura desde NVMe cuando el modelo excede la VRAM disponible, el sobrecoste de aplicar LoRA en tiempo de ejecucion y la contaminacion de datasets por fugas de benchmarks. Segun la model card, el componente `qb_cortex_lite.py` mejora metricas de matematicas del 87,50% al 96,88% y reduce las lecturas NVMe en un 95,00% (factor 20,0x) mediante `MADV_RANDOM` y `MADV_HUGEPAGE`.

La relevancia actual del paquete es operativa: propone un flujo de despliegue de un solo comando para servir un modelo de 38,86 GB con contexto de 512K en Linux, con guardas de seguridad (UID, permisos `022`, PIN de LAN de al menos 72 bits) y decontaminacion de datos a nivel de 13-gramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (toolkit de sistemas para modelos GGUF; el modelo objetivo es Qwen4-35B-A3B-ZeroSpine-512K) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 512K tokens (contexto objetivo del modelo soportado) |
| Tipos de cuantizacion | GGUF v3; promocion de matrices Spine a Q8_0; expertos IQ3_S sin tocar |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (v3) |

## Arquitectura y entrenamiento

El repositorio no contiene pesos de un modelo entrenado, sino codigo de infraestructura. Sus componentes principales son: `qb_cortex_lite.py` (v1.3.1, 2.029 lineas de codigo, sin dependencias), que implementa un arbitro de slots LIFO (`PinnedSlotArbiter`), un empalme AST de matematicas basado en token 198 con `bwrap`, una prueba de humo publica sin oraculo (`49/49` de paridad) y reparacion acotada de CoT en un salto; `gguf_ple_thp_preload.c`, una biblioteca `LD_PRELOAD` que aplica `MADV_RANDOM` sobre VMAs `ngram-` y `MADV_HUGEPAGE` de 2 MiB sobre arenas de computo; `gguf_q8_spine_patcher.py`, que promueve en streaming con RAM `O(1)` 74 matrices Spine a Q8_0 (+462,75 MiB) manteniendo 256 expertos IQ3_S; `qb_zerospine.py`, que perfila GPU/VRAM/SO y gestiona enlaces simbolicos Split-2 y un supervisor con 6 reintentos; y `cleanroom_dataset_sanitizer.py`, que aplica decontaminacion exacta de 13-gramas con cuarentena por entropia de Shannon.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO, ya que el paquete no entrena modelos. Las innovaciones tecnicas documentadas son de sistemas: aceleracion de lectura NVMe, promocion de precision en pesos GGUF sin coste de LoRA en runtime y reparacion acotada de cadenas de razonamiento.

## Capacidades

- Generacion de texto delegada al modelo objetivo Qwen4-35B-A3B-ZeroSpine-512K; el toolkit no genera texto por si mismo.
- Gestion de contexto largo de hasta 512K tokens mediante el auto-configurador `qb_zerospine.py`.
- Aceleracion de carga de pesos desde NVMe con `LD_PRELOAD` (hasta 20,0x segun la model card).
- Parcheo de pesos GGUF v3 en streaming con uso de RAM constante `O(1)`.
- Saneamiento de datasets con decontaminacion de 13-gramas (0,00% de solapamiento en mas de 371.529 13-gramas) y cuarentena de secretos por entropia.
- Arranque de `llama-server` con 12 flags gestionados automaticamente y supervisor con reintentos.
- Despliegue de un comando con guardas de seguridad: comprobacion de UID, permisos `022` y PIN de LAN de al menos 72 bits.
- Integracion con Ollama mediante un comando.
- Soporte de modo "thinking" acotado mediante reparacion de un salto en `qb_cortex_lite.py` (etiquetas think gestionadas por el toolkit).

## Casos de uso

- Despliegue de modelos GGUF de gran contexto en Linux: `qb_zerospine.py up --ctx 512k` perfila GPU, VRAM y sistema operativo y lanza `llama-server` con los flags adecuados, reduciendo 12 pasos manuales a uno.
- Servicio de inferencia con modelo de 38,86 GB en maquinas con VRAM insuficiente: el acelerador `LD_PRELOAD` reduce las lecturas NVMe de 24.678,72 MiB a 1.234,30 MiB (95,00% menos), haciendo viable el servicio con almacenamiento NVMe en lugar de RAM.
- Razonamiento matematico de precision en produccion: `qb_cortex_lite.py` aplica empalme AST y reparacion acotada de CoT, elevando la metrica de matematicas del 87,50% al 96,88% segun la model card.
- Eliminacion del coste de LoRA en runtime: `gguf_q8_spine_patcher.py` promueve 74 matrices Spine a Q8_0 en streaming, evitando la penalizacion de 10-14 tok/s que supone `--lora` en runtime y alcanzando 100,28 tok/s.
- Preparacion de datasets para entrenamiento o evaluacion: `cleanroom_dataset_sanitizer.py` elimina fugas de benchmarks con decontaminacion exacta de 13-gramas y cuarentena de credenciales y rangos RFC1918.
- Evaluacion de modelos con ventanas de 512K: el toolkit soporta pruebas tipo RULER (100,0% reportado) y configuracion Split-2 con auto-reparacion de enlaces simbolicos.
- Integracion en pipelines de CI/CD: el instalador de un comando (`curl ... | bash`) y `make && python3 qb_zerospine.py up` permiten automatizar el arranque de entornos de inferencia verificados.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del toolkit y comparan el estado con y sin los componentes del paquete. No se han verificado de forma independiente.

| Metrica | Baseline | Con toolkit | Notas |
|---|---|---|---|
| Matematicas | 87,50% | 96,88% | `qb_cortex_lite.py` v1.3.1 |
| HE+ | no disponible | 93,29% | HumanEval+ |
| LCBv6 | no disponible | 61,22% (Easy 100,0%) | LiveCodeBench v6 |
| RULER | no disponible | 100,0% (509,60x) | Contexto largo |
| Lecturas NVMe | 24.678,72 MiB (42,62% hit) | 1.234,30 MiB (97,14% hit) | `-95,00%` / 20,0x |
| Tokens por segundo | no disponible | 100,28 tok/s | Sin coste de LoRA |
| Paridad de prueba de humo | no disponible | 49/49 | Prueba publica sin oraculo |
| Solapamiento de 13-gramas | no disponible | 0,00% | Mas de 371.529 13-gramas |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo objetivo pesa 38,86 GB y el toolkit esta disenado para escenarios donde los pesos exceden la VRAM y se leen desde NVMe.
- GPU recomendadas: no disponibles en la informacion proporcionada; `qb_zerospine.py` perfila GPU y VRAM automaticamente.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `llama-server` (llama.cpp), Ollama (un comando), instalador `curl -fsSL https://qing.blue/assets/install.sh | bash`, y compilacion local con `make`.
- Latencia y throughput: 100,28 tok/s reportados con el parche Q8_0 Spine y sin coste de LoRA; no se dispone de latencia p50/p99.
- Requisitos de sistema: Linux con soporte de `LD_PRELOAD`, `MADV_HUGEPAGE` y `MADV_RANDOM`; almacenamiento NVMe para el modo acelerado.

## Comparativa con modelos similares

No disponible. El paquete es un toolkit de sistemas y no un modelo de lenguaje, por lo que no existen alternativas directamente comparables en la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo; su utilidad depende del modelo objetivo `qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K`, que debe descargarse por separado.
- Los datos de rendimiento provienen exclusivamente de la model card del autor y no se han verificado de forma independiente.
- El acelerador `gguf_ple_thp_preload.c` es especifico de Linux y depende de `LD_PRELOAD`, `MADV_HUGEPAGE` y `MADV_RANDOM`; no es portable a otros sistemas operativos.
- El instalador de un comando descarga y ejecuta un script remoto (`curl ... | bash`), lo que implica riesgos de seguridad en entornos de produccion.
- El toolkit solo declara soporte de ingles (`en`).
- La licencia Apache-2.0 permite uso comercial, pero el modelo objetivo puede tener condiciones adicionales no cubiertas por este repositorio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- Las cifras de mejora (96,88% en matematicas, 20,0x en NVMe) dependen de configuraciones especificas y pueden no reproducirse en otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/qingblue-ai/gguf-zerospine-toolkit
- Modelo objetivo en Hugging Face: https://huggingface.co/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K
- Modelo objetivo en ModelScope: https://modelscope.cn/models/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K
- GitHub del modelo objetivo: https://github.com/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K
- Perfil del autor en GitHub: https://github.com/qingblue-ai
- Sitio del autor: https://qing.blue
- Monografia M09 (Central-Brain): https://qing.blue/blog/monographs/
- Instalador: https://qing.blue/assets/install.sh
