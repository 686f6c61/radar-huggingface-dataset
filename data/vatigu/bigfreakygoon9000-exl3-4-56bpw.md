# Vatigu/BigFreakyGoon9000-EXL3-4.56bpw

## Resumen

BigFreakyGoon9000-EXL3-4.56bpw es una cuantización EXL3 (4,56 bits por peso) de un finetune experimental de Qwen/Qwen3.8-Flash-Next realizado por UltimateIntent. El modelo está orientado a generación creativa, roleplay y conversación (ERP), con etiquetas explícitas de contenido para adultos, abliteración y fine-tuning sobre un modelo base multimodal de texto e imagen. La cuantización y el empaquetado los firma el usuario Vatigu, que no es el autor del finetune ni de la abliteración.

El repositorio ocupa 127,8 GB repartidos en diez shards safetensors, e incluye una tabla de embeddings n-grama de 48,3 GiB que el motor EXL3 necesita al cargar. El modelo pertenece a la familia exllamav3 y se ejecuta con exllamav3 o TabbyAPI; no es un formato portable a llama.cpp ni a Ollama.

Es relevante para quien quiera evaluar modelos conversacionales experimentales y sin filtros de seguridad en formato EXL3, pero conviene tratarlo como una release de laboratorio: el autor declara que no se han ejecutado benchmarks, evaluaciones de capacidades ni de rehusado sobre esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tabla de embeddings n-grama parametrizada (detalles del backbone no disponibles); formato de motor EXL3 |
| Parametros totales | No disponible (el recuento del hub está sin verificar y el autor no da el dato) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de uso configura `max_num_tokens=8192`, pero no es una especificación del modelo) |
| Tipos de cuantizacion | EXL3 a 4,56 bpw; pesos en safetensors cuantizados con tablas de cuantización EXL3 |
| Idiomas soportados | Inglés (en) |
| Licencia | Qwen Community License 1.0 (campo `license: other` con nombre de licencia personalizado) |
| Formato de pesos | safetensors (10 shards) más `ngram_embedding.safetensors` (48,3 GiB) y `quantization_config.json` |

## Arquitectura y entrenamiento

La ficha no describe la arquitectura interna del backbone. Los datos disponibles indican que el modelo deriva de Qwen/Qwen3.8-Flash-Next, que en el repositorio aparece con el identificador de pipeline `image-text-to-text`, es decir, texto con entrada de imagen. El assert `qwen4_exp` apunta a una variante experimental de la familia Qwen, aunque no hay documentación pública que detalle su diseño en esta información.

El entrenamiento visible es un fine-tune con LoRA y abliteración aplicados por UltimateIntent sobre el modelo base, heredado de su repositorio BigFreakyGoon9000-GGUF. No se especifican número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni hiperparámetros del LoRA. Esta cuantización añade una tabla de lookup n-grama de 48,3 GiB, que actúa como memoria de recuperación de secuencias durante la generación; su impacto en latencia y calidad no ha sido evaluado por el autor.

## Capacidades

- Generación de texto conversacional y de formato largo (storytelling, escritura creativa, roleplay).
- Procesamiento de entrada de imagen y texto, según el pipeline declarado (`image-text-to-text`), aunque no hay evaluación publicada que lo confirme.
- Abliteración: el finetune se describe como abliterado, por lo que se espera una reducción de mecanismos de rechazo. No existe evaluación de rehusado.
- Conversación multi-turno en inglés, con soporte del chat template incluido (`chat_template.jinja`).
- No hay evidencia publicada de tool calling, function calling, uso como agente ni razonamiento multi-paso.
- Capacidades multilingües: solo inglés declarado.
- No se documentan modos de pensamiento ni etiquetas think.

## Casos de uso

- Roleplay conversacional de larga duración: el modelo está etiquetado `roleplay` y `conversational`, y el chat template incluido permite mantener una persona consistente a lo largo de varios turnos. Uso propio de entusiastas y pruebas de reflectores de personaje.
- Escritura creativa y narrativa: la etiqueta `storytelling` y el ajuste sobre el modelo base lo orientan a generar ficción y prosa larga; el usuario controla el estilo mediante el prompt de sistema.
- Investigación sobre abliteración: sirve para estudiar el efecto de quitar mecanismos de rechazo sobre un modelo fino, comparando su tasa de cumplimiento con el modelo base. Requiere evaluaciones posteriores que el autor no ha hecho.
- Evaluación de motores EXL3: como artefacto para medir throughput, uso de VRAM y comportamiento de la tabla n-grama en exllamav3 y TabbyAPI frente a otras cuantizaciones del mismo finetune.
- Pruebas de robustez y seguros: útil como ejemplo de modelo sin alineamiento para testear filtros, clasificadores de contenido y pipelines de moderación en aplicaciones de terceros.
- Experimento de multimodalidad: el pipeline declara entrada de imagen, por lo que puede probarse en tareas de descripción o diálogo con imagen en entornos de investigación, siempre que se valide su comportamiento real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ejecutó ningún benchmark en exllamav3 para esta cuantización, que no se realizó ninguna evaluación de rehusado, suavizado ni capacidades, y que las cifras de velocidad existentes corresponden a un paquete en formato basalt de los mismos pesos que no son transferibles entre motores.

## Requisitos de hardware

- VRAM: no determinable con precisión a partir de la ficha; el repo pesa 127,8 GB en disco, con 48,3 GiB solo de la tabla n-grama. Como referencia de mínimos, no cabe en GPU de consumo con el repo completo.
- GPU recomendadas: no hay compatibilidad probada publicada; por tamaño del artefacto se apunta a GPUs de datacenter (A100 80 GB, H100 80 GB) o a múltiples GPUs, sin datos de soporte confirmados.
- GPU de consumo: el ejemplo de la ficha no indica una GPU objetivo; no se puede confirmar que quepa en RTX 4090 sin dividir la carga.
- Opciones de despliegue: exllamav3 y TabbyAPI, apuntando al directorio del repo. No hay soporte de llama.cpp u Ollama por el formato EXL3. La tabla n-grama admite streaming desde disco con la variable `EXL3_NGRAM_STREAM=1` para reducir presión de RAM del host.
- Latencia y throughput: no disponibles para esta cuantización. La ficha remite a las cifras del repo hermano `-Basalt`, que no aplican al motor exllamav3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| BigFreakyGoon9000-EXL3-4.56bpw (este) | No disponible | No disponible | Qwen Community License 1.0 | safetensors EXL3 / exllamav3 | Cuantización del finetune de UltimateIntent |
| UltimateIntent/BigFreakyGoon9000-GGUF | No disponible | No disponible | Qwen Community License 1.0 | GGUF / llama.cpp | Autor del finetune y la abliteración |
| Vatigu/BigFreakyGoon9000-EXL3-4.56bpw-Basalt | No disponible | No disponible | Qwen Community License 1.0 | Paquete basalt | Mismos pesos en formato basalt; tiene cifras de velocidad propias |
| Qwen/Qwen3.8-Flash-Next | No disponible | No disponible | Qwen Community License 1.0 | safetensors | Modelo base original; entrada texto e imagen |

No se han identificado en la información disponible otros modelos de la misma familia con datos comparables de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Contenido para adultos: el modelo está etiquetado `not-for-all-audiences`, `nsfw` y `erp`. Los usuarios deben cumplir la legislación aplicable y proteger a los usuarios finales.
- Sin evaluaciones de seguridad ni de capacidades: el autor no midió rehusado, degradación de capacidades ni alucinación. No debe asumirse un comportamiento concreto.
- Idiomas: solo inglés; no hay respaldo para castellano ni otros idiomas.
- Contexto y calidad en contextos largos: no documentados; la ventana de 8192 tokens del ejemplo es una decisión del usuario, no una especificación.
- Herramientas y agentes: sin soporte documentado de tool calling ni razonamiento multi-paso.
- Licencia: Qwen Community License 1.0 (no MIT ni Apache). La redistribución y los derivados están condicionados; el texto completo está en el fichero `LICENSE` del repo.
- Formatos: los pesos EXL3 no cargan sin `quantization_config.json` y dependen del motor exllamav3; no son portables a otras runtimes.
- Tabla n-grama de 48,3 GiB: necesita RAM del host o streaming desde disco; puede degradar el rendimiento si la máquina no tiene recursos.
- Estado experimental: el modelo base está etiquetado `experimental`; no se recomienda su uso en producción sin evaluaciones previas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vatigu/BigFreakyGoon9000-EXL3-4.56bpw
- Repo del finetune original: https://huggingface.co/UltimateIntent/BigFreakyGoon9000-GGUF
- Repo hermano en formato basalt: https://huggingface.co/Vatigu/BigFreakyGoon9000-EXL3-4.56bpw-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia (Qwen Community License 1.0): https://huggingface.co/UltimateIntent/BigFreakyGoon9000-GGUF/blob/main/LICENSE
