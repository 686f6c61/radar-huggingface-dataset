# Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo base Qwen/Qwen3.5-9B-Base, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la funcionalidad de continuacion de texto del modelo original, pero sus pesos se han reempaquetado en formatos de bloque de coma flotante (BFP4 y BFP8) que el hardware Tensix puede consumir de forma nativa a traves de las librerias tt-metal y ttnn.

El modelo base pertenece a la familia Qwen3.5, presentada por el equipo Qwen en febrero de 2026 bajo el titulo "Towards Native Multimodal Agents", y esta disenado para tareas multimodales (image-text-to-text). La variante aqui descrita es la version *base*, es decir, sin ajuste por instrucciones: no es un modelo de chat ni sigue directrices, sino que completa texto y, por su pipeline declarado, procesa entradas de imagen y texto.

La relevancia de esta ficha radica en que es una de las primeras distribuciones publicas de pesos Qwen3.5 cuantizados para aceleradores Tenstorrent, con dos carpetas (bfp4 y bfp8) que permiten elegir entre menor huella de memoria (7,965 GB empaquetados) y mayor fidelidad numerica (0,00064 de KL medio frente a BF16). Incluye ademas scripts de empaquetado y verificacion para el hardware Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y capas DeltaNet (hibrida, segun nombres de pesos de la model card) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion, MLP y DeltaNet; bfloat8_b en a/b de DeltaNet), BFP8 (bfloat8_b en atencion, DeltaNet y MLP); resto en bf16/float32. Referencia Q4_K_M (llama.cpp) |
| Idiomas soportados | no disponible (la evaluacion KL usa texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json / index.json), empaquetado para Tensix |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base es un transformer de aproximadamente 9,65 mil millones de parametros. Los nombres de pesos que aparecen en la model card (capas de atencion, MLP y DeltaNet) sugieren una arquitectura hibrida que combina atencion clasica con capas DeltaNet, un tipo de mecanismo de estado lineal recurrente. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; la model card de esta cuantizacion no las incluye y el modelo es la variante *base*, por lo que cabe esperar entrenamiento de preentrenamiento puro sin ajuste por preferencias.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion para Tensix: los pesos se reempaquetan en formatos de bloque de coma flotante (bfloat4_b y bfloat8_b) que las NPU Tenstorrent procesan de forma nativa, con un reparto selectivo por capas. En la carpeta bfp4, atencion, MLP y DeltaNet usan bfloat4_b excepto los parametros a/b de DeltaNet, que se mantienen en bfloat8_b; el resto de tensores permanece en bf16 o float32. La fidelidad se mide con divergencia KL sobre 8.188 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia coreana), con un limite de KL medio de 1,5 veces la referencia Q4_K_M. El repo incluye `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar los pesos en dispositivo.

## Capacidades

- Generacion y continuacion de texto: al ser un modelo *base*, completa secuencias y no sigue instrucciones de forma fiable.
- Procesamiento multimodal image-text-to-text, segun el pipeline declarado en la model card.
- Razonamiento y conocimiento general heredados del modelo base Qwen3.5-9B-Base (no cuantificados en esta ficha).
- Capacidad multilingue: la evaluacion KL incluye ingles y coreano, pero no se documenta el conjunto completo de idiomas.
- Soporte de tool calling / function calling: no disponible para esta variante base.
- Soporte de agentes y razonamiento multi-paso: no disponible para esta variante base.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: la finalidad principal de esta publicacion es ejecutar el modelo en NPU Wormhole o Blackhole usando tt-metal y ttnn, con pesos ya empaquetados en BFP4 o BFP8 y sin necesidad de conversion adicional.
- Investigacion sobre cuantizacion de bajo bit: la carpeta bfp4 permite estudiar el impacto de bfloat4_b en un modelo de 9,65B con una metrica KL documentada (0,02453 frente a BF16), util para comparar tecnicas de cuantizacion en aceleradores no-GPU.
- Prototipado de pipelines multimodales en el borde: al ser image-text-to-text y caber en 7,965 GB empaquetados en BFP4, puede integrarse en entornos con NPU de bajo consumo para tareas de generacion condicionada por imagen.
- Continuacion de texto y autocompletado en dominios especializados: como modelo base, es adecuado para fine-tuning posterior o para tareas de completado sobre corpus en ingles o coreano, idiomas cubiertos en la evaluacion KL.
- Evaluacion de fidelidad numerica en hardware Tensix: los scripts `pack_tensix.py` y `verify_grid.py` permiten verificar la ida y vuelta de pesos en dispositivo, util para validar despliegues en produccion.
- Benchmarking de inferencia en NPU: sirve como referencia para medir latencia y throughput de un modelo de 9,65B en Wormhole o Blackhole frente a alternativas en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta fidelidad de cuantizacion mediante divergencia KL:

| Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| bfp4 | 7,965 | 0,02453 |
| bfp8 | 11,422 | 0,00064 |
| BF16 (base) | 17,91 | 0 |
| Q4_K_M (llama.cpp) | 5,780 | 0,02644 |

La evaluacion KL cubre 8.188 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia coreana), con un limite de KL medio de 1,5 veces la referencia Q4_K_M.

## Requisitos de hardware

- VRAM/memoria: el formato bfp4 ocupa 7,965 GB empaquetados; el bfp8, 11,422 GB; el BF16 original, 17,91 GB. La memoria necesaria en dispositivo debe sumar los tensores en bf16/float32 que se mantienen sin cuantizar.
- GPU: no aplica como destino principal; el modelo esta pensado para NPU Tenstorrent Wormhole y Blackhole. Puede cargarse en GPU mediante transformers con dtype bfloat16, pero sin las ventajas de memoria del formato BFP.
- Consumer GPU: el BF16 (17,91 GB) no cabe en GPUs de 16 GB o menos; en bfp4 empaquetado (7,965 GB) podria caber en GPUs de 8-12 GB si el runtime lo soporta, aunque el objetivo del repo es Tensix.
- Despliegue: transformers (carga estandar), tt-metal y ttnn para ejecucion en Tensix, y scripts `pack_tensix.py` / `verify_grid.py` para empaquetado y verificacion. No se menciona soporte de vLLM, llama.cpp u Ollama para estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4 | 9,65B | no disponible | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B-Base | 9,65B | no disponible | BF16 (safetensors) | Apache 2.0 | Hugging Face |
| Q4_K_M (llama.cpp) del mismo base | 9,65B | no disponible | Q4_K_M | Apache 2.0 | Hugging Face / llama.cpp |

La comparativa se limita al mismo modelo base en distintos formatos, ya que no se dispone de datos de rendimiento de tareas para contrastar con otras familias.

## Limitaciones y advertencias

- Es un modelo *base*, no ajustado por instrucciones: no debe usarse como asistente conversacional sin fine-tuning previo.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones especificas publicadas.
- La cobertura idiomatica no esta documentada; la evaluacion KL solo incluye ingles y coreano.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios (NOTICE) indicado por el autor.
- Los pesos estan optimizados para Tensix; su uso en GPU u otras plataformas no aprovecha el formato BFP y puede requerir conversion.
- La fidelidad de cuantizacion en bfp4 (KL 0,02453) es ligeramente mejor que Q4_K_M (0,02644) pero muy superior en error a bfp8 (0,00064); conviene validar la calidad en la tarea concreta antes de produccion.
- No se dispone de informacion sobre latencia, throughput ni soporte en runtimes de inferencia alternativos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
