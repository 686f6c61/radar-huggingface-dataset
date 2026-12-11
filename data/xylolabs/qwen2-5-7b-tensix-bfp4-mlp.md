# Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Tensix-BFP4-MLP es una cuantizacion del modelo base Qwen/Qwen2.5-7B realizada por Xylolabs, optimizada especificamente para su ejecucion en aceleradores Tenstorrent Tensix (NPUs). El modelo conserva la arquitectura transformer decoder-only original de 7.615.616.512 parametros, pero sustituye los pesos de las capas MLP por formatos de bloque flotante bfloat4_b y los de atencion por bfloat8_b, dejando el resto en bf16. El objetivo es reducir el peso en disco y la huella de memoria para su despliegue en hardware Tensix mediante las pilas tt-metal, ttnn y tt-forge.

La relevancia de este artefacto es practica: permite ejecutar un modelo de 7B en NPUs de Tenstorrent con una degradacion de calidad medida y controlada. Segun la model card, la variante BFP4 ocupa 6,262 GB empaquetada y presenta una divergencia media de KL frente a BF16 de 0,05152 sobre 8.184 posiciones de texto en ingles y coreano, mientras que la variante BFP8 ocupa 9,114 GB con una KL media de 0,00133.

Es importante subrayar que se trata del modelo preentrenado, no de una version ajustada por instrucciones: continua texto y no sigue ordenes de forma fiable. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-7B) |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) y BFP8 (atencion y MLP bfloat8_b, resto bf16); versiones empaquetadas en tiles Tensix |
| Idiomas soportados | en (segun metadatos); la evaluacion KL incluye texto en ingles y coreano |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp4-packed/, bfp8/, bfp8-packed/) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B, un transformer decoder-only con atencion por cabezas agrupadas (GQA), RoPE y capas MLP con activacion SwiGLU. Xylolabs no reentrena el modelo: aplica cuantizacion de punto flotante por bloques (block floating point) mediante su herramienta tensix-bfp-gptq, mapeando los pesos a los formatos nativos de Tensix bfloat4_b y bfloat8_b. En la variante BFP4, las capas MLP usan 4 bits por bloque mientras que la atencion se mantiene en 8 bits y el resto de tensores en bf16; en BFP8, atencion y MLP van en 8 bits.

Las carpetas `-packed` contienen los mismos valores almacenados directamente como tiles Tensix y se cargan con tensix-runner (commit 1cd8d64 o posterior); su contenido es identico al de las carpetas no empaquetadas salvo el signo del cero. La model card indica que la ejecucion en Tensix requiere tt-metal v0.81.1 y el flag `--use_hf_rope` en tt-transformers. No se detalla el dataset de calibracion ni el numero de tokens usado en la cuantizacion.

## Capacidades

- Generacion de texto autoregresiva (modelo preentrenado, no ajustado por instrucciones).
- Razonamiento y conocimiento general heredados de Qwen2.5-7B en su forma base.
- Generacion de codigo y matematicas en modo continuacion de texto, sin garantia de seguir formatos de respuesta.
- Capacidades multilingues del modelo base, aunque los metadatos solo declaran ingles y la evaluacion KL cubre ingles y coreano.
- No dispone de tool calling ni function calling fiable al no estar ajustado por instrucciones.
- No soporta modo thinking, vision ni audio.
- Despliegue especifico en NPUs Tenstorrent Tensix mediante ttnn y tt-metal.

## Casos de uso

- Investigacion en cuantizacion de bajo bit: sirve para reproducir y validar la metodologia block floating point de Xylolabs comparando la KL frente a BF16 en tareas de continuacion de texto.
- Evaluacion de hardware Tenstorrent: permite medir throughput y latencia de un 7B en NPUs Tensix con distintas precisiones (BFP4 frente a BFP8) usando tt-metal y ttnn.
- Generacion de texto por continuacion en ingles: adecuado para completar parrafos, articulos o documentacion tecnica donde no se requiere seguir instrucciones estrictas.
- Base para fine-tuning posterior: al ser un checkpoint preentrenado con licencia Apache 2.0, puede servir como punto de partida para ajustes supervisados en dominios concretos.
- Pruebas de regresion de calidad numerica: la verificacion tensor a tensor entre carpetas empaquetadas y no empaquetadas permite auditar pipelines de conversion de pesos.
- Prototipado de inferencia en entornos con restricciones de memoria: la variante BFP4 de 6,26 GB reduce la huella frente a los 9,11 GB de BFP8 y frente a los pesos bf16 completos.
- Benchmarking comparativo de precisiones en hardware no GPU: util para equipos que evaluan alternativas a CUDA para servir modelos de 7B.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL media a BF16 | Posiciones evaluadas |
|---|---|---|---|
| BFP4 (`bfp4/`) | 6,262 | 0,05152 | 8.184 |
| BFP4 empaquetado (`bfp4-packed/`) | 6,269 | 0,05152 | 8.184 |
| BFP8 (`bfp8/`) | 9,114 | 0,00133 | 8.184 |
| BFP8 empaquetado (`bfp8-packed/`) | 9,121 | 0,00133 | 8.184 |

La KL se calcula sobre 8.184 posiciones de WikiText-2 (test) y Wikipedia en coreano. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible; la model card remite a BENCHMARKS.md para una comparacion completa con modelos rivales.

## Requisitos de hardware

- Acelerador objetivo: NPUs Tenstorrent Tensix; requiere tt-metal v0.81.1 y tt-transformers con `--use_hf_rope`.
- Memoria: la variante BFP4 ocupa 6,26 GB y BFP8 9,11 GB en disco; la VRAM o memoria de dispositivo necesaria sera al menos de ese orden, aunque no se especifica en la informacion disponible.
- GPU consumer: no es el objetivo del artefacto; la carga en transformers con `dtype="bfloat16"` y `device_map="auto"` es posible en GPUs con memoria suficiente para un 7B en bf16, pero el rendimiento optimizado se obtiene en Tensix.
- Opciones de despliegue: ttnn/tt-metal, tt-transformers, tensix-runner (para las carpetas empaquetadas) y transformers para carga generica.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Herramientas auxiliares: `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar los pesos en tiles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP | 7,6 B | no disponible | BFP4/BFP8 para Tensix | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-7B (base) | 7,6 B | no disponible en la informacion | bf16 original | apache-2.0 | Hugging Face |
| Xylolabs/Qwen2.5-7B-Tensix-BFP8 | 7,6 B | no disponible | BFP8 para Tensix | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento en tareas para comparar con alternativas cuantizadas de otros ecosistemas (por ejemplo, GPTQ o AWQ en GPU) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo preentrenado: no sigue instrucciones ni mantiene conversaciones de forma fiable; su uso esperado es la continuacion de texto.
- La cuantizacion BFP4 introduce una divergencia medible (KL media 0,05152) que puede degradar tareas sensibles a la precision; para mayor fidelidad debe usarse BFP8 (KL 0,00133).
- Los metadatos solo declaran ingles; el soporte multilingue real no esta verificado mas alla de la evaluacion KL en coreano.
- No se documentan sesgos especificos del artefacto; hereda los del modelo base Qwen2.5-7B.
- Riesgo de alucinacion inherente a un modelo de 7B preentrenado, sin mitigaciones adicionales.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en el fichero NOTICE segun indica la model card.
- El rendimiento optimizado depende de hardware Tenstorrent y de versiones concretas de tt-metal y tt-transformers; fuera de ese ecosistema las ventajas de la cuantizacion se reducen.
- Las carpetas empaquetadas requieren tensix-runner 1cd8d64 o posterior y tratan -0.0 como +0.0 al cargar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper de referencia citado en tags (arXiv 2407.10671): https://arxiv.org/abs/2407.10671
