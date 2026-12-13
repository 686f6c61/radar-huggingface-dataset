# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step780

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step780 es un checkpoint de investigación publicado por el usuario thkim0305-SNU en Hugging Face. Se trata de un ajuste fino mediante GRPO (Group Relative Policy Optimization) sobre el modelo base mistralai/Ministral-3-8B-Reasoning-2512, orientado a mejorar el comportamiento de seguridad y el razonamiento del modelo. El checkpoint corresponde a la actualización 780 de un entrenamiento planificado de 1031 actualizaciones, por lo que el autor lo describe explícitamente como un checkpoint intermedio.

El modelo conserva la arquitectura del base: un transformer multimodal Mistral3 (clase Mistral3ForConditionalGeneration) con torre de visión y proyector intactos respecto al modelo original. El entrenamiento se realizó con un juez binario basado en Mistral-Small-4 con decodificación argmax, que asigna recompensa a las respuestas generadas sobre una mezcla de prompts denominada newmix. La licencia declarada es Apache 2.0, heredada del modelo base.

La relevancia de este checkpoint es fundamentalmente metodológica: documenta un pipeline de safety tuning con RL (GRPO) sobre un modelo de razonamiento de 8B, con hiperparámetros concretos (learning rate 1e-6 constante, KL 0.001 respecto al init, batch de 15 prompts x 8 muestras). No obstante, al ser un checkpoint intermedio, sin descargas ni validación comunitaria, y sin benchmarks publicados, no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral3 (Mistral3ForConditionalGeneration), con torre de visión y proyector |
| Parametros totales | no disponible (el nombre sugiere familia 8B; el recuento no está verificado) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye `model-base-extra.safetensors` con torre de visión/proyector sin cambios; `EXPORT.json` registra la exportación) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Reasoning-2512 (commit f92c85ca) y mantiene su arquitectura Mistral3 multimodal: un decoder transformer de lenguaje más una torre de visión y un proyector que, según la model card, son los tensores originales sin modificar. El ajuste se aplica únicamente sobre el modelo de lenguaje mediante GRPO, una variante de optimización por política con recompensas relativas dentro de grupos de muestras.

El entrenamiento utilizó una mezcla de prompts llamada newmix, con un juez binario Mistral-Small-4 en modo argmax (los prompts benignos se juzgan con el prompt benigno v4) y recompensa 0 para respuestas truncadas. Los hiperparámetros documentados son: learning rate 1e-6 constante, penalización KL de 0.001 respecto al modelo inicial, batch de 15 prompts con 8 muestras por prompt, temperatura 1.0 y top-p 0.95. Se empleó el system prompt de razonamiento de la model card del base (SYSTEM_PROMPT.txt) y el entrenamiento se ejecutó con Megatron (iteración 779 para este checkpoint). El total planificado es de 1031 actualizaciones, de modo que este checkpoint es intermedio.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades de razonamiento del modelo base Ministral-3-8B-Reasoning, incluyendo modo de pensamiento con etiquetas think.
- Procesamiento multimodal: conserva la torre de visión y el proyector del base, por lo que mantiene entrada de imágenes según la arquitectura Mistral3.
- Safety reasoning: el ajuste GRPO está específicamente orientado a que el modelo razone sobre seguridad y responda de forma alineada ante prompts sensibles.
- Generación de código y matemáticas: capacidad presumible por herencia del base, aunque no se documenta explícitamente en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no declara idiomas.

## Casos de uso

- Investigación en safety tuning con RL: sirve como referencia reproducible de un pipeline GRPO con juez binario externo, útil para estudiar cómo evoluciona la alineación de seguridad a lo largo de las actualizaciones (este checkpoint es el paso 780 de 1031).
- Evaluación comparativa de checkpoints intermedios: permite analizar la curva de aprendizaje entre el init y el checkpoint final (paso 1031) midiendo tasas de respuesta segura sobre el mismo conjunto de prompts.
- Estudio de la penalización KL en RLHF/GRPO: con KL 0.001 frente al init y learning rate constante de 1e-6, es un caso práctico para medir deriva respecto al modelo base en tareas de razonamiento.
- Análisis de robustez multimodal: al conservar la torre de visión intacta, permite comprobar si el safety tuning sobre el lenguaje afecta al comportamiento ante entradas con imagen.
- Baseline para experimentos de jueces automáticos: el uso de Mistral-Small-4 como juez argmax ofrece un punto de partida para comparar otras estrategias de recompensa (por ejemplo, jueces con muestreo o rúbricas).
- Docencia y divulgación técnica: útil para ilustrar en un blog o curso cómo se documenta un checkpoint intermedio de GRPO con sus hiperparámetros y artefactos de exportación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (17.9 GB) incluye pesos en safetensors, pero no se debe inferir de ahí el tamaño exacto del modelo ni la VRAM necesaria.
- GPU recomendadas: no disponible en la información proporcionada.
- Viabilidad en GPU de consumo: no disponible; depende del tamaño real del modelo y de la cuantización, que no se documentan.
- Opciones de despliegue: el formato es compatible con Hugging Face transformers mediante la clase Mistral3ForConditionalGeneration; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (step 780) | no disponible (familia 8B) | no disponible | Safety tuning GRPO sobre Ministral-3-8B-Reasoning | Apache 2.0 | Hugging Face, 0 descargas |
| mistralai/Ministral-3-8B-Reasoning-2512 | familia 8B | no disponible | Razonamiento multimodal base | Apache 2.0 (según herencia) | Hugging Face, modelo base |
| Checkpoint final (step 1031) | no disponible | no disponible | Mismo pipeline GRPO, entrenamiento completo | Apache 2.0 | No confirmado en la información disponible |

## Limitaciones y advertencias

- Checkpoint intermedio: el autor indica explícitamente que es un checkpoint de investigación y que el estado final corresponde al paso 1031; no debe tratarse como modelo terminado.
- Sin validación externa: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de evaluaciones independientes.
- Sin benchmarks: no se publican métricas de seguridad, razonamiento ni multilingüismo, por lo que el efecto real del tuning es desconocido.
- Riesgo de alucinación: inherente a los modelos de lenguaje; el safety tuning no elimina este comportamiento.
- Sesgos: no documentados; el juez binario (Mistral-Small-4) puede introducir sesgos en la señal de recompensa que se transfieren al modelo.
- Idiomas: no se declaran idiomas soportados; el comportamiento fuera del inglés es incierto.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar de un modelo base conviene verificar los términos del modelo original y de los datos de entrenamiento, no documentados.
- Producción: no recomendado para despliegue en producción sin una evaluación propia de seguridad y calidad.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step780
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
