# sanggusti/dev-gsm8k-su-rft-s01a-qwen35-2b-sft-r1

## Resumen

El modelo `dev-gsm8k-su-rft-s01a-qwen35-2b-sft-r1` es un ajuste fino supervisado (SFT) publicado por el usuario sanggusti en Hugging Face, construido sobre una base de la familia Qwen 3.5 de aproximadamente 2B parametros (1.881.825.088 parametros segun los pesos en safetensors). El nombre del repositorio sugiere un entrenamiento orientado a tareas de razonamiento matematico sobre GSM8K, con una etapa de SFT realizada con la libreria TRL (tag `sft`), aunque la model card no documenta el procedimiento con detalle.

Se trata de un modelo de generacion de texto con arquitectura `qwen3_5_text`, compatible con la libreria transformers y con `endpoints_compatible`, lo que indica que puede desplegarse en Inference Endpoints de Hugging Face. El repositorio ocupa 3,9 GB y se publico el 6 de diciembre de 2026, sin descargas ni likes registrados en el momento de la consulta.

La relevancia de este modelo es limitada y experimental: la model card es la plantilla autogenerada por Hugging Face y no contiene informacion sustantiva sobre datos de entrenamiento, hiperparametros, evaluacion ni licencia. Debe considerarse un checkpoint de investigacion o de pruebas, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer, familia Qwen 3.5) |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada en los tags es `qwen3_5_text`, lo que situa el modelo en la familia Qwen 3.5 de Alibaba, en su variante exclusivamente de texto. Con 1,88B parametros encaja en el tramo pequeno de la familia, pensado para inferencia en hardware de consumo. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa.

El entrenamiento se realizo con TRL en modo SFT (supervised fine-tuning), segun el tag `sft` y el sufijo `sft-r1` del nombre. El prefijo `gsm8k-su-rft-s01a` sugiere un ajuste orientado a GSM8K (problemas matematicos de primaria) con alguna variante de rejection fine-tuning o refuerzo, pero la model card no aporta ningun detalle sobre el dataset, el numero de tokens, la composicion de los datos ni si hubo etapas de RLHF o DPO. Toda la seccion de entrenamiento de la model card esta marcada como `[More Information Needed]`.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` indica que el modelo esta formateado para dialogos multi-turno.
- Razonamiento matematico: el nombre del repositorio apunta a un entrenamiento especifico sobre GSM8K, por lo que se espera cierta competencia en problemas aritmeticos de nivel escolar.
- Ajuste supervisado sobre una base Qwen 3.5: hereda las capacidades generales del modelo base, aunque no se documentan explicitamente.
- Compatibilidad con Inference Endpoints: el tag `endpoints_compatible` permite desplegarlo en la infraestructura gestionada de Hugging Face.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el sufijo `r1` podria sugerir razonamiento por etapas, pero no esta confirmado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Experimentacion academica con SFT: el modelo sirve como punto de partida para reproducir o comparar recetas de ajuste supervisado sobre Qwen 3.5 en tareas de matematicas, dado su tamano reducido y su publicacion abierta en el Hub.
- Evaluacion de pipelines TRL: util para validar flujos de entrenamiento con la libreria TRL y verificar la integracion con transformers antes de escalar a modelos mayores.
- Prototipado de tutores de matematicas: por su entrenamiento orientado a GSM8K, puede emplearse en demos de resolucion paso a paso de problemas aritmeticos, siempre con validacion humana.
- Pruebas de despliegue en Inference Endpoints: el tag `endpoints_compatible` permite usarlo como banco de pruebas para configurar endpoints gestionados con modelos de ~2B.
- Fine-tuning posterior en dominios especificos: al ser un checkpoint pequeno y abierto en formato safetensors, es adecuado como base para ajustes adicionales en tareas concretas de razonamiento numerico.
- Investigacion sobre alineacion y evaluacion de modelos pequenos: permite estudiar como se comportan modelos de ~2B tras SFT en benchmarks de matematicas y comparar con la base original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye la seccion de evaluacion completada ni cifras de MMLU, GSM8K, HumanEval u otras metricas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,8 GB solo para los pesos (1,88B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 5 y 8 GB para contextos moderados.
- Cuantizacion a 8 bits: ~2 GB de pesos; a 4 bits: ~1 GB de pesos, lo que permite ejecucion en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); para cuantizacion 4/8 bits basta con 4-6 GB (RTX 3050, GTX 1660 con 6 GB).
- GPU de datacenter (A100, H100): sobredimensionadas para este tamano, utiles solo para batcheo masivo o fine-tuning.
- Opciones de despliegue: transformers nativo, vLLM, TGI y llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repo).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| dev-gsm8k-su-rft-s01a-qwen35-2b-sft-r1 | ~1,88B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-Math-1.5B | ~1,5B | 4.096 tokens | Apache 2.0 | Hugging Face, orientado a matematicas |
| SmolLM2-1.7B-Instruct | ~1,7B | 8.192 tokens | Apache 2.0 | Hugging Face |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo evaluado, por lo que no puede establecerse una comparacion cuantitativa con las alternativas. Los modelos citados son referencias habituales en el tramo de 1,5-2B con licencia permisiva y documentacion completa, a diferencia de este checkpoint.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre datos de entrenamiento, sesgos, evaluacion ni uso previsto, lo que impide auditar el modelo.
- Licencia no especificada: no puede asumirse uso comercial; es necesario contactar con el autor o consultar la licencia del modelo base Qwen 3.5.
- Riesgo elevado de alucinacion: al ser un SFT sobre un modelo pequeno y sin evaluacion publicada, no hay garantias de fidelidad en las respuestas.
- Idiomas no documentados: se desconoce si conserva el multilingusimo del modelo base o si el ajuste lo ha degradado.
- Contexto no documentado: no se puede planificar su uso en tareas de contexto largo sin verificar experimentalmente la ventana real.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni reportes de la comunidad.
- Fecha de creacion futura (diciembre de 2026): conviene verificar la procedencia y autenticidad del checkpoint antes de integrarlo en cualquier flujo.
- Sin pesos cuantizados publicados: para desplegarlo en CPU o GPUs de gama baja habria que generar los GGUF manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-su-rft-s01a-qwen35-2b-sft-r1
- Paper de referencia citado en los tags (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
- Repositorio TRL (libreria de entrenamiento): https://github.com/huggingface/trl
- Documentacion de transformers: https://huggingface.co/docs/transformers
