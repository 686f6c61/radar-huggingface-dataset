# Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix

## Resumen

Qwen2.5-14B-Tenstorrent-Tensix es una cuantizacion de los pesos del modelo base Qwen/Qwen2.5-14B, publicada por Xylolabs (28 descargas, creada el 12 de noviembre de 2026) para ejecutarse en aceleradores Tenstorrent de arquitectura Tensix (Wormhole y Blackhole). El modelo no genera una nueva version del modelo, sino un empaquetado de los pesos originales en bloques Tensix con una precisión por carpeta (BFP4 y BFP8), pensado para el runtime tensix-runner y las herramientas tt-metal, tt-nn y tt-forge.

La relevancia del artefacto es de infraestructura: permite desplegar un modelo de 14 millones de parametros en una plataforma NPU alternativa a NVIDIA y AMD, con dos niveles de cuantizacion medidos por divergencia KL frente a BF16 (0,08835 para BFP4 y 0,00178 para BFP8, sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano). El repositorio ocupa 27,8 GB y se distribuye como pesos cuantizados en safetensors.

Al tratarse de una cuantizacion del checkpoint base Qwen2.5-14B (antes de cualquier ajuste por instrucciones), el uso previsto es generacion de texto por completion, no asistencia conversacional ni agentes. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2.5) con pesos redistribuidos en bloques Tensix; precision mixta en block floating-point |
| Parametros totales | 14B (segun el modelo base Qwen/Qwen2.5-14B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (gate/up MLP en bfloat4_b, attention y MLP down en bfloat8_b, resto en bf16) y BFP8 (attention y MLP en bfloat8_b, resto en bf16); paquetes `bfp4-packed/` y `bfp8-packed/` |
| Idiomas soportados | Ingles (declarado `language: [en]`); el checkpoint base Qwen2.5 es multilingue, pero esta publicacion solo declara ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados como bloques Tensix (`-packed`), con despaquetado opcional a BF16 via tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (segun los tags, GPTQ aplicado sobre bloques de la arquitectura Tensix) del checkpoint denso Qwen2.5-14B. La cuantizacion no se hace con esquemas de enteros convencionales (INT4/INT8) sino con block floating-point: `bfloat4_b` para las capas gate y up de los MLP, `bfloat8_b` para las proyecciones de atencion y la down del MLP, y `bf16` para el resto de tensores. Cada precision se distribuye como conjunto completo de pesos en una carpeta independiente, de modo que el usuario elige el compromiso entre tamano y fidelidad antes de descargar.

La informacion proporcionada incluye metricas de fidelidad frente al original en BF16: KL media de 0,08835 para el paquete BFP4 (13,764 GB) y de 0,00178 para BFP8 (17,161 GB), calculadas sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano. La validacion de decodificacion codiciosa con 32 tokens coincide 32/32 con transformers en configuraciones de 1, 2 y 4 chips, con PCC minimo por capa >= 0,999977. No se documenta redimensionado del vocabulario, ajuste fino adicional ni cambios en la tokenizacion; se trata de los mismos pesos del base Qwen2.5-14B reorganizados para los bloques Tensix y ejecutados sobre tt-nn 0.83.0.

## Capacidades

- Generacion de texto por completion (el modelo base es un checkpoint base, no instruction-tuned).
- Razonamiento, generacion de codigo y matematicas inherentes al modelo base Qwen2.5-14B, aunque no hay evaluaciones especificas publicadas en esta ficha.
- Decodificacion en modo greedy reproducible: la decodificacion de 32 tokens coincide 32/32 con transformers en 1, 2 y 4 chips.
- Modo de "plain traced decode" en el runtime (MTP desactivado).
- Ejecucion multi-chip con paralelismo de tensor y `FABRIC_1D_RING` (configuraciones TP1, TP2 y TP4 documentadas).
- Prefill y decode con metricas de potencia y energia medidas en hardware Blackhole p300c.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni thinking mode; al ser un checkpoint base, cualquiera de estas capacidades requeriria ajuste posterior o prompts estructurados y no esta validada en la publicacion.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: ejecutar un modelo de 14B en Wormhole o Blackhole mediante tensix-runner, aprovechando las metricas documentadas (por ejemplo, 43,27 tok/s en decode tg128 con BFP4 en 4 chips y 219,1 W).
- Completion de texto en pipelines por lotes: el modelo es un checkpoint base, adecuado para tareas de continuacion, reescritura o generacion estructurada con prompt bien definido y sin need de modo chat.
- Evaluacion de cuantizacion block-floating-point: comparar los paquetes BFP4 y BFP8 contra BF16 usando el despaquetado a BF16 con tensix-bfp-gptq y las metricas KL reportadas.
- Investigacion sobre energia por token: los datos de J/tok (2,669 en BFP4 TP1 frente a 4,739 en TP2/TP4) permiten estudiar eficiencia energetica de despliegues multi-chip.
- Servicio de texto autoalojado con requisitos de soberania de hardware: desplegar un 14B Apache 2.0 en NPUs Tenstorrent como alternativa a GPUs NVIDIA, con paquete BFP8 si la fidelidad frente a BF16 (KL 0,00178) es prioritaria.
- Banchmarking de compiladores/runtimes: el contrato de coincidencia 32/32 con transformers sobre tp-nn sirve como prueba de regresion para kernels tt-metal, tt-nn y tt-forge.
- Integracion con flujos de agentes de codigo para despliegue: la propia model card propone un prompt de arranque rapido para agentes que ejecutan el modelo en tensix-runner.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas son de fidelidad de la cuantizacion y de rendimiento en hardware Blackhole p300c (limite de placa 180 W, batch 1, decode trazado simple con MTP desactivado, tt-nn 0.83.0):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sustained tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 2.151,12 | 27,59 | 26,11 | 28,23 | 75,4 | 2,669 |
| bfp4-packed | 2 | 824,14 | 36,73 | 33,38 | 37,55 | 122,2 | 3,255 |
| bfp4-packed | 4 | 4.324,86 | 43,27 | 39,12 | 46,23 | 219,1 | 4,739 |
| bfp8-packed | 1 | 2.144,01 | 24,17 | 22,57 | 24,22 | 70,5 | 2,913 |
| bfp8-packed | 2 | 819,49 | 32,93 | 30,16 | 33,65 | 127,3 | 3,783 |
| bfp8-packed | 4 | 3.697,36 | 42,02 | 37,83 | 42,92 | 225,4 | 5,252 |

| Carpeta | Formato de pesos | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---:|---:|
| Xylolabs BFP4 | gate/up MLP `bfloat4_b`; attention y MLP down `bfloat8_b`; resto `bf16` | 13,764 | 0,08835 |
| Xylolabs BFP8 | attention y MLP `bfloat8_b`; resto `bf16` | 17,161 | 0,00178 |

## Requisitos de hardware

- VRAM no aplica: es un modelo para NPU Tenstorrent (Wormhole y Blackhole), no para GPU NVIDIA o AMD; no se documenta ejecucion en GPU.
- Aceleradores objetivo: Tenstorrent Wormhole y Blackhole; las mediciones publicadas usan Blackhole p300c con limite de placa de 180 W y configuraciones TT-QuietBox 2 de 1, 2 y 4 chips.
- Tamano en disco de los pesos empaquetados: 13,764 GB (BFP4) y 17,161 GB (BFP8); el repositorio completo ocupa 27,8 GB.
- No cabe en GPU de consumo en el sentido de estar soportado por el runtime; el paquete esta disenado para bloques Tensix y requiere despliegue en hardware Tenstorrent.
- Opciones de despliegue: tensix-runner (repositorio XylolabsInc/tensix-runner), tt-nn 0.83.0, tt-metal, tt-forge; despaquetado a BF16 con tensix-bfp-gptq para inspeccion o evaluacion en otros entornos.
- Rendimiento documentado: prefill pp512 entre 824 y 4.325 tok/s segun chips y precision; decode tg128 entre 24,17 y 43,27 tok/s; latencia no reportada de forma directa; sostenido de hasta 46,23 tok/s.
- Energia: de 2,669 a 5,252 J por token segun configuracion (la mejor eficiencia es BFP4 en 1 chip).
- Escalado multi-chip validado con TP1, TP2 y TP4 y `FABRIC_1D_RING`, con coincidencia 32/32 en decodificacion greedy frente a transformers y PCC minimo de capa >= 0,999977.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware/Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix (esta ficha) | 14B denso | No disponible | Apache 2.0 | Bloques Tensix BFP4/BFP8; 13,8-17,2 GB | Hugging Face (28 descargas) |
| Qwen/Qwen2.5-14B (modelo base) | 14B denso | No disponible en la informacion | Apache 2.0 | BF16 en safetensors para GPU/CPU | Hugging Face (modelo oficial) |
| Cuantizaciones GGUF de Qwen2.5-14B (p. ej. variantes de la comunidad) | 14B denso | No disponible | Apache 2.0 | GGUF INT4/INT8 para llama.cpp/Ollama | Comunidad |
| No disponible | - | - | - | - | - |

La comparacion mas pertinente es contra el checkpoint base y frente a cuantizaciones convencionales para GPU; en calidad las metricas de esta ficha solo cubren la fidelidad frente a BF16 (KL de 0,08835 en BFP4 y 0,00178 en BFP8), por lo que no se puede afirmar una ventaja de calidad frente a GGUF sin datos comparativos publicados.

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado por instrucciones: no cumple expectativas de asistente, chat ni seguimiento de instrucciones complejas sin ingenieria de prompts o un ajuste posterior.
- La model card declara solo ingles; el checkpoint base Qwen2.5 es multilingue, pero esta publicacion no valida otros idiomas.
- Solo soportado en hardware Tenstorrent con el stack tt-nn/tt-metal/tensix-runner; no hay rutas de ejecucion en GPU o CPU documentadas.
- Requiere versiones concretas del stack (tt-nn 0.83.0) y, para TP2/TP4, configuracion `FABRIC_1D_RING`; pequeñas diferencias de version o entorno pueden romper la reproducibilidad 32/32.
- La perdida de calidad de BFP4 es apreciable (KL 0,08835 frente a 0,00178 de BFP8); para tareas sensibles conviene BFP8 o comparison contra BF16.
- No hay benchmarks estandar de calidad (MMLU, HumanEval, GSM8K) que permitan juzgar el rendimiento en tareas reales.
- Las mediciones estan hechas con batch 1, decodificacion trazada simple y MTP desactivado; el rendimiento con batching u otras tecnicas de decodificacion especulativa no esta documentado.
- No se ha publicado informacion sobre sesgos, seguridad o resistencia a alucinaciones especifica de esta cuantizacion.
- Las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.; el autor se declara proyecto comunitario independiente y no afiliado ni patrocinado.
- Las modificaciones sobre el modelo base se recogen en el archivo NOTICE, pero no se detalla un listado exhaustivo en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-14b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantizacion y despaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Archivo de benchmarks del autor: BENCHMARKS.md (referenciado en el README del repositorio)
- Archivo de licencia: LICENSE (incluido en el repositorio)
