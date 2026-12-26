# PGRG/Qwen3-8B-FinQA-AttnGr-FFNGr-step150

## Resumen

Qwen3-8B-FinQA-AttnGr-FFNGr-step150 es un punto de control derivado de Qwen3-8B que publica el usuario PGRG en Hugging Face. No se trata de un modelo entrenado de forma independiente: segun la model card, se ha ensamblado copiando tensores completos en BF16 desde otros checkpoints publicos, por lo que debe entenderse como una pieza de analisis y no como un modelo final listo para produccion.

La construccion hibrida mezcla las proyecciones de atencion (Q, K, V, O y las normas Q/K) y las proyecciones de la red feed-forward (gate, up y down) de PGRG/Qwen3-8B-FinQA-Gr-step150 (commit 49dbc91), mientras que las embeddings, las layer norms, la LM head, el tokenizer y la configuracion provienen de Qwen/Qwen3-8B (commit b968826). El modelo base es, por tanto, Qwen3-8B, con aproximadamente 8.190 millones de parametros.

Su relevancia es metodologica: permite estudios de atribucion de modulos (module attribution) al aislar el efecto de pesos de atencion y FFN procedentes de un fine-tune concreto frente a los pesos originales de embeddings y cabecera. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), con pesos de atencion y FFN ensamblados desde checkpoints distintos |
| Parametros totales | 8.190.735.360 (8,19 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; los pesos publicados se ensamblan en BF16 (repo de 16,4 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-8B: un transformer decoder-only con 8,19 mil millones de parametros. Lo distintivo es su proceso de construccion. Segun la model card, los tensores de atencion (proyecciones Q, K, V y O, ademas de las normas Q/K) y los tensores FFN (proyecciones gate, up y down) se copian integramente desde el checkpoint PGRG/Qwen3-8B-FinQA-Gr-step150 en el commit 49dbc911821e3878ca258674559ccf9c12214eff. Las embeddings, las layer norms y la LM head, junto con el tokenizer y la configuracion, se copian desde Qwen/Qwen3-8B en el commit b968826d9c46dd6066d109eabc6255188de91218.

El autor indica explicitamente que el modelo "no fue entrenado como un modelo separado" y que su proposito es el estudio de atribucion de modulos. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO aplicadas a este checkpoint concreto. El sufijo "step150" sugiere que los tensores de atencion y FFN provienen de un paso 150 de un proceso de fine-tune del checkpoint referenciado, aunque ese detalle no se aclara en la informacion disponible.

## Capacidades

- Generacion de texto conversacional, heredada de la cabecera y del tokenizer de Qwen3-8B.
- Hereda la configuracion de Qwen3-8B, por lo que se espera compatibilidad con las capacidades habituales del modelo base (razonamiento, codigo y matematicas), aunque no se documentan evaluaciones especificas para este ensamblaje.
- Soporte de tool calling y function calling: no verificado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no verificado.
- Capacidades multilingues: no disponible.
- Capacidad especial: el checkpoint esta disenado para experimentos de atribucion de modulos, no para uso conversacional directo.

## Casos de uso

- Estudios de atribucion de modulos: el modelo permite medir cuanto del comportamiento de un fine-tune concreto (FinQA-AttnGr-FFNGr) depende de los pesos de atencion y FFN frente a las embeddings y la cabecera originales, comparando sus salidas con Qwen3-8B y con PGRG/Qwen3-8B-FinQA-Gr-step150.
- Analisis de ablaciones de atencion frente a FFN: al mantener fijas las embeddings y la LM head de Qwen3-8B, se puede aislar el efecto de las proyecciones Q/K/V/O y gate/up/down en tareas de razonamiento o QA financiero (FinQA) que motivaron el fine-tune de origen.
- Investigacion de interpretabilidad: util como referencia controlada en estudios que comparan checkpoints ensamblados por modulos (model stitching, grafting de tensores) con modelos entrenados de forma end-to-end.
- Evaluacion de reproducibilidad: al documentar los commits exactos (49dbc91 y b968826), sirve para replicar experimentos de mezcla de pesos en entornos de investigacion con transformers.
- Docencia y formacion: ejemplo practico de como combinar tensores de dos checkpoints con el mismo shape para estudiar el impacto de los pesos en la salida del modelo.
- Validacion de infraestructura de despliegue: al tener el mismo formato y tamano que Qwen3-8B, permite probar cargas en transformers, TGI o endpoints compatibles antes de pasar a un checkpoint final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta evaluaciones de MMLU, HumanEval, GSM8K ni de tareas FinQA para este checkpoint ensamblado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 16 GB solo para pesos, mas overhead de activaciones y KV cache, por lo que se recomiendan 24 GB o mas en BF16.
- En cuantizaciones de 8 bits o 4 bits (no incluidas en el repo, habria que generarlas con herramientas como llama.cpp o bitsandbytes) se podria reducir el peso a unos 8 GB u 4-5 GB respectivamente.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090/4080 para cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en BF16 con contexto limitado, o en GPUs de 16 GB o menos si se cuantiza.
- Opciones de despliegue: transformers (libreria declarada), TGI (tag text-generation-inference), endpoints compatibles. vLLM, llama.cpp u Ollama no estan documentados para este checkpoint, aunque al compartir arquitectura con Qwen3-8B serian tecnicamente plausibles si se convierten los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGRG/Qwen3-8B-FinQA-AttnGr-FFNGr-step150 | 8,19 B | No disponible | Ensamblaje para atribucion de modulos | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| PGRG/Qwen3-8B-FinQA-Gr-step150 | No disponible | No disponible | Checkpoint fuente de atencion y FFN | No disponible en la informacion | Hugging Face (commit 49dbc91) |
| Qwen/Qwen3-8B | 8,19 B | No disponible en la informacion | Modelo base conversacional y de razonamiento | Apache 2.0 | Hugging Face (ampliamente usado) |

## Limitaciones y advertencias

- No es un modelo entrenado de forma independiente: el autor advierte que se ensamblo copiando tensores, por lo que su comportamiento puede degradarse respecto a cualquiera de los dos checkpoints de origen.
- No esta pensado para uso en produccion ni para tareas conversacionales reales; su proposito es el estudio de atribucion de modulos.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion proporcionada.
- Longitud de contexto e idiomas: no disponibles en la ficha de Hugging Face; no se debe asumir ningun limite concreto sin consultar la configuracion del repo.
- No hay resultados de benchmarks que respalden el rendimiento en FinQA ni en tareas generales.
- Licencia Apache 2.0: permite uso comercial siempre que se respeten las condiciones de la licencia, pero la procedencia mixta de tensores hace recomendable verificar tambien las condiciones de los checkpoints de origen.
- El repositorio no registra descargas ni likes, y se creo el 2026-12-26, por lo que no existe validacion comunitaria.
- Caveat para produccion: antes de cualquier uso, conviene comparar sus salidas con Qwen3-8B y con PGRG/Qwen3-8B-FinQA-Gr-step150 para detectar posibles incoherencias por el emparejamiento de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-FinQA-AttnGr-FFNGr-step150
- Checkpoint fuente de atencion y FFN: https://huggingface.co/PGRG/Qwen3-8B-FinQA-Gr-step150/tree/49dbc911821e3878ca258674559ccf9c12214eff
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
