# valentinenzeakor/flySmall-2509

## Resumen

flySmall-2509 es un ajuste fino (finetune) del modelo Mistral-Small-3.2-24B-Instruct-2506, publicado por el usuario valentinenzeakor en Hugging Face. Se distribuye con licencia Apache 2.0, aunque el repositorio esta marcado como de acceso restringido (gated), por lo que es necesario aceptar las condiciones en la plataforma antes de descargarlo. El modelo conserva la arquitectura Mistral 3 del modelo base y un total de 24.011.361.280 parametros segun los pesos en safetensors.

La relevancia de esta ficha es limitada: se trata de una publicacion con 2 descargas y 0 likes en el momento de la consulta, sin model card publica accesible ni resultados de benchmarks propios. La informacion disponible se reduce a los metadatos del repositorio (tags, idiomas, licencia, modelo base y tamano), por lo que muchos apartados de esta ficha se marcan explicitamente como "no disponible".

El modelo hereda del base Mistral-Small-3.2-24B-Instruct-2506 el soporte multilingue (24 idiomas declarados), la integracion con vLLM y el formato de pesos safetensors. No obstante, al no existir documentacion del proceso de ajuste, no es posible confirmar que capacidades del base se conservan intactas ni que tipo de especializacion se ha aplicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral 3, segun tag `mistral3`); detalles no disponibles |
| Parametros totales | 24.011.361.280 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el base Mistral-Small-3.2 soporta 128k, pero no se confirma en este finetune) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF en el repo) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria de inferencia | vLLM |
| Tokenizer | mistral-common |
| Acceso | restringido (gated) |
| Tamano del repositorio | 96,1 GB |

## Arquitectura y entrenamiento

El modelo es un finetune del Mistral-Small-3.2-24B-Instruct-2506, un transformer de la familia Mistral 3 con 24 mil millones de parametros. Los tags del repositorio confirman el uso de la arquitectura `mistral3` y del tokenizer `mistral-common`, y la presencia del tag `vllm` sugiere que los pesos estan preparados para servirse con esa libreria. El tag `arxiv:2506.10910` apunta a un paper asociado, presumiblemente el del modelo base, aunque no se dispone del contenido en la informacion proporcionada.

No hay informacion publica sobre el dataset de ajuste, el numero de tokens utilizados, la composicion de los datos, ni sobre si se aplicaron tecnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla de las que pueda aportar el modelo base. Cualquier afirmacion sobre el proceso de entrenamiento de este finetune concreto seria especulativa.

## Capacidades

- Generacion de texto en 24 idiomas declarados (incluido el castellano).
- Se asume herencia de las capacidades del base Mistral-Small-3.2-24B-Instruct-2506 (razonamiento, codigo, matematicas, tool calling), pero no hay documentacion que lo confirme para este finetune.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multimodales: no confirmadas (el base Mistral-Small-3.x es multimodal, pero no se verifica en este repo).
- Modo thinking: no disponible.

## Casos de uso

Dado que no hay model card ni benchmarks, los casos de uso se plantean como escenarios plausibles a validar por el equipo que adopte el modelo, no como garantias:

- Evaluacion comparativa de finetunes: usar el modelo como candidato en un banco de pruebas interno frente al base Mistral-Small-3.2-24B-Instruct-2506, midiendo si el ajuste mejora en el dominio objetivo sin degradar el resto de capacidades.
- Despliegue con vLLM en infraestructura propia: al estar etiquetado para vLLM y publicar safetensors, se puede servir mediante esa libreria en un nodo con GPU de clase A100/H100, con contexto largo si se confirma la ventana del base.
- Generacion de texto multilingue: el modelo declara 24 idiomas, lo que permite probarlo en tareas de traduccion o redaccion en castellano, frances, aleman, portugues, etc., previa validacion de calidad.
- Prototipado de asistentes conversacionales: con 24B de parametros y licencia Apache 2.0, es un candidato razonable para pruebas de concepto de chatbots internos, siempre que el acceso gated sea aceptado por la organizacion.
- Investigacion sobre ajuste fino: util como caso de estudio de como un finetune de un modelo grande se distribuye en Hugging Face (metadatos, licencia, gating) para analisis de reproducibilidad.
- Base para nuevos ajustes: al ser Apache 2.0 y safetensors, puede servir como punto de partida para experimentos de SFT/DPO adicionales, asumiendo el coste de inferencia de 24B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 48 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica se recomienda 80 GB por GPU para contextos largos.
- Cuantizacion a 8 bits: en torno a 24-26 GB de VRAM, viable en una RTX 4090 (24 GB) solo con contextos muy cortos o cuantizacion mas agresiva.
- Cuantizacion a 4 bits (si se generan pesos GGUF/AWQ, no incluidos en el repo): aproximadamente 13-15 GB, cabe en RTX 4090, RTX 3090 o similares.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16 sin cuantizar; multiples GPU para servir con paralelismo tensorial.
- Opciones de despliegue: vLLM (etiquetado oficialmente), y en teoria TGI o transformers; llama.cpp/Ollama requeririan conversion a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| flySmall-2509 | 24,0B | no disponible | Apache 2.0 | Gated | Finetune sin benchmarks publicos |
| Mistral-Small-3.2-24B-Instruct-2506 (base) | 24,0B | 128k (segun documentacion del base) | Apache 2.0 | Abierto | Modelo de referencia con benchmarks publicos |
| Mistral-Small-3.1-24B-Instruct | 24,0B | 128k | Apache 2.0 | Abierto | Version anterior del base |
| Gemma 2 27B Instruct | 27B | 8k | Gemma license | Abierto | Alternativa de tamano similar, licencia mas restrictiva |

La comparacion con el base es la mas relevante: flySmall-2509 no aporta informacion que permita afirmar mejoras sobre Mistral-Small-3.2-24B-Instruct-2506, por lo que en la practica el base sigue siendo la opcion por defecto salvo que se valide el finetune en el dominio concreto.

## Limitaciones y advertencias

- Ausencia total de model card: no hay documentacion sobre el proceso de ajuste, los datos usados ni las capacidades preservadas.
- Riesgo elevado de alucinacion y de degradacion respecto al base: un finetune sin evaluacion publica puede haber sufrido olvido catastrofico o sobreajuste al dataset de ajuste.
- Sesgos desconocidos: al no documentarse los datos de entrenamiento, no es posible evaluar sesgos de genero, raza, idioma o dominio.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face; puede complicar la automatizacion en CI/CD o el despliegue en entornos corporativos.
- Idiomas: aunque se declaran 24 idiomas, no hay evidencia de calidad por idioma; el castellano esta listado pero sin validacion publica.
- Licencia Apache 2.0: permite uso comercial, pero el adoptante asume toda la responsabilidad sobre la calidad y los sesgos del finetune.
- Repositorio de 96,1 GB: la descarga y el almacenamiento requieren planificacion de infraestructura.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ): el despliegue en consumer GPU requiere trabajo adicional de conversion.
- Popularidad practicamente nula (2 descargas, 0 likes): no hay comunidad que haya validado el modelo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/valentinenzeakor/flySmall-2509
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- Paper referenciado en tags: arxiv:2506.10910 (https://arxiv.org/abs/2506.10910)
- Libreria vLLM: https://github.com/vllm-project/vllm
- Tokenizer mistral-common: https://github.com/mistralai/mistral-common
