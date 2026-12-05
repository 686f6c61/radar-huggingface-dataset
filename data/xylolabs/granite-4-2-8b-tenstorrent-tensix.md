# Xylolabs/granite-4.2-8b-Tenstorrent-Tensix

## Resumen

Xylolabs/granite-4.2-8b-Tenstorrent-Tensix es una distribucion cuantizada del modelo ibm-granite/granite-4.2-8b, adaptada especificamente para su ejecucion sobre las NPU Tensix de Tenstorrent. El autor, Xylolabs, aplica una tecnica propia de cuantizacion post-entrenamiento en formato block-floating-point (BFP) para reducir el peso de los pesos de atencion y de las capas MLP, manteniendo el resto en bf16. El resultado son dos variantes empaquetadas, BFP4 y BFP8, con tamanos de 6,127 GB y 10,112 GB respectivamente.

El modelo base es un transformer de 8.000 millones de parametros desarrollado por IBM Research dentro de la familia Granite 4.2, con soporte nativo para doce idiomas y una licencia Apache 2.0 permisiva. Esta version no modifica la arquitectura ni el comportamiento funcional del modelo original: unicamente cambia la representacion numerica de determinados pesos para que puedan residir y ejecutarse de forma eficiente en el hardware Tensix mediante las pilas tt-metal, ttnn y tt-forge.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo de 8B en aceleradores Tenstorrent, un ecosistema alternativo a las GPU convencionales. La model card proporciona metricas de divergencia KL frente a bf16, lo que permite evaluar el coste de calidad de cada formato antes de adoptarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Granite 4.2) |
| Parametros totales | 8.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con indices y ficheros de metadatos quant4.json y model.safetensors.index.json) |

## Arquitectura y entrenamiento

Esta distribucion no entrena un modelo nuevo: parte de los pesos de ibm-granite/granite-4.2-8b y aplica una cuantizacion post-entrenamiento en formato block-floating-point. La tecnica, denominada por el autor tensix-bfp-gptq, convierte las matrices de atencion y de las capas MLP a bfloat4_b o bfloat8_b, mientras que el resto de tensores (embeddings, normalizaciones, cabezales) permanecen en bf16. El empaquetado se realiza con los scripts pack_tensix.py y verify_grid.py, que permiten verificar la ida y vuelta de los valores empaquetados contra los originales.

La model card no detalla el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es la calidad de la cuantizacion: la divergencia KL media frente a bf16 es de 0,13995 para BFP4 y de 0,00487 para BFP8, calculada sobre 16.216 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como aplicando la plantilla de chat. Esta metrica es el principal indicador tecnico para decidir entre ambos formatos.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Granite 4.2 de 8B.
- Soporte multilingue en doce idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino.
- Generacion de codigo y matematicas, segun las capacidades del modelo base (no verificadas de forma independiente en esta ficha).
- Ejecucion en hardware Tenstorrent Tensix mediante las pilas tt-metal, ttnn y tt-forge.
- Dos niveles de precision (BFP4 y BFP8) que permiten intercambiar calidad por tamano y velocidad.
- Compatibilidad con transformers para inferencia estandar en bf16 sobre GPU, ademas del despliegue en NPU.
- Soporte de plantilla de chat mediante apply_chat_template del tokenizador.
- Tool calling y capacidades de agente: no disponibles en la informacion proporcionada para esta version.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo esta empaquetado para ejecutarse en NPU Tensix con tt-metal y ttnn, lo que permite montar inferencia de un 8B en hardware alternativo a las GPU y aprovechar el formato BFP nativo del silicio.
- Prototipado en entornos con memoria limitada: la variante BFP4 ocupa 6,127 GB empaquetados, lo que facilita cargar el modelo en nodos con poca DRAM y evaluar su comportamiento antes de pasar a BFP8.
- Evaluacion de calidad de cuantizacion: los valores de divergencia KL (0,13995 en BFP4 y 0,00487 en BFP8) permiten decidir que formato usar segun la tolerancia a degradacion en tareas de generacion abierta.
- Asistentes multilingues: al cubrir doce idiomas, el modelo sirve para construir interfaces conversacionales en espanol, aleman, frances, japones o coreano usando la plantilla de chat del tokenizador.
- Generacion de codigo en pipelines internos: el modelo base esta orientado a tareas de codigo, por lo que puede integrarse en herramientas de autocompletado o revision siempre que se valide la calidad tras la cuantizacion.
- Investigacion en cuantizacion BFP: los scripts pack_tensix.py y verify_grid.py permiten reproducir el empaquetado y comparar la fidelidad numerica de cada formato contra bf16, util para estudiar el impacto de block-floating-point en transformers.
- Inferencia en borde o laboratorio: la variante BFP8 (10,112 GB) cabe en aceleradores con memoria moderada y permite ejecutar el modelo en entornos de laboratorio sin GPU de gran formato.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 6,127 | 10,112 |
| Divergencia KL media vs bf16 | 0,13995 | 0,00487 |
| Posiciones evaluadas | 16.216 (WikiText-2 test + Wikipedia coreano) | 16.216 (WikiText-2 test + Wikipedia coreano) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,2 GB en BFP4 y 10,1 GB en BFP8, segun el tamano empaquetado de cada carpeta.
- GPU recomendadas: no especificadas para esta distribucion; el destino principal es la NPU Tensix de Tenstorrent. Para la ruta transformers en bf16 se requiere una GPU con al menos 16 GB de memoria.
- Cabe en GPU de consumo: la variante BFP4 podria caber en GPUs con 8 GB si se ejecuta la ruta transformers, aunque el formato esta pensado para Tensix; no hay datos de rendimiento en GPU de consumo.
- Opciones de despliegue: tt-metal, ttnn y tt-forge sobre Tensix; transformers con dtype bfloat16 y device_map auto para la ruta generica.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/granite-4.2-8b-Tenstorrent-Tensix | 8B | no disponible | Apache 2.0 | Hugging Face, formato BFP4/BFP8 para Tensix |
| ibm-granite/granite-4.2-8b | 8B | no disponible | Apache 2.0 | Hugging Face, pesos bf16 originales |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 8B | no disponible | Apache 2.0 | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a la propia distribucion, ya que la informacion proporcionada no incluye datos de otras alternativas de cuantizacion ni de modelos de la misma categoria en hardware Tensix.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,13995 frente a bf16, un valor notablemente superior al de BFP8 (0,00487); puede degradar la calidad en tareas sensibles a la precision numerica.
- El modelo esta empaquetado para Tensix; fuera de ese hardware debe usarse la ruta transformers en bf16, lo que anula la ventaja de tamano de los formatos BFP.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones especificas de contexto o idioma para esta distribucion; deben asumirse los del modelo base Granite 4.2.
- La licencia Apache 2.0 permite uso comercial, pero el aviso NOTICE recoge los cambios realizados por Xylolabs y debe conservarse.
- La model card no detalla el proceso de entrenamiento del modelo base ni resultados de benchmarks de tareas, por lo que la evaluacion de calidad debe hacerse por cuenta propia.
- El repositorio tiene 33,5 GB y descargas muy bajas (181), lo que sugiere un ecosistema pequeno y poca validacion comunitaria.
- Los scripts pack_tensix.py y verify_grid.py son necesarios para reproducir el empaquetado; su uso incorrecto puede invalidar la fidelidad numerica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Comparativa completa de benchmarks: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix/blob/main/LICENSE
