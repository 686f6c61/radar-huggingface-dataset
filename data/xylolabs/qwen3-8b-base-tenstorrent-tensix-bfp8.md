# Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix-BFP8

## Resumen

Qwen3-8B-Base-Tenstorrent-Tensix-BFP8 es una version cuantizada del modelo base Qwen3-8B-Base de Alibaba Qwen, adaptada por Xylolabs para ejecutarse en aceleradores NPU de Tenstorrent con arquitectura Tensix. La cuantizacion emplea formatos de coma flotante por bloques (block-floating-point, BFP) propios del hardware Tensix: bfloat8_b para las capas de atencion y MLP, manteniendo el resto de pesos en bf16. El resultado es un checkpoint de aproximadamente 9,87 GB empaquetado que reduce drasticamente el peso respecto al original en bf16.

El modelo subyacente, Qwen3-8B-Base, es un transformer denso de 8.190.735.360 parametros entrenado sobre 36 billones de tokens en 119 idiomas, con enfasis en codigo, STEM y razonamiento. Al ser la variante "Base", no ha pasado por ajuste por instrucciones ni RLHF, por lo que su funcion es la continuacion de texto y el preentrenamiento, no el dialogo conversacional directo.

La relevancia de esta ficha radica en que es una de las pocas publicaciones que ofrece pesos cuantizados especificamente para el ecosistema Tenstorrent (tt-metal, ttnn, tt-forge), un stack de inferencia alternativo a CUDA que gana traccion en entornos de bajo consumo y hardware abierto. Incluye scripts de empaquetado y verificacion, y documenta la divergencia KL frente al modelo en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado en formatos BFP para Tensix |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-8B soporta contexto largo, pero la cifra no se detalla en la model card de esta ficha) |
| Tipos de cuantizacion | bfloat8_b (BFP8) y bfloat4_b (BFP4) en atencion y MLP; resto en bf16 |
| Idiomas soportados | no disponibles en esta ficha; el modelo base cubre 119 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp8/` y `bfp4/`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-8B-Base: un transformer denso con atencion multi-cabeza estandar y capas MLP, preentrenado por Alibaba Qwen sobre 36 billones de tokens en 119 idiomas con una mezcla enriquecida de codigo, STEM, razonamiento y libros. No se ha aplicado RLHF ni DPO en esta variante Base; el checkpoint es puramente de preentrenamiento y su tokenizador conserva la plantilla de chat del modelo original, aunque el modelo no esta ajustado para instrucciones.

La innovacion de esta publicacion es la cuantizacion BFP especifica para Tensix. Xylolabs aplica un esquema de block-floating-point en el que las matrices de atencion y MLP se almacenan en bfloat8_b (o bfloat4_b en la variante BFP4), mientras el resto de tensores permanece en bf16. La model card reporta la divergencia KL frente al modelo en bf16 medida sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano): 0,00161 para BFP8 y 0,04163 para BFP4. El repositorio incluye `pack_tensix.py` y `verify_grid.py` para empaquetar matrices y verificar el round-trip en dispositivo, y requiere tt-metal v0.81.1 con la opcion `--use_hf_rope`.

## Capacidades

- Generacion de texto y continuacion de secuencias (modelo Base, no instruido).
- Razonamiento y conocimiento general heredados del preentrenamiento de Qwen3.
- Generacion de codigo y matemematicas, gracias al corpus de entrenamiento con enfasis en STEM.
- Capacidades multilingues del modelo base (119 idiomas), aunque no se documentan evaluaciones por idioma en esta ficha.
- No incluye tool calling ni function calling nativo (es un modelo Base).
- No incluye modo thinking ni capacidades de vision o audio.
- No soporta agentes ni razonamiento multi-paso de forma nativa; requeriria ajuste fino o prompting especifico.

## Casos de uso

- Investigacion en hardware Tenstorrent: permite validar pipelines de inferencia en NPUs Tensix con pesos ya empaquetados en BFP8/BFP4, reduciendo el trabajo de conversion previo.
- Despliegue en entornos de bajo consumo: la variante BFP4 ocupa 6,397 GB empaquetados, lo que facilita su ejecucion en aceleradores con memoria limitada.
- Generacion de texto en lote (batch): util para tareas de continuacion y sintesis de documentos donde no se requiere dialogo instruido.
- Base para ajuste fino: al ser un checkpoint Base con licencia Apache 2.0, sirve como punto de partida para fine-tuning supervisado o DPO en dominios concretos.
- Evaluacion de degradacion por cuantizacion: la metrica KL publicada permite comparar el impacto de BFP8 frente a BFP4 en tareas de lenguaje reales.
- Prototipado de pipelines tt-metal/ttnn: los scripts `pack_tensix.py` y `verify_grid.py` sirven para integrar el modelo en flujos de verificacion y benchmarking del stack Tenstorrent.
- Investigacion comparativa de stacks de inferencia: permite contrastar el rendimiento de Tensix frente a CUDA/ROCm con el mismo modelo base.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|
| Xylolabs BFP4 (`bfp4/`) | 6,397 | 0,04163 |
| Xylolabs BFP8 (`bfp8/`) | 9,870 | 0,00161 |

La KL se mide sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,87 GB para BFP8 y 6,397 GB para BFP4 en el empaquetado, mas overhead de activaciones y cache KV.
- Hardware objetivo: NPUs Tenstorrent con arquitectura Tensix (requiere tt-metal v0.81.1).
- GPU consumer: la variante BFP8 podria caber en GPUs con 12-16 GB de VRAM si se ejecuta en modo transformers estandar; BFP4 en GPUs de 8-10 GB, aunque el formato BFP esta pensado para Tensix y no para CUDA.
- Opciones de despliegue: transformers (con `device_map="auto"`), tt-metal/ttnn para Tensix, tt-transformers para demo de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-8B-Base-Tenstorrent-Tensix-BFP8 (este) | 8,19 B | no disponible | Apache 2.0 | Hugging Face, 180 descargas |
| Qwen/Qwen3-8B-Base (original) | 8,19 B | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Variante BFP4 del mismo autor | 8,19 B | no disponible | Apache 2.0 | Hugging Face (mismo repo) |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo Base: no esta ajustado para instrucciones, por lo que no debe usarse directamente como asistente conversacional sin fine-tuning.
- La cuantizacion BFP introduce degradacion medible: la KL de BFP4 (0,04163) es aproximadamente 25 veces mayor que la de BFP8 (0,00161), lo que puede afectar a tareas sensibles a la precision.
- El formato BFP esta disenado para Tensix; su uso en GPUs convencionales no aprovecha las ventajas del hardware y puede requerir conversion.
- Requiere tt-metal v0.81.1 y la opcion `--use_hf_rope`; versiones distintas pueden no ser compatibles.
- No se documentan sesgos especificos en esta ficha; hereda los del modelo base Qwen3.
- Riesgo de alucinacion inherente a modelos de lenguaje de 8 B en tareas de conocimiento factual.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios realizados por Xylolabs.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- tt-metal: https://github.com/tenstorrent/tt-metal
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
- README upstream del modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base/blob/49e3418fbbbca6ecbdf9608b4d22e5a407081db4/README.md
