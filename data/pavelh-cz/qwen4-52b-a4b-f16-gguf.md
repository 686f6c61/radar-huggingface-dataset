# PavelH-cz/Qwen4-52B-A4B-F16-GGUF

## Resumen

Qwen Max es un modelo experimental de tipo Frankenmerge creado por el usuario PavelH-cz a partir de Qwen4-35B-A3B-FP8, el modelo MoE de Qwen. Mediante duplicacion y reordenamiento de capas (LayerDuplication) se ha expandido la arquitectura original de 35.000 millones de parametros hasta un modelo de 52.000 millones, con 4.000 millones de parametros activos por token. Se publica como conversion GGUF en F16 dividida en seis shards, junto con componentes separados PLE, MTP y un proyector multimodal (mmproj).

El objetivo declarado es aumentar la profundidad y el tamano del modelo base para mejorar su rendimiento, aunque el autor advierte de que se trata de un proyecto comunitario en fase temprana: el Repair LoRA / Heal LoRA que supuestamente corrige los artefactos de la fusion aun no esta publicado y sigue en entrenamiento. Es relevante ahora porque muestra el estado de las tecnicas de expansion de profundidad sobre modelos MoE abiertos y las herramientas GGUF asociadas (sharding, PLE, MTP y proyector multimodal).

La ficha refleja unicamente los datos publicados en la model card del autor; la mayoria de especificaciones de entrenamiento, benchmarks y rendimiento no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE expandido por duplicacion de capas (Frankenmerge / LayerDuplication), derivado de Qwen4-35B-A3B |
| Parametros totales | 52.000 millones (segun el autor) |
| Parametros activos | 4.000 millones (A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 publicada; version con imatrix anunciada pero no publicada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (6 shards F16) + PLE F16 + MTP F16 + mmproj F16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B-FP8, un transformer con arquitectura Mixture of Experts de 35.000 millones de parametros totales y 3.000 millones activos. El autor aplica una tecnica de Frankenmerge consistente en duplicar y reordenar capas para llevar la profundidad y el numero de parametros hasta 52.000 millones totales y 4.000 millones activos, manteniendo el patron MoE del modelo base. Ademas, la publicacion separa componentes PLE (probablemente capas de embedding posicional o similar, no especificado), MTP (multi-token prediction) y un proyector multimodal, lo que sugiere que el modelo base incorporaba estas piezas y que se exportan de forma independiente en GGUF.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni sobre procesos de alineacion como RLHF o DPO. El propio autor indica que el Repair LoRA / Heal LoRA destinado a corregir los artefactos de la fusion esta todavia en entrenamiento y no se ha publicado, por lo que el modelo actual debe considerarse una version intermedia e inestable.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento y resolucion de tareas multi-paso, presumiblemente similar al modelo base, aunque sin verificacion publicada.
- Capacidad multimodal gracias al proyector mmproj incluido en la publicacion (vision inherente del modelo base, no detallada por el autor).
- Multi-token prediction (MTP) como componente separado, orientado a acelerar la decodificacion especulativa.
- PLE como componente separado para el mecanismo propio del modelo base.
- Soporte de tool calling y agentes: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Investigacion sobre fusion de modelos MoE: replicar o evaluar la tecnica LayerDuplication sobre Qwen4-35B-A3B y comparar con el modelo original en tareas de generacion y razonamiento.
- Experimentos de decodificacion especulativa: usar el componente MTP exportado junto con llama.cpp para medir aceleraciones en generacion autoregresiva.
- Despliegue de un modelo grande en local con llama.cpp: la cuantizacion GGUF y el sharding en seis ficheros permiten cargar el modelo en entornos con memoria limitada, aunque la version F16 exige recursos elevados.
- Evaluacion multimodal: cargar el proyector mmproj para probar tareas de imagen-texto sobre el modelo base, sin depender del pipeline completo original.
- Base para tareas en ingles de generacion y analisis: el modelo esta etiquetado solo en ingles y puede usarse en prototipos de asistencia textual siempre que se acepte su caracter experimental.
- Produccion no recomendada: al no estar publicado el Repair LoRA, no es adecuado para cargas productivas estables sin validacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la version F16 de 52.000 millones de parametros ocupa aproximadamente 104 GB solo en pesos, mas los componentes PLE, MTP y mmproj y la memoria del KV cache; en la practica exige configuraciones multi-GPU o memoria unificada de al menos 128 GB.
- GPU recomendadas: A100 80 GB x2 o H100 80 GB x2 para F16; en GPUs consumer (RTX 4090 de 24 GB) no cabe el modelo completo en F16, solo con futuras cuantizaciones de menor precision.
- Cabida en consumer GPU: no en F16; se requiere una cuantizacion (anunciada con imatrix pero no publicada) para acercarse a 48 GB o menos.
- Opciones de despliegue: llama.cpp con la version recomendada por el autor (necesaria para cargar shards, PLE, MTP y mmproj); otras opciones como vLLM, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen Max (este modelo) | 52.000 millones | 4.000 millones | no disponible | Apache 2.0 | GGUF F16 (PavelH-cz) |
| Qwen/Qwen4-35B-A3B-FP8 | 35.000 millones | 3.000 millones | no disponible | Apache 2.0 | Modelo base en FP8 |
| Alternativas Frankenmerge de Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable fiable es el propio modelo base Qwen4-35B-A3B-FP8, del que Qwen Max se obtiene por duplicacion de capas; no se dispone de datos de rendimiento comparativo publicado.

## Limitaciones y advertencias

- Modelo experimental de tipo Frankenmerge: la duplicacion de capas puede introducir degradaciones en coherencia, repeteciones o artefactos no corregidos mientras el Repair LoRA siga en entrenamiento.
- El autor advierte explicitamente de que el Repair LoRA / Heal LoRA no esta publicado; no debe usarse en produccion sin validacion exhaustiva.
- Riesgo de alucinacion: no cuantificado, pero presumiblemente similar o superior al del modelo base por el proceso de fusion.
- Soporte de idiomas limitado al ingles; no se han publicado datos sobre otros idiomas.
- Licencia Apache 2.0 del modelo fusionado, pero deben respetarse las condiciones de atribucion y licencia del modelo base Qwen4-35B-A3B.
- Longitud de contexto no documentada, por lo que no se aconseja apoyarse en ventanas largas sin verificar experimentalmente.
- La publicacion GGUF depende de una version reciente de llama.cpp y de mantener juntos los seis shards y los componentes PLE, MTP y mmproj.
- Sin benchmarks publicados, no hay evidencia objetiva de mejora frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/PavelH-cz/Qwen4-52B-A4B-F16-GGUF
- Modelo base: Qwen/Qwen4-35B-A3B-FP8 (referenciado en la model card)
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
