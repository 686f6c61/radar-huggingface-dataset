# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step847

## Resumen

Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step847 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base google/gemma-4-E4B-it, desarrollado por el usuario thkim0305-SNU. El ajuste se ha realizado sobre un conjunto de datos de seguridad y razonamiento ("newmix") con trayectorias generadas por el modelo profesor Gemma-4-31B-it, compuesto por 61.863 ejemplos, con una tasa de aprendizaje de 1e-5.

El modelo tiene 7.996.156.490 parametros en pesos completos y un tamano de repositorio de 16,0 GB. Se trata de un checkpoint de investigacion (paso 847 de 968, iteracion 846 de Megatron, epoca 1,75 de 2) dentro de una ejecucion mas amplia cuyo checkpoint final es la variante ...-2ep-step968. El entrenamiento se realizo con slime Megatron y PLE (probablemente "Per-Layer Embeddings" o similar, segun la nomenclatura del autor).

Su relevancia radica en que documenta un proceso de alineacion de seguridad sobre un modelo Gemma 4 de 4B con destilacion de trayectorias de razonamiento desde un modelo profesor de 31B, un enfoque habitual para mejorar el comportamiento seguro sin necesidad de anotacion humana directa a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun el modelo base) |
| Parametros totales | 7.996.156.490 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it (revision 4ecc2ba6) y conserva la arquitectura del modelo base. Segun la model card, los tensores que el entrenamiento no produjo (torres de vision y audio, y las claves/valores de las capas con KV compartida) se mantienen como los tensores originales del modelo base, con la misma forma y tipo de dato, lo que indica que el ajuste solo modifico un subconjunto de los pesos.

El entrenamiento consistio en un SFT sobre un dataset de seguridad y razonamiento ("newmix") con 61.863 ejemplos, usando trayectorias generadas por el modelo profesor Gemma-4-31B-it. Se empleo una tasa de aprendizaje de 1e-5, un regimen de 2 epocas y el framework slime Megatron con PLE entrenado. El checkpoint corresponde al paso 847 de 968 (iteracion 846 de Megatron, epoca 1,75 de 2). No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Gemma 4 E4B-it y reforzadas con trayectorias de razonamiento del profesor de 31B.
- Comportamiento de seguridad alineado mediante SFT sobre datos especificos de seguridad.
- Capacidades multimodales potenciales (vision y audio) presentes en el modelo base, aunque los tensores de esas torres no fueron entrenados en este ajuste.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en alineacion de seguridad: el checkpoint permite analizar como evoluciona el comportamiento seguro de un modelo Gemma 4 de 4B a lo largo del entrenamiento SFT, comparando el paso 847 con el checkpoint final (paso 968) y con el modelo base.
- Destilacion de razonamiento desde modelos grandes: sirve como ejemplo reproducible de como transferir trayectorias de razonamiento de un profesor de 31B a un modelo de 4B mediante SFT con 61.863 ejemplos.
- Evaluacion de checkpoints intermedios: util para estudiar el punto de inflexion entre rendimiento y seguridad antes de la convergencia (epoca 1,75 de 2), informando decisiones sobre cuando detener el entrenamiento.
- Generacion de texto con filtro de seguridad en entornos de investigacion: el ajuste sobre datos de seguridad puede reducir respuestas inseguras en tareas de generacion, aunque su uso en produccion requiere evaluacion adicional.
- Base para experimentos de ajuste posterior: al conservar los tensores originales de vision y audio, puede servir como punto de partida para experimentos que combinen seguridad con capacidades multimodales.
- Reproducibilidad de pipelines Megatron/slime: el checkpoint documenta hiperparametros (lr 1e-5, 2 epocas, PLE) utiles para replicar el entrenamiento en otros modelos de la familia Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 7.996.156.490 parametros, en precision completa (FP32) serian aproximadamente 32 GB, en BF16/FP16 unos 16 GB, y en cuantizacion de 8 bits unos 8 GB (estimaciones derivadas del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; por tamano, un modelo de ~8B en BF16 requiere al menos 16 GB de VRAM, lo que excluye GPUs de consumo de gama media-baja sin cuantizacion.
- Opciones de despliegue: el formato es Hugging Face transformers segun la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-SFT-...-step847 | 7.996.156.490 | no disponible | gemma | Hugging Face (0 descargas, 0 likes) |
| google/gemma-4-E4B-it (modelo base) | no disponible | no disponible | gemma | Hugging Face |
| Checkpoint final ...-2ep-step968 (misma ejecucion) | no disponible | no disponible | gemma | Hugging Face (mencionado en la model card) |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion (paso 847 de 968), no el modelo final; su rendimiento puede ser inferior al del checkpoint ...-2ep-step968.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su calidad o de su nivel de seguridad.
- Los tensores de vision y audio no fueron entrenados en este ajuste; su comportamiento multimodal no esta validado.
- La licencia "gemma" impone restricciones de uso comercial que deben revisarse antes de cualquier despliegue en produccion.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada, pero son riesgos inherentes a los modelos de lenguaje ajustados con SFT.
- Idiomas soportados y longitud de contexto: no disponibles, lo que limita la planificacion de despliegues multilingues o con ventanas largas.
- El modelo tiene 0 descargas y 0 likes en el Hub, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step847
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
