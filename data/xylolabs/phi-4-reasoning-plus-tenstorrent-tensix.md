# Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix

## Resumen

Phi-4-reasoning-plus-Tenstorrent-Tensix es una cuantizacion del modelo microsoft/Phi-4-reasoning-plus publicada por Xylolabs, empaquetada en tiles Tensix y formatos de coma flotante en bloque (BFP) para su ejecucion en aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El modelo resuelve un problema concreto de despliegue: llevar un modelo de razonamiento de 14.000 millones de parametros a hardware Tensix con un formato de cuantizacion nativo (`bfloat4_b` y `bfloat8_b`) que no es compatible con los formatos estandar de Hugging Face (GGUF, AWQ, GPTQ).

El repositorio contiene un unico directorio, `bfp4-packed/`, con los pesos cuantizados en tiles Tensix: capas MLP en `bfloat4_b`, atencion en `bfloat8_b` y el resto en `bf16`. El tamano empaquetado es de 11,040 GB, frente a los aproximadamente 28 GB de los pesos BF16 originales. La cuantizacion mantiene una divergencia KL media de 0,02118 frente a BF16 medida sobre 14.528 posiciones de texto de referencia en ingles y coreano.

Es relevante porque documenta un pipeline completo de cuantizacion y ejecucion sobre NPUs Tenstorrent con metricas de rendimiento reales (throughput de prefill y decode, potencia y energia por token) en configuraciones de 1, 2 y 4 chips Blackhole p300c, algo poco habitual en modelos cuantizados para hardware no NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Phi-4-reasoning-plus); pesos empaquetados en tiles Tensix |
| Parametros totales | No disponible en la informacion proporcionada (modelo base Phi-4 de 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (MLP), `bfloat8_b` (atencion), `bf16` (resto); block floating point (BFP) |
| Idiomas soportados | Ingles (segun la model card; la evaluacion KL incluye texto de referencia en coreano) |
| Licencia | MIT |
| Formato de pesos | Tiles Tensix empaquetados en `bfp4-packed/` (no safetensors estandar; se descomprime a BF16 con `tensix-bfp-gptq`) |

## Arquitectura y entrenamiento

El modelo base es microsoft/Phi-4-reasoning-plus, un transformer decoder-only de la familia Phi-4 orientado a razonamiento. Esta publicacion no reentrena el modelo: aplica una cuantizacion post-entrenamiento con GPTQ sobre pesos en coma flotante en bloque, un formato que Tenstorrent Tensix procesa de forma nativa. La asignacion de precision es mixta: las capas MLP usan `bfloat4_b` (4 bits con exponente compartido por bloque), las capas de atencion usan `bfloat8_b` (8 bits con exponente compartido) y el resto de tensores permanece en `bf16`.

El proceso de cuantizacion se documenta en el repositorio `tensix-bfp-gptq`, que tambien permite descomprimir los tiles empaquetados de vuelta a BF16. La fidelidad de la cuantizacion se mide con divergencia KL frente a BF16 sobre 14.528 posiciones de texto de referencia en ingles y coreano, con un valor medio de 0,02118 para el paquete `bfp4-packed`. La model card indica que la decodificacion greedy de 32 tokens coincide con la implementacion de transformers (32/32) y que la correlacion de Pearson por capa (PCC) es igual o superior a 0,999993.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento extendido, heredado de Phi-4-reasoning-plus.
- Razonamiento multi-paso y cadenas de pensamiento (el modelo base usa etiquetas think para delimitar el razonamiento).
- Generacion de codigo y resolucion de problemas matematicos, segun las capacidades del modelo base.
- Ejecucion en inferencia de batch 1 con decodificacion trazada (plain traced decode) en NPUs Tenstorrent Blackhole y Wormhole.
- Soporte de tensor parallelism (TP2 y TP4) mediante `tensix-runner` y `tensix-kernels`.
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes en la informacion proporcionada.
- Capacidad multilingue limitada: la model card declara solo ingles, aunque las metricas de cuantizacion incluyen texto coreano.

## Casos de uso

- Inferencia de razonamiento en NPUs Tenstorrent: el paquete `bfp4-packed/` permite ejecutar Phi-4-reasoning-plus en Wormhole y Blackhole sin conversion adicional, usando `tensix-runner` con los kernels de `tensix-kernels`. Es el caso de uso principal y el unico documentado por el autor.
- Despliegue en servidores con limite de potencia: en Blackhole p300c con limite de placa de 180 W, la configuracion de 1 chip consume 85,5 W y 1,951 J/token en decode sostenido, lo que resulta adecuado para entornos con restricciones termicas o energeticas.
- Escalado horizontal con tensor parallelism: la configuracion de 2 chips alcanza 68,55 tok/s en tg128 y 71,73 tok/s en decode sostenido, con 167,2 W, util para servir cargas de batch 1 con mayor throughput que un solo chip.
- Evaluacion de cuantizacion BFP4: investigadores que necesiten medir el impacto de `bfloat4_b`/`bfloat8_b` frente a BF16 pueden usar el paquete y descomprimirlo a BF16 con `tensix-bfp-gptq` para comparar salidas token a token (la model card reporta coincidencia 32/32 en greedy).
- Integracion en pipelines de generacion de texto en ingles: el modelo se expone con pipeline `text-generation` y puede invocarse mediante el CLI de `tensix-runner` con una pregunta y la ruta a los kernels.
- Prototipado de kernels Tensix: al estar empaquetado en tiles Tensix, sirve como referencia para validar implementaciones de `tt-metal`/`ttnn` (probado sobre TT-NN 0.83.0) y comparar precision numerica por capa (PCC >= 0,999993).
- Benchmarking energetico de NPUs: las metricas de potencia (W) y energia por token (J/tok) permiten comparar eficiencia entre configuraciones de 1, 2 y 4 chips en Blackhole.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP:

| Configuracion | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.360,40 | 41,10 | 38,03 | 43,80 | 85,5 | 1,951 |
| `bfp4-packed/` | 2 | 3.514,14 | 68,55 | 61,74 | 71,73 | 167,2 | 2,331 |
| `bfp4-packed/` | 4 | 4.210,72 | 79,44 | 65,80 | 84,38 | 263,4 | 3,122 |

Metricas de cuantizacion:

| Paquete | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| Xylolabs BFP4 (`bfp4-packed/`) | MLP `bfloat4_b`; atencion `bfloat8_b`; resto `bf16` | 11,040 | 0,02118 |

La KL se calcula sobre 14.528 posiciones de texto de referencia en ingles y coreano. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole). No se documenta ejecucion en GPU NVIDIA, AMD ni en CPU.
- Tamano del paquete cuantizado: 11,0 GB en `bfp4-packed/`, frente a los aproximadamente 28 GB de BF16 del modelo base.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole p300c con limite de placa de 180 W.
- Potencia observada: 85,5 W (1 chip), 167,2 W (2 chips) y 263,4 W (4 chips).
- Despliegue: `tensix-runner` (commits `ce67aea` para 1 chip y `f80b900` para TP2/TP4) con `tensix-kernels` (`02d7470`) sobre TT-NN 0.83.0.
- Desempaquetado a BF16: `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack ...`).
- Throughput de decode en un chip: 41,10 tok/s en tg128 y 43,80 tok/s en decode sostenido; con 4 chips asciende a 79,44 y 84,38 tok/s respectivamente.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Phi-4-reasoning-plus-Tenstorrent-Tensix (este) | No disponible (base 14B) | No disponible | Tiles Tensix BFP4/BFP8 | MIT | Tenstorrent Wormhole/Blackhole |
| microsoft/Phi-4-reasoning-plus | 14B | No disponible en esta ficha | Safetensors BF16 | MIT | GPU NVIDIA/AMD, CPU |
| Otras cuantizaciones de Phi-4-reasoning-plus (GGUF, AWQ, GPTQ) | 14B | No disponible en esta ficha | GGUF, AWQ, GPTQ | MIT | GPU consumer y servidor, CPU |

La diferencia principal frente al modelo base y sus cuantizaciones estandar es el formato de pesos: este paquete solo es utilizable en hardware Tenstorrent, mientras que las alternativas GGUF/AWQ/GPTQ estan orientadas a GPU y CPU. No hay datos de benchmarks de calidad (MMLU, HumanEval) en la informacion disponible para comparar el rendimiento de razonamiento frente a las alternativas.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el uso en otros idiomas no esta garantizado aunque la evaluacion de cuantizacion incluya texto coreano.
- El formato de pesos es propietario de Tenstorrent (tiles Tensix empaquetados): no es cargable directamente con transformers, vLLM, llama.cpp ni Ollama. Requiere `tensix-runner` y `tensix-kernels`.
- Dependencia de versiones concretas: TT-NN 0.83.0 y commits especificos de `tensix-runner` y `tensix-kernels`; otras versiones pueden no ser compatibles.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,02118 frente a BF16; en tareas sensibles a la precision numerica conviene validar salidas o usar el despaquetado a BF16.
- El rendimiento medido es con batch 1 y decodificacion trazada sin MTP; no hay datos de throughput con batching mayor ni de latencia en prefill de secuencias largas.
- La licencia MIT del paquete coincide con la del modelo base, pero se recomienda revisar `NOTICE` para las modificaciones introducidas.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Riesgo de alucinacion inherente a los modelos de razonamiento del modelo base; no se han publicado evaluaciones de seguridad o sesgos en la informacion disponible.
- Repositorio con 127 descargas y 0 likes: adopcion muy limitada, lo que reduce la probabilidad de soporte comunitario y de correccion de errores.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
