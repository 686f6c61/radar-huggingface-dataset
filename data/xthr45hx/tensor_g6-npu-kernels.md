# xThr45hx/Tensor_G6-NPU-kernels

## Resumen

Tensor_G6-NPU-kernels es un repositorio de programmes (kernels) para la NPU del Google Tensor G6, el SoC que equipa los Pixel 11, publicado por el usuario xThr45hx. No contiene pesos de ningun modelo: lo que distribuye son programas de tiles int4 (y variantes int8) de multiplicacion de matrices, junto con programas de atencion, que el backend `backends/ggml` (`GGML_G6NPU`) de llama.cpp utiliza para ejecutar las matmuls de cualquier modelo GGUF directamente sobre la NPU del telefono.

El objetivo es acelerar la inferencia on-device en el Pixel 11 sin necesidad de compilar un kernel por modelo: cada peso se empaqueta desde el GGUF a tiles int4 en tiempo de carga y se cachea en disco. El repositorio incluye ademas programas con lista de comandos (`t4cmd_*`, `t4cmd2_*`) que encadenan en una sola llamada a la NPU las operaciones de toda una capa (o de proyeccion + RMSNorm + SwiGLU + proyeccion siguiente), lo que segun las mediciones del autor eleva el throughput de generacion de Llama-3.2-3B de 7,07 a 10,18 tokens por segundo (+44 %) en un Pixel 11 Pro XL.

Es relevante porque demuestra un enfoque de aceleracion NPU agnostico al modelo, con cuantizacion int4 en tiles de 1024x2048 y 1024x3072, atencion en la NPU para diferentes longitudes de contexto y cabezas KV (probado con 8/32 y 8/24), y una via de ejecucion sin root a traves del servicio Tachyon de Google. El repo es ligero (0,0 GB) y se actualiza con frecuencia; la ultima modificacion es del 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje: son programas NPU (tiles int4/int8 de matmul y atencion) para el SoC Google Tensor G6. Pensados para modelos transformer tipo Llama (Llama-3.2-1B/3B con hidden 2048/3072) |
| Parametros totales | no disponible (el repo no contiene pesos; es agnostico al modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como limite fijo del modelo; los programas de atencion soportan segmentos de 1024 a 16384 celdas (head dim 64) y de 1024 a 4096 celdas (head dim 128), con segmentos mayores divididos en tramos de 4096 y fusionados en CPU |
| Tipos de cuantizacion | int4 con escalas por fila (tiles `t4fma_*`, `t4k3_*`, `t4cmd_*`); int8 con pesos y activaciones int8 hi/lo (~int16) en tiles `tile1024_r*` (seleccionable con `G6NPU_TILE_BITS=8`) |
| Idiomas soportados | no disponible (depende del modelo GGUF con el que se use) |
| Licencia | tensor-g6-npu-programs (licencia personalizada; enlace a NOTICE en GitHub). Etiqueta HF: license:other |
| Formato de pesos | Programas NPU y tablas de layout `.g6i4`; el modelo de destino es GGUF (Q8_0 / F16 dan el mejor resultado tras la requantizacion a int4) |

## Arquitectura y entrenamiento

El repositorio distribuye programas NPU de bajo nivel escritos en el lenguaje de control del DSP de Google Tensor, junto con el manifiesto `manifest.txt` que lee el backend de llama.cpp. Los componentes principales son: tiles de FMA int4 para matrices empaquetadas como 1024x2048 y 1024x3072 (`t4fma_m8_loop` para 8 tokens de decode y `t4fma_m64_loop` para 64 tokens de prefill), programas con lista de comandos (`t4cmd_m8/m64`, `t4cmd2_m8/m64`) que ejecutan en el core de control RISC-V (con float de precision simple y vectores de 512 bits) operaciones de union escritas en C (RMSNorm con gamma, SwiGLU y rotacion de Hadamard), tiles int8 de 1024x1024 (`tile1024_r2/r16/r128`), y programas de atencion (`attn/` con head dim 64 y `attn128/` con head dim 128) que operan sobre K int8 y V uint4.

El bucle de los programas de tile ocupa 212 bytes de codigo de control DIVE (`kernels/tile4_loop/tile4_cave.s`) y recorre toda la rejilla Q x P de una matmul en una unica llamada NPU, acumulando las rodajas K en la propia NPU. El mecanismo de encadenado (`t4cmd_*`) empaqueta por capa las proyecciones o, gate|up, down y q|k|v siguiente en un mismo buffer y ejecuta o + residual, RMSNorm, gate|up, SwiGLU, down + residual, RMSNorm y q|k|v como una sola llamada a la NPU por capa; se activa automaticamente si el manifiesto tiene las lineas `tile4cmd` y se desactiva con `G6NPU_CHAIN=0`.

No hay datos de entrenamiento: no es un modelo entrenado, sino un conjunto de kernels. La seleccion de tile por peso se hace estimando el tiempo de NPU; el empaquetado de pesos int4 se cachea en `$HOME/.cache/g6npu` (primera carga de un modelo de 3B en torno a 20 s, cargas posteriores en torno a 3 s).

## Capacidades

- Ejecucion de matmuls int4 (y opcionalmente int8) de modelos GGUF sobre la NPU del Tensor G6 sin compilacion por modelo.
- Encadenado por capa de operaciones auxiliares en el core de control de la NPU: RMSNorm con gamma, SwiGLU y rotacion de Hadamard.
- Atencion en la NPU para head dim 64 y 128, en segmentos de 1024 a 16384 celdas (64) y de 1024 a 4096 celdas (128), con fusion en CPU para contextos mayores.
- Soporte de configuraciones de cabezas KV de 8 o mas con hasta 4 x (8 / kv) cabezas de consulta por cabeza KV (probado con 8/32 y 8/24).
- Modos diferenciados de decode (8 o 1 token por llamada) y prefill (64 tokens por llamada).
- Ejecucion sin privilegios de root a traves del servicio Tachyon de Google, disponible para cualquier aplicacion; probado con SELinux en modo enforcing.
- Integracion con `llama-server` mediante variables de entorno (`G6NPU_KERNELS`, `G6NPU_ATTN`, `G6NPU_CHAIN`, `G6NPU_TILE_BITS`, `G6NPU_PACK_CACHE`, `G6NPU_UCLAMP_MIN`).

## Casos de uso

- Inferencia local de Llama-3.2-1B/3B en Pixel 11: el backend empaqueta los pesos del GGUF en tiles int4 y ejecuta las matmuls y la atencion en la NPU; con encadenado alcanza 10,18 t/s en Llama-3.2-3B sobre un Pixel 11 Pro XL, suficiente para asistentes de texto en el propio telefono sin conexion.
- Asistentes conversacionales on-device con contextos de varios miles de tokens: los programas de atencion cubren hasta 16384 celdas con head dim 64 y segmentacion para contextos mayores, de modo que se puede mantener un historial de conversacion largo en memoria local.
- Ejecucion de modelos de codigo o texto de ~3B en aplicaciones Android: la licencia y el backend permiten integrar llama.cpp con la NPU en una app que use Tachyon, sin root, util para autocompletado o resumen de notas en el dispositivo.
- Experimentacion en arquitecturas Llama con distintas proporciones de cabezas KV (8/32, 8/24, 4/28, 2/16): los programas de atencion admiten esas configuraciones, lo que permite desplegar modelos destilados o afinados con GQA agresiva.
- Pipeline de cuantizacion a int4 con calidad controlada: el empaquetado parte de GGUF Q8_0 o F16 y, cuando int4 es demasiado agresivo, se puede forzar int8 por peso o por regex (`G6NPU_T8_MATCH`), como ocurrio con el codificador de texto de Qwen3-VL-8B en Tensor_G6-ImageGen-int8.
- Benchmarking reproducible de la NPU: el repositorio incluye resultados en Pixel 11 Pro XL con configuraciones concretas (`-t 1 -tb 4`, prompt de 822 tokens, 256 o 1024 tokens generados) que sirven para medir el efecto del encadenado y del floor de frecuencia de CPU.
- Desarrollo de kernels para otros modelos transformer con hidden 2048 o 3072: los programas de tile cubren los anchos tipicos de Llama-3.2-1B y 3B y se seleccionan por peso, por lo que se pueden extender a modelos con esas dimensiones internas.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en un Pixel 11 Pro XL (bateria al ~30 %, ejecuciones alternadas sin cadena / con cadena):

| Modelo y configuracion | Metrica | Sin encadenar | Con encadenado |
|---|---|---|---|
| Llama-3.2-3B, prompt 822 tokens + 256 generados, `-t 1 -tb 4` | Generacion | 7,07 / 7,09 t/s | 10,18 / 10,22 t/s (+44 %) |
| Llama-3.2-3B, prompt 822 tokens | Prompt | ~195-200 t/s | ~195-200 t/s (sin cambios) |
| Llama-3.2-3B, `-t 1` con floor de frecuencia de CPU (uclamp.min 850) | Generacion | 7,7-8,4 t/s (sin floor) | 10,0-10,4 t/s (con floor) |

Precision de las operaciones de union en el core de control: coincidencia con la CPU de cos 1,0000000 (RMSNorm + rotacion ~0,014 ms; SwiGLU + rotacion de 8192 valores ~0,064 ms). El texto generado de forma greedy es identico byte a byte en los dos caminos cuando se usan los mismos tiles de 3072.

Otras mediciones: primera carga de un modelo de 3B ~20 s (empaquetado int4) y ~3 s en cargas posteriores con cache en `$HOME/.cache/g6npu`. Con mas de un hilo en generacion, un trabajador OpenMP inactivo consume ~2 W por llamada NPU. No se han publicado benchmark estandarizados tipo MMLU, HumanEval o GSM8K, porque el repositorio no es un modelo.

## Requisitos de hardware

- Dispositivo: Google Pixel 11 con SoC Google Tensor G6 (NPU objetivo). Los programas estan escritos para la NPU del Tensor G6; no hay datos de compatibilidad con SoCs anteriores.
- VRAM estimada: no aplica como modelo; el repo ocupa 0,0 GB y la memoria de trabajo depende del GGUF cargado. Un Llama-3.2-3B en Q8_0 requiere en torno a 3 GB de pesos en memoria mas los tiles empaquetados en int4, que reducen el espacio de pesos aproximadamente a la mitad.
- GPU recomendadas: no aplica GPU; el calculo se ejecuta en la NPU del Tensor G6 y el resto en CPU. No hay soporte declarado para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no aplica; el objetivo es inferencia on-device en telefono movil.
- Opciones de despliegue: llama.cpp con el backend `backends/ggml` (`GGML_G6NPU`) del repositorio pixel-tensor-npu, a traves de `llama-server`; tambien funciona con la CPU como fallback. Con root se puede aplicar un floor de frecuencia de CPU en el hilo de decodificacion; sin root se usa el servicio Tachyon.
- Latencia y throughput estimados: ver la tabla de la seccion de benchmarks (7-10 t/s de generacion en Llama-3.2-3B, ~195-200 t/s de prompt). En el caso Llama-3.2-1B Q8_0 (hidden 2048, 822 tokens de prompt + 1024 generados) el autor publica mediciones adicionales alternando caminos, aunque la informacion proporcionada no incluye los valores completos.

## Comparativa con modelos similares

| Alternativa | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Tensor_G6-NPU-kernels (este repo) | Programas NPU para GGUF | no aplica (agnostico al modelo) | Segmentos de atencion de 1024 a 16384 celdas | tensor-g6-npu-programs | Int4/int8 en NPU, encadenado por capa, sin compilacion por modelo, soporte sin root via Tachyon |
| Backend CPU por defecto de llama.cpp | Ejecucion en CPU en el dispositivo | no aplica | Segun modelo y RAM | MIT (llama.cpp) | Compatible con cualquier Android, pero sin aceleracion NPU; rendimiento dependiente de los cores del Tensor G6 |
| Backends GPU/NPU de NNAPI o LiteRT | Runtime de aceleracion Android | no aplica | Segun modelo y delegado | Apache 2.0 / licencias de Google | Enfoque generalista, requiere conversion y puede no soportar todos los GGUF ni cuantizaciones int4 |
| Backends de llama.cpp para GPU movil (Vulkan, OpenCL) | Ejecucion en GPU del SoC | no aplica | Segun modelo | MIT | No aprovechan la NPU del Tensor G6; el rendimiento y consumo son distintos de los medidos aqui |

No se dispone de cifras comparativas publicadas frente a NNAPI, LiteRT ni Vulkan en el mismo dispositivo.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es un conjunto de programas y tablas de layout; no es un modelo de lenguaje y no tiene capacidades propias de generacion, idiomas ni benchmarks de calidad.
- Dependencia del hardware: los programas estan disenados para la NPU del Google Tensor G6 (Pixel 11). No hay evidencia en la informacion disponible de que funcionen en otros SoCs o versiones de Tensor.
- Licencia personalizada (`tensor-g6-npu-programs`, con enlace a NOTICE): es necesario revisar los terminos antes de uso comercial o redistribucion; la licencia no es estandar como Apache 2.0 o MIT.
- Configuracion de rendimiento delicada: con `-t 1` recomendado para generacion, el backend puede aplicar un floor de frecuencia de CPU solo si se ejecuta como root (o usar Tachyon sin root); con mas hilos, los trabajadores OpenMP inactivos consumen ~2 W por llamada NPU y el telefono se calienta.
- La atencion con head dim 128 usa segmentos de 4096 celdas fusionados en CPU para contextos mayores, con posible perdida de rendimiento y de precision fuera de ese tramo.
- La cuantizacion int4 desde pesos Q4_0 puede ser demasiado agresiva en codificadores de texto (el autor reporta que en Qwen3-VL-8B fue necesario usar int8), lo que reduce a la mitad la compresion.
- Las mediciones publicadas corresponden a un Pixel 11 Pro XL concreto, con bateria al ~30 %, y las cifras de Llama-3.2-1B no estan completas en la informacion disponible. No hay datos de latencia en otras condiciones termicas o de carga.
- Requisito de flashes y setup: hay que compilar llama.cpp con el backend `GGML_G6NPU`, descargar los kernels y fijar las variables de entorno indicadas; no es un despliegue llave en mano.
- Idiomas soportados no disponibles: dependen exclusivamente del modelo GGUF cargado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xThr45hx/Tensor_G6-NPU-kernels
- Repositorio GitHub del backend pixel-tensor-npu: https://github.com/xThr45hx-npu/pixel-tensor-npu
- Licencia (NOTICE): https://github.com/xThr45hx-npu/pixel-tensor-npu/blob/main/NOTICE
- Pruebas publicadas: https://github.com/xThr45hx-npu/pixel-tensor-npu/blob/main/TESTED.md
- Modelo relacionado Tensor_G6-ImageGen-int8: https://huggingface.co/xThr45hx/Tensor_G6-ImageGen-int8
