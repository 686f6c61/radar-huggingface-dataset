# unifer/qwen4-35b-a3b-16gb-recipe

## Resumen

Qwen4-35B-A3B es un modelo de tipo Mixture of Experts (MoE) desarrollado por Alibaba, con 35.000 millones de parametros totales y unos 3.000 millones activos por token, vision nativa y una ventana de contexto nativa de 1.048.576 tokens. Este repositorio, publicado por el usuario unifer bajo licencia MIT, no contiene pesos del modelo sino una receta de despliegue reproducible ("recipe") para ejecutarlo en una unica GPU consumer de 16 GB de la familia RTX 40 (las mediciones se hicieron en una RTX 4080 de 16 GB).

La receta combina cuatro piezas publicas: el modelo original de Alibaba (Apache 2.0), un pack cuantizado de la comunidad (`Qwen4-35B-A3B-STQ-3.000bpw-16GB.basalt`, 3,0 bits por peso, 26,56 GiB, que conserva la torre de vision), el motor Basalt-RTX40 fork v0.3.19 (MIT) y un drafter integrado `dflash2` para decodificacion especulativa. El resultado declarado por el autor es de aproximadamente 294,5 tokens/s de decodificacion en chat con 1M de contexto activo, recall exacto en pruebas de aguja a 1M y comprension de imagenes extremo a extremo en torno a 1 segundo.

Su relevancia actual es operativa: demuestra que un MoE de 35B con vision y contexto de un millon de tokens puede servirse en 16 GB de VRAM mediante cuantizacion agresiva a 3,0 bpw, KV en formato nvfp4 y desborde del KV a RAM fijada (`pinned RAM`) con `--kv-resident 20480`. Los datos de rendimiento estan medidos en un caso concreto y documentados en ficheros crudos, no extrapolados de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con torre de vision nativa; no se detalla si incorpora atencion lineal u otras innovaciones |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens (nativa); variante documentada de 262.144 tokens |
| Tipos de cuantizacion | Pack STQ a 3,000 bpw (3 bits por peso), formato `.basalt`; KV cache en `nvfp4` |
| Idiomas soportados | no disponible |
| Licencia | MIT (repositorio de receta); modelo base Apache 2.0; motor Basalt-RTX40 MIT |
| Formato de pesos | `.basalt` (pack cuantizado de 26,56 GiB); no se indica disponibilidad en safetensors o GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B de parametros totales y aproximadamente 3B activos por token, disenado para que la capacidad del modelo sea alta sin que el coste por token escala con el total de parametros. Incluye soporte de vision nativo (torre de vision) y un contexto nativo de 1.048.576 tokens. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La contribucion tecnica del repositorio no esta en el entrenamiento sino en la pila de inferencia. Se usa cuantizacion a 3,0 bpw con el pack STQ que conserva la torre de vision, cache KV en `nvfp4`, decodificacion especulativa con el drafter `dflash2` y una configuracion de vision en modo `dynamic`. Para sostener 1M de contexto en 16 GB de VRAM, el motor desborda el KV a RAM fijada mediante `--kv-resident 20480`; sin ese parametro el pool KV queda completamente residente en VRAM y la configuracion solo es viable hasta 262K tokens. El autor atribuye parte de la mejora de rendimiento entre las versiones v0.3.12 y v0.3.19 del motor a ajustes especificos para Ada/sm_89 (ruta de prefill W4A4 INT8 y cache adaptativa de expertos borrador), sin cambios en el pack.

## Capacidades

- Generacion de texto y decodificacion de chat multirronda con contexto de hasta 1.048.576 tokens.
- Razonamiento con esfuerzo configurable: el lanzador declara `--reasoning-effort xhigh`.
- Comprension de imagenes nativa: descripcion de formas, colores y texto embebido en imagenes, segun la prueba end-to-end declarada.
- Recall de largo alcance verificado: prueba de aguja con 3/3 aciertos en prompts de 27.066, 54.123 y 107.079 tokens con ventana de 1M.
- Salida estructurada en JSON (661,8 tokens/s medidos en la categoria "Structured/JSON" con v0.3.19).
- Decodificacion especulativa integrada mediante el drafter `dflash2`.
- Capacidades multilingues: no disponible (no se documentan idiomas).
- Soporte de tool calling, agentes y function calling: no disponible.

## Casos de uso

- Analisis de documentos extensos: ingerir un repositorio de documentacion, un expediente o un libro completo de hasta un millon de tokens y hacer preguntas sobre el sin trocear el contenido, gracias a la ventana nativa de 1.048.576 tokens y al recall verificado en la prueba de aguja.
- Servicio local de chat en estacion de trabajo: ejecutar un assistant de proposito general en una unica RTX 4080 de 16 GB con un throughput medido de 294,5 tokens/s en la mezcla de chat Probe4 (ensayo 161,8 / codigo 212,2 / listas 370,6 / matematicas 433,5).
- Revision de capturas y diagramas: usar el modo de vision `dynamic` para describir interfaces, diagramas o imagenes con texto embebido, con un coste declarado de aproximadamente 1 segundo por peticion a traves de proxy inverso.
- Generacion de codigo asistida en local: el parametro medido de codigo es de 212,2 tokens/s con 1M de contexto activo, adecuado para autocompletado, explicacion de ficheros grandes y refactorizaciones que requieren ver un proyecto entero dentro del prompt.
- Extraccion de datos con salida estructurada: con 601,8 tokens/s en salida JSON, sirve para pipelines de extraccion de campos y transformacion de documentos a JSON sin depender de la nube.
- Despliegue de servicio en produccion domestica con autoarranque: el repositorio incluye un watchdog de 5 minutos (`scripts/watchdog.vbs`) que relanza el servidor si muere, pensado para ejecutarlo desacoplado con salida capturada.
- Prototipado de agentes y evaluacion de modelos MoE grandes con techo de VRAM bajo: permite probar un MoE de 35B con vision y 1M de contexto antes de invertir en GPUs caras, usando el motor MIT y el pack comunitario.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 4080 de 16 GB, harness oficial del fork, tres pasadas con medias en caliente:

| Metrica | v0.3.12 | v0.3.19 | Variacion |
|---|---|---|---|
| Lectura de prompt a 32K | 9.208,6 tok/s | 9.873,5 tok/s | +7,2% |
| Decodificacion de chat | 240,2 ±9,5 tok/s | 270,3 ±15,5 tok/s | +12,5% |
| Salida estructurada / JSON | 535,3 ±8,2 tok/s | 601,8 ±5,9 tok/s | +12,4% |
| Decodificacion de prosa | 195,3 ±5,3 tok/s | 220,8 ±10,9 tok/s | +13,1% |

Mezcla Probe4 de chat con contexto de 1M (`results/probes/probe_stq_1m.json`): ensayo 161,8 / codigo 212,2 / listas 370,6 / matematicas 433,5; media 294,5 tok/s.

| Prueba | Resultado |
|---|---|
| Prueba de aguja a 1M | 3/3 aciertos en 27.066, 54.123 y 107.079 tokens de prompt |
| Vision extremo a extremo via proxy inverso | Descripcion correcta de imagen de prueba (formas, colores, texto embebido) en ~1 s |
| Tiempo de carga | ~40-50 s |
| Huella | ~15,3 GiB de VRAM y ~3,4 GiB de RAM de suelo |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: ~15,3 GiB con el pack de 3,0 bpw y contexto de 1M (26,56 GiB de pesos cuantizados estan repartidos entre VRAM y acceso desde sistema, con el KV en `nvfp4`).
- RAM del sistema: suelo de ~3,4 GiB; el autor recomienda dejar unos 5 GiB de margen libre porque el motor se autoprotege y termina si queda menos de 2 GiB libres. La configuracion a 1M es sensible a la presion de memoria: se documenta un cierre provocado por una compilacion pesada en la misma maquina.
- GPU: medida en una RTX 4080 de 16 GB; dirigida a la familia RTX 40 (Ada, sm_89) por el tuning del motor. Otras GPU de 16 GB (por ejemplo RTX 4060 Ti de 16 GB o RTX 4070 Ti SUPER) son candidatas por VRAM, pero no se han medido en el repositorio.
- Cabe en GPU consumer: si, en una unica tarjeta de 16 GB.
- Opciones de despliegue: motor Basalt-RTX40 fork v0.3.19 (MIT) con la orden `basalt.exe serve` y los parametros `--kv nvfp4`, `--max-context 1048576`, `--kv-resident 20480`, `--ple-io direct`, `--drafter dflash2`, `--vision dynamic`. Se documentan vLLM, llama.cpp, Ollama o TGI: no disponible (no se mencionan en la receta).
- Latencia y throughput: 294,5 tok/s de media en la mezcla Probe4 a 1M de contexto; 9.873,5 tok/s de lectura de prompt a 32K; ~1 s en vision extremo a extremo; ~40-50 s de carga.
- Variante relajada: `--max-context 262144` sin `--kv-resident`, que reduce la presion de memoria y es la opcion recomendada por el autor cuando no se necesita el millon de tokens.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. La model card solo documenta una comparacion interna entre dos versiones del motor de inferencia (v0.3.12 frente a v0.3.19) sobre el mismo pack, no una comparativa con modelos alternativos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta receta) | 35B totales / ~3B activos | 1.048.576 tokens | ~294,5 tok/s (Probe4 a 1M) | MIT (receta); Apache 2.0 (modelo base) | no disponible (solo receta publicada en este repo) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un repositorio de pesos: el contenido es una receta, un conjunto de benchmarks y notas de operacion. Para ejecutarlo hay que descargar por separado el modelo base de Alibaba, el pack comunitario `Qwen4-35B-A3B-STQ-3.000bpw-16GB.basalt` (26,56 GiB) y el motor Basalt-RTX40.
- Cuantizacion a 3,0 bpw: es un nivel muy agresivo; se conserva la torre de vision pero no se documenta la perdida de calidad respecto al modelo en precision completa.
- Sensibilidad a la memoria: con la configuracion de 1M, el motor sale con menos de 2 GiB de RAM libre; el autor documenta cierres por procesos ajenos. La variante de 262K es la opcion estable.
- Compatibilidad de parametros: en v0.3.19 o superior, `--vision` exige un valor (`off|dynamic|cpu|<gpu#>`); usar la bandera desnuda produce error.
- Red y seguridad: para exponer el servidor a traves de un proxy inverso hay que declarar `--allowed-host` (repetible) para no activar la proteccion contra DNS rebinding; localhost funciona sin ese parametro.
- Rendimiento dependiente del pack y del motor: el autor advierte que las afirmaciones sobre mejoras deben reverificarse con cada version del motor y con cada pack; v0.3.16 se descarto por no aportar mejora, mientras que v0.3.18/19 si transfirio ganancias (+12,5% en decodificacion). Las cifras declaradas por el fabricante de un motor pueden no transferirse a un pack concreto.
- Proceso: el servidor debe lanzarse desacoplado con salida capturada y un watchdog; las ventanas de consola mueren con su ventana.
- Sesgos conocidos y riesgo de alucinacion: no se documentan en la informacion disponible, por lo que no hay evaluacion propia de fiabilidad factual.
- Idiomas: no se documenta el conjunto de idiomas soportados; no asumir soporte multilingue fuera de los idiomas del modelo base.
- Licencias: el respositorio se declara MIT y el modelo base Apache 2.0, pero el pack comunitario de terceros no tiene licencia detallada en la informacion disponible; conviene verificarla antes de uso comercial o redistribucion.
- Ausencia de traccion verificada: el repositorio registra 0 descargas y 0 likes en el momento de la captura, y no se aporta evidencia externa de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/unifer/qwen4-35b-a3b-16gb-recipe
- Repositorio relacionado (strata-sm89-sdraft): https://github.com/MrFadiAi/strata-sm89-sdraft
- Repositorio relacionado en Hugging Face: https://huggingface.co/unifer/strata-sm89-sdraft
- Motor de inferencia Basalt-RTX40: https://github.com/FahadAlAlawi/basalt-RTX40
- Ficheros internos citados en la model card: `docs/SETUP.md`, `examples/serve-1m.cmd`, `examples/basalt_swift_config.json`, `scripts/watchdog.vbs`, `scripts/run_needle.py`, `results/basalt_upgrade/`, `results/probes/probe_stq_1m.json` (rutas relativas del repositorio; no se proporcionan URL directas en la informacion disponible).
