# Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix

## Resumen

Spark-X2.6-4B-Base-Tenstorrent-Tensix es una distribucion cuantizada del modelo base XHToken/Spark-X2.6-4B-Base, preparada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent de las familias Wormhole y Blackhole. El paquete incluye dos formatos de punto flotante por bloques (block-floating-point) compatibles con la pila `tt-metal`/`ttnn`: BFP4 (capas MLP y de atencion en `bfloat4_b`, resto en `bf16`) y BFP8 (`bfloat8_b` en MLP y atencion, resto en `bf16`). El modelo subyacente es un transformer de 4.000 millones de parametros orientado a generacion de texto y a tareas de agente en dispositivo.

La relevancia de esta publicacion es doble. Por un lado, demuestra un flujo de cuantizacion especifico para el hardware Tensix de Tenstorrent, con scripts de empaquetado (`pack_tensix.py`) y verificacion de rejilla (`verify_grid.py`) incluidos en el repositorio. Por otro, cuantifica la perdida de fidelidad respecto a BF16 mediante divergencia KL sobre 8.188 posiciones de texto en ingles y coreano, lo que permite comparar de forma objetiva el coste de cada formato. El repositorio ocupa 16,4 GB e incluye ambos directorios de pesos.

El modelo base se publica bajo licencia Apache 2.0 y soporta ingles y chino. Esta variante esta pensada para despliegues en hardware Tenstorrent, no para GPU convencionales, aunque los pesos pueden cargarse en PyTorch con `trust_remote_code=True` para inspeccion o validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (codigo de modelado de XHToken/Spark-X2.6-4B-Base, `modeling_spark.py`) |
| Parametros totales | 4B (segun el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el codigo base menciona atencion con ventana deslizante, sin cifra publicada) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en MLP y atencion, resto `bf16`), BFP8 (`bfloat8_b` en MLP y atencion, resto `bf16`); tambien existe una variante Q4_K_M en GGUF en otro repositorio |
| Idiomas soportados | Ingles (en) y chino (zh) segun los tags; la evaluacion KL usa texto en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con index (`model.safetensors.index.json`), mas ficheros `quant4.json`/`quant8.json` de metadatos de cuantizacion y scripts Python |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de 4.000 millones de parametros. La model card de esta distribucion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponderia al repositorio base XHToken/Spark-X2.6-4B-Base y no se reproduce aqui. El codigo de modelado incluye soporte de mascara causal con ventana deslizante (`create_sliding_window_causal_mask`), lo que sugiere atencion local combinada con atencion completa en algunas capas, aunque no se especifica la configuracion exacta.

La innovacion tecnica de esta publicacion es el pipeline de cuantizacion para Tensix. Los pesos de las matrices MLP y de atencion se convierten a formatos de punto flotante por bloques propios del hardware (`bfloat4_b`, `bfloat8_b`) y se empaquetan en el orden de filas del dispositivo. Un detalle relevante: las 36 matrices fusionadas `q_k_v_proj` se almacenan en el orden de filas del modelo base, pero solo caen en la rejilla BFP4 cuando se reordenan al orden del dispositivo, lo que obliga a usar los scripts de empaquetado y verificacion incluidos. La calidad se mide con divergencia KL frente a BF16 sobre 8.188 posiciones de texto en ingles y coreano.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino; es un modelo base (pretrained), por lo que continua texto y no sigue instrucciones de forma nativa.
- Razonamiento y codigo: capacidades heredadas del modelo base de 4B, sin evaluaciones publicadas en esta distribucion.
- Soporte de tool calling / function calling: no documentado en la model card; al ser un modelo base, no se espera un formato de llamadas a herramientas sin ajuste adicional.
- Soporte de agentes multi-paso: el titulo del paper citado menciona agentes en dispositivo, pero esta variante concreta es base y no incluye plantilla de agente especifica.
- Multilingue: limitado a ingles y chino segun los tags; la evaluacion KL incluye coreano, pero no se declara como idioma soportado.
- Capacidades especiales: ejecucion nativa en aceleradores Tenstorrent Wormhole y Blackhole mediante `ttnn`, con verificacion de rejilla BFP y scripts de empaquetado incluidos.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar el directorio `bfp4/` o `bfp8/` en una tarjeta Wormhole o Blackhole mediante `ttnn.as_tensor` para servir generacion de texto en ingles o chino con huella de memoria reducida (2,798 GB empaquetado en BFP4 frente a 4,685 GB en BFP8).
- Prototipado de agentes en dispositivo: el modelo base de 4B encaja en el perfil de "on-device agents" que menciona el paper citado; se usaria como punto de partida para fine-tuning con plantillas de herramientas y razonamiento multi-paso.
- Evaluacion de cuantizacion en hardware emergente: el par BFP4/BFP8 con KL medido permite comparar el impacto de la precision reducida en un mismo modelo y decidir que formato usar en produccion segun el presupuesto de error (KL 0,03158 frente a 0,00029).
- Validacion de pipelines de empaquetado: los scripts `pack_tensix.py` y `verify_grid.py` sirven para comprobar que los pesos empaquetados hacen round-trip exacto en la rejilla del dispositivo, util en CI de despliegues Tenstorrent.
- Generacion de texto en chino e ingles en entornos con GPU no convencional: cuando el objetivo es evitar dependencia de CUDA, esta variante ofrece pesos listos para Tensix con licencia Apache 2.0.
- Investigacion sobre formatos de punto flotante por bloques: el repositorio documenta el mapeo entre `bfloat4_b`/`bfloat8_b` y tensores PyTorch, lo que facilita estudios sobre precision numerica en aceleradores.

## Benchmarks y rendimiento

La model card solo publica divergencia KL frente a BF16, no resultados de tareas estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Formato | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|
| Xylolabs BFP4 (`bfp4/`) | 2,798 | 0,03158 |
| Xylolabs BFP8 (`bfp8/`) | 4,685 | 0,00029 |
| Xylolabs Q4_K_M (llama.cpp, otro repo) | 2,600 | 0,02702 |

La KL se calcula sobre 8.188 posiciones de texto en ingles y coreano. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el destino es memoria DRAM de aceleradores Tenstorrent. Como referencia, el paquete BFP4 ocupa 2,798 GB y el BFP8 4,685 GB en disco.
- GPU recomendadas: no disponible para GPU; el modelo esta pensado para Tenstorrent Wormhole y Blackhole.
- Compatibilidad con GPU de consumo: los pesos pueden cargarse en PyTorch con `dtype="bfloat16"` y `device_map="auto"`, pero no se documenta rendimiento ni soporte optimizado en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: `ttnn`/`tt-metal` para Tensix; `transformers` 4.57.1 con `trust_remote_code=True` para carga en PyTorch (en transformers 5.x requiere dos cambios en el codigo de modelado); existe una variante GGUF Q4_K_M en un repositorio separado para llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Base-Tenstorrent-Tensix (este) | 4B | no disponible | BFP4/BFP8 para Tensix; safetensors | Apache 2.0 | Hugging Face, 44 descargas |
| XHToken/Spark-X2.6-4B-Base | 4B | no disponible | safetensors BF16 | Apache 2.0 (heredada) | Hugging Face |
| Xylolabs/Spark-X2.6-4B-Base-GGUF | 4B | no disponible | GGUF Q4_K_M para llama.cpp | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas que permitan comparar rendimiento cualitativo con modelos de otros autores del mismo tamano.

## Limitaciones y advertencias

- Es un modelo base, no ajustado a instrucciones: no sigue ordenes ni mantiene formato conversacional de forma fiable sin fine-tuning adicional.
- Idiomas limitados a ingles y chino; el coreano aparece solo en la evaluacion KL, no como idioma declarado.
- La cuantizacion BFP4 introduce una divergencia KL de 0,03158 frente a BF16, notablemente superior a la de BFP8 (0,00029); para tareas sensibles a la precision conviene usar BFP8 o la variante GGUF Q4_K_M (KL 0,02702).
- Las matrices fusionadas `q_k_v_proj` requieren reordenacion al orden de filas del dispositivo; usarlas sin los scripts de empaquetado puede producir resultados incorrectos.
- El codigo de modelado apunta a transformers 4.57.1; en transformers 5.x necesita parches manuales (`_tied_weights_keys` como mapa y `create_causal_mask` con `inputs_embeds`).
- Riesgo de alucinacion no cuantificado en esta distribucion; no hay evaluaciones de sesgo publicadas.
- Licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse en el fichero `NOTICE` incluido.
- El repositorio tiene muy poca adopcion (44 descargas, 0 likes) y no se han publicado resultados de benchmarks de tareas, lo que limita la confianza para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Variante GGUF Q4_K_M: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-GGUF
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
