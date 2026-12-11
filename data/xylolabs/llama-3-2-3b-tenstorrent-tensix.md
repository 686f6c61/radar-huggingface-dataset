# Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix

## Resumen

Llama-3.2-3B-Tenstorrent-Tensix es una cuantizacion del modelo meta-llama/Llama-3.2-3B realizada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo resuelve el problema de desplegar un LLM de 3.000 millones de parametros sobre aceleradores de inferencia de bajo consumo que no ejecutan directamente tensores en bf16, empleando formatos de bloque de coma flotante (bfloat4_b y bfloat8_b) nativos del hardware Tensix.

La propuesta tecnica consiste en aplicar cuantizacion de punto flotante en bloque (block-floating-point, BFP) solo a las capas de atencion y MLP, manteniendo el resto de tensores en bf16. Se ofrecen cuatro variantes: BFP4 y BFP8, cada una en formato desempaquetado (grid) y empaquetado como tiles Tensix. La variante BFP4 ocupa 2,374 GB y presenta una divergencia media de 0,0440 KL respecto a bf16, mientras que BFP8 ocupa 3,783 GB con una KL de 0,0009.

Es relevante ahora porque permite ejecutar un modelo Llama 3.2 sobre hardware de inferencia alternativo a las GPU de Nvidia, con una perdida de calidad medible y cuantificada, y porque el repositorio incluye herramientas de empaquetado y verificacion (tensix-bfp-gptq v0.1.0) que permiten reproducir el proceso. Se trata del modelo preentrenado base, sin plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.000 millones (modelo base Llama-3.2-3B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atencion y MLP; resto bf16 |
| Idiomas soportados | en, ko |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors; variantes empaquetadas como tiles Tensix |

## Arquitectura y entrenamiento

El modelo base es Llama 3.2 3B, un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, entrenado por Meta. Xylolabs no reentrena el modelo: aplica un proceso de cuantizacion BFP sobre las matrices de atencion y MLP, dejando el resto de tensores en bf16. El resultado son cuatro carpetas: `bfp4/`, `bfp4-packed/`, `bfp8/` y `bfp8-packed/`. Las variantes empaquetadas contienen los mismos valores que las desempaquetadas, pero almacenados como bytes de tiles Tensix, y se cargan con tensix-runner (commit 1cd8d64 o posterior).

La innovacion principal es el uso del formato block-floating-point nativo de Tensix, que agrupa valores en bloques con un exponente compartido y mantiene una mantisa reducida por elemento. Esto permite que el hardware Tensix opere directamente sobre los pesos sin conversion a bf16 en tiempo de ejecucion, reduciendo el ancho de banda de memoria y el consumo energetico. La fidelidad se mide como divergencia KL media frente a bf16: 0,0440 para BFP4 y 0,0009 para BFP8. No se dispone de informacion sobre datos de entrenamiento, RLHF o DPO, ya que el modelo es el preentrenado de Meta sin ajuste adicional.

## Capacidades

- Generacion de texto autoregresiva (modelo preentrenado, sin plantilla de chat).
- Continuacion de texto y completado de prompts.
- Razonamiento basico y conocimiento general heredado de Llama 3.2 3B.
- Generacion de codigo y matematicas basicas (capacidad del modelo base, no evaluada en esta cuantizacion).
- Soporte multilingue limitado a ingles y coreano segun los metadatos del modelo.
- No incluye tool calling ni function calling de serie (modelo base sin ajuste de instrucciones).
- No dispone de modo thinking, vision ni audio.
- Ejecucion sobre NPU Tensix (Wormhole, Blackhole) mediante tensix-runner.

## Casos de uso

- Inferencia en hardware Tenstorrent: desplegar generacion de texto sobre NPU Wormhole o Blackhole usando las variantes empaquetadas, aprovechando el formato BFP nativo para reducir el ancho de banda de memoria.
- Prototipado de pipelines de generacion de texto en entornos con restricciones de memoria: la variante BFP4 de 2,374 GB permite cargar el modelo en dispositivos con poca memoria dedicada.
- Evaluacion de calidad de cuantizacion: comparar la divergencia KL entre BFP4 (0,0440) y BFP8 (0,0009) para decidir el compromiso entre tamano y fidelidad en una aplicacion concreta.
- Investigacion en aceleradores alternativos: usar el modelo como banco de pruebas para estudiar el rendimiento de formatos block-floating-point frente a bf16 en tareas de generacion.
- Generacion de texto en ingles y coreano: el modelo declara soporte para ambos idiomas, adecuado para tareas de continuacion de texto en esos idiomas.
- Reproduccion de cuantizaciones: emplear `pack_tensix.py` y `verify_grid.py` de tensix-bfp-gptq v0.1.0 para empaquetar y verificar pesos en tiles Tensix en otros modelos Llama.
- Fine-tuning posterior sobre la variante BFP8: al mantener una KL de 0,0009, la version BFP8 puede servir como punto de partida para ajuste con perdida minima respecto a bf16.

## Benchmarks y rendimiento

La model card reporta unicamente la divergencia KL media frente a bf16 por variante. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Variante | Formato | Tamano (GB, empaquetado) | KL media vs bf16 |
|---|---|---|---|
| Xylolabs BFP4 (`bfp4/`) | bfloat4_b en atencion y MLP; resto bf16 | 2,374 | 0,0440 |
| Xylolabs BFP4 packed (`bfp4-packed/`) | tiles Tensix | 2,383 | 0,0440 |
| Xylolabs BFP8 (`bfp8/`) | bfloat8_b en atencion y MLP; resto bf16 | 3,783 | 0,0009 |
| Xylolabs BFP8 packed (`bfp8-packed/`) | tiles Tensix | 3,792 | 0,0009 |

## Requisitos de hardware

- VRAM estimada: 2,4 GB para BFP4 y 3,8 GB para BFP8 (pesos empaquetados); el resto de tensores en bf16 anade overhead adicional.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole) con tensix-runner 1cd8d64 o posterior.
- Compatibilidad con GPU consumer: las variantes desempaquetadas pueden cargarse con transformers en bf16 (`dtype="bfloat16"`, `device_map="auto"`), por lo que caben en GPUs con 8 GB o mas, aunque el objetivo declarado es Tensix.
- Opciones de despliegue: transformers (variantes desempaquetadas), tensix-runner (variantes empaquetadas). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Tenstorrent-Tensix (este) | 3B | no disponible | BFP4 / BFP8 para Tensix | Llama 3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B | 3B | no disponible | bf16 / fp16 | Llama 3.2 | Hugging Face |
| Otras cuantizaciones Llama-3.2-3B (GGUF, AWQ, GPTQ) | 3B | no disponible | 4-8 bits enteros | Llama 3.2 | Hugging Face |

La diferencia principal frente a las cuantizaciones convencionales es el formato BFP en bloque orientado a NPU Tensix, en lugar de cuantizacion entera para GPU. No se dispone de datos de rendimiento comparativo con esas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo preentrenado sin plantilla de chat: no es adecuado para conversacion directa sin ajuste de instrucciones.
- La variante BFP4 introduce una divergencia KL de 0,0440 frente a bf16, lo que puede degradar tareas sensibles a la precision.
- Idiomas declarados limitados a ingles y coreano; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente al modelo base Llama 3.2 3B, no mitigado por la cuantizacion.
- Licencia Llama 3.2 Community License con Acceptable Use Policy: revisar restricciones para uso comercial y redistribucion.
- Dependencia de hardware Tensix para las variantes empaquetadas; el resto de variantes requieren transformers y bf16.
- No se han publicado benchmarks estandar de calidad, por lo que la evaluacion se limita a la divergencia KL.
- El repositorio ocupa 16,6 GB en total; descargar solo la carpeta necesaria con `--include`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Repositorio de codigo tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Tensix runner (commit 1cd8d64): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix/blob/main/LICENSE
