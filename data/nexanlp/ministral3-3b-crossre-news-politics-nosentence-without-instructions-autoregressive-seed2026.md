# NexaNLP/ministral3-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed2026

## Resumen

NexaNLP/ministral3-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed2026 es un ajuste fino completo (full fine-tuning) del modelo Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly, especializado en la tarea CrossRE (extraccion de relaciones entre entidades) sobre el dominio de noticias y politica. Lo publica el usuario NexaNLP en Hugging Face con fecha de creacion 24 de diciembre de 2026.

El modelo parte de la familia Ministral 3 de 3B parametros (3.429.006.336 parametros segun metadatos del Hub) y se ha reentrenado sobre el dataset fahmidiqbal/crossre_without_instructions_news-politics en su variante without_instruction_ar con semilla 2026. La relevancia actual es acotada: se trata de un checkpoint de investigacion recien subido, con 0 descargas y 0 likes, orientado a reproducir experimentos de extraccion de relaciones en un dominio concreto.

No se ha publicado informacion sobre arquitectura detallada, licencia, idiomas o desempeno en benchmarks en la ficha disponible, por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Ministral 3; detalles no disponibles) |
| Parametros totales | 3.429.006.336 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors BF16 segun nombre del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Ministral 3 3B Instruct en su variante TextOnly proporcionada por Aratako, por lo que hereda una arquitectura transformer decoder-only de aproximadamente 3.429 millones de parametros. No se han detallado en la model card innovaciones tecnicas adicionales (atencion, decodificacion especulativa, etc.).

El entrenamiento es un full fine-tuning sin instrucciones ("without_instruction_ar") sobre el dataset fahmidiqbal/crossre_without_instructions_news-politics, correspondiente a la tarea CrossRE (extraccion de relaciones) en el dominio de noticias y politica, con semilla 2026. Se indica que se guardan diez condiciones de evaluacion en la carpeta evaluation/ del repositorio, aunque no se ofrecen los resultados numericos en la informacion disponible. No se especifica si hubo RLHF o DPO adicional.

## Capacidades

- Generacion de texto autoregresiva.
- Extraccion de relaciones entre entidades (CrossRE) sobre textos de noticias y politica, dominio para el que ha sido ajustado.
- Ajuste fino completo sobre una base instruct, por lo que conserva el formato instruct del modelo base; no obstante, la variante del dataset es sin instrucciones, lo que puede afectar al comportamiento conversacional.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma especifica.
- Capacidades multilingues: no disponibles (no se indica lista de idiomas).
- Capacidad de vision/audio: no disponible; la base es TextOnly.

## Casos de uso

- Extraccion de relaciones en articulos de noticias: el modelo puede procesar textos periodisticos y devolver tuplas de entidades relacionadas, que es la tarea de entrenamiento.
- Analisis de cobertura politica: uso para construir grafos de relaciones entre actores politicos a partir de corpus de prensa.
- Sistemas de monitoreo de medios: extraccion estructurada de relaciones entre personas, organizaciones y eventos.
- Investigacion academica en NLP: reproduccion de experimentos CrossRE con la semilla 2026 y las diez condiciones guardadas en evaluation/.
- Generacion de datos etiquetados para entrenar clasificadores posteriores sobre dominio noticias-politica.
- Evaluacion comparativa de ajustes finos sobre el mismo modelo base (Ministral 3 3B).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la carpeta evaluation/ con diez condiciones de evaluacion, pero sin valores numericos accesibles desde la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 6,9 GB solo de pesos, mas overhead de activaciones; se recomienda GPU con 16 GB o mas para comodidad.
- GPU profesionales recomendadas: A100, H100, L40S, A6000.
- GPU consumer: cabe en RTX 4090 (24 GB), y potencialmente en RTX 3090/4080 (16 GB) si se cuantiza.
- Cuantizacion a int8 o int4 reduce requisitos a aproximadamente 3,5 GB y 1,8-2 GB de pesos respectivamente.
- Opciones de despliegue: vLLM, llama.cpp (tras conversion a GGUF), TGI, Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NexaNLP/ministral3-3b-crossre-... | 3.429 M | no disponible | no disponible | Fine-tune CrossRE noticias-politica |
| Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly | no disponible | no disponible | seguir la licencia del modelo base (no especificada) | Modelo base instruct |
| Ministral 3 (familia original de Mistral AI) | 3B (aprox.) | no disponible en la info | no disponible en la info | Familia base |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles explicitamente; al estar ajustado sobre noticias y politica, puede heredar sesgos del corpus.
- Riesgo de alucinacion: no se ha evaluado en la informacion disponible; el modelo base es de 3B parametros, con menor fiabilidad factual que modelos mayores.
- Limitaciones de contexto o idioma: no disponible; no se indica longitud de contexto ni idiomas.
- Licencia: no disponible explicitamente; la model card indica seguir la licencia aplicable del modelo base.
- Caveat para produccion: checkpoint de investigacion con 0 descargas, 0 likes y sin benchmarks publicados; su uso en produccion no esta validado en la informacion disponible.
- Variante entrenada "without_instruction": puede responder peor a formatos conversacionales que se esperen del modelo base instruct.

## Enlaces

- Hugging Face: https://huggingface.co/NexaNLP/ministral3-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed2026
- Modelo base: https://huggingface.co/Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly
- Dataset: https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics
