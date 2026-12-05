# Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4-Experts

## Resumen

Este repositorio contiene los pesos de `openai/gpt-oss-20b` cuantizados especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). Lo desarrolla Xylolabs y resuelve un problema concreto de despliegue: el modelo original, con 20.914.757.184 parametros, no cabe de forma eficiente en la memoria de un acelerador Tensix sin una conversion al formato de coma flotante por bloques (block floating point, BFP) que el hardware sabe interpretar de forma nativa. La cuantizacion se hace con la herramienta `tensix-bfp-gptq` del mismo autor.

La relevancia es practica: permite ejecutar un modelo de tipo Mixture-of-Experts de 20B en hardware de inferencia alternativo a las GPU de NVIDIA, con un coste de memoria notablemente inferior. El repositorio ofrece dos variantes: `bfp4/`, que cuantiza los expertos enrutados a `bfloat4_b` y deja atencion y LM head en `bfloat8_b` (13,218 GB empaquetados, KL medio de 0,0636 frente a BF16), y `bfp8/`, que lleva atencion, expertos y LM head a `bfloat8_b` (22,773 GB, KL de 0,0488). Ambos formatos mantienen el resto de pesos en bf16.

El modelo base es un transformer MoE de OpenAI con contexto largo y modo de razonamiento, publicado bajo licencia Apache 2.0. Esta version conserva esa licencia y anade scripts de empaquetado (`pack_tensix.py`) y verificacion (`verify_grid.py`) para validar el round-trip de los pesos en la NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (base: openai/gpt-oss-20b) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (expertos enrutados `bfloat4_b`, atencion y LM head `bfloat8_b`, resto bf16); BFP8 (atencion, expertos y LM head `bfloat8_b`, resto bf16) |
| Idiomas soportados | no disponible (la evaluacion KL usa texto en ingles y coreano) |
| Licencia | Apache 2.0 (con USAGE_POLICY del modelo base) |
| Formato de pesos | safetensors, con metadatos `quant4.json` / `quant8.json` e indice `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del `gpt-oss-20b` de OpenAI: un transformer con capas de mezcla de expertos (MoE) en las que solo una fraccion de los expertos se activa por token. Sobre esa base, Xylolabs aplica cuantizacion post-entrenamiento de tipo block floating point, un formato en el que un bloque de valores comparte un exponente y cada elemento guarda solo la mantisa. Esto encaja con la forma en que las NPU Tensix procesan matrices y reduce el ancho de banda de memoria sin recurrir a enteros de 4 bits convencionales.

La cuantizacion se realiza con `tensix-bfp-gptq`, que combina GPTQ con los formatos `bfloat4_b` y `bfloat8_b` de `ttnn`. La calidad se mide con divergencia KL frente al modelo en BF16 sobre 8.188 posiciones de texto plano en ingles (WikiText-2 test) y coreano (Wikipedia en coreano). El resultado: BFP4 obtiene 0,0636 y BFP8 0,0488, frente a 0,0678 de la cuantizacion MXFP4 de llama.cpp. No se detalla en la informacion disponible el proceso de entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO) ni innovaciones como decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Razonamiento y modo de pensamiento heredados del modelo base, con etiquetas think.
- Capacidad de mezcla de expertos con activacion dispersa por token.
- Inferencia en hardware Tensix (Wormhole, Blackhole) mediante `ttnn` y `tt-metal`, con empaquetado de matrices en `bfloat4_b` y `bfloat8_b`.
- Ejecucion tambien en `transformers` en GPU/CPU cargando la carpeta `bfp4/` o `bfp8/` con `dtype="bfloat16"`.
- Verificacion de integridad de pesos con `verify_grid.py` y round-trip opcional con `--device`.
- Capacidades multilingues: no documentadas de forma explicita; la evaluacion KL incluye ingles y coreano.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `bfp4/` en una NPU Wormhole o Blackhole para servir generacion de texto con 13,2 GB de pesos empaquetados, liberando GPU para otras tareas.
- Inferencia en el borde o en servidores con presupuesto de memoria ajustado: la variante BFP4 reduce el peso a menos de un tercio del BF16 (41,83 GB), lo que permite alojar el modelo en un solo dispositivo Tensix.
- Prototipado en `transformers`: usar la misma carpeta con `device_map="auto"` y `dtype="bfloat16"` para validar prompts y plantillas de chat antes de pasar a la NPU.
- Evaluacion de calidad de cuantizacion: comparar la KL de BFP4 (0,0636) y BFP8 (0,0488) frente a BF16 y MXFP4 para decidir el equilibrio entre memoria y fidelidad en produccion.
- Pipelines de investigacion en hardware abierto: integrar `ttnn` y `tt-forge` en flujos experimentales que necesitan ejecutar un MoE de 20B sin depender de CUDA.
- Verificacion de integridad en CI: ejecutar `pack_tensix.py` y `verify_grid.py` como pasos automatizados que comprueban que los pesos empaquetados coinciden con los originales antes de desplegar.
- Servicio de chat ligero con contexto conversacional: usar la plantilla de chat del tokenizer para gestionar dialogos multi-turno en aplicaciones de asistencia.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL medio vs BF16 |
|---|---|---|
| BFP4 | 13,218 | 0,0636 |
| BFP8 | 22,773 | 0,0488 |
| BF16 (base) | 41,83 | 0 |
| MXFP4 (llama.cpp) | 12,110 | 0,0678 |

La metrica KL cubre 8.188 posiciones de WikiText-2 test (ingles) y Wikipedia en coreano. No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria del dispositivo: BFP4 requiere unos 13,2 GB de pesos empaquetados; BFP8, unos 22,8 GB. Hay que sumar memoria para activaciones y cache KV.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante `ttnn` y `tt-metal`.
- En GPU: la carpeta se puede cargar con `transformers` en bf16, lo que implica el tamano cercano al modelo base; no se especifica el minimo de VRAM.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el formato BFP esta pensado para Tensix, no para CUDA.
- Opciones de despliegue: `transformers` (GPU/CPU), `ttnn`/`tt-metal` (Tensix), `tt-forge`; no se menciona soporte de vLLM, llama.cpp, Ollama o TGI para estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gpt-oss-20b Tensix BFP4/BFP8 | 20,9B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b (BF16) | 20,9B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| gpt-oss-20b MXFP4 (llama.cpp) | 20,9B | no disponible | MXFP4 | Apache 2.0 | Hugging Face / llama.cpp |

La comparativa se limita al mismo modelo base en distintos formatos, ya que la informacion proporcionada no incluye alternativas de otros desarrolladores con caracteristicas equivalentes.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: KL de 0,0636 en BFP4 y 0,0488 en BFP8 frente a BF16; puede afectar a tareas sensibles a pequenas variaciones en la distribucion de probabilidad.
- Los pesos estan optimizados para Tensix; su uso en GPU mediante `transformers` no aprovecha el formato BFP y puede requerir conversion a bf16.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se hereda la `USAGE_POLICY` del modelo base; conviene revisarla antes de desplegar.
- No hay datos publicados de latencia, throughput ni benchmarks de tareas, lo que dificulta estimar el rendimiento real en produccion.
- El repositorio pesa 81,4 GB e incluye varias carpetas de formato; hay que descargar solo la variante necesaria con `--include`.
- La evaluacion de calidad KL se limita a ingles y coreano; el comportamiento en castellano no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper del modelo base: https://arxiv.org/abs/2508.10925
