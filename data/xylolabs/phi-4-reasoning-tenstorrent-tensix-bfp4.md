# Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-reasoning-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo de razonamiento Phi-4-reasoning de Microsoft, publicada por Xylolabs para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo mantiene la arquitectura transformer decoder-only del original, con pesos empaquetados en "tiles" Tensix y precision mixta de bloque: capas MLP en `bfloat4_b`, atencion en `bfloat8_b` y el resto en `bf16`.

La relevancia de esta ficha es que no se trata de un checkpoint generico para GPU, sino de un formato especifico para NPUs de Tenstorrent, con metricas de calidad (KL frente a BF16) y de rendimiento (prefill y decode) medidas sobre hardware Blackhole real. El repositorio ocupa 11,0 GB en formato empaquetado, con una divergencia media de KL de 0,01581 respecto al modelo en BF16 sobre 14.528 posiciones de texto en ingles y coreano.

El modelo base es Phi-4-reasoning, un modelo orientado a razonamiento de cadena de pensamiento, distribuido bajo licencia MIT. La cuantizacion esta pensada para despliegue en TT-QuietBox 2 y placas Blackhole p300c, no para inferencia convencional en CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-4-reasoning de Microsoft), pesos empaquetados en tiles Tensix |
| Parametros totales | no disponible (el recuento del repo no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: MLP en `bfloat4_b`, atencion en `bfloat8_b`, resto en `bf16`; empaquetado en `bfp4-packed/` |
| Idiomas soportados | Ingles (etiqueta `language: en`); la evaluacion de KL incluye tambien texto en coreano |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados como tiles Tensix (carpeta `bfp4-packed/`); convertible a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `microsoft/Phi-4-reasoning`, un transformer decoder-only con capacidad de razonamiento explicito. Sobre esa base, Xylolabs aplica una cuantizacion de punto flotante en bloque (block floating point) adaptada al formato nativo de los nucleos Tensix: los pesos se organizan en tiles y se representan con exponente compartido por bloque, usando `bfloat4_b` para las capas MLP y `bfloat8_b` para la atencion, dejando el resto de tensores en `bf16`.

No se proporcionan datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) ni sobre el proceso de calibracion de la cuantizacion mas alla de la metrica de calidad publicada: una divergencia media de KL de 0,01581 frente a BF16 medida sobre 14.528 posiciones de WikiText-2 test y Wikipedia en coreano. La verificacion de fidelidad indica que la decodificacion greedy de 32 tokens coincide 32/32 con transformers y que la PCC por capa es mayor o igual a 0,999992.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento (etiquetas think heredadas de Phi-4-reasoning).
- Razonamiento multi-paso y resolucion de problemas, segun las capacidades del modelo base.
- Generacion de codigo y matematicas (capacidades del modelo base; no se aportan benchmarks especificos en esta cuantizacion).
- Inferencia en aceleradores Tenstorrent Tensix mediante `tensix-runner` y kernels `tensix-kernels` sobre TT-NN 0.83.0.
- Desempaquetado a BF16 para inspeccion o conversion mediante `tensix-bfp-gptq`.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Despliegue en TT-QuietBox 2: el checkpoint esta empaquetado para ejecutarse directamente en Blackhole con `tensix-runner`, alcanzando 1.587,08 tok/s de prefill (pp512) y 38,85 tok/s de decode (tg128) con un solo chip, y hasta 4.198,00 tok/s de prefill y 78,86 tok/s de decode con cuatro chips.
- Inferencia de bajo consumo energetico: con 91,2 W y 2,194 J/token en configuracion de un chip, es adecuado para cargas de razonamiento en entornos con restricciones termicas o de potencia, como edge servers o equipos de laboratorio.
- Evaluacion de cuantizacion en NPU: util para investigadores que quieran medir el impacto de BFP4/BFP8 en modelos de razonamiento, usando la metrica de KL publicada y la verificacion greedy-32 como referencia reproducible.
- Prototipado de pipelines de razonamiento en hardware no CUDA: permite validar prompts y cadenas de razonamiento sobre Tenstorrent antes de portar a produccion.
- Escalado multi-chip: la configuracion de 2 y 4 chips (hasta 70,28 tok/s sostenidos en 2 chips) sirve para servir varias peticiones concurrentes con un throughput agregado mayor.
- Conversion y reempaquetado: el flujo `unpack` a BF16 permite reutilizar los pesos en otros frameworks o generar nuevas cuantizaciones a partir de la version descomprimida.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decode trazado sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.587,08 | 38,85 | 35,96 | 41,60 | 91,2 | 2,194 |
| `bfp4-packed/` | 2 | 3.425,86 | 65,48 | 58,80 | 70,28 | 165,2 | 2,351 |
| `bfp4-packed/` | 4 | 4.198,00 | 78,86 | 65,37 | 75,80 | 248,9 | 3,285 |

Calidad de cuantizacion:

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,01581 |
| Posiciones evaluadas | 14.528 (WikiText-2 test y Wikipedia en coreano) |
| Coincidencia greedy-32 con transformers | 32/32 |
| PCC minima por capa | 0,999992 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole (incluida TT-QuietBox 2 y placas Blackhole p300c con limite de 180 W).
- Tamano del repositorio empaquetado: 11,0 GB; el espacio necesario tras desempaquetar a BF16 sera mayor (no se indica la cifra exacta).
- No esta pensado para GPU consumer (RTX 4090, etc.) ni para CUDA; el formato de tiles Tensix no es directamente compatible con vLLM, llama.cpp u Ollama.
- Software necesario: `tensix-runner` (commits `ce67aea` para 1 chip y `f80b900` para 2/4 chips), `tensix-kernels` (commit `02d7470`) y TT-NN 0.83.0.
- Throughput y latencia medidos: ver tabla de benchmarks (prefill de 1.587 a 4.198 tok/s y decode de 38,85 a 78,86 tok/s segun numero de chips).
- Consumo: 91,2 W con 1 chip, 165,2 W con 2 chips y 248,9 W con 4 chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Phi-4-reasoning-Tenstorrent-Tensix-BFP4 | no disponible | no disponible | Tiles Tensix BFP4/BFP8 | MIT | Tenstorrent Tensix |
| microsoft/Phi-4-reasoning (base) | no disponible en la informacion | no disponible | safetensors BF16 | MIT | GPU/CPU genericos |
| Otras cuantizaciones de Phi-4-reasoning (GGUF, AWQ, GPTQ) | no disponible | no disponible | GGUF/AWQ/GPTQ | MIT (heredada) | GPU consumer y servidor |

La comparativa con alternativas de la misma categoria no esta disponible con datos numericos en la informacion proporcionada; la unica referencia cuantitativa es la KL frente a BF16 (0,01581) y el rendimiento en Blackhole.

## Limitaciones y advertencias

- El modelo esta etiquetado solo para ingles; aunque la evaluacion de KL incluye coreano, no hay garantia de calidad multilingue en generacion.
- La cuantizacion BFP4 en MLP introduce una divergencia medible (KL media 0,01581); en tareas sensibles a precision puede degradar la calidad respecto al modelo en BF16.
- El formato de pesos es especifico de Tenstorrent Tensix: no es portable a CUDA, ROCm ni CPU sin desempaquetar a BF16.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni restricciones adicionales mas alla de la licencia MIT; deben evaluarse sobre el modelo base `microsoft/Phi-4-reasoning`.
- Las cifras de rendimiento corresponden a configuraciones concretas (batch 1, decode trazado sin MTP, commits especificos); variaciones de version de software pueden alterar los resultados.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir VRAM o tamano de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq/blob/main/BENCHMARKS.md
