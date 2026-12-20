# open-sci/open-sci-ref-v0.02-1.7b-mixturevitae-noinstruct-ftrest-300B-4096-DPO-Tulu3-decontaminated

## Resumen

open-sci-ref-v0.02-1.7b-mixturevitae-noinstruct-ftrest-300B-4096-DPO-Tulu3-decontaminated es un modelo de lenguaje de 1.714.377.728 parametros (aproximadamente 1,7B) desarrollado por open-sci, distribuido en Hugging Face bajo el pipeline de text-generation. Se trata de un checkpoint ajustado mediante DPO (Direct Preference Optimization) con el conjunto de preferencias Tulu3 decontaminado, construido sobre un modelo base MixtureVitae de 300B tokens entrenado sin el subconjunto de instrucciones y razonamiento (arm "noinstruct") y con los shards de texto formateado reincorporados.

El modelo forma parte de la familia open-sci-ref v0.02 y su proposito principal es servir como referencia reproducible para experimentos de alineamiento: la model card documenta con detalle la receta de entrenamiento (TRL DPO, 272.585 pares de preferencia, 1 epoca, perdida sigmoide con beta 5, learning rate 5e-7, longitud maxima 2.048 tokens, batch efectivo 128, semilla 42) y sustituye a un checkpoint previo de la misma rama alojado en otra cuenta. Es relevante ahora porque permite comparar el efecto del DPO sobre un base "noinstruct" frente a variantes SFT, y porque la decontaminacion del conjunto de preferencias reduce el riesgo de fuga de benchmarks en evaluaciones posteriores.

El contexto de entrenamiento declarado es de 2.048 tokens (no se especifica la longitud de contexto nativa del modelo base). No se dispone de informacion sobre arquitectura interna, licencia ni idiomas soportados en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia open-sci-ref v0.02, transformer; detalles no publicados) |
| Parametros totales | 1.714.377.728 (aprox. 1,7B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 2.048 tokens en entrenamiento DPO; contexto nativo no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repo: 3,4 GB) |
| Libreria | transformers (custom_code) |
| Pipeline | text-generation |
| Tags | transformers, safetensors, opensci, text-generation, open-sci-ref, mixturevitae, trl, dpo, conversational, custom_code, region:us |
| Fecha de creacion | 2026-12-19 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de atencion, capas, dimensiones, tokenizador ni funcion de activacion). Los metadatos indican que requiere `custom_code` en transformers, lo que sugiere una implementacion de modelo no estandar respecto a las clases nativas de la libreria. El modelo pertenece a la familia open-sci-ref v0.02 y se apoya en un base MixtureVitae de 300B tokens entrenado en la rama "noinstruct" (sin el subconjunto de instrucciones y razonamiento), con los shards de texto formateado anadidos de vuelta.

El ajuste se realizo con TRL DPO siguiendo el script `scripts/dpo.py` de alignment-handbook sobre el conjunto `ali-elganzory/llama-3.1-tulu-3-8b-preference-mixture-decontaminated`, que contiene 272.585 pares de preferencia decontaminados. Hiperparametros: 1 epoca, perdida sigmoide con beta 5, learning rate 5e-7 con decaimiento lineal y 10% de warmup, longitud maxima 2.048 tokens, batch efectivo 128 y semilla 42. El entrenamiento se ejecuto en 32 GH200 sobre JUPITER (8 nodos), con batch 4 por GPU sin acumulacion, DeepSpeed ZeRO-3 y atencion `sdpa` (sin build de flash-attn para aarch64), usando TRL 0.27.1 y transformers 4.57.6. Se completaron 2.130 pasos; la perdida por paso sigue de cerca a la del run original (2,699 frente a 2,599 en el primer 5% de pasos; 2,830 frente a 2,805 en el ultimo 10%). El run se interrumpio en el paso 1.205 por un fallo de GPU ("CUDA error: invalid program counter") y se reanudo desde el checkpoint del paso 1.200 en otros nodos. El checkpoint DPO se construye sobre el SFT previo de la misma rama: `open-sci/open-sci-ref-v0.02-1.7b-mixturevitae-noinstruct-ftrest-300B-4096-SFT-Tulu3-decontaminated`.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y el ajuste DPO sobre preferencias Tulu3 indican optimizacion para respuestas alineadas con preferencias humanas en formato de dialogo.
- Razonamiento y matematicas: no hay evidencia publicada en la informacion disponible; el base excluye explicitamente el subconjunto de instrucciones y razonamiento ("noinstruct"), por lo que no se debe asumir capacidad de razonamiento reforzada.
- Generacion de codigo: no disponible en la documentacion; no se declara soporte especifico.
- Tool calling / function calling: no disponible; no se menciona en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se enumeran idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el pipeline es exclusivamente text-generation.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Investigacion en alineamiento y DPO: el modelo sirve como punto de referencia reproducible para estudiar el efecto del DPO sobre un base "noinstruct" frente a variantes SFT, gracias a que la receta, hiperparametros, perdidas por paso y hardware estan documentados.
- Evaluacion de decontaminacion de conjuntos de preferencia: al entrenarse sobre el mixto Tulu3 decontaminado, es adecuado para medir cuanto del rendimiento en benchmarks proviene de fuga de datos frente a capacidad real.
- Generacion de texto conversacional en entornos de investigacion: con 1,7B de parametros y pesos safetensors, puede desplegarse en una unica GPU consumer para prototipos de dialogo de un solo turno o multi-turno corto (hasta 2.048 tokens).
- Baseline para comparativas de modelos pequenos: util como linea base de 1,7B en estudios que comparen tecnicas de post-entrenamiento (SFT, DPO, RLHF) manteniendo el mismo base MixtureVitae.
- Reproduccion de experimentos de scaling de datos: al estar entrenado sobre 300B tokens de MixtureVitae, permite analizar el impacto del volumen y composicion del dataset en modelos de menos de 2B.
- Filtrado o puntuacion de preferencias: el checkpoint DPO puede usarse para generar respuestas candidatas que luego se evaluan con recompensas o modelos de preferencia en pipelines de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,714.377.728 parametros en fp16/bf16, los pesos ocupan aproximadamente 3,4 GB (coincide con el tamano del repo); a 8 bits, unos 1,7 GB; a 4 bits, unos 0,9 GB. La VRAM total debe sumar el cache KV para 2.048 tokens de contexto, que no se puede calcular sin conocer el numero de capas y cabezas.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bf16; el entrenamiento se realizo en 32 GH200 con DeepSpeed ZeRO-3, pero la inferencia es viable en GPUs mucho menores.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares con al menos 6 GB de VRAM en bf16 (o menos con cuantizacion, aunque no se publican cuantizaciones oficiales).
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere `custom_code`); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la documentacion y dependen de que exista soporte para la implementacion custom del modelo.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada. La comparativa se limita a los checkpoints de la misma familia open-sci-ref v0.02 mencionados en la model card.

| Modelo | Parametros | Contexto | Etapa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| open-sci-ref-v0.02-1.7b-...-DPO-Tulu3-decontaminated (este) | 1,7B | 2.048 (entrenamiento) | DPO sobre SFT | no disponible | Hugging Face, 0 descargas |
| open-sci-ref-v0.02-1.7b-...-SFT-Tulu3-decontaminated | no disponible (misma familia) | no disponible | SFT | no disponible | Hugging Face |
| ali-elganzory/open-sci-ref-v0.02-1.7b-...-DPO-Tulu3-decontaminated | no disponible (misma familia) | no disponible | DPO (version previa) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre preferencias Tulu3 derivadas de datos web, es esperable heredar sesgos del corpus, pero no hay analisis publicado.
- Riesgo de alucinacion: no evaluado; al tratarse de un base "noinstruct" sin subconjunto de razonamiento, la fiabilidad factual puede ser limitada y no hay benchmarks que la cuantifiquen.
- Limitaciones de contexto o idioma: el entrenamiento DPO usa 2.048 tokens como longitud maxima; el contexto nativo del base no se documenta. No se declaran idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- Restricciones de licencia: la licencia no esta disponible en los metadatos ni en la model card; no se debe asumir uso comercial permitido sin verificarlo con el autor.
- Caveat de produccion: el modelo requiere `custom_code` en transformers, lo que implica ejecutar codigo remoto y puede no ser compatible con servidores de inferencia estandar (vLLM, TGI) sin adaptaciones. Ademas, el checkpoint tiene 0 descargas y 0 likes, y la model card no incluye evaluaciones; no hay evidencia de calidad en produccion.
- El checkpoint sustituye a una version previa de otra cuenta (`ali-elganzory`), lo que puede generar confusion si se referencian ambos en pipelines.
- El run de entrenamiento sufrio una interrupcion por fallo de GPU y se reanudo desde checkpoint; la perdida final difiere ligeramente del run original (2,830 frente a 2,805 en el ultimo 10% de pasos), lo que puede introducir diferencias menores respecto al modelo de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-sci/open-sci-ref-v0.02-1.7b-mixturevitae-noinstruct-ftrest-300B-4096-DPO-Tulu3-decontaminated
- Checkpoint SFT base: https://huggingface.co/open-sci/open-sci-ref-v0.02-1.7b-mixturevitae-noinstruct-ftrest-300B-4096-SFT-Tulu3-decontaminated
- Checkpoint DPO previo (sustituido): https://huggingface.co/ali-elganzory/open-sci-ref-v0.02-1.7b-mixturevitae-noinstruct-300B-4096-DPO-Tulu3-decontaminated
- Conjunto de preferencias: `ali-elganzory/llama-3.1-tulu-3-8b-preference-mixture-decontaminated` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Repositorio de la receta: `config.yaml` en el propio repositorio del modelo; script `scripts/dpo.py` de alignment-handbook (referenciado en la model card)
- No se han encontrado enlaces adicionales relevantes en la busqueda web proporcionada.
