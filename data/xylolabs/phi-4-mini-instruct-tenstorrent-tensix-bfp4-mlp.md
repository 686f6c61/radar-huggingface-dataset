# Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP es una cuantizacion del modelo microsoft/Phi-4-mini-instruct realizada por Xylolabs, optimizada especificamente para su despliegue en aceleradores Tensix de Tenstorrent mediante la libreria tt-metal y el stack ttnn. El modelo base es un transformer denso de 4.450.618.368 parametros (aproximadamente 3.800 millones en el modelo original de Microsoft, con el recuento total incluyendo embeddings y cabezas), disenado para generacion de texto, razonamiento y codigo con una ventana de contexto de 128.000 tokens en su version original.

La innovacion principal de esta ficha no esta en el modelo base sino en el esquema de cuantizacion: se aplica block floating point de 4 bits (bfloat4_b) a las capas MLP, bfloat8_b a las capas de atencion, y se mantiene el resto en bf16. El resultado empaquetado ocupa 3.444 GB frente a los aproximadamente 7,7 GB en bf16, con una divergencia media de KL respecto a BF16 de 0,05027 sobre 16.312 posiciones de referencia en ingles y coreano.

Es relevante porque demuestra la viabilidad de ejecutar modelos de la familia Phi-4 en hardware no-GPU (NPUs Tensix) con perdida de calidad medida y documentada, y porque publica tanto los pesos en formato de rejilla estandar como una version empaquetada en tiles Tensix lista para cargar con tensix-runner. La licencia MIT del modelo y Apache 2.0 del codigo facilitan su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Phi-4-mini-instruct), con atencion y MLP cuantizados en block floating point |
| Parametros totales | 4.450.618.368 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; el adaptador incluido reconstruye el prefijo al cruzar 4.096 tokens en generacion con cache |
| Tipos de cuantizacion | bfloat4_b en MLP, bfloat8_b en atencion, bf16 en el resto; carpetas bfp4/ (rejilla) y bfp4-packed/ (tiles Tensix) |
| Idiomas soportados | en (segun la model card; el modelo base soporta mas idiomas, pero la ficha solo declara ingles) |
| Licencia | MIT (pesos); codigo del adaptador Apache 2.0 |
| Formato de pesos | safetensors (rejilla) y tiles Tensix empaquetados en bfp4-packed/ |

## Arquitectura y entrenamiento

El modelo base Phi-4-mini-instruct es un transformer denso de Microsoft entrenado con un pipeline que combina datos web filtrados, datos sinteticos de razonamiento y datos de codigo y matematicas, con fases de ajuste supervisado y preferencias (DPO) documentadas en la model card original. Esta version de Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento con un esquema de block floating point especifico para Tensix, donde cada bloque de valores comparte un exponente y los mantiene con 4 u 8 bits de mantisa segun la capa.

La innovacion tecnica reside en la herramienta tensix-bfp-gptq (v0.1.0), que genera los pesos cuantizados y los empaqueta en el formato de tiles que espera ttnn. Se incluyen los scripts pack_tensix.py y verify_grid.py para empaquetar y verificar la equivalencia tensor a tensor entre la version de rejilla y la empaquetada (identicas salvo el signo del cero). El adaptador phi3_longrope_generation.install_prefix_rebuild gestiona la reconstruccion del prefijo de cache al superar los 4.096 tokens, necesario por la forma en que se almacenan las posiciones rotatorias en este esquema.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredadas del modelo base Phi-4-mini-instruct.
- Generacion de codigo y resolucion de problemas matematicos de nivel medio.
- Soporte de tool calling y function calling segun el modelo base.
- Capacidades de agente y razonamiento encadenado.
- Multilingue limitado: la ficha declara solo ingles, aunque el modelo base cubre mas idiomas.
- Sin vision ni audio: es un modelo puramente de texto.
- Sin modo thinking explicito en esta version cuantizada.
- Ejecucion en NPUs Tensix mediante ttnn, con tipos bfloat4_b y bfloat8_b nativos.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el modelo esta pensado para ejecutarse en aceleradores Tensix, lo que permite servir generacion de texto en hardware no-GPU con un consumo energetico menor que GPUs equivalentes.
- Prototipado de pipelines de inferencia en tt-metal: util para equipos que evaluan ttnn y necesitan un modelo de referencia ya cuantizado y verificado.
- Generacion de codigo asistida en entornos con restricciones de memoria: los 3,4 GB empaquetados permiten cargar el modelo en DRAM de NPUs con capacidad limitada.
- Atencion al cliente automatizada en ingles: el modelo base maneja conversaciones multi-turno y el adaptador de prefijo permite cache largo mas alla de 4.096 tokens.
- Extraccion de informacion y resumen de documentos: con contexto de hasta 128.000 tokens en el modelo base, adecuado para documentos largos si se gestiona correctamente la cache.
- Educacion y tutoria automatizada: razonamiento matematico y explicaciones paso a paso con coste de inferencia reducido por la cuantizacion a 4 bits en MLP.
- Evaluacion comparativa de tecnicas de cuantizacion: la publicacion de la KL media frente a BF16 permite medir el impacto de BFP4 en tareas reales.

## Benchmarks y rendimiento

La model card publica unicamente la divergencia KL media respecto a BF16, no resultados de benchmarks de tareas estandar.

| Metrica | BFP4 (bfp4/) | BFP4 empaquetado (bfp4-packed/) |
|---|---|---|
| Tamano empaquetado (GB) | 3,444 | 4,689 |
| KL media vs BF16 | 0,0502733368136 | 0,0502733368136 |
| Posiciones de referencia | 16.312 | 16.312 |
| Idiomas de referencia | ingles y coreano | ingles y coreano |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 3,4 GB para bfp4/ y 4,7 GB para bfp4-packed/, mas overhead de activaciones y cache KV.
- Hardware objetivo: NPUs Tensix de Tenstorrent con tt-metal y ttnn; no esta pensado para GPU convencional, aunque los pesos de rejilla pueden cargarse en Transformers 5.23.0 con dtype bfloat16.
- GPU consumer: no aplica como destino principal; en GPU requeriria al menos 8 GB para cargar en bf16 y no aprovecharia la cuantizacion BFP4.
- Opciones de despliegue: ttnn (nativo), tensix-runner 1cd8d64 o superior para la version empaquetada, Transformers 5.23.0 para la version de rejilla.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP (este) | 4.450.618.368 | 128.000 (base) | BFP4 MLP / BFP8 atencion | MIT | Tensix (Tenstorrent) |
| microsoft/Phi-4-mini-instruct | ~3.800 millones | 128.000 | bf16 nativo | MIT | GPU/CPU |
| Phi-4-mini cuantizado GGUF (comunidad) | ~3.800 millones | 128.000 | Q4_K_M, Q5_K_M, etc. | MIT | CPU/GPU consumer |
| Llama-3.2-3B-Instruct | 3.210 millones | 128.000 | bf16, GGUF | Llama 3.2 Community | GPU/CPU |

La comparativa con cuantizaciones GGUF es la mas directa: ambas reducen el modelo a ~4 bits, pero la de Xylolabs esta optimizada para tiles Tensix y publica la KL frente a BF16, mientras que las GGUF de comunidad rara vez documentan esa metrica.

## Limitaciones y advertencias

- Solo se declara soporte de ingles en la model card, aunque el modelo base es multilingue; el rendimiento en otros idiomas no esta verificado.
- La cuantizacion BFP4 en MLP introduce una divergencia KL media de 0,0503 frente a BF16, que puede degradar tareas sensibles a precision (matematicas exactas, codigo con sintaxis estricta).
- Requiere Transformers 5.23.0 y el adaptador install_prefix_rebuild para generacion con cache; sin el, la generacion mas alla de 4.096 tokens puede fallar.
- El hardware objetivo son NPUs Tensix; en GPU no se aprovecha la cuantizacion y el rendimiento sera inferior al de un modelo bf16 nativo.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- La licencia MIT permite uso comercial, pero el codigo del adaptador y los scripts estan bajo Apache 2.0 y deben cumplir sus terminos.
- No se publican benchmarks de tareas, solo KL; la idoneidad para produccion debe validarse con evaluaciones propias.
- El repo ocupa 13,6 GB porque incluye ambas carpetas; descargar solo la necesaria con --include.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
