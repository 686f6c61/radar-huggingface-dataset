# qda-lab/QDA-Qwen3.6-35B-A3B-W4A16-SGLang

## Resumen

QDA-Qwen3.6-35B-A3B-W4A16-SGLang es un checkpoint cuantizado a 4 bits del modelo Qwen/Qwen3.6-35B-A3B, publicado por el laboratorio qda-lab. Se trata de una variante empaquetada en formato AWQ (W4A16) especificamente adaptada para que SGLang pueda cargarla sin modificaciones, manteniendo los pesos de 4 bits con puntos cero y escalas en BF16 agrupados en bloques de 128. Las activaciones permanecen en 16 bits.

El modelo base es un transformer de tipo Mixture-of-Experts (la arquitectura declarada es `qwen3_5_moe`) con 35.951.822.704 parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun la nomenclatura A3B del identificador. El repositorio ocupa 22,3 GB en safetensors, lo que refleja la reduccion propia de la cuantizacion a 4 bits frente a los pesos originales en BF16.

La relevancia de esta publicacion es doble: por un lado, demuestra el flujo de trabajo del metodo QDA (Closed-Loop LLM Quantization Design with Agents), descrito en el paper arXiv:2611.23388, que automatiza el diseno de esquemas de cuantizacion mediante agentes; por otro, ofrece una via practica de desplegar un MoE de 35B en hardware mas modesto usando SGLang como motor de inferencia. El empaquetado es una conversion de formato, no una recuantizacion: cada peso dequantizado es identico al del checkpoint fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (`qwen3_5_moe`) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | ~3.000 millones (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos INT4 con puntos cero, grupos de 128; activaciones BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en layout AWQ, compatible con SGLang |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura transformer con capas de mezcla de expertos: de los 35.951 millones de parametros totales, solo unos 3.000 millones se activan por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion propia de un modelo denso de mayor tamano. El checkpoint aqui descrito no introduce cambios arquitectonicos: es una conversion de formato de los pesos cuantizados.

El proceso de cuantizacion se enmarca en el metodo QDA (Closed-Loop LLM Quantization Design with Agents), documentado en el paper arXiv:2611.23388 de Li, Zhao, Han y Zhu. QDA plantea el diseno del esquema de cuantizacion como un bucle cerrado guiado por agentes, que ajustan iterativamente la configuracion (bits, granularidad de grupo, tratamiento de puntos cero) evaluando el impacto en calidad. El resultado es un esquema W4A16 con grupos de 128 y puntos cero, con escalas en BF16. El repositorio SGLang se genera repaquetando los mismos codigos de 4 bits del checkpoint W4A16 original, sin recuantizar ni redondear, mediante el script `repack_sglang.py` publicado por el autor. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado `text-generation` y la etiqueta `conversational`.
- Razonamiento y resolucion de tareas complejas, heredadas del modelo base Qwen3.6-35B-A3B (no se detallan capacidades especificas en la informacion disponible).
- Capacidad de mezcla de expertos con activacion dispersa (~3B parametros activos por token), lo que permite throughput alto con calidad de modelo de 35B.
- Compatibilidad nativa con SGLang 0.5.23 o superior para servir el modelo con pesos AWQ INT4 y escalas BF16.
- Soporte de tool calling, agentes, vision o modo thinking: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible; la model card no declara lista de idiomas.

## Casos de uso

- Despliegue de un MoE de 35B en infraestructura con VRAM limitada: gracias a la cuantizacion W4A16 y a la activacion dispersa, el modelo puede servirse en GPUs de 24-48 GB, algo inviable con los pesos BF16 originales.
- Servicio de chat conversacional de alta concurrencia: SGLang ofrece gestion eficiente de KV cache y batching continuo, adecuado para atender muchas sesiones simultaneas con un modelo de calidad 35B.
- Backend de asistentes para desarrollo de software: el modelo base Qwen3.6 esta orientado a generacion de codigo, y esta variante permite integrarlo en pipelines internos con coste de inferencia reducido.
- Prototipado e investigacion en cuantizacion: el repositorio sirve como referencia reproducible del flujo QDA, con script de repaquetado y paper asociado, para estudiar el impacto de W4A16 en un MoE de gran tamano.
- Evaluacion comparativa de motores de inferencia: al existir una variante equivalente para vLLM, permite medir latencia y throughput de SGLang frente a vLLM sobre los mismos pesos.
- Razonamiento por lotes en entornos con presupuesto de GPU ajustado: tareas de clasificacion, resumen o extraccion sobre grandes volumenes de texto donde el coste por token es determinante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 22,3 GB en safetensors; con overhead de runtime y KV cache, se estima un minimo practico de 24-32 GB de VRAM para contexto corto, y 40-80 GB para contextos largos o alta concurrencia (estimacion propia, no confirmada por el autor).
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB o RTX 6000 Ada 48 GB para produccion; RTX 4090 24 GB puede ser suficiente para inferencia con contexto limitado y batch pequeno.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizacion W4A16 y contextos moderados; en GPUs de 16 GB no es viable con este checkpoint.
- Opciones de despliegue: SGLang (soporte nativo, probado con 0.5.23); para vLLM debe usarse el checkpoint hermano qda-lab/QDA-Qwen3.6-35B-A3B-W4A16. No se declara soporte para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|---|
| QDA-Qwen3.6-35B-A3B-W4A16-SGLang | 35,95B | ~3B | no disponible | W4A16 (AWQ) | Apache 2.0 | SGLang |
| QDA-Qwen3.6-35B-A3B-W4A16 | 35,95B | ~3B | no disponible | W4A16 | Apache 2.0 | vLLM |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B | ~3B | no disponible | BF16 | Apache 2.0 | SGLang, vLLM, TGI |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion disponible no incluye datos de rendimiento ni especificaciones de modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de precision frente al modelo base en BF16; el autor no publica evaluaciones de degradacion de calidad.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- No se declara lista de idiomas soportados; el rendimiento multilingue es desconocido.
- La longitud de contexto no esta especificada en la informacion disponible, lo que dificulta dimensionar el KV cache en produccion.
- El checkpoint esta empaquetado especificamente para SGLang; usarlo con vLLM requiere el repositorio hermano, y no hay soporte declarado para llama.cpp u Ollama.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial; el texto de la licencia se copia sin cambios desde Qwen/Qwen3.6-35B-A3B.
- El modelo tiene solo 178 descargas y 0 likes en el momento de la ficha, por lo que la validacion comunitaria es practicamente nula.
- No se dispone de informacion sobre sesgos conocidos del modelo base ni sobre evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/qda-lab/QDA-Qwen3.6-35B-A3B-W4A16-SGLang
- Checkpoint hermano para vLLM: https://huggingface.co/qda-lab/QDA-Qwen3.6-35B-A3B-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Paper QDA: https://arxiv.org/abs/2611.23388
- Script de repaquetado: https://huggingface.co/datasets/qda-lab/qda-recipe-inputs/blob/main/QDA-Qwen3.6-35B-A3B-W4A16/repack_sglang.py
