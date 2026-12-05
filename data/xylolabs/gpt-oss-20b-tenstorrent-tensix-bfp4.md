# Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4

## Resumen

gpt-oss-20b-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo openai/gpt-oss-20b realizada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una conversion de los pesos originales a formatos de bloque en coma flotante (block floating point, BFP) que las NPU de Tenstorrent pueden consumir directamente a traves de la pila tt-metal y ttnn.

El modelo base gpt-oss-20b es un transformer de tipo Mixture of Experts (MoE) con 20.914.757.184 parametros totales, publicado por OpenAI bajo licencia Apache 2.0 y disenado para razonamiento, generacion de texto y uso de herramientas. Xylolabs aplica cuantizacion GPTQ sobre los pesos y los empaqueta en dos variantes: bfp4 (expertos enrutados a bfloat4_b, atencion y LM head a bfloat8_b) y bfp8 (atencion, expertos y LM head a bfloat8_b).

La relevancia de esta ficha es que permite ejecutar un modelo de 20B en hardware no GPU, reduciendo el peso empaquetado de 41,83 GB en BF16 a 13,218 GB en bfp4, con una divergencia media de KL de 0,0636 frente a BF16. Es una opcion practica para despliegues en Tenstorrent donde no se dispone de GPUs NVIDIA o AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivado de openai/gpt-oss-20b |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfp4 (bfloat4_b en expertos enrutados, bfloat8_b en atencion y LM head, resto bf16); bfp8 (bfloat8_b en atencion, expertos y LM head, resto bf16) |
| Idiomas soportados | no disponible en la informacion proporcionada (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con empaquetado BFP para tt-metal/ttnn; carpetas separadas bfp4/ y bfp8/ |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de OpenAI, con 20.914.757.184 parametros totales segun los safetensors del repositorio. Xylolabs no reentrena el modelo: parte de los pesos de openai/gpt-oss-20b y aplica cuantizacion GPTQ con formato de bloque en coma flotante (block floating point) para producir los tensores bfloat4_b y bfloat8_b que las NPU Tensix procesan de forma nativa.

La innovacion tecnica de esta version es el empaquetado para tt-metal y ttnn: cada matriz se convierte a ttnn.TILE_LAYOUT y se almacena en DRAM de la NPU, con scripts pack_tensix.py y verify_grid.py que permiten empaquetar y verificar la ida y vuelta de los valores. El repositorio incluye un fichero quant4.json que describe el formato por capa y un indice de safetensors para localizar cada tensor. La evaluacion de calidad se realizo sobre 8.188 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), midiendo la divergencia KL frente a BF16.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base gpt-oss-20b de OpenAI.
- Codigo y matematicas: el modelo base esta disenado para tareas de programacion y razonamiento numerico.
- Soporte de tool calling y function calling: capacidad del modelo base, no verificada de forma independiente en esta cuantizacion.
- Razonamiento multi-paso y uso como agente: capacidad del modelo base.
- Capacidades multilingues: no documentadas en esta ficha; la evaluacion KL solo cubre ingles y coreano.
- Modo de razonamiento con etiquetas think: heredado del modelo base (la model card no lo detalla para esta version).
- Ejecucion en NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn.

## Casos de uso

- Despliegue en hardware Tenstorrent sin GPU: el modelo se empaqueta en bfp4 (13,218 GB) o bfp8 (22,773 GB) y se ejecuta en NPU Wormhole o Blackhole mediante tt-metal, lo que permite servir generacion de texto en infraestructura no NVIDIA.
- Prototipado de inferencia en entornos de investigacion con NPU: el repositorio incluye scripts de empaquetado y verificacion que permiten validar la conversion de cada matriz antes de desplegar.
- Generacion de codigo asistida en pipelines internos: al heredar las capacidades del modelo base, puede integrarse en herramientas de autocompletado o revision, siempre que el backend sea Tensix.
- Razonamiento y respuesta a preguntas sobre documentos: el modelo base soporta contexto largo (longitud exacta no disponible); util para resumenes y QA en entornos con NPU.
- Evaluacion comparativa de cuantizaciones: la metrica de divergencia KL frente a BF16 (0,0636 en bfp4, 0,0488 en bfp8) permite comparar el impacto de la cuantizacion en un mismo hardware.
- Educacion y demos de block floating point: el codigo de empaquetado y verificacion sirve para ilustrar como se representan matrices bfloat4_b y bfloat8_b en tt-metal.
- Sustitucion de despliegues llama.cpp en hardware Tenstorrent: la variante bfp4 (13,218 GB, KL 0,0636) es comparable en tamano a MXFP4 de llama.cpp (12,110 GB, KL 0,0678) y permite migrar sin GPU.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Solo se ofrece la divergencia KL frente a BF16 sobre 8.188 posiciones de ingles y coreano:

| Formato | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|
| bfp4 | 13,218 | 0,0636 |
| bfp8 | 22,773 | 0,0488 |
| BF16 (openai/gpt-oss-20b) | 41,83 | 0 |
| MXFP4 (llama.cpp) | 12,110 | 0,0678 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/NPU: requiere NPU Tenstorrent Tensix (Wormhole o Blackhole); no esta pensado para GPU convencional, aunque los pesos pueden cargarse con transformers en bfloat16 (41,83 GB) si se dispone de memoria suficiente.
- Tamano empaquetado: 13,218 GB en bfp4 y 22,773 GB en bfp8, mas el resto de tensores en bf16.
- GPU recomendadas: no aplica; el destino es NPU Tenstorrent. Para la variante BF16 se necesitarian GPUs con al menos 48 GB (A6000, A100 80 GB, H100).
- Cabe en GPU de consumo: no en su formato BF16; la variante bfp4 no esta disenada para GPU de consumo.
- Opciones de despliegue: tt-metal y ttnn (documentados en la model card), transformers para carga en bfloat16, y scripts pack_tensix.py y verify_grid.py del propio repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4 | 20.914.757.184 | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b (BF16) | 20.914.757.184 | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| MXFP4 de llama.cpp (mismo modelo base) | 20.914.757.184 | no disponible | MXFP4 para CPU/GPU | Apache 2.0 | llama.cpp |

La comparativa se limita al mismo modelo base en distintos formatos, ya que la informacion proporcionada no incluye otros modelos de la misma categoria con los que contrastar.

## Limitaciones y advertencias

- No es un modelo nuevo: todas las capacidades y sesgos provienen de openai/gpt-oss-20b; la cuantizacion anade degradacion medible (KL 0,0636 en bfp4).
- Dependencia de hardware: el formato BFP esta pensado para NPU Tenstorrent Tensix; fuera de ese hardware no se aprovecha el empaquetado.
- Idiomas: la evaluacion de calidad solo cubre ingles y coreano; el rendimiento en castellano no esta documentado.
- Longitud de contexto: no especificada en la informacion disponible; conviene consultar la model card del modelo base antes de usarlo en produccion.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion puede incrementarlo en tareas de razonamiento largo.
- Licencia: Apache 2.0, con la politica de uso (USAGE_POLICY) del modelo base; revisar restricciones de uso aceptable antes de un despliegue comercial.
- Parametros activos del MoE no documentados en esta ficha; relevante para estimar coste de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper del modelo base: https://arxiv.org/abs/2508.10925
