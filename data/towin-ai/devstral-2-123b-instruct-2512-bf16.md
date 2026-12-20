# TOWIN-AI/Devstral-2-123B-Instruct-2512-BF16

## Resumen

Devstral-2-123B-Instruct-2512-BF16 es una conversión a BF16 del modelo Devstral 2 123B Instruct 2512, publicado originalmente en FP8_E4M3 por Mistral AI. El repositorio, alojado por TOWIN-AI (autor de la conversión: Erik Crespo Pera, colaborador de TOWINIA), ofrece los pesos decuantizados en formato safetensors BF16 para facilitar la carga en transformadores e infraestructuras que no soportan FP8 de forma nativa.

El modelo base es un transformer de tipo Mistral 3 (tag `ministral3` en el Hub) con 125.025.988.608 parámetros totales (aproximadamente 125B) y orientado a generación de texto, instrucciones y tareas de código y razonamiento propias de la familia Devstral. La conversión se ha verificado tensor a tensor: 616 pesos FP8 convertidos, 0 NaN y 0 Inf, y un error relativo máximo del 0,358 % frente a la referencia en fp32.

Es relevante ahora porque permite ejecutar el modelo con precisión BF16 en GPUs Ampere o superiores sin necesidad de kernels FP8, a cambio de duplicar aproximadamente el espacio en disco y en memoria respecto al checkpoint original (unos 250 GB de repositorio, repartidos en 27 shards).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mistral 3 (tag `ministral3` en el Hub) |
| Parametros totales | 125.025.988.608 (aproximadamente 125B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint decuantizado desde FP8_E4M3); no se documentan otras cuantizaciones en este repositorio |
| Idiomas soportados | no disponible en la ficha; los tags incluyen `spanish` y `multilingual` |
| Licencia | apache-2.0 en metadatos del Hub; la model card indica "Modified MIT" heredada del modelo base |
| Formato de pesos | safetensors (27 shards, BF16) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá del identificador de familia (`ministral3`) y del hecho de que se trata de un modelo de generación de texto de 125B parámetros. No se documentan en la ficha el número de capas, la dimensión de atención, el mecanismo de atención, ni si se emplea mezcla de expertos. Tampoco se especifican los datos de entrenamiento: número de tokens, composición del corpus, ni si se aplicaron fases de RLHF, DPO o similares.

La innovación técnica documentada en este repositorio es el propio proceso de conversión: cada uno de los 27 shards se procesó de forma independiente aplicando `W_bf16 = W_fp8 × weight_scale_inv`, con escalas por tensor (1232 escalas descartadas) y verificación posterior de integridad estructural, numérica y de generación. El resultado son 616 pesos convertidos y 179 tensores copiados sin cambios.

## Capacidades

- Generación de texto conversacional e instrucciones, con plantilla de chat incluida (`chat_template.jinja`).
- Orientación a tareas de código y razonamiento propias de la familia Devstral, según el nombre del modelo base.
- Soporte multilingüe declarado mediante tags (`spanish`, `multilingual`), aunque la lista exacta de idiomas no está disponible.
- Compatibilidad con el pipeline `text-generation` de Transformers y con endpoints compatibles (`endpoints_compatible` en los tags).
- No se documentan en la información disponible capacidades de visión, audio, tool calling, uso de agentes o modo de razonamiento extendido.

## Casos de uso

- Asistente de código en IDE o CLI: el modelo puede integrarse mediante la API de Transformers o un servidor compatible con OpenAI para autocompletar, explicar y refactorizar código en proyectos de gran tamaño, aprovechando su tamaño de 125B para tareas de razonamiento sobre código.
- Generación de documentación técnica: a partir de fragmentos de código o especificaciones, el modelo puede redactar documentación y comentarios en varios idiomas, incluido el español según los tags.
- Atención al cliente multilingüe: con la plantilla de chat incluida, puede gestionar conversaciones multi-turno en un servicio de soporte, siempre que se valide la latencia y el coste de inferencia en BF16.
- Evaluación comparativa de checkpoints FP8 frente a BF16: este repositorio sirve como referencia decuantizada para medir la pérdida de calidad respecto al modelo original de Mistral AI en tareas de generación y código.
- Investigación en cuantización y destilación: al disponer de una versión BF16 verificada (0 NaN, 0 Inf, error relativo máximo 0,358 %), es útil como punto de partida para experimentos de cuantización posterior (GGUF, AWQ, GPTQ) sin partir del checkpoint FP8.
- Despliegue en clústeres con GPUs Ampere: en entornos con A100 que no aprovechan kernels FP8, la versión BF16 permite ejecutar el modelo con precisión nativa de la GPU.
- Generación de contenido en español: los tags indican soporte de español, por lo que puede emplearse en tareas de redacción y resumen en castellano tras validación cualitativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 250 GB de pesos, por lo que se necesitan del orden de 250-260 GB de memoria agregada (sin contar caché KV).
- GPU recomendadas: NVIDIA A100 80 GB (al menos 4 unidades en paralelo), H100 80 GB (al menos 4 unidades) o configuraciones equivalentes con `device_map="auto"`.
- No cabe en GPUs de consumo como RTX 4090 (24 GB) en BF16; sería necesario cuantizar a formatos de 4-8 bits, no incluidos en este repositorio.
- Opciones de despliegue: Transformers 5.0.0rc0 o superior con PyTorch 2.15.0 o superior y safetensors; el pipeline `text-generation` está soportado. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la ficha.
- Latencia y throughput: no disponibles.
- Espacio en disco: al menos 250 GB para almacenar los 27 shards.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Devstral-2-123B-Instruct-2512-BF16 (este) | 125B | no disponible | apache-2.0 / Modified MIT | safetensors BF16 | Hugging Face, 127 descargas |
| mistralai/Devstral-2-123B-Instruct-2512 | no disponible | no disponible | Modified MIT | FP8_E4M3 | Hugging Face (modelo base oficial) |
| Otros modelos de la familia Mistral 3 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el modelo no ha sido desplegado en la infraestructura del autor de la conversión y que su uso en producción debe ser validado por el usuario final.
- La licencia presenta una discrepancia: los metadatos del Hub indican `apache-2.0`, mientras que la model card declara "Modified MIT" heredada del modelo base. Conviene verificar la licencia aplicable antes de un uso comercial.
- Al tratarse de una conversión desde FP8 a BF16, existe una pérdida numérica residual (error relativo máximo del 0,358 %), que puede afectar ligeramente a tareas sensibles a la precisión.
- No se documentan sesgos conocidos, riesgo de alucinación, longitud de contexto ni lista de idiomas soportados.
- El tamaño de 250 GB y la necesidad de múltiples GPUs de 80 GB limitan su despliegue a infraestructuras de clúster.
- No se documentan capacidades de tool calling, agentes, visión ni audio, por lo que no deben asumirse sin validación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TOWIN-AI/Devstral-2-123B-Instruct-2512-BF16
- Modelo base oficial: https://huggingface.co/mistralai/Devstral-2-123B-Instruct-2512
- Revisión del modelo base: `9e1ea36ef022e0eeee598f0edbd27a54b8e09334`
