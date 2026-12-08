# thousandml/Ergo-CQ-4bit

## Resumen

Ergo CQ 4-bit es una versión cuantizada a 4 bits del modelo Amazon Ergo, un transformer de tipo mixture of experts (MoE) desarrollado por Amazon-FMR. La cuantización la realiza ThousandML mediante su método CQ (CQ quantization), que no requiere datos de calibración y aplica una comprobación estricta de calidad por matriz. El checkpoint resultante ocupa aproximadamente 645 GB (601 GiB), frente a los cerca de 2,2 TB de los pesos originales en BF16.

El modelo base Ergo es un MoE de 1,1 billones de parámetros con 256 expertos enrutados en cada una de sus 63 capas MoE; el checkpoint cuantizado declarado en safetensors suma 53.049.065.216 parámetros, cifra que corresponde a los tensores almacenados y no al total de parámetros del modelo base. La relevancia de esta ficha radica en que permite ejecutar y ajustar un modelo de escala de billón de parámetros en hardware de 8 GPU de clase datacenter, algo imposible con los pesos en BF16.

La aportación diferencial frente a la release oficial de Amazon (ya en MXFP4, unos 626 GB) no es el ahorro de espacio, sino la verificación de error por matriz y el soporte de fine-tuning con adaptadores GCMP sobre la base cuantizada. El modelo está pensado para experimentación e investigación en entornos con recursos muy elevados, no para despliegues de producción convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture of experts (MoE), 63 capas MoE con 256 expertos enrutados por capa |
| Parametros totales | 53.049.065.216 (tensores almacenados en safetensors); modelo base declarado de 1,1 billones de parametros |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | CQ 4-bit en proyecciones de atencion, expertos compartidos, MLP densa y expertos enrutados; embeddings, normas, routers y capa de salida en BF16 |
| Idiomas soportados | no disponible |
| Licencia | ergo (Amazon Ergo Open-Weights License para los pesos; Training Factory license para las herramientas) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts con 63 capas MoE y 256 expertos enrutados en cada una de ellas, además de expertos compartidos, una MLP densa y proyecciones de atención. La cuantización CQ se aplica a las proyecciones de atención, los expertos compartidos, la MLP densa y los expertos enrutados; los embeddings, las normas, los routers y la capa de salida permanecen en BF16. CQ no necesita datos de calibración.

La innovación principal del proceso es la verificación de error por matriz: tras cuantizar, cada matriz se comprueba y, si su error cuadrático medio normalizado supera el umbral de -22 dB, se conserva en BF16. En este checkpoint, 1.445 de los 32.256 expertos enrutados (aproximadamente el 4,5%) quedaron en BF16, casi todos proyecciones down de expertos en las capas finales. Los 30.811 expertos restantes y las 256 proyecciones densas están en CQ. Los expertos en precisión completa se almacenan individualmente y se cargan de forma automática. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Amazon Ergo.
- Capacidad de mezcla de expertos con 256 expertos enrutados por capa, lo que permite especialización interna por dominio.
- Fine-tuning mediante adaptadores GCMP sobre la base cuantizada, entrenando capas de atención y capas densas y de expertos compartidos mientras los expertos enrutados permanecen congelados.
- Servicio mediante endpoint compatible con OpenAI a través de `training/serve_cq_hf.py`.
- Soporte de entrenamiento con datos en JSONL, tanto texto plano como mensajes de chat.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en cuantización de modelos MoE masivos: el checkpoint permite estudiar el impacto del error de cuantización por matriz en un modelo de billón de parámetros, gracias a la auditoría de error a -22 dB y al registro individual de los expertos que quedan en BF16.
- Fine-tuning de dominio sobre base cuantizada: un equipo con 8 GPU H200 o B200 puede entrenar adaptadores GCMP sobre Ergo sin necesidad de los 2,2 TB de pesos en BF16, ajustando atención y capas densas para tareas específicas.
- Evaluación comparativa de métodos de cuantización: al existir una release oficial en MXFP4 de tamaño similar, sirve para comparar calidad y comportamiento entre CQ y MXFP4 sobre la misma arquitectura.
- Experimentación con serving compatible con OpenAI: `serve_cq_hf.py` expone `/v1/chat/completions`, lo que permite probar prompts y flujos de integración con clientes estándar antes de invertir en infraestructura de producción.
- Reproducción de pipelines de entrenamiento a escala: Training Factory permite validar el flujo completo de cuantización, carga, entrenamiento y serving sobre una arquitectura Ergo reducida, según indica la propia model card.
- Pruebas de viabilidad de despliegue en clústeres de 8 GPU: el requisito de `--split-model` y la necesidad de 601 GiB de VRAM lo convierten en un banco de pruebas para planificar despliegues de modelos de escala extrema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han ejecutado benchmarks sobre el modelo completo y que la validación se limitó a una auditoría de layout (los 32.256 expertos enrutados y las 256 proyecciones densas contabilizados exactamente una vez) y a pruebas de extremo a extremo del pipeline sobre un modelo más pequeño con la misma arquitectura.

## Requisitos de hardware

- VRAM estimada: aproximadamente 601 GiB de memoria GPU, más espacio para activaciones.
- GPU recomendadas: 8× H200 o 8× B200. 8× H100 (8 × 80 GB) se considera insuficiente.
- Cabe en GPU de consumo: no. El tamaño del checkpoint (645 GB) y la VRAM requerida lo impiden.
- Almacenamiento: unos 650 GB de disco para el checkpoint.
- Opciones de despliegue: `training/serve_cq_hf.py` con Transformers (endpoint compatible con OpenAI, una petición a la vez, no apto para producción); imagen Docker `thousandml/cq:4bit-hf`; vLLM no soporta Ergo en sus releases actuales, por lo que el plugin CQ de vLLM tampoco lo cubre.
- Requisitos de software: Transformers 5.26 o superior, en un entorno separado del que usa el instalador de Training Factory para vLLM. Los kernels nativos compilados requieren una comprobación de licencia de ThousandML, gratuita durante el acceso anticipado.
- Latencia y throughput: no disponibles. El servidor incluido procesa una petición cada vez y está pensado para pruebas, no para tráfico de producción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo CQ 4-bit (este) | 53.049.065.216 en safetensors; base de 1,1 B | no disponible | CQ 4-bit con verificacion por matriz | ergo (Amazon Ergo Open-Weights License) | Hugging Face, 46 descargas |
| Amazon Ergo (release oficial) | 1,1 B (MoE) | no disponible | MXFP4, ~626 GB | ergo (Amazon Ergo Open-Weights License) | Hugging Face |
| Amazon Ergo BF16 | 1,1 B (MoE) | no disponible | BF16, ~2,2 TB | ergo (Amazon Ergo Open-Weights License) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks del modelo completo; la calidad real de la cuantización CQ no está verificada empíricamente a esta escala.
- El modelo base es de 1,1 billones de parámetros, lo que exige infraestructura de 8 GPU H200 o B200 y unos 650 GB de disco; no es viable en hardware de consumo.
- vLLM no soporta Ergo en sus releases actuales, lo que limita las opciones de serving de alto rendimiento; el servidor incluido procesa una petición a la vez.
- Los kernels nativos compilados requieren una comprobación de licencia de ThousandML; el acceso gratuito es solo durante la fase de acceso anticipado.
- La licencia ergo (Amazon Ergo Open-Weights License) es distinta de las licencias open source habituales; es necesario revisar sus términos antes de cualquier uso comercial.
- Las herramientas Training Factory y sus componentes CQ y GCMP tienen su propia licencia, independiente de la de los pesos.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto, por lo que no pueden evaluarse estos aspectos para producción.
- El fine-tuning con `--split-model` reparte el modelo entre GPU pero estas se turnan, por lo que no es más rápido que usar una sola GPU.
- El checkpoint no es más pequeño que la release oficial de Amazon en MXFP4; su valor añadido es la verificación de calidad por matriz y el soporte de adaptadores GCMP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thousandml/Ergo-CQ-4bit
- Modelo base Amazon Ergo: https://huggingface.co/Amazon-FMR/Ergo
- Licencia de Amazon Ergo: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Repositorio Training Factory: https://github.com/thousandml/training-factory
- Licencia de Training Factory: https://github.com/thousandml/training-factory/blob/main/LICENSE.md
- Issues de Training Factory: https://github.com/thousandml/training-factory/issues
- Contacto: contact@thousandml.com
