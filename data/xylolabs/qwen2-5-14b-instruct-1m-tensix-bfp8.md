# Xylolabs/Qwen2.5-14B-Instruct-1M-Tensix-BFP8

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-1M-Tensix-BFP8 es una cuantizacion en bloque de punto flotante (block floating point, BFP) del modelo Qwen/Qwen2.5-14B-Instruct-1M, empaquetada en tiles nativos para los NPU Tensix de Tenstorrent (Wormhole y Blackhole). La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent, y su objetivo es ejecutar un modelo de 14B con ventana de contexto de hasta 1 millon de tokens sobre aceleradores Tensix usando el runtime `tensix-runner`.

El repo contiene dos variantes empaquetadas: una BFP8 (atencion y MLP en `bfloat8_b`, resto en bf16, 17,161 GB) y una BFP4 (gate y up del MLP en `bfloat4_b`, atencion y down del MLP en `bfloat8_b`, resto en bf16, 13,764 GB). La variante BFP8 reporta una divergencia media de KL de 0,00197 frente a BF16 sobre 16.184 posiciones de texto en ingles y coreano, lo que la hace practicamente indistinguible del modelo original en calidad de generacion.

Es relevante porque permite desplegar un modelo de razonamiento y codigo de 14B con contexto de 1M en hardware no-GPU (NPU Tensix), con una reduccion de huella de pesos de aproximadamente 28 GB a 17 GB en la variante BFP8, manteniendo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), cuantizado en block floating point y empaquetado en tiles Tensix |
| Parametros totales | 14B (heredados del modelo base Qwen2.5-14B-Instruct-1M; recuento no verificado en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens (segun el modelo base Qwen2.5-14B-Instruct-1M) |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`) y BFP4 (`bfloat4_b`) en bloque, con capas residuales en bf16 |
| Idiomas soportados | Ingles (tag `en`); la evaluacion KL incluye coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp8-packed/`, `bfp4-packed/`); desempaquetables a safetensors BF16 mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-14B-Instruct-1M: un transformer denso de 14B parametros con atencion de contexto largo (hasta 1M tokens) y ajuste por instrucciones. Xylolabs no reentrena el modelo; aplica cuantizacion post-entrenamiento en block floating point, una representacion donde un exponente compartido se aplica a un bloque de valores, lo que reduce el error frente a cuantizacion escalar por elemento.

En la variante BFP8, las capas de atencion y MLP usan `bfloat8_b` y el resto de tensores permanecen en bf16; en la variante BFP4, las proyecciones gate y up del MLP bajan a `bfloat4_b`, mientras atencion y down del MLP siguen en `bfloat8_b`. Los pesos se empaquetan en tiles Tensix para su consumo directo por `tensix-runner` (commit `e4361257` o posterior) en Wormhole y Blackhole. No se documenta en la model card el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF/DPO; esos datos pertenecen al modelo base Qwen2.5-14B-Instruct-1M y no se reproducen aqui.

## Capacidades

- Generacion de texto en ingles con contexto largo de hasta 1M tokens (heredado del modelo base).
- Razonamiento, matematicas y generacion de codigo propios de la familia Qwen2.5-Instruct.
- Instrucciones multi-turno y seguimiento de prompts complejos.
- Capacidad de evaluacion en coreano segun la medicion KL publicada (aunque el tag de idioma solo declara ingles).
- Ejecucion en NPU Tensix (Wormhole, Blackhole) mediante `tensix-runner`.
- Desempaquetado a safetensors BF16 para uso en Transformers con `tensix_bfp.packed unpack`.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: el contexto de 1M tokens permite cargar libros completos, expedientes o bases de codigo enteras en una sola pasada sin troceado, algo inviable en modelos de 8K-32K.
- Inferencia en hardware no-GPU: despliegue en aceleradores Tensix (Wormhole/Blackhole) para entornos donde no hay GPUs NVIDIA disponibles o donde se busca eficiencia energetica.
- Prototipado en edge y laboratorio: la variante BFP4 de 13,7 GB cabe en nodos Tensix con memoria limitada y permite experimentar con modelos de 14B en hardware de bajo consumo.
- Generacion de codigo asistida: uso del modelo base Qwen2.5-14B-Instruct para autocompletado y refactorizacion, ejecutado sobre Tensix en pipelines internos.
- Evaluacion comparativa de cuantizacion: la metrica KL publicada (0,00197 en BFP8, 0,07850 en BFP4) sirve como referencia para equipos que comparan esquemas de cuantizacion en block floating point.
- Investigacion en compiladores y runtimes: el repo y `tensix-bfp-gptq` permiten estudiar el empaquetado en tiles y el desempaquetado a BF16 para validar pipelines de cuantizacion.
- Servicio de chat en ingles con contexto largo: atencion al cliente o asistentes tecnicos que requieren recordar conversaciones muy extensas.

## Benchmarks y rendimiento

La model card publica unicamente metricas de divergencia KL frente a BF16 sobre 16.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano):

| Variante | Formato | Tamano (GB) | KL media vs BF16 |
|---|---|---:|---:|
| Xylolabs BFP4, packed | MLP gate/up `bfloat4_b`; atencion y MLP down `bfloat8_b`; resto bf16 | 13,764 | 0,07850 |
| Xylolabs BFP8, packed | Atencion y MLP `bfloat8_b`; resto bf16 | 17,161 | 0,00197 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Para esos datos habria que consultar la model card del modelo base Qwen/Qwen2.5-14B-Instruct-1M.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent (Wormhole y Blackhole), no GPUs convencionales.
- VRAM/VRAM equivalente: no disponible como cifra de VRAM; la huella de pesos es de 17,161 GB (BFP8) y 13,764 GB (BFP4) en disco, mas memoria de activaciones y KV cache para el contexto usado.
- Contexto de 1M tokens: el KV cache a 1M tokens con 14B parametros es muy grande; no se documenta la memoria total necesaria para ese caso.
- GPU recomendadas: no aplica; el formato esta empaquetado para Tensix. Para GPU habria que desempaquetar a BF16 safetensors (requiere aproximadamente el tamano del modelo base, ~28 GB en BF16) y usar Transformers/vLLM.
- Cabe en GPU consumer: no en formato Tensix; tras desempaquetar a BF16, un modelo de 14B requiere ~28 GB, por lo que solo cabria en GPUs de 32 GB o mas (por ejemplo RTX 5090) o en configuraciones multi-GPU.
- Opciones de despliegue: `tensix-runner` (commit `e4361257` o posterior) para Tensix; `tensix_bfp.packed unpack` + Transformers para BF16 en GPU/CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-Tensix-BFP8 | 14B | 1M | Tiles Tensix BFP8/BFP4 | Apache 2.0 | NPU Tensix (Wormhole, Blackhole) |
| Qwen/Qwen2.5-14B-Instruct-1M (base) | 14B | 1M | Safetensors BF16 | Apache 2.0 | GPU/CPU |
| Qwen2.5-14B-Instruct (sin 1M) | 14B | 128K (segun version) | Safetensors BF16 | Apache 2.0 | GPU/CPU |

La ventaja diferencial de esta variante es el empaquetado nativo para Tensix y la reduccion de tamano (17,161 GB frente a ~28 GB en BF16), con una perdida de calidad medida por KL muy baja en BFP8. No se dispone de comparativas de rendimiento (throughput, latencia) frente a otras cuantizaciones (GPTQ, AWQ, GGUF) en la informacion proporcionada.

## Limitaciones y advertencias

- El tag de idioma declara solo ingles; el rendimiento en castellano no esta evaluado en la informacion disponible.
- La variante BFP4 introduce una divergencia KL de 0,07850, notablemente mayor que la BFP8 (0,00197); para produccion se recomienda BFP8 salvo que el ahorro de memoria sea critico.
- Los pesos estan empaquetados en tiles Tensix y no son directamente cargables por Transformers; requieren desempaquetado previo con `tensix_bfp.packed unpack`.
- Dependencia de una version concreta de `tensix-runner` (`e4361257` o posterior); versiones anteriores pueden no ser compatibles.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent; el soporte y la continuidad no estan garantizados.
- El contexto de 1M tokens implica un KV cache muy grande; no se documenta la memoria necesaria para explotarlo completo en Tensix.
- Riesgo de alucinacion y sesgos heredados del modelo base Qwen2.5-14B-Instruct-1M; no se documentan mitigaciones adicionales.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las obligaciones de atribucion y el archivo `NOTICE` con los cambios realizados.
- El recuento de parametros de 14B se hereda del modelo base y no esta verificado en este repo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Benchmarks (referenciado en la model card): `./BENCHMARKS.md` dentro del repo de Hugging Face
