# Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix

## Resumen

Qwen3.5-2B-Tenstorrent-Tensix es una version cuantizada del modelo Qwen/Qwen3.5-2B, publicada por Xylolabs, preparada especificamente para ejecutarse en aceleradores Tenstorrent Tensix (en particular el chip Blackhole p300c). El modelo mantiene la arquitectura y las capacidades del original, pero sus pesos se han convertido a mosaicos `bfloat4_b` (block-floating-point de 4 bits) empaquetados en formato Tensix, lo que permite cargarlos directamente con el runtime `tensix-runner` sobre `tt-metal` y `ttnn`.

El repositorio ocupa 2.6 GB en disco (pesos empaquetados) y declara el pipeline `image-text-to-text`, lo que indica que hereda el soporte multimodal del modelo base. La cuantizacion afecta a las capas DeltaNet, de atencion y MLP, mientras que el resto de tensores permanecen en BF16/FP32. El autor reporta una divergencia media de KL de 0.0577 frente a BF16 y una coincidencia exacta de decodificacion greedy con Transformers en 32 de 32 tokens, lo que sugiere una degradacion controlada.

Su relevancia radica en que demuestra la viabilidad de ejecutar modelos Qwen3.5 de 2B parametros en hardware Tenstorrent con cuantizacion de 4 bits de bloques, alcanzando 5,417 tok/s en prefill (pp512) y 183.68 tok/s en decodificacion sostenida con un solo chip a 59.3 W.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas DeltaNet y atencion (heredada de Qwen3.5-2B) |
| Parametros totales | 2B (modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (block-floating-point de 4 bits) en capas DeltaNet, atencion y MLP; BF16/FP32 en el resto |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados como mosaicos Tensix (`bfp4-packed/`); desempaquetables a BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura transformer hibrida que combina capas DeltaNet (una variante de atencion lineal con estado recurrente) con capas de atencion estandar, segun se deduce de la descripcion de las capas cuantizadas ("DeltaNet, attention, and MLP"). Xylolabs no ha reentrenado el modelo: ha aplicado un proceso de cuantizacion post-entrenamiento (GPTQ con representacion block-floating-point) para adaptar los pesos a los mosaicos `bfloat4_b` nativos de Tensix.

La innovacion tecnica principal es el formato de cuantizacion `bfloat4_b` empaquetado en mosaicos Tensix, que permite que el hardware ejecute las operaciones directamente sin desempaquetar a BF16 en tiempo de inferencia. El autor reporta que las capas 0, 12 y 23 alcanzan un PCC (coeficiente de correlacion de Pearson) de al menos 0.999974 frente a la referencia, y que la decodificacion greedy coincide con Transformers en 32/32 tokens. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento (heredadas del modelo base Qwen3.5-2B).
- Capacidad multimodal de entrada imagen-texto, segun el pipeline declarado `image-text-to-text`.
- Soporte de conversacion multi-turno.
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos declarados.
- Ejecucion optimizada en hardware Tenstorrent Tensix mediante `tensix-runner`.
- Desempaquetado a BF16 para uso en otros entornos mediante `tensix_bfp.packed unpack`.
- No se documenta explicitamente soporte de tool calling, agentes o modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia de bajo consumo en edge con Tenstorrent Blackhole: el modelo se ejecuta en un chip p300c a 59.3 W con 183.68 tok/s sostenidos, adecuado para despliegues donde la eficiencia energetica (0.323 J/tok) es critica.
- Procesamiento de imagenes y texto en dispositivos Tensix: al declarar pipeline `image-text-to-text`, puede emplearse en tareas de descripcion de imagenes o VQA en entornos con aceleradores Tenstorrent.
- Servicio de chat multilingue ingles-coreano: el modelo soporta ambos idiomas y puede atender conversaciones multi-turno en aplicaciones de atencion al cliente o asistentes para esos mercados.
- Prototipado de pipelines de inferencia en `tt-metal`/`ttnn`: util para desarrolladores que quieran validar cargas de trabajo LLM en hardware Tenstorrent antes de escalar a modelos mayores.
- Evaluacion de tecnicas de cuantizacion block-floating-point: el repositorio incluye metricas de KL y PCC que sirven como referencia para investigar cuantizacion de 4 bits en arquitecturas hibridas DeltaNet.
- Generacion de codigo y texto en entornos con restricciones de memoria: con 2.6 GB empaquetados, cabe en dispositivos con poca VRAM o memoria dedicada.
- Desempaquetado a BF16 para reutilizar los pesos en GPUs convencionales: el script `tensix_bfp.packed unpack` permite recuperar el modelo en BF16 para ejecutarlo con frameworks estandar.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`, `tensix-runner ce67aea`, `--kernels` en `02d7470`):

| Metrica | Valor |
|---|---|
| pp512 (tok/s) | 5,417.97 |
| tg128 d=0 (tok/s) | 158.64 |
| tg128 d=4096 (tok/s) | 159.07 |
| Decodificacion sostenida (tok/s) | 183.68 |
| Potencia (W) | 59.3 |
| Energia (J/tok) | 0.323 |
| KL media frente a BF16 | 0.0577 |
| PCC capas 0, 12, 23 | >= 0.999974 |
| Coincidencia greedy vs Transformers | 32/32 tokens |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 2.6 GB en disco para los pesos empaquetados `bfp4-packed/`; el modelo se ejecuta en memoria del chip Tensix, no en VRAM de GPU convencional.
- GPU/acelerador recomendado: Tenstorrent Blackhole p300c (un solo chip suficiente segun las mediciones).
- Compatibilidad con GPU de consumo: no aplica directamente; el formato Tensix requiere hardware Tenstorrent. Para GPUs convencionales seria necesario desempaquetar a BF16.
- Opciones de despliegue: `tensix-runner` (version `ce67aea` o posterior) sobre `tt-metal`/`ttnn`; desempaquetado a BF16 con `tensix_bfp.packed unpack` de `tensix-bfp-gptq` para otros runtimes.
- Latencia y throughput: 5,417.97 tok/s en prefill (pp512), 158.64-159.07 tok/s en tg128 segun distancia, 183.68 tok/s sostenidos, 59.3 W y 0.323 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix | 2B | no disponible | apache-2.0 | Tenstorrent Tensix (Blackhole) | Hugging Face (83 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | apache-2.0 | GPU/CPU genericos | Hugging Face |
| Otras cuantizaciones de Qwen3.5-2B (GGUF, AWQ, GPTQ) | 2B | no disponible | apache-2.0 | GPU/CPU | Hugging Face |

La comparativa se limita al modelo base y a cuantizaciones genericas, ya que no se dispone de datos de rendimiento de alternativas en la informacion proporcionada. La ventaja especifica de esta version es la integracion nativa con el formato Tensix `bfloat4_b` y el runtime `tensix-runner`.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una divergencia media de KL de 0.0577 frente a BF16, lo que puede degradar tareas sensibles a precision.
- El formato de pesos esta ligado al hardware Tenstorrent Tensix; no es directamente ejecutable en GPUs convencionales sin desempaquetar a BF16.
- Solo se declaran los idiomas ingles y coreano; el rendimiento en castellano u otros idiomas no esta garantizado.
- No se documentan capacidades de tool calling, agentes o razonamiento extendido, por lo que no deben asumirse en produccion.
- El modelo es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero se debe citar el modelo base Qwen/Qwen3.5-2B y respetar las condiciones del `NOTICE`.
- Riesgo de alucinacion inherente a modelos de 2B parametros; no se han publicado evaluaciones de seguridad o sesgo.
- El numero de descargas (83) y likes (0) indica una adopcion muy limitada, con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
