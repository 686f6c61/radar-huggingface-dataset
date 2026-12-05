# Xylolabs/gemma-4-26B-A4B-Tensix-BFP8

## Resumen

Gemma 4 26B-A4B es un modelo multimodal de tipo image-text-to-text desarrollado por Google (Gemma Team) y publicado originalmente como `google/gemma-4-26B-A4B`. Esta ficha concreta, `Xylolabs/gemma-4-26B-A4B-Tensix-BFP8`, es una cuantizacion del modelo base realizada por Xylolabs para aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole), usando formatos de coma flotante por bloques (block floating point, BFP) propios del hardware: `bfloat8_b` y `bfloat4_b`. No es un modelo nuevo, sino un artefacto de despliegue optimizado para NPUs de Tenstorrent.

El modelo base emplea una arquitectura Mixture-of-Experts (MoE) con 26.544.133.710 parametros totales (segun los safetensors del repo) y una designacion "A4B" que indica aproximadamente 4 mil millones de parametros activos por token. Es multimodal (procesa imagen y texto) y esta pensado para generacion de texto, razonamiento y tareas de vision-lenguaje. La relevancia de esta variante radica en que permite ejecutar un MoE de 26B en hardware Tenstorrent con un coste de memoria muy reducido: 27,5 GB en BFP8 y 15,3 GB en BFP4, frente a 50,5 GB en BF16.

La licencia es Apache 2.0, lo que facilita el uso comercial. El repositorio ocupa 102,1 GB e incluye las carpetas `bfp4/` y `bfp8/`, ademas de scripts de empaquetado (`pack_tensix.py`) y verificacion (`verify_grid.py`). La model card advierte que se trata del modelo preentrenado, sin plantilla de chat: continua texto y no esta ajustado para dialogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal image-text-to-text |
| Parametros totales | 26.544.133.710 |
| Parametros activos | aproximadamente 4B (designacion A4B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`), BFP4 (`bfloat4_b`), BF16 (referencia base) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado Tensix/ttnn), carpetas `bfp4/` y `bfp8/` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con atencion y capas MLP compartidas mas expertos enrutados (routed experts). La cuantizacion de Xylolabs aplica BFP a atencion, MLP y expertos enrutados, dejando el resto de pesos en BF16. El formato `bfloat8_b` y `bfloat4_b` es nativo de Tenstorrent Tensix y se integra mediante `ttnn` (tt-metal) y `tt-forge`. El repositorio incluye metadatos por capa (`quant4.json`) que indican el formato aplicado a cada matriz, y scripts para empaquetar y verificar la ida y vuelta de valores contra el original.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La model card cita el informe tecnico "Gemma 4 Technical Report" (arXiv:2607.02770) como referencia. La innovacion destacable de esta variante es la cuantizacion BFP por bloques con una perdida de fidelidad medida: KL medio de 0,00268 para BFP8 y 0,04541 para BFP4 sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), frente a 0,05678 de la referencia Q4_K_M de llama.cpp.

## Capacidades

- Generacion de texto y continuacion de texto (modelo preentrenado, sin plantilla de chat).
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento y conocimiento general heredados del modelo base Gemma 4.
- Capacidades multilingues del modelo base (evaluacion KL en ingles y coreano; lista completa no disponible).
- Despliegue en NPUs Tenstorrent Tensix mediante `ttnn` con formatos BFP4/BFP8.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en hardware Tenstorrent: desplegar un MoE de 26B en Wormhole o Blackhole con 15-27 GB de pesos, aprovechando los formatos BFP nativos del acelerador.
- Servicio de generacion de texto en produccion: usar la carpeta `bfp8/` como compromiso entre calidad (KL 0,00268) y huella de memoria (27,5 GB) para tareas de continuacion y generacion.
- Escenarios con memoria muy restringida: emplear `bfp4/` (15,3 GB) cuando el presupuesto de DRAM del dispositivo sea el factor limitante, aceptando mayor degradacion (KL 0,04541).
- Procesamiento de documentos con imagen: el pipeline image-text-to-text permite extraer y describir contenido de capturas o documentos escaneados.
- Investigacion en cuantizacion: comparar la fidelidad BFP frente a Q4_K_M usando los scripts `pack_tensix.py` y `verify_grid.py` y el calculo de KL documentado.
- Evaluacion de modelos base: al ser un modelo preentrenado sin plantilla de chat, sirve para experimentos de continuacion de texto y benchmarking de perplexity/KL en ingles y coreano.
- Prototipado multimodal en entornos de borde con aceleradores Tenstorrent, donde el consumo energetico y la memoria son criticos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El unico dato de rendimiento disponible es la divergencia KL respecto a BF16:

| Formato | Tamano empaquetado (GB) | KL medio a BF16 | Referencia |
|---|---|---|---|
| `bfp4/` | 15,271 | 0,04541 | limite 1,5x Q4_K_M |
| `bfp8/` | 27,513 | 0,00268 | limite 1,5x Q4_K_M |
| BF16 (base) | 50,47 | 0 | - |
| Q4_K_M (llama.cpp) | 16,796 | 0,05678 | referencia |

El KL se calcula sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano).

## Requisitos de hardware

- VRAM/DRAM para inferencia: 27,5 GB en BFP8 y 15,3 GB en BFP4 (pesos empaquetados); el modelo base en BF16 requiere 50,47 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, via `ttnn` (tt-metal) y `tt-forge`.
- GPU consumer: no es el objetivo de esta variante; el modelo base de 26B en BF16 no cabe en GPUs consumer de 24 GB, y BFP8/BFP4 estan pensados para Tensix, no para CUDA.
- Opciones de despliegue: runtime de Tenstorrent con configuracion de formato por capa (`attention`, `shared_mlp`, `experts`); tambien carga en `transformers` con `dtype="bfloat16"` y `device_map="auto"` para inspeccion o uso en GPU.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-Tensix-BFP8 (esta ficha) | 26,5B totales, ~4B activos | no disponible | BFP8/BFP4 para Tensix | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B (base) | 26,5B totales, ~4B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Q4_K_M (llama.cpp) del mismo base | 26,5B totales, ~4B activos | no disponible | GGUF 4 bits | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es el modelo preentrenado: no tiene plantilla de chat y no esta ajustado para dialogo; su uso conversacional requiere ajuste posterior.
- La cuantizacion BFP introduce degradacion medible: KL 0,04541 en BFP4, cercano al limite de 1,5x la referencia Q4_K_M (0,05678).
- Los formatos BFP4/BFP8 son especificos de Tenstorrent Tensix; no son directamente utilizables en CUDA ni en llama.cpp sin conversion.
- Riesgo de alucinacion y sesgos del modelo base: no se documentan en la informacion disponible.
- Lista completa de idiomas soportados no disponible; la evaluacion de fidelidad solo cubre ingles y coreano.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar `NOTICE` por los cambios introducidos por Xylolabs.
- El repositorio ocupa 102,1 GB, por lo que la descarga selectiva por carpeta (`--include "bfp8/*"`) es recomendable.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Paper: https://arxiv.org/abs/2607.02770 (Gemma 4 Technical Report)
