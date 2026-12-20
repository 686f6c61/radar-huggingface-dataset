# yamatazen/DarkLily-12B

## Resumen

DarkLily-12B es un modelo de lenguaje de 12.247.782.400 parámetros publicado por el usuario yamatazen en Hugging Face, obtenido mediante la fusión de dos modelos preentrenados con la herramienta mergekit. No es un modelo entrenado desde cero, sino un merge por interpolación esférica (SLERP) entre Elizezen/Himeyuri-v0.1-12B y MuXodious/Mistral-Nemo-Instruct-2407-absolute-heresy, tomando este último como modelo base.

El resultado es un modelo de la familia Mistral-Nemo (arquitectura transformer densa de 12B, con contexto nativo de 128K tokens en el modelo original de Mistral AI) orientado a generación de texto conversacional en inglés y japonés. La relevancia de este tipo de publicaciones radica en que permite combinar capacidades de dos checkpoints (estilo conversacional y ajuste instruct) sin coste de entrenamiento, aunque con garantías limitadas al no existir evaluación publicada.

El modelo se distribuye en formato safetensors con licencia Apache 2.0, es compatible con text-generation-inference y con los endpoints de Hugging Face, y el repositorio ocupa 24,5 GB (pesos en bfloat16). A fecha de la información disponible registra 0 descargas y 1 like, lo que indica que es una publicación reciente y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Nemo) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el modelo base Mistral-Nemo-Instruct-2407 declara 128K tokens |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en bfloat16) |
| Idiomas soportados | ingles (en), japones (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DarkLily-12B no ha sido entrenado: es un merge generado con mergekit aplicando el método SLERP en precisión bfloat16 (dtype y out_dtype bfloat16). Los dos modelos fusionados son Elizezen/Himeyuri-v0.1-12B y MuXodious/Mistral-Nemo-Instruct-2407-absolute-heresy, usando este último como base_model. La configuración YAML aplica coeficientes de interpolación diferenciados por módulo: `t` variable por capas en las capas MLP con la secuencia [0.25, 0.5, 0.75, 0.5, 0.25], `t = 0.25` en self_attn, `t = 0.75` en lm_head y `t = 0.5` por defecto en el resto de tensores.

Al derivar de Mistral-Nemo, la arquitectura subyacente es un transformer denso con atención estándar, tokenizador de Mistral y ventana de contexto larga en el modelo original (128K tokens según la documentación de Mistral-Nemo-Instruct-2407). No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en los modelos de origen, más allá de lo que declaren sus respectivas model cards. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés y japonés, según los idiomas declarados en la model card.
- Herencia de las capacidades instruct de Mistral-Nemo-Instruct-2407 (seguimiento de instrucciones, formato de chat), aunque sin evaluación que lo confirme en el merge.
- Razonamiento, código y matemáticas: no disponible de forma verificada; depende de los modelos de origen y no hay benchmarks publicados para este merge.
- Soporte de tool calling / function calling: no disponible de forma verificada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma verificada.
- Capacidades multilingües: limitadas a inglés y japonés según los metadatos; no se declaran otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Chat conversacional en inglés y japonés: el modelo está etiquetado como conversational y declara ambos idiomas, por lo que puede usarse como base para asistentes de chat bilingües en esos dos idiomas, siempre que se valide su calidad con pruebas propias.
- Experimentación con técnicas de merging: al incluir la configuración YAML completa de mergekit, sirve como caso de estudio reproducible para investigadores que quieran analizar el efecto de coeficientes SLERP diferenciados por módulo (MLP, self_attn, lm_head).
- Generación de texto creativo en japonés: la combinación de un modelo con foco en japonés (Himeyuri) y un instruct generalista (Mistral-Nemo) puede emplearse para tareas de escritura creativa en ja, con evaluación manual previa.
- Prototipado rápido con text-generation-inference: al ser compatible con TGI y endpoints de Hugging Face, puede desplegarse como endpoint de inferencia para pruebas internas sin infraestructura propia.
- Base para ajuste fino (fine-tuning) posterior: con licencia Apache 2.0 y pesos safetensors, puede usarse como punto de partida para LoRA o SFT en dominios concretos, aprovechando el tamaño de 12B como compromiso entre capacidad y coste.
- Evaluación comparativa de merges: útil en pipelines de investigación que comparan checkpoints fusionados frente a sus modelos de origen para medir degradación o mejora en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de DarkLily-12B no incluye tablas de MMLU, HumanEval, GSM8K ni ninguna otra métrica, y tampoco se proporcionan resultados de los modelos fusionados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 24,5 GB solo para pesos (el repositorio ocupa 24,5 GB), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 32 GB de VRAM para bfloat16.
- Cuantización a 8 bits: alrededor de 12-13 GB de VRAM; a 4 bits: alrededor de 7-8 GB, aunque no se distribuyen versiones cuantizadas oficiales y habría que generarlas con herramientas como llama.cpp o bitsandbytes.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para bfloat16 sin cuantizar; RTX 4090 (24 GB) puede funcionar en bfloat16 con cuidado o en cuantización de 8 bits; GPUs consumer de 16 GB o menos requieren cuantización a 4 bits.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) con cuantización, y en GPUs de 24 GB o más en bfloat16 ajustado; en GPUs de 16 GB solo con cuantización agresiva.
- Opciones de despliegue: text-generation-inference (declarado compatible), transformers, y previsiblemente vLLM, llama.cpp y Ollama al ser arquitectura Mistral, aunque no están confirmados en la ficha.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DarkLily-12B | 12,25B | no disponible (base Mistral-Nemo: 128K) | sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| Mistral-Nemo-Instruct-2407 (modelo de origen) | 12B | 128K | benchmarks publicados por Mistral AI | Apache 2.0 | ampliamente disponible |
| Elizezen/Himeyuri-v0.1-12B (modelo de origen) | 12B | no disponible | sin datos en esta ficha | no disponible en esta ficha | Hugging Face |
| MuXodious/Mistral-Nemo-Instruct-2407-absolute-heresy (modelo de origen) | 12B | no disponible | sin datos en esta ficha | no disponible en esta ficha | Hugging Face |

La comparación relevante es frente a sus dos modelos de origen: DarkLily-12B no aporta mejoras documentadas respecto a ellos, y al ser un merge SLERP su rendimiento esperado es intermedio entre ambos, sin evidencia empírica publicada.

## Limitaciones y advertencias

- Ausencia total de evaluación: no hay benchmarks ni pruebas publicadas, por lo que el rendimiento real es desconocido y debe validarse antes de cualquier uso en producción.
- Riesgo de alucinación: inherente a los modelos de 12B y no mitigado con datos específicos; sin evaluación no puede acotarse.
- Sesgos conocidos: no disponible; al ser un merge de modelos entrenados con datos web, es previsible que herede sesgos de sus orígenes, pero no se documentan.
- Limitaciones de idioma: solo se declaran inglés y japonés; el soporte de español no está garantizado y no hay evaluación multilingüe.
- Contexto: la ficha no declara longitud de contexto; aunque el modelo base Mistral-Nemo soporta 128K, el merge no confirma que se preserve esa capacidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos de origen (Himeyuri-v0.1-12B y Mistral-Nemo-Instruct-2407-absolute-heresy), que no se detallan en esta ficha.
- Madurez: 0 descargas y 1 like indican que el modelo no ha sido validado por la comunidad; es un artefacto experimental.
- Naturaleza del merge: los merges SLERP pueden degradar capacidades de los modelos originales de forma no lineal; sin pruebas comparativas no puede asumirse que herede lo mejor de ambos.
- Compatibilidad de cuantización: no se ofrecen versiones GGUF ni cuantizadas oficiales; habría que generarlas y validar su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yamatazen/DarkLily-12B
- Modelo base 1: https://huggingface.co/Elizezen/Himeyuri-v0.1-12B
- Modelo base 2: https://huggingface.co/MuXodious/Mistral-Nemo-Instruct-2407-absolute-heresy
- Repositorio de mergekit: https://github.com/cg123/mergekit
- Referencia sobre SLERP: https://en.wikipedia.org/wiki/Slerp
