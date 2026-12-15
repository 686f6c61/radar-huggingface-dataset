# Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix

## Resumen

Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix es una version cuantizada y empaquetada en formato de tiles de Tensix del modelo Qwen2.5-14B-Instruct-1M de Qwen, publicada por Xylolabs. El objetivo es ejecutar el modelo sobre aceleradores NPU de Tenstorrent (Wormhole y Blackhole) mediante el runtime `tensix-runner`, en lugar de sobre GPU convencionales. El modelo base es un transformer denso de 14.000 millones de parametros con una ventana de contexto de hasta 1 millon de tokens, orientado a generacion de texto e instrucciones en ingles.

La relevancia de esta publicacion es que traslada un modelo de 14B con contexto extremadamente largo a un formato de pesos nativo para hardware Tensix, con dos variantes de cuantizacion en bloque (BFP4 y BFP8) que reducen el tamano del repositorio de 27,8 GB a 13,764 GB y 17,161 GB respectivamente. El autor reporta metricas de divergencia KL frente al modelo en BF16, lo que permite evaluar la perdida de calidad de cada variante antes de desplegarla.

La ficha se centra en lo que la informacion disponible documenta: formatos de pesos, tamanos, metricas de KL y el flujo de ejecucion con `tensix-runner` y `tensix-bfp-gptq`. Los datos de arquitectura interna, entrenamiento y benchmarks del modelo base no aparecen en la model card y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-14B-Instruct-1M); pesos empaquetados en tiles Tensix |
| Parametros totales | 14B (segun el nombre del modelo base; cifra exacta no disponible en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1M tokens (segun el modelo base Qwen2.5-14B-Instruct-1M) |
| Tipos de cuantizacion | Block floating point: bfloat4_b y bfloat8_b (variantes BFP4-packed y BFP8-packed) |
| Idiomas soportados | Ingles (tag `language: en`); las metricas KL se evaluan sobre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`); desempaquetables a rejilla BF16 para Transformers |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-14B-Instruct-1M, un transformer denso de la familia Qwen2.5 ajustado para instrucciones y con soporte de contexto de hasta 1 millon de tokens. La model card de esta publicacion no detalla la arquitectura interna (numero de capas, dimensiones de atencion, tipo de atencion) ni los datos de entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF o DPO. Toda esa informacion se marca como no disponible en la fuente consultada.

La innovacion tecnica de esta publicacion es el empaquetado de pesos en tiles Tensix con cuantizacion en bloque (block floating point). Se ofrecen dos builds: en `bfp4-packed/` los pesos de gate y up del MLP usan bfloat4_b, atencion y down del MLP usan bfloat8_b y el resto queda en bf16; en `bfp8-packed/` atencion y MLP usan bfloat8_b y el resto en bf16. El autor reporta la divergencia KL media frente a BF16 sobre 16.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano): 0,07850 para BFP4 y 0,00197 para BFP8. Existe una herramienta, `tensix-bfp-gptq`, para desempaquetar los pesos a una rejilla BF16 compatible con Transformers.

## Capacidades

- Generacion de texto e instrucciones en ingles, heredadas del modelo base Qwen2.5-14B-Instruct-1M.
- Ventana de contexto de hasta 1M tokens, adecuada para documentos largos y conversaciones extensas.
- Ejecucion sobre NPU de Tenstorrent (Wormhole y Blackhole) mediante `tensix-runner` (version `e4361257` o posterior).
- Dos niveles de cuantizacion seleccionables (BFP4 y BFP8) para equilibrar tamano y fidelidad frente a BF16.
- Desempaquetado a rejilla BF16 para su uso con Transformers si se necesita fuera del runtime Tensix.
- Soporte de tool calling, function calling, modo de razonamiento o capacidades multimodales: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en NPU de Tenstorrent: desplegar el modelo en aceleradores Wormhole o Blackhole usando `tensix-runner`, con la variante BFP8 (17,161 GB) cuando se prioriza fidelidad (KL 0,00197) o BFP4 (13,764 GB) cuando se prioriza huella de memoria (KL 0,07850).
- Procesamiento de documentos largos: aprovechar la ventana de hasta 1M tokens del modelo base para tareas de resumen, extraccion o preguntas sobre corpus extensos, siempre que el runtime y la memoria del NPU lo permitan.
- Evaluacion comparativa de cuantizacion: usar las metricas KL reportadas para decidir entre BFP4 y BFP8 en funcion del presupuesto de memoria y la tolerancia a perdida de calidad.
- Integracion en pipelines de Transformers: desempaquetar los pesos con `tensix-bfp-gptq` a una rejilla BF16 y cargarlos en Transformers para pruebas de calidad o comparativas frente al modelo base.
- Prototipado en hardware alternativo: validar cargas de trabajo de generacion de texto en NPU Tensix antes de portar a produccion, usando el ejemplo de la model card ("What is the capital of France?").
- Investigacion sobre formatos de bloque flotante: emplear las dos builds y sus metricas KL como referencia para estudiar el impacto de bfloat4_b y bfloat8_b en un modelo de 14B.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Solo reporta metricas de fidelidad de cuantizacion frente a BF16:

| Variante | Formato | Tamano (GB) | KL media a BF16 |
|---|---|---:|---:|
| BFP4-packed | MLP gate/up bfloat4_b; atencion y MLP down bfloat8_b; resto bf16 | 13,764 | 0,07850 |
| BFP8-packed | Atencion y MLP bfloat8_b; resto bf16 | 17,161 | 0,00197 |

Las metricas KL se calculan sobre 16.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de Tenstorrent, familias Wormhole y Blackhole (formato de tiles Tensix).
- Runtime: `tensix-runner` version `e4361257` o posterior; descarga via `hf download` con el filtro de carpeta correspondiente.
- Huella de pesos: 13,764 GB (BFP4-packed) o 17,161 GB (BFP8-packed); el repositorio completo ocupa 27,8 GB.
- VRAM estimada para inferencia en GPU: no disponible; el formato esta pensado para NPU Tensix, no para GPU consumer.
- GPU recomendadas: no aplica; para ejecucion en GPU habria que desempaquetar a BF16 con `tensix-bfp-gptq` y disponer de memoria suficiente para un modelo de 14B en BF16 (no se especifica cifra en la fuente).
- Opciones de despliegue: `tensix-runner` (runtime nativo Tensix) y `tensix-bfp-gptq` para desempaquetado a Transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix | 14B | 1M | Tiles Tensix BFP4/BFP8 | Apache 2.0 | Orientado a NPU Wormhole/Blackhole |
| Qwen/Qwen2.5-14B-Instruct-1M (base) | 14B | 1M | Safetensors BF16 | Apache 2.0 | Modelo original para GPU/Transformers |
| Otras variantes cuantizadas de Qwen2.5-14B | 14B | 1M | GGUF, AWQ, GPTQ (no verificado en la fuente) | Apache 2.0 | No disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a la propia publicacion; no se dispone de datos de rendimiento de terceros en la informacion consultada.

## Limitaciones y advertencias

- El modelo esta etiquetado solo para ingles (`language: en`), aunque las metricas KL incluyan texto en coreano; el soporte multilingue real no esta documentado.
- La variante BFP4 introduce una divergencia KL media de 0,07850 frente a BF16, notablemente mayor que la de BFP8 (0,00197); puede degradar la calidad en tareas sensibles.
- Los pesos estan empaquetados en tiles Tensix y no son cargables directamente en Transformers sin desempaquetado previo con `tensix-bfp-gptq`.
- Requiere hardware Tenstorrent (Wormhole o Blackhole) y `tensix-runner` `e4361257` o posterior; no hay soporte documentado para GPU consumer.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base; los cambios se listan en `NOTICE`.
- No se documentan sesgos, tasas de alucinacion ni restricciones adicionales de uso comercial en la informacion disponible.
- El numero de descargas (106) y likes (0) indica una adopcion muy limitada; no hay evidencia de validacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
