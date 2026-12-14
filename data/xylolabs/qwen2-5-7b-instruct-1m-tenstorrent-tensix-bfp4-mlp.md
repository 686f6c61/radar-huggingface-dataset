# Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Este repositorio contiene los pesos del modelo Qwen2.5-7B-Instruct-1M cuantizados especificamente para las NPU Tensix de Tenstorrent. Lo desarrolla Xylolabs, un tercero independiente de Alibaba (Qwen), y su proposito no es ofrecer un modelo nuevo sino un formato de despliegue optimizado para hardware de inferencia de Tenstorrent. El modelo base es un transformer denso de 7 mil millones de parametros con ventana de contexto extendida a 1 millon de tokens, ajustado para instrucciones.

La relevancia de esta ficha es doble. Por un lado, documenta un caso practico de cuantizacion en bloque de punto flotante (block floating point, BFP) aplicada a MLP y atencion, con formatos bfloat4_b y bfloat8_b empaquetados como tiles de Tensix. Por otro, sirve como referencia de como se distribuye un modelo para un acelerador no convencional, con un runner propio (tensix-runner) en lugar de los stacks habituales de GPU.

El repositorio ocupa 13,2 GB e incluye dos variantes empaquetadas: BFP4 (6,269 GB) y BFP8 (9,121 GB). La licencia es Apache 2.0, heredada del modelo base. La informacion disponible sobre capacidades y benchmarks del modelo base es limitada en esta ficha; los datos de calidad de la cuantizacion se reducen a la divergencia KL frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-7B-Instruct-1M) |
| Parametros totales | 7B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1M tokens (modelo base) |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16); BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | en (declarado en la model card); el modelo base soporta mas idiomas, pero esta ficha solo declara en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; carpetas empaquetadas como tiles de Tensix (`tensix_pack.json`, `quant4.json`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Qwen2.5, la variante Instruct-1M, que extiende la ventana de contexto hasta 1 millon de tokens mediante tecnicas de interpolacion y entrenamiento especifico descritas en el informe tecnico de Qwen2.5-1M (arXiv:2501.15383). Esta ficha no dispone de detalles de composicion del dataset ni del proceso de RLHF/DPO del modelo base; esos datos pertenecen a la documentacion de Qwen y no se incluyen aqui.

La innovacion de este repositorio es la cuantizacion. Se aplica block floating point con formatos bfloat4_b y bfloat8_b sobre las capas MLP (en la variante BFP4) y sobre atencion y MLP (en BFP8), dejando el resto en bf16. Los pesos se almacenan como bytes de tile de TT-NN, lo que permite cargarlos directamente en tensix-runner o desempaquetarlos a bf16 con la herramienta `tensix_bfp.packed` del proyecto tensix-bfp-gptq. La calidad se mide como divergencia KL media frente a BF16 sobre 16.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano): 0,03451 para BFP4 y 0,00154 para BFP8.

## Capacidades

- Generacion de texto e instrucciones: hereda las capacidades del modelo base Qwen2.5-7B-Instruct-1M.
- Contexto largo: ventana de hasta 1 millon de tokens en el modelo base, adecuada para documentos extensos.
- Razonamiento y codigo: capacidades propias del modelo base, no verificadas de forma independiente en esta ficha.
- Tool calling y function calling: no disponible en la informacion proporcionada para esta variante.
- Agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: la model card declara unicamente ingles; el modelo base soporta mas idiomas pero no se detallan aqui.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Despliegue en NPU Tenstorrent: cargar la carpeta `bfp4-packed/` con tensix-runner para ejecutar inferencia en hardware Tensix, aprovechando el formato de tile nativo y evitando conversion en tiempo de ejecucion.
- Evaluacion de cuantizacion BFP: comparar la divergencia KL de BFP4 (0,03451) y BFP8 (0,00154) frente a BF16 para decidir el equilibrio entre tamano (6,269 GB frente a 9,121 GB) y fidelidad.
- Procesamiento de documentos largos: usar el contexto de 1M tokens del modelo base para resumir o extraer informacion de corpus extensos, con la variante BFP8 si se prioriza calidad.
- Investigacion en hardware alternativo: estudiar el rendimiento de transformers en NPU Tensix frente a GPU, usando este repositorio como referencia reproducible.
- Prototipado de pipelines de texto en entornos con aceleradores Tenstorrent: integrar tensix-runner en flujos de generacion de texto para pruebas de concepto.
- Generacion de texto en ingles: emplear el modelo para tareas de generacion y respuesta a instrucciones en ingles, idioma declarado en la model card.
- Conversion a bf16 para Transformers: desempaquetar las carpetas con `tensix_bfp.packed` y ejecutar el checkpoint resultante en el stack de Transformers cuando no se disponga de hardware Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de calidad son las divergencias KL frente a BF16:

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 | 6,269 | 0,03451 |
| BFP8 | 9,121 | 0,00154 |

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent; el modelo esta empaquetado para TT-NN y no esta pensado para ejecucion directa en GPU.
- VRAM estimada: no disponible; depende del acelerador Tensix y no de VRAM de GPU.
- GPU recomendadas: no aplica para las carpetas empaquetadas. Tras desempaquetar a bf16, el checkpoint resultante requiere el espacio correspondiente a un modelo de 7B en bf16 (aproximadamente 14-15 GB), aunque este dato no se confirma en la informacion proporcionada.
- Cabe en consumer GPU: solo tras desempaquetar a bf16 y con suficiente memoria; no verificado en esta ficha.
- Opciones de despliegue: tensix-runner (version e4361257 o posterior) para las carpetas empaquetadas; Transformers tras desempaquetar con `tensix_bfp.packed`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Instruct-1M Tensix BFP4/BFP8 | 7B | 1M | Tiles Tensix BFP4/BFP8 | Apache 2.0 | Hugging Face (128 descargas) |
| Qwen2.5-7B-Instruct-1M (base) | 7B | 1M | safetensors bf16, GPU/CPU | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen2.5-7B (GPTQ, AWQ, GGUF) | 7B | 1M (segun variante) | GPU/CPU | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: las carpetas empaquetadas solo se cargan con tensix-runner en NPU Tensix; no son ejecutables directamente en GPU ni CPU sin desempaquetar.
- Perdida de calidad por cuantizacion: BFP4 presenta una divergencia KL de 0,03451 frente a BF16, notablemente superior a la de BFP8 (0,00154); para tareas sensibles a la fidelidad conviene BFP8.
- Idiomas: la model card declara solo ingles, aunque la evaluacion KL incluye texto coreano; el soporte multilingue no esta garantizado en esta variante.
- Sesgos y alucinacion: no se documentan en la informacion proporcionada; se heredan los del modelo base Qwen2.5-7B-Instruct-1M.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y las notas de cambios en `NOTICE`.
- Versionado: el repositorio elimino las carpetas desempaquetadas (`bfp4/`, `bfp8/`) el 2026-12-12; solo quedan las empaquetadas, lo que obliga a usar la herramienta de desempaquetado si se necesita bf16.
- Madurez: 128 descargas y 0 likes indican adopcion muy baja; no hay validacion independiente de las capacidades del modelo en este formato.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Informe tecnico Qwen2.5-1M: https://arxiv.org/abs/2501.15383
