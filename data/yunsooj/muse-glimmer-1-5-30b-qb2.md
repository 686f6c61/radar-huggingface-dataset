# yunsooJ/muse-glimmer-1.5-30b-qb2

## Resumen

Muse-Glimmer-1.5-30B-qb2 es un paquete de despliegue `tt-model` (esquema 5.1, `kind: http-server`) publicado por el usuario `yunsooJ` que sirve el modelo de texto `meta-models/Muse-Glimmer-1.5-30B` (30.000 millones de parámetros, BF16) junto al borrador especulativo `meta-models/Muse-Glimmer-1.5-30B-assistant` (DFlash-2). No es un modelo nuevo: es una receta de ejecución optimizada para el acelerador Tenstorrent QuietBox 2, formado por dos tarjetas p300x2 que agrupan 4 ASIC Blackhole P300c (480 tiles Tensix, 2.400 núcleos RISC-V y un anillo Ethernet de 8 enlaces).

El paquete sustituye al stack convencional (no depende de vLLM ni de TTNN) por firmware bare-metal RISC-V/Tensix/ERISC1 sin PCIe y un servidor HTTP/SSE en C++20 compatible con la API de OpenAI. Su relevancia está en la eficiencia: ejecuta las 52 capas del modelo objetivo íntegramente en chip, empaqueta los pesos BF16 directamente a `orig_bfp4` (BFP4_B nativo) sin doble cuantización y usa decodificación especulativa DFlash-2 con árbol adaptativo para elevar la longitud de aceptación (`tau`) de 5,0 a 8,0-10,5.

El repositorio ocupa 0,4 GB porque **no contiene los pesos**: solo el manifiesto, la configuración del contenedor y el servidor. En el primer arranque se descargan los checkpoints BF16 desde `HF_HOME` y se empaquetan en un volumen persistente (`/weight-cache`) de aproximadamente 16,8 GiB repartidos en 4 chips (4,197 GB/chip).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas con GQA 8:1 y FlashAttention (modelo base); borrador especulativo DFlash-2 de 5 capas bidireccional con SWA |
| Parametros totales | 30.000 millones (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint original) y `orig_bfp4` (BFP4_B nativo de Blackhole, empaquetado directo desde BF16; `avg_cos` = 0,994711, `min_cos` = 0,988768, sin BFP2) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors BF16 (checkpoints externos) convertidos a cache `orig_bfp4` por chip |
| Hardware objetivo | Tenstorrent p300x2 (QuietBox 2): 4 ASIC Blackhole P300c, 480 tiles Tensix, 2.400 nucleos RISC-V, anillo Ethernet de 8 enlaces |
| Vocabulario | 202.000 tokens (tokenizador BPE nativo `o200k`) |
| Tamano del repo | 0,4 GB (sin pesos) |
| Servidor | HTTP/SSE compatible con OpenAI en C++20, puerto 20000 |
| Perfiles de servicio | `zero-pcie-fast` (por defecto), `zero-pcie-reason`, `zero-pcie-linear16` |

## Arquitectura y entrenamiento

El modelo objetivo, Muse-Glimmer-1.5-30B, es un transformer denso de 52 capas con atención de consultas agrupadas en proporción 8:1 (`d=6656` en las operaciones de reducción colectiva), atención Flash sobre la FPU HiFi2 de Tensix, una puerta de atención implementada con SFPU de 32 anchos y un LMHead compartido de 202.000 entradas. Sobre él se acopla un borrador DFlash-2 de 5 capas bidireccional con ventana deslizante que actúa como modelo de decodificación especulativa. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF o DPO), ya que la ficha solo describe el paquete de despliegue.

Las innovaciones documentadas son de inferencia. El empaquetado directo de BF16 a `orig_bfp4` evita la doble cuantización y permite usar la instrucción hardware `UNPACR` con coste cero de ciclos; el anillo Ethernet de 8 enlaces ejecuta All-Reduce en `Bfp8_b` mediante ERISC1 `L1_QUAD` con doble canal virtual sin interbloqueos, logrando 104 All-Reduces consecutivos (`B=32, d=6656`) en 2,572 ms (24,73 µs por operación) con `cos` = 0,9999884 frente a FP32 y cero reentrenamientos de enlace. La operación `BH_MUSE_OP_STEP52` ejecuta las 52 capas más el Top-1 del LMHead con una sola llamada de host, con 22,17 ms de tiempo real a `B=32`, reparto de extremos GDDR6 en tres puertos que alcanza 417 GB/s (97 % del techo hardware) en `ffn_down`, Dual-NoC `NOC0 || NOC1` para All-Gather y reducción RMSNorm con dos líderes sobre 5 núcleos. El borrador se ejecuta con `BH_MUSE_OP_DF_INGEST` (ingesta directa de 5 tomas desde GDDR6 en 0,47 ms) y `BH_MUSE_OP_DF_DRAFT5` (5 capas en 4,19 ms), más Top-16 en el LMHead compartido y proyección en chip de `selector_hidden` (0,01 ms).

En el lado del servidor, el modo de decodificación es árbol Adaptive-K Tree-DFlash con cadena de 2 pasos, sufijo/PLD y razonamiento nativo, con lote dinámico de 1 o 2, prefill paralelo fusionado de 2 ranuras a `B=48`, lotes de All-Reduce en `B ∈ {16, 32, 48}` siempre en hardware `Bfp8_b`, y salida estructurada con `reasoning_content` y `content` controlada por `reasoning_effort` (`direct`, `low`, `medium`, `high`, `xhigh`). Incluye vigilancia térmica mediante ARC `hwmon`.

## Capacidades

- Generación de texto autoregresiva con hasta 202.000 tokens de vocabulario mediante tokenizador BPE nativo `o200k`.
- Modo de razonamiento nativo con esfuerzo configurable por petición (`direct`, `low`, `medium`, `high`, `xhigh`) y salida separada en `reasoning_content` y `content`.
- Decodificación especulativa Tree-DFlash adaptativa con cadena de 2 pasos, sufijo y búsqueda PLD, que eleva la longitud de aceptación a 8,0-10,5 tokens.
- Prefill paralelo fusionado de 2 ranuras a lote 48 y lotes de servicio dinámicos de 1 o 2 en generación.
- Servidor HTTP/SSE con API compatible con OpenAI, consumible por clientes estándar.
- No se documentan en la información disponible capacidades de tool calling, function calling, uso de agentes, visión, audio ni multilingüismo explícito.

## Casos de uso

- Despliegue de inferencia de texto en clústeres Tenstorrent: el paquete permite servir un modelo de 30.000 millones de parámetros con BF16 equivalente (BFP4_B, `avg_cos` = 0,9947) en una única QuietBox 2 mediante `tt serve yunsooJ/muse-glimmer-1.5-30b-qb2`, sin instalar vLLM ni TTNN.
- Sustitución de endpoints compatibles con OpenAI: el servidor C++20 expone HTTP/SSE en el puerto 20000, de modo que aplicaciones existentes que apuntan a la API de OpenAI pueden redirigirse cambiando la URL base.
- Razonamiento de alta exigencia con modo explícito: el perfil `zero-pcie-reason` activa por defecto `reasoning_effort=low`, adecuado para tareas de razonamiento paso a paso donde se necesita la cadena de pensamiento separada del texto final.
- Cargas de baja latencia en generación: el modo lineal determinista `zero-pcie-linear16` (`B=32`) ofrece un comportamiento predecible y reproducible para evaluaciones comparativas o pruebas de regresión.
- Servicio con arranque en caliente: tras el empaquetado inicial (aproximadamente 45 s), los reinicios recargan la cache en unos 3 segundos, lo que facilita entornos de desarrollo con reinicios frecuentes.
- Evaluación de la decodificación especulativa en hardware no convencional: los perfiles permiten medir el impacto de Tree-DFlash frente a la decodificación lineal determinista con el mismo modelo y hardware.
- Verificación rápida del servicio: `tt-model check` envía una consulta de aritmética y valida que el endpoint responde, útil en pipelines de comprobación posterior al despliegue.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento del paquete de inferencia, no de calidad del modelo base:

| Metrica | Valor |
|---|---|
| All-Reduce en anillo Ethernet (104 operaciones, `B=32, d=6656`) | 2,572 ms en total, 24,73 µs por operación, `cos` = 0,9999884 frente a FP32, 0 reentrenamientos |
| Metodo `BH_MUSE_OP_STEP52` (52 capas + Top-1 LMHead, `B=32`) | 22,17 ms |
| Ancho de banda en `ffn_down` | 417 GB/s (97 % del techo hardware) |
| Borrador DFlash-2: ingesta | 0,47 ms |
| Borrador DFlash-2: 5 capas | 4,19 ms |
| Proyeccion `selector_hidden` en chip | 0,01 ms |
| Longitud de aceptacion `tau` | De 5,0 a 8,0-10,5 |
| Calidad del empaquetado `orig_bfp4` | `avg_cos` = 0,994711, `min_cos` = 0,988768 |
| Tiempo de empaquetado inicial / arranque en caliente | ~45 s / ~3 s |
| Perfil `zero-pcie-reason` (dato citado en la ficha) | KMMLU 73,11 %, KMMLU-HARD 64,00 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible más allá de los valores de KMMLU mencionados para el perfil de razonamiento.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent QuietBox 2 / p300x2, compuesto por 2 tarjetas P300 con 4 ASIC Blackhole P300c en total, 480 tiles Tensix, 2.400 núcleos RISC-V y anillo Ethernet de 8 enlaces. No hay soporte documentado para GPU comercial.
- Memoria: la cache empaquetada ocupa aproximadamente 16,8 GiB distribuidos en 4 chips (4,197 GB por chip).
- Software previo: Docker, CLI de Tenstorrent (`uv tool install tenstorrent`) o `tt-model-manager` (`pip install tt-model-manager`); no se requiere vLLM ni TTNN.
- Despliegue: `tt serve yunsooJ/muse-glimmer-1.5-30b-qb2` (vía CLI Tenstorrent) o `tt-model serve yunsooJ/muse-glimmer-1.5-30b-qb2` (vía gestor), con selección de perfil mediante `--profile`.
- Puertos: el servidor escucha en 20000 o en el siguiente puerto libre.
- Latencia y throughput: documentados a nivel de operación (22,17 ms para las 52 capas con `B=32`; 24,73 µs por All-Reduce). No se dispone de cifras de tokens por segundo extremo a extremo.
- Tiempos de arranque: compilación de kernels en el primer arranque (varios minutos), empaquetado de pesos (~45 s) y recarga en caliente (~3 s).
- No cabe en GPU de consumo: la ejecución depende de la ISA Tensix/ERISC1 de Blackhole.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yunsooJ/muse-glimmer-1.5-30b-qb2 | 30.000 M (BFP4_B empaquetado) | No disponible | 22,17 ms/52 capas a B=32; KMMLU 73,11 % en perfil de razonamiento | Apache-2.0 | Solo hardware Tenstorrent p300x2 |
| meta-models/Muse-Glimmer-1.5-30B | 30.000 M (BF16) | No disponible | No disponible | No disponible | Checkpoint Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-assistant | No disponible (borrador de 5 capas DFlash-2) | No disponible | Longitud de aceptacion 8,0-10,5 en combinacion | No disponible | Checkpoint Hugging Face |

No se dispone de información sobre modelos comparables de otros fabricantes ejecutados en el mismo hardware, ni de resultados de calidad del modelo base que permitan compararlo con alternativas de su tamaño.

## Limitaciones y advertencias

- El paquete requiere hardware Tenstorrent Blackhole p300x2; no es ejecutable en GPU NVIDIA, AMD ni en CPU.
- El repositorio de 0,4 GB no contiene pesos: el primer arranque necesita acceso a Hugging Face para descargar `meta-models/Muse-Glimmer-1.5-30B` (revisión `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`) y `meta-models/Muse-Glimmer-1.5-30B-assistant` (revisión `f8417c127ef82fd30337acd210ea2a89c9f9f65c`).
- El primer arranque implica compilación de kernels durante varios minutos y consumo de disco para la cache de pesos (~16,8 GiB).
- No se especifica la longitud de contexto soportada, lo que impide planificar cargas con ventanas largas sin verificación empírica.
- No se documentan idiomas soportados; la única evaluación de calidad citada es en coreano (KMMLU/KMMLU-HARD).
- No se documentan capacidades de tool calling ni de agentes; no deben asumirse en producción.
- La licencia declarada es Apache-2.0, pero las licencias de los checkpoints base no aparecen en la información disponible, por lo que conviene verificarlas antes de un uso comercial.
- La documentación menciona las etiquetas think como parte del formato de salida del modo de razonamiento, lo que exige filtrarlas en el cliente si no se quiere exponer la cadena de pensamiento.
- LosASIC están sujetos a limitaciones térmicas; el servidor añade un vigilante ARC `hwmon`, pero no se detallan umbrales ni estrategias de degradación.
- Riesgo de alucinación y sesgos: no hay evaluación publicada en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yunsooJ/muse-glimmer-1.5-30b-qb2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Borrador especulativo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Requisitos previos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
