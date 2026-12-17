# Xylolabs/Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP es una cuantizacion del modelo Qwen/Qwen2.5-7B-Instruct-1M publicada por Xylolabs, orientada especificamente a aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo aplica block floating point (BFP) en formato `bfloat4_b` a las capas MLP y `bfloat8_b` a la atencion, manteniendo el resto de pesos en bf16, y almacena los tensores como tiles nativos de Tensix en lugar de safetensors convencionales.

El modelo base Qwen2.5-7B-Instruct-1M es un transformer decoder-only de 7.000 millones de parametros con 1 millon de tokens de contexto, desarrollado por Alibaba Qwen. Esta variante cuantizada reduce el peso empaquetado a 6,269 GB (frente a los 9,121 GB de la variante BFP8 y los aproximadamente 15 GB del BF16 original), con una divergencia media de KL de 0,03451 respecto a BF16, medida sobre 16.184 posiciones de texto en ingles y coreano.

Su relevancia radica en que habilita la inferencia de un modelo de contexto largo en hardware NPU de Tenstorrent mediante el runtime `tensix-runner`, un nicho hasta ahora con escaso soporte de modelos cuantizados de gran tamano. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado a block floating point para Tensix |
| Parametros totales | 7B (modelo base Qwen2.5-7B-Instruct-1M; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1M tokens (modelo base) |
| Tipos de cuantizacion | BFP4: MLP en `bfloat4_b`, atencion en `bfloat8_b`, resto bf16. BFP8: atencion y MLP en `bfloat8_b`, resto bf16 |
| Idiomas soportados | en (segun metadatos; el modelo base Qwen2.5 soporta multiples idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); no safetensors estandar ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct-1M: un transformer decoder-only con atencion completa, RoPE, GQA y capas MLP SwiGLU, entrenado por Alibaba Qwen para soportar ventanas de 1M tokens mediante tecnicas de extension de contexto (RoPE scaling y entrenamiento con secuencias largas). El modelo Instruct incorpora ajuste supervisado y preferencias (RLHF/DPO) sobre el modelo base Qwen2.5-7B.

La contribucion de Xylolabs es una cuantizacion post-entrenamiento con block floating point (BFP) especifica para las unidades Tensix de Tenstorrent. Cada bloque de pesos comparte un exponente y almacena mantisas de 4 bits (`bfloat4_b`) o 8 bits (`bfloat8_b`), lo que permite operaciones matriciales nativas en el formato de tiles Tensix. El proceso se implementa en el repositorio `tensix-bfp-gptq` y los pesos se cargan con `tensix-runner` (version `e4361257` o superior). No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el metodo exacto de calibracion de la cuantizacion.

## Capacidades

- Generacion de texto en ingles con contexto de hasta 1M tokens (heredado del modelo base).
- Razonamiento, codigo, matematicas y comprension lectora propias de Qwen2.5-7B-Instruct.
- Soporte de tool calling / function calling (capacidad del modelo base Instruct).
- Capacidad de agentes y razonamiento multi-paso (modelo base Instruct).
- Instrucciones de sistema y conversacion multi-turno (chat template de Qwen2.5).
- Cuantizacion block floating point optimizada para NPU Tensix (no ejecutable en GPU estandar sin desempaquetado).
- Desempaquetado a BF16 mediante `tensix-bfp-gptq` para uso fuera de Tensix.

## Casos de uso

- Inferencia en aceleradores Tenstorrent Wormhole/Blackhole: el modelo esta disenado para ejecutarse directamente sobre NPU Tensix con `tensix-runner`, aprovechando la cuantizacion BFP4 para reducir huella de memoria a 6,269 GB en el dispositivo.
- Procesamiento de documentos largos en ingles: la ventana de 1M tokens permite analizar libros completos, expedientes o bases de codigo sin chunking, siempre que el hardware Tensix disponga de memoria suficiente para el KV cache.
- Asistentes de codigo en entornos con NPU dedicada: el soporte de tool calling y contexto largo permite integrar el modelo en pipelines de generacion y revision de codigo sobre hardware Tensix.
- Resumen y extraccion de informacion sobre corpus extensos: util en tareas de analisis documental donde el contexto largo evita perdida de informacion entre fragmentos.
- Despliegue de bajo consumo en servidores con tarjetas Tenstorrent: la variante BFP4 reduce el ancho de banda de memoria frente a BF16, adecuada para entornos con restricciones de memoria HBM/LPDDR.
- Evaluacion comparativa de cuantizacion BFP: sirve como referencia para medir la degradacion (KL 0,03451 frente a BF16) al cuantizar modelos Qwen2.5 a 4 bits en Tensix.
- Investigacion en cuantizacion block floating point: el modelo y los scripts de `tensix-bfp-gptq` permiten reproducir y extender el metodo a otros modelos.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 6,269 | 9,121 |
| KL media frente a BF16 | 0,03451 | 0,00154 |
| Posiciones evaluadas | 16.184 (WikiText-2 test y Wikipedia en coreano) | 16.184 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card enlaza a un archivo `BENCHMARKS.md` no incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: 6,269 GB para la variante BFP4 empaquetada y 9,121 GB para BFP8 (pesos). El KV cache para 1M tokens anade una cantidad sustancial de memoria no cuantificada en la informacion disponible.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole). No esta pensado para GPU NVIDIA/AMD en su formato empaquetado.
- Uso en GPU consumer: no directamente; seria necesario desempaquetar a BF16 con `tensix-bfp-gptq` (aproximadamente 15 GB en BF16), lo que requeriria una GPU con al menos 16 GB (RTX 4090, RTX 4080) o cuantizacion adicional a formatos GGUF no proporcionados.
- Despliegue: `tensix-runner` (version `e4361257`+) para Tensix; `tensix-bfp-gptq` para desempaquetar a BF16. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Instruct-1M Tensix BFP4 (este) | 7B | 1M | BFP4/BFP8 | Apache 2.0 | Tenstorrent Tensix |
| Xylolabs BFP8 (misma familia) | 7B | 1M | BFP8 | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7B | 1M | BF16 | Apache 2.0 | GPU/CPU generico |
| Qwen2.5-7B-Instruct (sin 1M) | 7B | 128K | BF16 | Apache 2.0 | GPU/CPU generico |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a las alternativas; la unica metrica objetiva es la KL frente a BF16 (0,03451 en BFP4 y 0,00154 en BFP8).

## Limitaciones y advertencias

- Formato propietario: los pesos estan empaquetados como tiles Tensix y no son cargables con `transformers` estandar pese a la etiqueta de libreria; requieren `tensix-runner` o desempaquetado previo.
- Dependencia de version: se exige `tensix-runner` `e4361257` o superior; versiones anteriores pueden no cargar los archivos.
- Degradacion por cuantizacion: la KL media de 0,03451 en BFP4 indica una divergencia no trivial frente a BF16; puede afectar a tareas sensibles a precision (matematicas, codigo).
- Idioma: los metadatos declaran solo `en`, aunque la evaluacion KL incluye texto en coreano; el soporte multilingue no esta garantizado en esta variante.
- Contexto de 1M tokens: el modelo base lo soporta, pero la memoria necesaria para el KV cache a esa longitud puede exceder la disponible en NPU Tensix de gama baja.
- Riesgo de alucinacion: inherente al modelo base Qwen2.5-7B-Instruct; la cuantizacion puede incrementarlo ligeramente.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar el archivo `NOTICE` con los cambios realizados.
- Proyecto comunitario: no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Wormhole y Blackhole pertenecen a Tenstorrent.
- Recuento de parametros sin verificar: el tamano exacto de pesos no debe inferirse del recuento de parametros de los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks referenciado (no incluido en la informacion): `BENCHMARKS.md` en el repositorio del modelo
