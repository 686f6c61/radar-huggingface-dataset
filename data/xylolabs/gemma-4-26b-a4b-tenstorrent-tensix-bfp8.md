# Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8

## Resumen

`Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8` es una cuantizacion del modelo base `google/gemma-4-26B-A4B` realizada por Xylolabs, orientada especificamente a aceleradores NPU Tensix de Tenstorrent (Wormhole y Blackhole). El objetivo no es ofrecer un checkpoint generico en transformers, sino pesos empaquetados en tiles Tensix con formato de coma flotante por bloques (block floating point), listos para ejecutarse sobre el stack `tt-metal`/`ttnn` mediante el runner propio del autor.

El repositorio se organiza en dos carpetas: `bfp8-packed/` (formato BFP8, 30,168 GB empaquetados, KL media de 0,00268 frente a BF16) y `bfp4-packed/` (formato BFP4, 17,926 GB, KL media de 0,04541). En ambas se cuantizan atencion, MLP y expertos enrutados a `bfloat8_b` o `bfloat4_b`, mientras el resto de tensores permanece en BF16. La relevancia actual radica en que permite ejecutar un modelo multimodal MoE de gran tamano sobre hardware Tenstorrent de bajo consumo (45,6 W en decodificacion segun el autor), algo poco habitual en el ecosistema open source.

El modelo hereda la pipeline `image-text-to-text` del base, aunque el autor advierte explicitamente de que la torre de vision todavia no se ejecuta en el dispositivo, por lo que en la practica el uso actual es solo texto. La licencia declarada es Apache 2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de google/gemma-4-26B-A4B); pesos cuantizados en tiles Tensix con block floating point |
| Parametros totales | 26B segun el nombre del modelo base (recuento sin verificar; no inferir tamano de pesos a partir de el) |
| Parametros activos | A4B segun el nombre del modelo base (aproximadamente 4B activos; dato no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`) y BFP4 (`bfloat4_b`) en atencion, MLP y expertos enrutados; resto en BF16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); no son safetensors estandar, requieren `tensix-runner` o desempaquetado a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del base `google/gemma-4-26B-A4B`, un transformer con mezcla de expertos (MoE) de 26B parametros totales y aproximadamente 4B activos por token segun la nomenclatura del checkpoint. Xylolabs aplica una cuantizacion de coma flotante por bloques (BFP) especifica para la unidad Tensix de Tenstorrent: los tensores de atencion, MLP y expertos enrutados se almacenan como `bfloat8_b` (BFP8) o `bfloat4_b` (BFP4), y el resto permanece en BF16. Los pesos se empaquetan como tiles Tensix nativos, lo que evita conversiones en tiempo de ejecucion sobre el dispositivo.

No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. La validacion de la cuantizacion se realiza midiendo la divergencia KL frente a BF16 sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL media de 1,5 veces la referencia Q4_K_M. Los resultados publicados son 0,00268 para BFP8 y 0,04541 para BFP4, lo que indica una degradacion muy contenida en BFP8.

## Capacidades

- Generacion de texto y razonamiento en el dispositivo, con coincidencia verificada frente a transformers en 32 tokens greedy.
- Soporte multimodal heredado del base (`image-text-to-text`), aunque la torre de vision no se ejecuta todavia en el dispositivo Tensix.
- Ejecucion de un modelo MoE de 26B en un unico chip Blackhole con 45,6 W de consumo en decodificacion.
- Prefill y decode de alto rendimiento en NPU: 1.719 tok/s en prefill pp512 y 19,0 tok/s en decode tg128 en BFP4.
- Capacidad multilingue parcial demostrada en la evaluacion (ingles y coreano); no se detalla la cobertura completa de idiomas.
- No se menciona soporte de tool calling, function calling ni modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia de texto en NPU Tenstorrent: el modelo esta disenado para ejecutarse con `tensix-runner` sobre Wormhole o Blackhole, aprovechando el formato BFP8/BFP4 para reducir el consumo electrico (45,6 W medidos en decode BFP4) en entornos donde la eficiencia energetica es critica.
- Despliegue en TT-QuietBox 2: el autor publica cifras de rendimiento especificas para esta estacion de trabajo con un chip Blackhole p300c, lo que permite planificar capacidad de servicio batch 1 con 19 tok/s de decode y 297,9 ms hasta el primer token con prompt de 512 tokens.
- Evaluacion de cuantizacion en hardware propietario: los datos de KL frente a BF16 (0,00268 en BFP8, 0,04541 en BFP4) sirven para decidir que formato usar segun la tolerancia de calidad del caso de uso.
- Investigacion en formatos block floating point: el repositorio y las herramientas `tensix-bfp-gptq` y `tensix-runner` permiten experimentar con el desempaquetado a BF16 y comparar el impacto de BFP8 frente a BFP4 en un MoE real.
- Prototipado de asistentes de texto en ingles y coreano: la validacion KL cubre ambos idiomas, por lo que es un punto de partida razonable para aplicaciones de generacion de texto en esos idiomas sobre NPU.
- Integracion en pipelines de inferencia de bajo consumo: para cargas de trabajo donde el consumo electrico o la disponibilidad de GPU son limitantes, el modelo ofrece una alternativa ejecutable en silicio Tenstorrent con requisitos de memoria reducidos (30,168 GB en BFP8, 17,926 GB en BFP4 empaquetados).

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), un chip Blackhole de placa p300c, batch 1, decode eager sin MTP, relojes de fabrica, media de 3 ejecuciones con `tensix-runner` `f46e7e1` sobre TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0):

| Formato | Prefill pp512 (tok/s) | Primer token, prompt 512 (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia decode (W) |
|---|---:|---:|---:|---:|---:|
| BFP4 (`bfp4-packed/`) | 1.719 | 297,9 | 19,0 | 17,7 | 45,6 |

Calidad de cuantizacion (KL media frente a BF16 sobre 8.184 posiciones de ingles y coreano):

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| BFP8 (`bfp8-packed/`) | 30,168 | 0,00268 |
| BFP4 (`bfp4-packed/`) | 17,926 | 0,04541 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras de rendimiento de BFP8 en Blackhole no aparecen en la model card.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, familias Wormhole y Blackhole. No esta pensado para GPU convencionales.
- Memoria: 30,168 GB empaquetados en BFP8 y 17,926 GB en BFP4; el modelo base completo en BF16 no se distribuye en este repositorio.
- Configuracion de referencia: un chip Blackhole de una placa p300c (TT-QuietBox 2) para las cifras publicadas.
- No cabe en GPU consumer (RTX 4090, etc.) en su formato nativo Tensix; podria desempaquetarse a BF16 con `tensix-bfp-gptq`, pero no se documentan requisitos de VRAM para ese caso.
- Opciones de despliegue: `tensix-runner` (version `e4361257` o superior) sobre TT-NN 0.83.0; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 1.719 tok/s en prefill pp512, 19,0 tok/s en decode tg128, 17,7 tok/s a profundidad 4096, 297,9 ms hasta el primer token con prompt de 512 tokens, 45,6 W en decode (BFP4, Blackhole).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-26B-A4B Tenstorrent Tensix BFP8 | 26B totales, ~4B activos (segun nombre) | no disponible | Tiles Tensix BFP8/BFP4 para Wormhole y Blackhole | Apache 2.0 | Hugging Face, 185 descargas |
| google/gemma-4-26B-A4B | 26B totales, ~4B activos (segun nombre) | no disponible | Pesos originales del base | Apache 2.0 (segun la model card de esta ficha) | Hugging Face |
| Xylolabs gemma-4-26B-A4B Tenstorrent Tensix BFP4 | 26B totales, ~4B activos (segun nombre) | no disponible | Tiles Tensix BFP4, 17,926 GB | Apache 2.0 | Incluido en el mismo repositorio |

No se dispone de datos de rendimiento de tareas para comparar con otros modelos de la misma categoria; la unica comparativa publicada es frente al propio base en BF16 mediante KL media.

## Limitaciones y advertencias

- La torre de vision no se ejecuta todavia en el dispositivo: aunque la pipeline declarada es `image-text-to-text`, el uso actual es solo texto.
- Los pesos no son safetensors estandar: requieren `tensix-runner` `e4361257` o superior, o desempaquetado previo a BF16 con `tensix-bfp-gptq`. No se pueden cargar directamente con transformers, vLLM o llama.cpp.
- Dependencia fuerte de versiones: TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0 son las versiones de referencia; otras combinaciones no estan validadas en la informacion disponible.
- La evaluacion de calidad KL solo cubre ingles y coreano; no hay datos de otros idiomas ni de tareas de razonamiento, codigo o matematicas.
- El recuento de parametros del nombre (26B totales, A4B activos) no esta verificado en la model card; no debe usarse para inferir tamano de pesos o VRAM.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se documentan sesgos conocidos, tasas de alucinacion ni restricciones adicionales de licencia mas alla de Apache 2.0.
- El rendimiento publicado corresponde a batch 1 y decode eager sin MTP; cargas con batching o decodificacion especulativa no estan medidas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Version de referencia de `tensix-runner`: https://github.com/XylolabsInc/tensix-runner/tree/f46e7e1c998196e3cef4bb003921c764799c7c52
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8/blob/main/BENCHMARKS.md
