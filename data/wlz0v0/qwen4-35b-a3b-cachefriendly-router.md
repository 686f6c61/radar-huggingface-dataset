# wlz0v0/Qwen4-35B-A3B-CacheFriendly-Router

## Resumen

Qwen4-35B-A3B-CacheFriendly-Router es un parche de pesos del router MoE (mixture of experts) de tan solo 80 MiB que sustituye las matrices `blk.0..39.ffn_gate_inp.weight` del modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario wlz0v0 y representa aproximadamente el 0,06 % de los parametros totales del modelo original. No es un modelo nuevo, sino un conjunto de pesos de enrutamiento estatico optimizado para reducir fallos de cache cuando se ejecuta con offloading de expertos en `llama.cpp` (`-cmoe` / `--moe-cache-mib`).

El problema que resuelve es el trafico constante por PCIe y NVMe que genera el enrutamiento dinamico de un MoE de 35B parametros cuando no cabe entero en VRAM. Al hacer el enrutamiento mas predecible entre pasos de decodificacion, el experto activado tiende a permanecer en cache: el autor reporta entre un 30 % menos de fallos de cache y mejoras de velocidad de decodificacion de entre +15,9 % y +22,5 % sobre la decodificacion especulativa oficial (`draft-mtp`), sin perdidas de precision medibles en HumanEval (164 problemas) ni en GSM8K (200 problemas).

Su relevancia actual es practica: permite obtener ganancias de rendimiento relevantes en GPU de consumo (16 GiB de VRAM, caso de una AMD RX 9070 XT) aplicando un parche reversible de un segundo sobre un GGUF ya cuantizado, sin modificar el motor de inferencia ni anadir memoria en tiempo de ejecucion (`alpha = 0`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer; el parche solo afecta a las matrices de gate del router (`ffn_gate_inp.weight`) |
| Parametros totales | 35B en el modelo base (A3B implica aproximadamente 3B activos); el parche pesa 80 MiB, un 0,06 % del total |
| Parametros activos | Aproximadamente 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada; los ejemplos de ejecucion usan `-c 4096` |
| Tipos de cuantizacion | El parche se distribuye en F32 (`qwen4_35b_a3b_cache_router_f32.safetensors`) y se aplica sobre GGUF cuantizados (`Q4_K_XL`, `Q4_K_M`, `Q5_K_M`, `Q6_K`, `Q8_0`) donde los pesos del router permanecen sin cuantizar en F32, F16 o BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (parche de 80 MiB) y GGUF (modelo base parcheado en sitio) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: cada capa del bloque feed-forward dispone de un router estatico cuyo peso de gate decide que expertos se activan por token. El parche de wlz0v0 sustituye exclusivamente esos pesos de gate en las 40 capas (`blk.0` a `blk.39`) por una version "cache-friendly", disenada para que la distribucion de expertos seleccionados sea mas estable y repetitiva entre tokens consecutivos, de modo que un esquema de cache de expertos en `llama.cpp` acierte mas a menudo. No se anade ningun mecanismo de EMA en tiempo de ejecucion ni se cambia el grafo de computo: la inferencia usa enrutamiento estandar (`alpha = 0`).

No hay informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) ni sobre el procedimiento concreto de construccion del router en el parche. Si se detalla la integracion: funciona con `llama.cpp` estandar mediante un script en Python >= 3.9 con `numpy` que aplica un parche reversible de aproximadamente un segundo (copia de seguridad de los 80 MiB originales y restauracion bit a bit con `restore`). La aceleracion se apoya en dos piezas: el cache de expertos MoE (`-cmoe --moe-cache-mib`) y la decodificacion especulativa `--spec-type draft-mtp --spec-draft-n-max 3`, con la variable `LLAMA_MOE_CACHE_DIRECT_IO=1` recomendada para lecturas directas de expertos en NVMe.

## Capacidades

- Generacion de texto y razonamiento: el parche no altera las capacidades del modelo base; los benchmarks miden matemematicas escolares (GSM8K) con `--reasoning off`.
- Generacion de codigo: evaluado con HumanEval (164 problemas), con 140/164 aciertos (85,4 %) usando el parche frente a 138/164 (84,1 %) en la version original.
- Enrutamiento MoE optimizado para cache: reduce fallos de cache (`-cmoe`) y transferencias PCIe H2D y NVMe directas.
- Compatibilidad con decodificacion especulativa `draft-mtp` de `llama.cpp` sin cambios en el motor.
- Aplicacion y restauracion reversibles sobre GGUF de un solo archivo o partidos en shards.
- Capacidades multilingues, tool calling, agentes o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de 35B en GPU de consumo con offloading: el parche reduce el trafico de expertos cuando el modelo no cabe en VRAM; con 16 GiB y `--moe-cache-mib 7680` se obtiene un rendimiento de decodificacion un 15,9 % (HumanEval) y un 22,5 % (GSM8K) superior sobre la version original con especulacion activa. Es el escenario principal del proyecto.
- 服务/pipeline de autocompletado de codigo: HumanEval completo a 85,4 % de Pass@1 y 34,11 tok/s de media de decodificacion en una RX 9070 XT, con un tiempo total de 823,4 s frente a 960,6 s de la version sin parche (un 14,3 % menos).
- Razonamiento matematico por lotes: GSM8K completo a 97,5 % de precision en 46,3 minutos frente a 52,4 minutos sin parche, manteniendo la exactitud y reduciendo el coste horario por ejecucion en un 11,6 %.
- Servidores `llama-server` con presupuesto de VRAM ajustado: los ejemplos muestran configuraciones de 4096 MiB de cache para GPU de 8-12 GiB y 7680 MiB para 16 GiB, con decodificacion especulativa de 3 tokens de borrador.
- Entornos con cuello de botella en disco NVMe: se reducen las lecturas directas de NVMe en 1.144,1 GiB (-26,6 %) en GSM8K y los envios PCIe H2D en 980,9 GiB (-30,0 %), util para estaciones de trabajo con SSD lento o presupuesto de ancho de banda limitado.
- Pruebas de rendimiento comparativas de routers MoE: el extracto controlado de 3 prompts y 256 tokens permite medir el efecto aislado del router (de 18,91 a 21,44 tok/s sin MTP, y de 22,53 a 28,32 tok/s con MTP).
- Pruebas reversibles en produccion: aplicar con `apply` (0,69 s) y revertir con `restore` (0,44 s) de forma bit a bit sobre un GGUF repartido en dos shards de 36,24 GB, validado con compilaciones sin modificar de `llama.cpp` para ROCm y Vulkan.

## Benchmarks y rendimiento

Resultados del autor medidos en una AMD RX 9070 XT (16 GiB VRAM), 32 GiB de RAM, SSD NVMe, Windows 10 con ROCm 7, modelo `Qwen4-35B-A3B-UD-Q4_K_XL` (36,24 GB, 2 shards), `-cmoe --moe-cache-mib 7680`, `LLAMA_MOE_CACHE_DIRECT_IO=1`, `--cache-ram 0`, decodificacion greedy y `--spec-type draft-mtp --spec-draft-n-max 3`. Ambas ramas usan el mismo binario de `llama.cpp` (upstream `7013832` con un pequeno parche de `slot_map` para WDDM en Windows) y `alpha = 0`.

### Calidad y trafico de offloading (364 problemas)

| Benchmark | Metrica | Original + MTP (`n=3`) | Con router + MTP (`n=3`) | Delta |
|---|---|---|---|---|
| HumanEval (164) | Pass@1 | 138/164 (84,1 %) | 140/164 (85,4 %) | +1,3 pp |
| HumanEval (164) | Velocidad media de decodificacion | 29,44 tok/s | 34,11 tok/s | +15,9 % |
| HumanEval (164) | Tiempo total | 960,6 s | 823,4 s | -14,3 % |
| GSM8K (200) | Precision | 195/200 (97,5 %) | 195/200 (97,5 %) | 0,0 pp |
| GSM8K (200) | Velocidad media de decodificacion | 24,63 tok/s | 30,18 tok/s | +22,5 % |
| GSM8K (200) | Tiempo total | 52,4 min | 46,3 min | -11,6 % |
| GSM8K (200) | Tasa de acierto de cache MoE | 87,69 % | 91,69 % | +4,00 pp (fallos -32,5 %) |
| GSM8K (200) | Subidas PCIe H2D | 3.275,3 GiB | 2.294,4 GiB | -980,9 GiB (-30,0 %) |
| GSM8K (200) | Lecturas directas NVMe | 4.303,0 GiB | 3.158,9 GiB | -1.144,1 GiB (-26,6 %) |
| GSM8K (200) | Aceptacion de borradores MTP | 81,59 % | 81,08 % | -0,51 pp |

### Ablacion controlada (3 prompts, `n=256`, 7680 MiB)

| Configuracion | Velocidad de decodificacion | Acierto de cache MoE | Fallos totales | Subidas PCIe |
|---|---|---|---|---|
| Original sin MTP | 18,91 tok/s | 91,08 % | 22.151 | 43.963 MiB |
| Con router sin MTP | 21,44 tok/s (+13,4 %) | 93,23 % | 16.822 (-24,1 %) | 33.136 MiB (-24,6 %) |
| Original + `draft-mtp` (`n=3`) | 22,53 tok/s | 87,59 % | 26.104 | 51.746 MiB |
| Con router + `draft-mtp` (`n=3`) | 28,32 tok/s (+25,7 %) | 90,65 % | 18.634 (-28,6 %) | 36.748 MiB (-29,0 %) |

No se han publicado otros resultados de benchmarks (MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: el parche en si solo ocupa 80 MiB; el consumo real lo marca el modelo base de 35B en el GGUF elegido (36,24 GB en `Q4_K_XL`). Con offloading de expertos, el presupuesto de VRAM se ajusta con `--moe-cache-mib`: 4096 MiB para GPU de 8-12 GiB y 7680 MiB para 16 GiB.
- GPU recomendadas: los datos del autor corresponden a una AMD RX 9070 XT de 16 GiB en ROCm 7 y se verifico tambien en Vulkan (compilacion 13664 de `llama.cpp`). No hay datos publicados para A100, H100 ni RTX 4090.
- GPU de consumo: si, en tarjetas con 16 GiB o mas con offloading de expertos; si el modelo de 35B cabe entero en VRAM, el cache MoE deja de ser cuello de botella y el parche es innecesario.
- Despliegue: `llama.cpp` (binarios sin modificar, `llama-server`) con `-cmoe --moe-cache-mib` y `--spec-type draft-mtp --spec-draft-n-max 3`; el parcheado requiere Python >= 3.9 y `numpy`, sin PyTorch. vLLM, Ollama o TGI no estan mencionados en la informacion proporcionada.
- Rendimiento y latencia segun los benchmarks: 18,91-22,53 tok/s sin parche y 21,44-28,32 tok/s con parche en la ablacion controlada; 29,44-24,63 tok/s sin parche y 34,11-30,18 tok/s con parche en tareas completas. Los tiempos de aplicacion y restauracion del parche son de 0,69 s y 0,44 s respectivamente.

## Comparativa con modelos similares

No hay datos en la informacion proporcionada sobre otras versiones de router para Qwen4-35B-A3B ni sobre variantes equivalentes. La comparativa utilizable es entre el modelo base y el modelo base para parcheado:

| Modelo | Parametros | Contexto | Rendimiento (HumanEval / GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base, sin parche) | 35B totales, A3B activos | No disponible | 138/164 (84,1 %) Pass@1; 195/200 (97,5 %) | No disponible en esta ficha | Referenciado como modelo base en Qwen |
| Qwen4-35B-A3B + CacheFriendly-Router (este) | 35B totales, A3B activos; parche de 80 MiB | No disponible | 140/164 (85,4 %) Pass@1; 195/200 (97,5 %) | Apache-2.0 | Repositorio de Hugging Face de wlz0v0, 0 descargas y 0 likes en el momento de la consulta |

Otros modelos comparables: no disponible.

## Limitaciones y advertencias

- Solo es util cuando el modelo no cabe completo en VRAM y se usa cache de expertos MoE de `llama.cpp`; si el modelo entero reside en VRAM, el parche no aporta beneficio.
- Requiere que los pesos del router en el GGUF destino no esten cuantizados (F32, F16 o BF16); sobre cuantizaciones mixtas que cuantifiquen el gate puede no aplicarse.
- Los benchmarks proceden de una unica plataforma (RX 9070 XT, ROCm 7, Windows) y de un unico autor; no hay evaluaciones independientes publicadas.
- La precision solo se ha comprobado en HumanEval (164) y GSM8K (200); el resto de capacidades del modelo base no se han reevaluado tras el parche.
- La diff de rendimiento depende de la version de `llama.cpp` y de la pestana de cache; el autor uso upstream `7013832` con un parche de `slot_map` para WDDM en Windows, por lo que en otras compilaciones los numeros pueden variar.
- Toda modificacion del GGUF debe hacerse con copia de seguridad: el script la crea automaticamente, pero se recomienda verificar y conservar el archivo de respaldo para restaurar bit a bit.
- La decodificacion especulativa MTP reduce ligeramente la tasa de aceptacion de borradores (-0,51 pp en GSM8K) y la configuracion con borradores aumenta el numero de tokens generados (5,1 % mas en GSM8K).
- No hay informacion sobre sesgos, idiomas, alucinacion ni restricciones de uso comercial mas alla de la licencia Apache-2.0 del repositorio del parche; las condiciones del modelo base Qwen4 debe consultarse en su propia model card.
- Es un fork/parche sin descargas ni validacion de la comunidad (0 descargas, 0 likes en el momento de la consulta); conviene tratarlo como publicacion experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wlz0v0/Qwen4-35B-A3B-CacheFriendly-Router
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Script de parcheado incluido en el repositorio: `qwen4-router-patch/patch_gguf_router.py` (subcomandos `inspect`, `apply` y `restore`)
- Otros enlaces (papers, blogs, repositorios o demos): no disponibles en la informacion proporcionada
