# xaitalk/esmfold-v1-mirror

## Resumen

ESMFold es un modelo de prediccion de estructura tridimensional de proteinas desarrollado originalmente por Meta AI (Facebook) y publicado en 2023 en la revista Science. El repositorio `xaitalk/esmfold-v1-mirror` no es un modelo nuevo, sino una copia espejo (mirror) del repositorio oficial `biohub/esmfold_v1` (antes `facebook/esmfold_v1`), mantenida por el usuario xaitalk como respaldo de disponibilidad. El autor declara que consulta primero el repositorio del publicador y recurre a esta copia solo si aquel falla, esperando obtener los mismos bytes.

El modelo resuelve el problema de la prediccion de estructura proteica a nivel atomico a partir de la secuencia de aminoacidos, usando un modelo de lenguaje proteico (ESM-2) como codificador y un modulo de plegamiento derivado de la arquitectura de Evoformer de AlphaFold2. Su relevancia radica en que predice estructuras con precision cercana a la experimental sin necesidad de alineamientos multiples de secuencias (MSA), lo que lo hace mucho mas rapido que AlphaFold2 en inferencia individual.

Al tratarse de un espejo byte a byte, todas las especificaciones tecnicas, licencia y citacion corresponden al publicador original. La model card de este repositorio no incluye detalles de arquitectura, numero de parametros ni datos de entrenamiento; esos datos deben consultarse en la documentacion del repositorio oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESM-2 (transformer de lenguaje proteico) como codificador + modulo de plegamiento tipo Evoformer (no disponible en detalle en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de proteinas; entrada en secuencia de aminoacidos) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (PyTorch, pesos en formato binario; no safetensors en este repo) |

## Arquitectura y entrenamiento

La model card del espejo no describe la arquitectura ni el proceso de entrenamiento. Por la publicacion citada (Lin et al., Science 2023) y el nombre del modelo, ESMFold combina un modelo de lenguaje proteico ESM-2 de gran escala con un cabezal de plegamiento que predice coordenadas atomicas, evitando la dependencia de MSA que caracteriza a AlphaFold2. El repositorio incluye `config.json`, `pytorch_model.bin`, `special_tokens_map.json`, `tokenizer_config.json` y `vocab.txt`, coherentes con un modelo ESM con tokenizador de secuencias proteicas.

No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo ajuste por RLHF/DPO (no aplicable en este dominio). Tampoco se detalla ninguna innovacion adicional mas alla de la prediccion end-to-end sin MSA.

## Capacidades

- Prediccion de estructura tridimensional de proteinas a nivel atomico a partir de la secuencia de aminoacidos.
- Inferencia rapida en comparacion con metodos dependientes de MSA (segun la publicacion citada).
- Procesamiento de secuencias proteicas mediante tokenizador especifico (vocabulario en `vocab.txt`).
- No soporta tool calling, function calling ni agentes multi-step.
- No tiene capacidades multilingues en el sentido de texto natural; su dominio es la biologia estructural.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prediccion de estructura de proteinas nuevas: dado un FASTA de secuencia, el modelo genera coordenadas 3D utiles para analisis estructural preliminar sin necesidad de MSA.
- Anotacion funcional de proteinas desconocidas: la estructura predicha permite inferir dominios y motivos funcionales en pipelines de genomica.
- Diseno de proteinas y mutagénesis: evaluar el impacto estructural de mutaciones puntuales comparando estructuras predichas.
- Cribado a gran escala: procesar lotes de secuencias para priorizar candidatos antes de caracterizacion experimental.
- Docencia y formacion: generar estructuras de ejemplo para practicas de biologia estructural.
- Respaldo de disponibilidad: usar este espejo como fallback cuando el repositorio oficial `biohub/esmfold_v1` no este accesible, garantizando los mismos bytes por SHA-256.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo no incluye metricas (TM-score, RMSD, perplexity, etc.); deben consultarse en la publicacion original (Lin et al., Science 2023) o en el repositorio oficial.

## Requisitos de hardware

- El repositorio ocupa 8,4 GB, lo que sugiere pesos de gran tamano; la VRAM necesaria para inferencia no esta documentada en la model card.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del checkpoint se espera necesitar GPU con memoria amplia (tipo A100/H100), pero no se confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser pesos PyTorch (`.bin`), se puede cargar con `transformers`/PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (y en general no aplican a modelos de plegamiento).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold (este espejo) | no disponible | no disponible | Prediccion de estructura sin MSA | MIT | Hugging Face (espejo) |
| AlphaFold2 | no disponible | no disponible | Prediccion con MSA | no disponible en esta ficha | Repositorio oficial DeepMind |
| OmegaFold | no disponible | no disponible | Prediccion sin MSA | no disponible en esta ficha | Repositorio oficial |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a categoria y enfoque.

## Limitaciones y advertencias

- Es un espejo no oficial: el autor indica que el repositorio autoritativo es `biohub/esmfold_v1`; cualquier actualizacion o correccion debe tomarse de alli.
- La model card no documenta sesgos, tasas de alucinacion estructural ni limites de longitud de secuencia; deben consultarse en el repositorio original.
- Licencia MIT segun el publicador; conviene verificar los terminos exactos en el repositorio oficial antes de uso comercial.
- Los pesos estan en `pytorch_model.bin` (no safetensors), lo que implica cargar con `torch.load` y las precauciones de seguridad asociadas.
- No es un modelo de lenguaje general: no debe usarse para generacion de texto, codigo ni conversacion.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta; su mantenimiento futuro no esta garantizado.

## Enlaces

- Repositorio espejo: https://huggingface.co/xaitalk/esmfold-v1-mirror
- Repositorio oficial (publicador): https://huggingface.co/biohub/esmfold_v1
- Publicacion: Lin, Z., Akin, H., Rao, R., et al. *Evolutionary-scale prediction of atomic-level protein structure with a language model.* Science 379(6637), pp. 1123-1130, 2023.
