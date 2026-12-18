# staccs/Qwen3.5-9B-Ablit-Qwencoin-GGUF

## Resumen

staccs/Qwen3.5-9B-Ablit-Qwencoin-GGUF es un repositorio de cuantizaciones GGUF derivado de DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF, un modelo de la familia Qwen 3.5 de 9.000 millones de parametros que ha sido sometido a un proceso de "abliteration" (eliminacion de los mecanismos de rechazo del modelo) por parte de DavidAU. El autor del repositorio, staccs, publica cuatro cuantizaciones (IQ4_NL, Q4_K_M, Q6_K y Q8_0) destinadas a ejecutarse en llama.cpp con backends HIP, Vulkan y Metal.

El repositorio se presenta explicitamente como un "open bake" en estado inacabado: la propia model card indica que la construccion del circuito Qwencoin no ha superado las pruebas de verificacion (gate) y que no se ha generado ningun token a partir de los checkpoints. La model card documenta que el cargador estandar de transformers no reconoce la arquitectura `Qwen35ForCausalLM`, que no existe plantilla de chat upstream y que el checkpoint no contiene un mapa de pesos valido. Se trata, por tanto, de un artefacto experimental y no verificado, no de un modelo listo para produccion.

Su relevancia es limitada y de nicho: interesa a quienes experimentan con modelos abliterated sin censura en entornos locales, y como caso de estudio de un repositorio cuyo propio autor reconoce que las afirmaciones previas sobre circuitos integrados en los pesos han sido retiradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen35ForCausalLM (model_type: qwen35); familia Qwen 3.5, transformer causal con MTP (multi-token prediction) segun las etiquetas del repo |
| Parametros totales | 9B (segun el nombre del modelo; el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL (6,29 GiB de pesos), Q4_K_M (6,50 GiB), Q6_K (8,16 GiB), Q8_0 (10,00 GiB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria gguf, llama.cpp) |

Tamano total del repositorio: 37,2 GB. Incluye un fichero `model-qwencoin-circuits.safetensors` que, segun la model card, ningun manifiesto cubre y que el runtime GGUF no lee.

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen35ForCausalLM` (model_type `qwen35`), dentro de la familia Qwen 3.5, con etiquetas que apuntan a soporte de MTP (multi-token prediction) y a un pipeline `image-text-to-text`. No obstante, la model card advierte de que la clase `Qwen35ForCausalLM` no existe en transformers, de que no hay plantilla de chat upstream ni slot nativo de herramientas, y de que el checkpoint preparado carece de mapa de pesos, por lo que no se ha producido ninguna inferencia valida.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El modelo base ha sido sometido a abliteration por DavidAU (etiqueta "Heretic uncensored base"), un proceso que modifica los pesos para suprimir la tendencia del modelo a rechazar peticiones. El autor del repositorio indica que la construccion de circuitos (SHA-256, QWork/1, Leanify/1) esta pendiente y que las afirmaciones anteriores al respecto se han retirado para este commit.

## Capacidades

- Generacion de texto conversacional en ingles, segun el pipeline declarado.
- Capacidad multimodal declarada (`image-text-to-text`), aunque no hay evidencia de que funcione en este commit.
- Soporte de MTP (multi-token prediction) por etiqueta del repositorio, no verificado.
- Comportamiento sin censura (abliterated/uncensored) por construccion del modelo base.
- Tool calling: no disponible; la model card indica que no hay slot de herramientas nativo ni plantilla de chat.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingues: limitadas a ingles.

## Casos de uso

- Experimentacion local con modelos sin censura: el modelo puede cargarse en llama.cpp con backends HIP, Vulkan o Metal para explorar respuestas sin filtros de rechazo, siempre que se asuma que el checkpoint actual no ha superado las pruebas de verificacion.
- Investigacion sobre abliteration: util como objeto de estudio de como se comporta un modelo Qwen 3.5 tras la modificacion de pesos por DavidAU, comparando con el modelo original.
- Evaluacion de cuantizaciones GGUF: los cuatro niveles (IQ4_NL a Q8_0) permiten medir el compromiso entre calidad y memoria en un modelo de 9B, con tamanos de 6,29 a 10,00 GiB.
- Pruebas de despliegue en hardware consumer: las cuantizaciones caben en GPU de 24 GB y en equipos con 36 GB o 128 GB (Strix Halo), segun la tabla de la model card.
- Analisis de seguridad de artefactos: el repositorio documenta un "gate" de verificacion fallido y puede usarse como ejemplo de auditoria de model cards y claims no respaldados.
- Desarrollo de pipelines con llama.cpp: sirve para probar la integracion de un modelo de la familia Qwen 3.5 en runtime stock, aunque el estado del cargador es incierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun la tabla de la model card): IQ4_NL 6,54 GiB totales, Q4_K_M 6,75 GiB, Q6_K 8,41 GiB, Q8_0 10,25 GiB.
- GPU recomendadas: la model card indica compatibilidad con GPU de 24 GB, 36 GB y 128 GB (Strix Halo); no especifica modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer de 24 GB (por ejemplo, RTX 4090) con cualquiera de las cuatro cuantizaciones.
- Opciones de despliegue: llama.cpp con backends HIP, Vulkan y Metal. TensorFold (ROCm, MLX, MPS) esta anunciado pero pendiente (PRs abiertos, sin tokens generados).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Qwen3.5-9B-Ablit-Qwencoin-GGUF | 9B (no verificado) | no disponible | sin benchmarks | apache-2.0 | GGUF en HF |
| DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF | 9B | no disponible | no disponible | no disponible | GGUF en HF (modelo base) |
| Qwen 3.5 9B original | 9B | no disponible | no disponible | no disponible | no disponible en la informacion |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor retira las afirmaciones previas sobre circuitos integrados en los pesos; el repositorio esta en estado "open bake" y no ha superado el gate de verificacion.
- `Qwen35ForCausalLM` no existe en transformers: el cargador estandar falla.
- El checkpoint preparado no tiene mapa de pesos; no se ha generado ningun token a partir de el.
- No hay plantilla de chat ni slot de herramientas nativo upstream.
- El fichero `model-qwencoin-circuits.safetensors` no esta cubierto por ningun manifiesto y el runtime GGUF no lo lee.
- Modelo abliterated: comportamiento sin censura, con riesgo de generar contenido inapropiado o danoso; no apto para aplicaciones orientadas al publico sin capas de moderacion.
- Solo ingles.
- Riesgo de alucinacion no evaluado; sin benchmarks publicados.
- Licencia apache-2.0 declarada, pero el modelo base es una modificacion de terceros (DavidAU) cuyos terminos no se detallan en la informacion disponible.
- El recuento de parametros no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.5-9B-Ablit-Qwencoin-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- Pull requests de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- FullStacc Radio: https://fullstacc.fun
- Los resultados de busqueda web encontrados corresponden a un juego de cartas llamado STACCS (boardgamegeek.com, sticcy.cc, amazon) y no guardan relacion con este modelo.
