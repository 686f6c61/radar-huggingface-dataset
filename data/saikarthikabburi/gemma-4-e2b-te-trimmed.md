# saikarthikabburi/gemma-4-e2b-te-trimmed

## Resumen

`saikarthikabburi/gemma-4-e2b-te-trimmed` es una variante podada del modelo multimodal y multilingüe Gemma 4 E2B de Google, publicada por el desarrollador independiente saikarthikabburi. Se trata de un derivado derivado de un modelo base: se han eliminado los codificadores de visión y audio (unos 0,47B de parámetros) y se ha reducido el vocabulario de 262.144 a 93.822 tokens, conservando únicamente los que aparecen en un corpus Telugu/inglés. El resultado es un modelo de solo texto de 2,88B parámetros y 5,8 GB en bfloat16.

La relevancia de esta ficha es práctica: permite ajustar y ejecutar Gemma 4 E2B en GPUs pequeñas, como una RTX 4050 de 6 GB con QLoRA, algo inviable con el modelo original de 5,12B parámetros y 10,3 GB. No se ha entrenado nada nuevo: los pesos que quedan son los de Google, sin modificar, y el repositorio está pensado como punto de partida para fine-tuning en Telugu e inglés.

Es importante señalar que este modelo no ha recibido instruction tuning y se distribuye con licencia Apache-2.0 según la documentación del repositorio, aunque los pesos son propiedad de Google. No es una publicación oficial de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma 4 E2B, sin codificadores de visión y audio) |
| Parametros totales | 2.880.742.179 (2,88B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat16 nativo; 4-bit NF4 con bitsandbytes (soportado y verificado por el autor) |
| Idiomas soportados | Telugu (te), inglés (en); otros idiomas solo a traves de tokens de byte |
| Licencia | Apache-2.0 (pesos originales de Google, Gemma 4 License) |
| Formato de pesos | safetensors |
| Tamano del modelo | 5,8 GB en bfloat16 (10,3 GB para el modelo original) |
| Vocabulario | 93.822 tokens (frente a 262.144 del original) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo conserva intacta la parte de decodificación de Gemma 4 E2B: 35 capas con aproximadamente 1,90B de parámetros. Lo que se ha eliminado es todo lo demás: los codificadores de visión y audio (0,47B), los tokens de vocabulario no relevantes (168.322 tokens) y las filas correspondientes en el token embedding y en los embeddings por capa (35 × 256 números por token). En total, el tamaño baja de 5,12B a 2,88B parámetros.

Los tokens conservados son: los que aparecen al menos dos veces en 110 millones de caracteres de texto web en telugu, Wikipedia en telugu, Wikipedia en inglés y telugu romanizado; los presentes en las conversaciones de entrenamiento y prueba del proyecto; todos los tokens especiales, los 256 tokens de byte y las letras sueltas; y los tokens por los que pasan los merges del tokenizer en el camino a un token conservado, para que la tokenización del texto permanezca idéntica. El resultado es una reducción del 64% en vocabulario y alrededor del 44% en tamaño de pesos.

No hay ningún entrenamiento nuevo: los pesos son los de Google sin modificar. Los checks que el autor reporta: la tokenización en telugu, inglés y telugu romanizado produce exactamente los mismos tokens que el tokenizer completo (probado en líneas mantenidas fuera del corpus y en 45.000 conversaciones); en los tokens conservados, las puntuaciones coinciden exactamente con el modelo original (diferencia máxima de 0,0000); el token de mayor puntuación coincide en el 96-99% de las posiciones, y en el resto el original prefería un token eliminado. Estos valores son los que aporta la documentación del repositorio, no se dispone de una evaluación independiente.

El repositorio incluye `kept_token_ids.json`, que mapea cada nuevo id de token a su id en Gemma 4 E2B.

## Capacidades

- Generación de texto en telugu, inglés y telugu romanizado, como modelo base (continuación de texto, no instrucciones).
- Tokenización idéntica a la del modelo completo en los tres idiomas citados.
- Capacidad multilingüe limitada a esos idiomas; otros idiomas solo funcionan a través de tokens de byte.
- Sin soporte de visión ni audio (codificadores eliminados).
- Sin modo de razonamiento ni etiquetas think (no es un modelo instruido).
- Sin soporte documentado de tool calling ni function calling.
- Sin capacidades de agente declaradas.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).

## Casos de uso

- Fine-tuning de bajo coste en Telugu: el modelo está publicado explícitamente como base para ajustar Gemma 4 E2B en GPUs pequeñas; con cuantización 4-bit NF4 y QLoRA cabe en una RTX 4050 de 6 GB y permite entrenar tareas específicas sin la horquilla de 10,3 GB del modelo original.
- Generación de texto en Telugu para contenidos sobre cultura, calendarios (panchangam) o regional: el autor lo usó como punto de partida de `telugu-panchangam-gemma4-e2b`, por lo que encaja en proyectos de generación de texto en ese dominio.
- Completado de texto para aplicaciones en inglés y Telugu en entornos de baja memoria: con 5,8 GB en bfloat16 o menos en 4-bit, puede servir en servidores que no admiten el modelo full de 5,12B.
- Investigación sobre poda de vocabulario: el repositorio documenta el proceso de selección de tokens y el script `gemma_vocab.py`, útil para reproducir o adaptar la metodología a otros idiomas.
- Prototipado de traducción o paráfrasis Telugu-Inglés: el modelo tiene capacidades generativas en ambos idiomas, aunque al ser un modelo base, requiere ajuste supervisado para tareas concretas.
- Fine-tuning con QLoRA de bajo presupuesto: el autor documenta un entrenamiento en 2 h 23 min en una RTX 4050 portátil; es un caso de uso realista para experimentos educativos o de validación de ideas.
- Pruebas de tokenización y evaluación de impacto de la reducción de vocabulario frente a Gemma 4 E2B completo, con una comparación directa de puntuaciones en tokens conservados.

No se recomienda para usos que requieran instrucciones, tool calling, visión, audio, ni para idiomas distintos de Telugu e inglés.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), solo verificaciones funcionales:

| Comprobacion | Resultado documentado |
|---|---|
| Identidad de tokenizacion (telugu, ingles, romanizado) | Igual que el tokenizer completo, en lineas fuera del corpus y 45.000 conversaciones |
| Diferencia maxima de puntuacion en tokens conservados | 0,0000 |
| Coincidencia del token de mayor puntuacion | 96-99% de las posiciones |
| Resto de posiciones | El modelo original preferia un token eliminado |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para bfloat16: aproximadamente 5,8 GB de pesos más overhead de ejecución; en la práctica, unos 7-8 GB para inferencia cómoda.
- VRAM para 4-bit (NF4, bitsandbytes): cabe en una GPU de 6 GB, según el autor, manteniendo en precision completa `embed_tokens`, `lm_head` y `per_layer_model_projection`.
- GPUs recomendadas: no hay recomendaciones específicas publicadas; por tamaño, GPUs consumer como RTX 3090, RTX 4090 o RTX 4050 (esta última en 4-bit) son adecuadas; en datacenter, cualquier GPU con 8 GB o más (L4, A10, A100) sirve para bfloat16.
- Cabe en consumer GPU: sí, en RTX 4050 con 4-bit (6 GB) y en GPUs de 8 GB o más en bfloat16.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM`, `bitsandbytes` para 4-bit; compatibilidad con endpoints de Hugging Face. No se menciona soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. El único dato operativo del autor es el tiempo de entrenamiento QLoRA de 2 h 23 min en una RTX 4050.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia |
|---|---:|---:|---|---|---|
| gemma-4-e2b-te-trimmed | 2,88B | 93.822 | no disponible | te, en | Apache-2.0 |
| google/gemma-4-E2B | 5,12B | 262.144 | no disponible | multilingue | Gemma 4 License |
| telugu-panchangam-gemma4-e2b | no disponible en la informacion proporcionada | no disponible | no disponible | te, en | Apache-2.0 |

El modelo original es multimodal (texto, imagen y audio) y tiene 1,78 veces más parámetros; el modelo podado gana en tamaño y velocidad a costa de perder idiomas más allá del Telugu/Iinglés y las modalidades no textuales. El modelo descendiente `telugu-panchangam-gemma4-e2b` es un fine-tuning de este mismo base, orientado a tareas concretas de calendario telugu.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones; necesita fine-tuning supervisado para tareas de chat o agente.
- Pérdida de idiomas: el vocabulario de otros idiomas (fuera de telugu e inglés) ha desaparecido; los textos en otros alfabetos funcionan solo a través de tokens de byte, lo que aumenta la longitud de la secuencia y degrada la calidad. El propio autor recomienda usar el modelo original para esos idiomas.
- Alucinaciones: sin datos cuantitativos, pero al ser un modelo base de 2,88B, el riesgo de generación incorrecta en usos de conocimiento es alto; cualquier uso en producción requiere evaluación propia.
- Sesgos: no se documentan análisis de sesgos; el corpus utilizado para la selección de tokens (web en telugu, Wikipedia) puede inducir sesgos de dominio y de idioma.
- Contexto: no se especifica la longitud máxima de contexto; es un dato relevante para despliegue que debe consultarse antes de usarlo.
- Licencia: el repositorio declara Apache-2.0 con enlace a la licencia de Gemma 4; los pesos son de Google y el autor no es Google. Debe revisarse la Gemma 4 License para uso comercial y cumplimiento de la atribución.
- El autor declara que no es una publicación oficial de Google y que no se ha entrenado nada; cualquier cambio de comportamiento respecto al original proviene solo de la poda.
- Descargas y likes a 0 en el momento de la consulta: no hay evidencia pública de adopción ni de evaluación independiente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/saikarthikabburi/gemma-4-e2b-te-trimmed
- Modelo base original: https://huggingface.co/google/gemma-4-E2B
- Fine-tuning derivado: https://huggingface.co/saikarthikabburi/telugu-panchangam-gemma4-e2b
- Repositorio del proyecto: https://github.com/abburisaikarthik/telugu-panchangam-llm
- Script de poda del vocabulario: https://github.com/abburisaikarthik/telugu-panchangam-llm/blob/main/telugu_llm/agent/gemma_vocab.py
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
