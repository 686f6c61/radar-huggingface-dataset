# Xylolabs/granite-4.2-30b-Tensix-BFP4

## Resumen

Xylolabs/granite-4.2-30b-Tensix-BFP4 es una cuantizacion del modelo ibm-granite/granite-4.2-30b, publicada por Xylolabs y orientada especificamente a las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una version del modelo base de IBM en la que las matrices de atencion y de las capas MLP se han empaquetado en formato de coma flotante por bloques bfloat4_b (BFP4), mientras que el resto de tensores permanece en bf16. El objetivo es reducir el peso en disco y en memoria de aproximadamente 58,55 GB (bf16) a unos 17,65 GB empaquetados, manteniendo una divergencia controlada respecto al original.

El modelo base, granite-4.2-30b, es un transformer denso de aproximadamente 29.276 millones de parametros, con licencia Apache 2.0 y soporte declarado para doce idiomas (ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino). Esta ficha describe la version cuantizada de Xylolabs; las capacidades funcionales son las del modelo de IBM, mientras que el interes diferencial de esta publicacion esta en el formato de pesos y en su integracion con el stack tt-metal/ttnn.

La relevancia de esta publicacion es doble: por un lado, demuestra la viabilidad de ejecutar un modelo de 30 000 millones de parametros en hardware de inferencia especializado de Tenstorrent con pesos de 4 bits; por otro, aporta una medicion de calidad objetiva (KL medio de 0,09391 frente a bf16 sobre 16 216 posiciones) que permite comparar la cuantizacion BFP4 con la referencia Q4_K_M de llama.cpp (KL 0,07629). La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base ibm-granite/granite-4.2-30b); pesos empaquetados para NPU Tensix |
| Parametros totales | 29.276.770.304 (29,28 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion y MLP; resto en bf16; carpeta `bfp4/` |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con metadatos `quant4.json`; empaquetado Tensix (ttnn) |
| Tamano empaquetado | 17,651 GB (bfp4) frente a 58,55 GB (bf16) y 17,721 GB (Q4_K_M) |
| Libreria | transformers (carga en bf16 para uso fuera de Tensix) |
| Modelo base | ibm-granite/granite-4.2-30b |
| Hardware objetivo | Tenstorrent Wormhole y Blackhole (Tensix) |
| Fecha de publicacion | 2026-11-12 (actualizado 2026-12-04) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,28 mil millones de parametros. La publicacion de Xylolabs no reentrena el modelo: aplica un proceso de cuantizacion post-entrenamiento (el repositorio de codigo se denomina tensix-bfp-gptq, lo que sugiere una variante de GPTQ adaptada al formato de bloque) y empaqueta los pesos resultantes en el formato nativo de las NPU Tensix mediante ttnn. Las matrices de las proyecciones de atencion y de las capas MLP se almacenan en bfloat4_b, un formato de coma flotante por bloques con exponente compartido por bloque y mantisa de 4 bits; el resto de tensores (embeddings, normalizaciones, cabezas) se conserva en bf16.

La validacion de calidad se realiza mediante divergencia KL frente al modelo en bf16, calculada sobre 16 216 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como aplicando la plantilla de chat. El KL medio obtenido es 0,09391, frente a 0,07629 de la cuantizacion Q4_K_M de llama.cpp tomada como referencia, con un limite de aceptacion fijado en 1,5 veces el KL de dicha referencia. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar las matrices y verificar el round-trip de los valores empaquetados en el dispositivo. No se detallan en la informacion disponible los datos de entrenamiento originales del modelo base (numero de tokens, composicion del corpus, fases de RLHF o DPO).

## Capacidades

- Generacion de texto en doce idiomas, con especial cobertura de ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino.
- Razonamiento y respuesta conversacional multi-turno mediante plantilla de chat (el ejemplo de la model card usa `apply_chat_template` con `add_generation_prompt`).
- Inferencia en hardware Tensix (Wormhole, Blackhole) con pesos BFP4 empaquetados y verificacion de integridad bit a bit tras el empaquetado.
- Carga y ejecucion en GPUs convencionales mediante transformers, ya que los pesos pueden cargarse en bfloat16 con `device_map="auto"`.
- Capacidades especificas del modelo base (codigo, matematicas, tool calling, agentes) no estan documentadas en la informacion proporcionada para esta cuantizacion; deben consultarse en la model card de ibm-granite/granite-4.2-30b.

## Casos de uso

- Despliegue en appliances con NPU Tenstorrent: el formato BFP4 y los scripts de empaquetado permiten cargar un modelo de 29 000 millones de parametros en Wormhole o Blackhole con un peso de 17,65 GB, reduciendo la presion sobre la memoria DRAM del acelerador frente a los 58,55 GB en bf16.
- Servicio de generacion de texto multilingue en produccion: la cobertura de doce idiomas permite atender consultas en espanol, aleman, frances, japones o arabe con un unico modelo, usando la plantilla de chat incluida.
- Evaluacion de cuantizaciones de 4 bits: el KL medio publicado (0,09391) y la comparacion directa con Q4_K_M (0,07629) sirven como referencia para equipos que necesiten decidir entre formatos de bloque y formatos de escalado por grupo.
- Investigacion en formatos de coma flotante por bloques: los scripts `pack_tensix.py` y `verify_grid.py`, junto con el round-trip verificado en dispositivo, permiten reproducir y auditar el pipeline de empaquetado BFP4 sobre otras matrices.
- Prototipado en transformers antes de portar a Tensix: el mismo repositorio permite cargar los pesos en bf16 con `AutoModelForCausalLM` para validar prompts y plantillas en GPU y, despues, ejecutar la version empaquetada en la NPU.
- Fine-tuning o evaluacion downstream sobre el modelo base: al mantener la licencia Apache 2.0 y los tensores no cuantizados en bf16, el checkpoint puede reutilizarse como punto de partida en flujos que ya trabajen con granite-4.2-30b.

## Benchmarks y rendimiento

| Metrica | bfp4 (esta publicacion) | Q4_K_M (llama.cpp) | BF16 (base) |
|---|---|---|---|
| Tamano empaquetado (GB) | 17,651 | 17,721 | 58,55 |
| KL medio frente a BF16 | 0,09391 | 0,07629 | 0 (referencia) |
| Posiciones evaluadas | 16 216 | 16 216 | 16 216 |
| Corpus de evaluacion | WikiText-2 test + Wikipedia coreano, plano y con plantilla de chat | Idem | Idem |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica de calidad publicada es la divergencia KL descrita.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: aproximadamente 17,65 GB para los pesos BFP4 empaquetados, mas overhead de activaciones y cache KV; en la practica, la carga via transformers se realiza en bf16, lo que eleva el requisito a unos 58,55 GB si no se usa el formato empaquetado.
- GPU recomendadas para la ruta transformers en bf16: A100 80 GB, H100 80 GB o configuraciones multi-GPU con `device_map="auto"`. En GPUs de consumo de 24 GB no cabe en bf16 sin offloading o cuantizacion adicional.
- Hardware objetivo nativo: NPU Tenstorrent Wormhole y Blackhole, con el stack tt-metal/ttnn; el empaquetado BFP4 esta pensado para estas tarjetas.
- Opciones de despliegue: transformers (carga bf16), ttnn (ejecucion en Tensix), scripts `pack_tensix.py` y `verify_grid.py`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-30b-Tensix-BFP4 | 29,28 mil M | No disponible | BFP4 empaquetado, 17,651 GB | Apache 2.0 | Hugging Face |
| ibm-granite/granite-4.2-30b (BF16) | 29,28 mil M | No disponible | bf16, 58,55 GB | Apache 2.0 | Hugging Face |
| granite-4.2-30b Q4_K_M (llama.cpp) | 29,28 mil M | No disponible | GGUF Q4_K_M, 17,721 GB | Apache 2.0 | Distribucion via llama.cpp |

La comparativa se limita al mismo modelo base en distintos formatos, ya que la informacion disponible no incluye modelos alternativos de otros autores con los que contrastar parametros, contexto o rendimiento. El dato diferencial es el KL medio: 0,09391 para BFP4 frente a 0,07629 para Q4_K_M, con tamanos empaquetados practicamente identicos (17,651 GB frente a 17,721 GB).

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible frente a bf16 (KL medio 0,09391); en tareas sensibles a la precision, como generacion de codigo o matematicas, conviene validar la salida antes de desplegar en produccion.
- El formato esta disenado para NPU Tensix; fuera de ese hardware, la ruta practica es cargar los pesos en bf16, lo que anula la ventaja de tamano y eleva el requisito de memoria a unos 58,55 GB.
- No se documentan en la informacion disponible los sesgos conocidos del modelo base, su tasa de alucinacion ni sus limitaciones por idioma mas alla de la lista de doce lenguas soportadas.
- La longitud de contexto no se especifica en la informacion proporcionada; debe consultarse en la model card de ibm-granite/granite-4.2-30b antes de disenar flujos con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero se mantienen las obligaciones de atribucion del modelo base y del aviso NOTICE incluido en el repositorio.
- El repositorio se renombro el 2026-11-27 desde granite-4.2-30b-Tenstorrent-Tensix-BFP4 y los archivos se movieron a `bfp4/`; los scripts y rutas de versiones anteriores pueden fallar.
- El numero de descargas (166) y de likes (0) es bajo, por lo que la validacion comunitaria del formato es todavia limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-Tensix-BFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia del repositorio: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix/blob/main/LICENSE
