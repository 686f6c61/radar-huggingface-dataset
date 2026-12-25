# Xylolabs/Pebble-10M-Tenstorrent-Tensix

## Resumen

Pebble-10M-Tenstorrent-Tensix es una exportacion cuantizada del modelo base basically-ai/Pebble-10M, un modelo de lenguaje autoregresivo hibrido de aproximadamente 10 millones de parametros (11M segun la ficha del exportador), desarrollado originalmente por Basically AI y convertido por Xylolabs al formato de pesos empaquetados en tiles para la arquitectura Tensix de Tenstorrent. El problema que resuelve es disponer de los pesos del modelo en los formatos nativos de bloque bfloat8_b (bfp8) y bfloat4_b (bfp4) que consumen los aceleradores Tensix, con una cuantizacion que preserva la paridad numerica respecto al checkpoint original.

El modelo base combina bloques Mamba2 (state-space) con bloques de atencion en un patron 3:1, con 8 capas (6 Mamba2 y 2 de atencion), dimension oculta de 384 y una ventana de contexto de 512 tokens. La exportacion cuantiza las 14 matrices lineales de Mamba2 y atencion alineadas a tiles, mientras que embeddings (`wte`, `lm_head`), normas, pesos de conv1d y las capas `in_proj` de Mamba2 no alineadas a 32 quedan sin cuantizar.

Es relevante ahora porque permite evaluar e integrar un modelo compacto de tipo state-space en hardware Tenstorrent (Wormhole/Blackhole) sin necesidad de reconvertir pesos, y porque el repositorio incluye utilidades de verificacion y desempaquetado (`tensix-bfp-gptq`) ademas de informes de paridad numerica medidos frente al checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 / Transformer (patron 3 bloques Mamba2 : 1 bloque de atencion) |
| Parametros totales | ~10M en el modelo base; la exportacion declara 11M (8 capas, dimension oculta 384) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | bfloat8_b empaquetado en tiles (`bfp8-packed/`, 28,82 MB) y bfloat4_b empaquetado en tiles (`bfp4-packed/`, 26,17 MB, exportacion de 4,5 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp8-packed/` y `bfp4-packed/`), desempaquetables a BF16 mediante `tensix-bfp-gptq` |

Detalles adicionales de la exportacion: se cuantizan 14 matrices lineales alineadas a tiles; embeddings (`wte`, `lm_head`), normas, pesos de conv1d y las capas `in_proj` de Mamba2 no alineadas a 32 permanecen sin cuantizar. El repositorio ocupa 0,1 GB y esta etiquetado como `endpoints_compatible`, pipeline `text-generation` y libreria `transformers`.

## Arquitectura y entrenamiento

El modelo base Pebble-10M es un modelo autoregresivo hibrido que intercala bloques Mamba2 (state-space) con bloques de atencion en una proporcion 3:1, con 8 capas en total (6 Mamba2 y 2 de atencion), dimension oculta de 384 y un vocabulario de 2048 tokens mediante un BPE a nivel de byte personalizado. El entrenamiento empleo un esquema de optimizadores dividido: Muon para los pesos ocultos 2D y AdamW para embeddings, normas y escalares, con pesos maestros en fp32 y autocast en bf16. No se documentan fases de RLHF ni DPO.

El preentrenamiento uso aproximadamente 25.000 millones de tokens extraidos de un subconjunto de datasets publicos: FineWeb-Edu (7,50 mil millones, 30%), DCLM (5,00 mil millones, 20%), Cosmopedia-v2 (3,75 mil millones, 15%), FineMath-4+ (3,75 mil millones, 15%), FinePhrase (3,00 mil millones, 12%) y NPset (2,00 mil millones, 8%). La innovacion destacable de esta variante concreta es la representacion de pesos en tiles Tensix con formatos de bloque bfp8 y bfp4, que reduce el espacio de almacenamiento y permite ejecucion nativa en aceleradores Tenstorrent manteniendo una paridad numerica muy alta frente al checkpoint original.

## Capacidades

- Generacion de texto autoregresiva con una ventana de contexto de 512 tokens.
- Modelado de lenguaje con vocabulario reducido (2048 tokens, BPE a nivel de byte).
- Capacidad aritmetica basica, medida con ArithMark-2.0 y ArithMark-3.0 por encima de la linea base aleatoria.
- Razonamiento de sentido comun elemental, con resultados por encima del azar en PIQA, ARC-Easy, ARC-Challenge y HellaSwag.
- Inferencia hibrida Mamba2 + atencion, que combina el coste lineal de los bloques de estado con la recuperacion de informacion de las capas de atencion.
- Compatibilidad con el ecosistema `transformers` (requiere `trust_remote_code=True` en el modelo base) y con despliegue en hardware Tenstorrent Tensix.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Prototipado en aceleradores Tenstorrent: cargar los pesos `bfp8-packed/` o `bfp4-packed/` directamente en un dispositivo Wormhole o Blackhole para validar pipelines de inferencia de modelos state-space sin necesidad de recuantizar desde cero.
- Pruebas de cuantizacion y paridad numerica: usar los informes `quant_report.json`, `MANIFEST` y `BENCHMARKS.md` para evaluar el impacto de bfp8 frente a bfp4 en las 14 matrices lineales cuantizadas y comparar con lineas base RTN.
- Investigacion sobre arquitecturas hibridas Mamba2/atencion: el modelo es lo bastante pequeno (10M de parametros) para entrenar y evaluar variantes del patron 3:1 en un unico GPU de consumo, sirviendo como banco de pruebas de nuevas proporciones de bloques.
- Generacion de texto de baja latencia en entornos embebidos: con 10M de parametros y contexto de 512 tokens, puede ejecutarse en tiempo real en hardware de borde para tareas de completado o clasificacion de texto corto.
- Educacion y demostraciones de state-space models: el tamano reducido y la disponibilidad de codigo de conversion facilitan explicar el funcionamiento de Mamba2 frente a atencion en talleres y cursos.
- Benchmarking de compiladores y kernels: los pesos empaquetados en tiles Tensix permiten medir el rendimiento de kernels conv1d y SSM en hardware Tenstorrent frente a implementaciones CUDA/Triton.
- Evaluacion de pipelines de CI para modelos cuantizados: los comandos `verify` y `unpack` de `tensix-bfp-gptq` pueden integrarse en un flujo de integracion continua que compruebe la paridad de cada nueva exportacion.

## Benchmarks y rendimiento

Resultados del modelo base basically-ai/Pebble-10M (evaluacion zero-shot de opcion multiple, sin fine-tuning especifico de tarea):

| Benchmark | Precision | Linea base aleatoria |
|---|---|---|
| PIQA | 58,43% | 50,00% |
| ARC-Easy | 37,29% | 25,00% |
| ARC-Challenge | 18,60% | 25,00% |
| HellaSwag | 26,81% | 25,00% |
| ArithMark-2.0 | 27,64% | 25,00% |
| ArithMark-3.0 | 32,80% | 25,00% |

Notas de evaluacion: PIQA, ARC-Easy, ARC-Challenge y HellaSwag se evaluaron en sus splits de test; ArithMark-2.0 y ArithMark-3.0 se evaluaron en el split de entrenamiento por falta de un split de test adecuado.

Paridad en espacio de pesos de la exportacion cuantizada frente al checkpoint original (medida en CPU con PyTorch 2.15.0 sobre las 14 matrices lineales empaquetadas):

| Carpeta | Tamano | Matrices empaquetadas | PCC minimo de pesos | PCC medio de pesos | L2 relativo medio |
|---|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 28,82 MB | 14 | 0,999928 | 0,999969 | 0,00774 |
| `bfp4-packed/` | 26,17 MB | 14 | 0,992589 | 0,993578 | 0,11307 |

No se han publicado resultados de benchmarks de tareas de generacion especificos para la version cuantizada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~10M de parametros, los pesos en bfp8 ocupan 28,82 MB y en bfp4 26,17 MB, por lo que la huella es inferior a 1 GB incluso con estados intermedios en contexto de 512 tokens.
- Hardware objetivo: aceleradores Tenstorrent Tensix (Wormhole, Blackhole) para consumir los pesos empaquetados; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc. y este proyecto es una iniciativa comunitaria independiente no afiliada.
- GPU recomendadas para el modelo base: el codigo de Mamba2 incluido depende de kernels CUDA/Triton y recomienda GPUs Ampere o superiores (por ejemplo, A100, H100, RTX 3090, RTX 4090).
- Cabe en GPU de consumo: si, el modelo base de 10M de parametros es muy pequeno y se ejecuta sin problemas en cualquier GPU de consumo; la version cuantizada en tiles esta pensada para hardware Tensix.
- Opciones de despliegue: `tensix-bfp-gptq` (utilidades `verify` y `unpack` para convertir a BF16), `transformers` con `trust_remote_code=True` para el modelo base, y despliegue nativo en dispositivos Tenstorrent; no se documentan configuraciones para vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Pebble-10M-Tenstorrent-Tensix | ~10M (exportacion 11M) | 512 | Hibrida Mamba2 + atencion, cuantizada a bfp8/bfp4 en tiles Tensix | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| basically-ai/Pebble-10M | ~10M | 512 | Hibrida Mamba2 + atencion (3:1), pesos fp32/bf16 | Apache-2.0 | Hugging Face (modelo base) |
| Alternativas de 10M de parametros en hardware Tenstorrent | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion disponible otros modelos comparables de la misma categoria o tamano.

## Limitaciones y advertencias

- El modelo base es de 10M de parametros con un vocabulario de 2048 tokens, lo que limita gravemente la calidad y la cobertura linguistica de las generaciones; se obtienen resultados cercanos o inferiores a lineas base aleatorias en ARC-Challenge (18,60%).
- Ventana de contexto muy corta (512 tokens): inadecuado para conversaciones multi-turno extensas o documentos largos.
- Riesgo alto de alucinacion dado el tamano extremadamente reducido del modelo y su entrenamiento limitado a 25.000 millones de tokens.
- No se documentan idiomas soportados; los datos de entrenamiento son mayoritariamente en ingles (FineWeb-Edu, DCLM, Cosmopedia-v2, FinePhrase), por lo que el rendimiento en castellano no esta garantizado.
- Los pesos cuantizados estan empaquetados para Tensix; ejecutarlos fuera de esa plataforma requiere desempaquetar a BF16 con `tensix-bfp-gptq` y cargar el modelo base.
- El modelo base requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; debe revisarse antes de desplegar en produccion.
- La exportacion bfp4 tiene un L2 relativo medio de 0,11307 frente a bfp8 de 0,00774, lo que supone una perdida numerica notablemente mayor.
- La licencia Apache-2.0 permite uso comercial, pero no hay una nota de exencion de responsabilidad adicional; el proyecto es una iniciativa comunitaria no afiliada a Tenstorrent Inc.
- Los benchmarks ArithMark-2.0 y ArithMark-3.0 se evaluaron en el split de entrenamiento, por lo que pueden estar sobreestimados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pebble-10M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/basically-ai/Pebble-10M
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe de benchmarks de cuantizacion: `BENCHMARKS.md` (en el repositorio del modelo)
- Informe de cuantizacion: `quant_report.json` (en el repositorio del modelo)
- Manifiesto: `MANIFEST` (en el repositorio del modelo)
- Licencia: `LICENSE` (en el repositorio del modelo)
- Aviso: `NOTICE` (en el repositorio del modelo)
