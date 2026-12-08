# Xylolabs/granite-3.0-8b-base-Tenstorrent-Tensix

## Resumen

Granite 3.0 8B Base para Tenstorrent Tensix es una cuantizacion del modelo base ibm-granite/granite-3.0-8b-base, publicada por Xylolabs y empaquetada especificamente para su ejecucion sobre aceleradores Tenstorrent (arquitecturas Wormhole y Blackhole) mediante el stack tt-metal y la libreria ttnn. No es un modelo nuevo: es el mismo transformer denso de 8.000 millones de parametros de IBM, pero con los pesos de atencion y MLP convertidos a formatos de coma flotante por bloques (block floating point, BFP) propios del hardware Tensix.

El interes practico esta en que reduce el peso del modelo de los aproximadamente 16 GB en BF16 a 4,886 GB en BFP4 y 8,871 GB en BFP8, con una divergencia medida frente al original BF16 de 0,05162 y 0,00090 de KL media respectivamente sobre 8.184 posiciones de texto en ingles y coreano. Es, por tanto, una pieza de infraestructura para quien quiera servir Granite 3.0 en silicio de Tenstorrent sin reentrenar ni recalibrar el modelo.

El repositorio incluye tanto los pesos cuantizados como scripts de empaquetado y verificacion (pack_tensix.py y verify_grid.py), lo que permite validar el round-trip de los valores empaquetados contra el tensor original. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Granite 3.0 8B); pesos cuantizados en block floating point para Tensix |
| Parametros totales | 8.000 millones (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion y MLP; BFP8 (bfloat8_b) en atencion y MLP; resto en bf16/float32; tambien existe variante Q4_K_M para llama.cpp en repo separado |
| Idiomas soportados | Ingles (segun la model card); el conjunto de evaluacion KL incluye ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos de cuantizacion en quant4.json e index de shards) |

## Arquitectura y entrenamiento

El modelo subyacente es Granite 3.0 8B Base de IBM, un transformer denso de 8.000 millones de parametros. Esta publicacion no entrena ni afina el modelo: aplica una cuantizacion post-entrenamiento de tipo GPTQ adaptada a los formatos nativos de Tenstorrent. Concretamente, las matrices de atencion y de las capas MLP se almacenan en bfloat4_b (BFP4) o bfloat8_b (BFP8), mientras que el resto de tensores permanece en bf16 o float32. Los formatos BFP agrupan valores en bloques con un exponente compartido, lo que encaja con la unidad de computo Tensix y permite que ttnn cargue los pesos directamente en DRAM del dispositivo sin conversion en tiempo de ejecucion.

La validacion de la cuantizacion se hace midiendo la divergencia KL frente al modelo BF16 original sobre 8.184 posiciones de texto en ingles y coreano, con resultados de 0,05162 (BFP4) y 0,00090 (BFP8). El repositorio incluye el script verify_grid.py para comprobar que el empaquetado y desempaquetado de cada matriz reproduce el tensor original, y pack_tensix.py para empaquetar matrices individuales en el formato Tensix. No se detalla en la informacion disponible el volumen de tokens de entrenamiento del modelo base ni si hubo fases de RLHF o DPO, ya que se trata de la variante base (no instruct).

## Capacidades

- Generacion de texto autoregresiva: es un modelo base sin plantilla de chat, por lo que continua texto en lugar de mantener conversaciones.
- Razonamiento y conocimiento general heredados de Granite 3.0 8B Base.
- Generacion de codigo y matematicas en la medida en que el modelo base las soporta; no hay evaluacion especifica en esta publicacion.
- Multilingue limitado: la model card declara solo ingles, aunque la evaluacion KL incluye coreano.
- No incluye tool calling ni function calling de forma nativa (es un modelo base, no instruct).
- No incluye modo thinking, vision ni audio.
- Ejecucion nativa en hardware Tenstorrent Wormhole y Blackhole mediante ttnn, con pesos ya empaquetados en BFP4/BFP8.
- Compatibilidad con transformers para inferencia en GPU estandar usando los mismos pesos (cargados como bfloat16).

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta bfp4 o bfp8 directamente en un dispositivo Wormhole o Blackhole con ttnn para servir generacion de texto con un consumo de DRAM de 4,9 GB o 8,9 GB respectivamente, muy por debajo de los ~16 GB del modelo en BF16.
- Evaluacion de hardware: usar las dos variantes (BFP4 y BFP8) para medir el impacto real de la precision en latencia y calidad sobre silicio Tensix antes de comprometer un despliegue en produccion.
- Fine-tuning sobre modelo base: partir de Granite 3.0 8B Base cuantizado para tareas de continuacion de texto o como punto de partida de adaptaciones con LoRA, dado que la licencia Apache 2.0 lo permite sin restricciones.
- Generacion de texto por lotes en ingles: tareas de completado, resumen o extraccion sobre documentos en ingles donde no se requiere interfaz conversacional.
- Validacion de pipelines de cuantizacion: emplear pack_tensix.py y verify_grid.py como referencia para empaquetar otros modelos en BFP4/BFP8 y comprobar la fidelidad del round-trip.
- Investigacion en cuantizacion de bajo bit: comparar la degradacion KL de BFP4 (0,05162) frente a Q4_K_M de llama.cpp (0,04580) sobre el mismo modelo base para estudiar el equilibrio precision/rendimiento entre formatos.

## Benchmarks y rendimiento

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | Atencion y MLP en bfloat4_b; resto bf16/float32 | 4,886 | 0,05162 |
| Xylolabs BFP8 | Atencion y MLP en bfloat8_b; resto bf16/float32 | 8,871 | 0,00090 |
| Xylolabs Q4_K_M (llama.cpp) | Q4_K_M | 4,943 | 0,04580 |

La KL se calcula sobre 8.184 posiciones de texto en ingles y coreano. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 4,886 GB para BFP4 y 8,871 GB para BFP8 en el dispositivo Tensix; en GPU estandar los pesos se cargan como bfloat16 y requieren aproximadamente 16 GB.
- GPU recomendadas para la ruta transformers: no especificadas; por tamano, una GPU con 16 GB o mas (RTX 4090, A100 40 GB, H100) es suficiente para inferencia en bf16.
- Aceleradores objetivo: Tenstorrent Wormhole y Blackhole (la model card indica explicitamente que los pesos estan pensados para estas arquitecturas).
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM para la ruta bf16; la ruta Tensix no usa GPU.
- Opciones de despliegue: transformers con device_map="auto"; ttnn/tt-metal para Tensix; llama.cpp mediante la variante Q4_K_M publicada en un repositorio separado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Granite 3.0 8B Tensix (BFP4/BFP8) | 8B | No disponible | safetensors BFP4/BFP8 | Apache 2.0 | Hugging Face |
| ibm-granite/granite-3.0-8b-base | 8B | No disponible | safetensors bf16 | Apache 2.0 | Hugging Face |
| Xylolabs Granite 3.0 8B GGUF (Q4_K_M) | 8B | No disponible | GGUF | Apache 2.0 | Hugging Face |

La comparativa se limita al mismo modelo base en distintos formatos, ya que la informacion disponible no incluye datos de rendimiento frente a otros modelos de 8B. La diferencia principal entre las tres variantes es el destino de ejecucion (Tensix, GPU estandar o CPU/llama.cpp) y el tamano resultante.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no mantiene conversaciones ni sigue instrucciones de forma fiable sin afinar.
- Idiomas: la model card declara solo ingles; el rendimiento en castellano no esta evaluado.
- La cuantizacion BFP4 introduce una divergencia KL de 0,05162 frente a BF16, superior a la de BFP8 (0,00090); para tareas sensibles a la precision conviene usar BFP8.
- Los pesos estan empaquetados para hardware Tenstorrent; fuera de ese stack deben cargarse como bf16, perdiendo la ventaja de tamano.
- Riesgo de alucinacion inherente a un modelo de 8B sin alineamiento instructivo.
- No hay informacion sobre sesgos especificos de esta variante; se heredan los del modelo base de IBM.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE por los cambios introducidos por Xylolabs.
- El repositorio tiene un volumen de descargas muy bajo (45) y cero likes, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- No se dispone de datos de latencia ni throughput en hardware Tensix.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Variante GGUF Q4_K_M: https://huggingface.co/Xylolabs/granite-3.0-8b-base-GGUF
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md dentro del repositorio
- Licencia: LICENSE dentro del repositorio
