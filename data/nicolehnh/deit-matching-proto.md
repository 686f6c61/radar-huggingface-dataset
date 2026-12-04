# nicolehnh/deit-matching-proto

## Resumen

`nicolehnh/deit-matching-proto` es un prototipo de investigación basado en la arquitectura DeiT (Data-efficient Image Transformer), orientado a tareas de *matching* (emparejamiento entre elementos, presumiblemente multimodal o entre pares de imágenes y texto, aunque el autor no lo especifica). Lo publica el usuario `nicolehnh` en Hugging Face y se distribuye con licencia BSD-3-Clause. No es un modelo entrenado: la model card indica explícitamente que el checkpoint `model.safetensors` es una inicialización válida para *smoke tests*, no un modelo con pesos entrenados ni evaluados.

El repositorio contiene un único artefacto principal, `finetune.py`, junto con `config.json`, `training_args.json` y el checkpoint de inicialización. El tamaño del repo es de 0.0 GB y el recuento de parámetros reportado por safetensors es de 33.088, lo que sugiere que se trata de una implementación mínima o de un esqueleto de código más que de un transformer DeiT completo (un DeiT-Large real ronda los 300M de parámetros). Esta discrepancia es una advertencia importante para cualquiera que intente utilizarlo en producción.

La relevancia de esta ficha es limitada: se trata de un experimento de investigación sin benchmarks publicados, sin datos de entrenamiento documentados y sin garantías de funcionamiento. Se documenta aquí para que desarrolladores e investigadores puedan evaluar rápidamente si merece la pena explorarlo, y para dejar constancia clara de sus carencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeiT (Data-efficient Image Transformer), escala "large" según la model card |
| Parametros totales | 33.088 (según safetensors; no coincide con un DeiT-Large estándar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (checkpoint de inicialización, no entrenado) |

Detalles adicionales declarados en la model card: atención *grouped query*, fusión por *tensor fusion*, activación swish y normalización RMSNorm.

## Arquitectura y entrenamiento

La arquitectura declarada es DeiT, un transformer de visión con destilación de conocimiento (el nombre viene de *Data-efficient Image Transformer*), pero la model card introduce variaciones respecto al DeiT original: atención *grouped query*, fusión por *tensor fusion*, activación swish y RMSNorm en lugar de LayerNorm. Estas elecciones no son las del DeiT canónico y apuntan a una implementación personalizada. La escala indicada es "large", aunque el recuento de parámetros de safetensors (33.088) no es compatible con un DeiT-Large (aproximadamente 304M de parámetros en la versión original), por lo que la etiqueta "large" debe tomarse con cautela.

No hay información sobre datos de entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO o fine-tuning supervisado. La model card es explícita al respecto: el checkpoint incluido es una inicialización para *smoke tests*, no un modelo entrenado. El recetario por defecto usa el optimizador AdamW con un schedule coseno, pero el autor advierte que son valores de partida del script, no evidencia de un entrenamiento completado. No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- No se declara ninguna capacidad funcional verificada. El modelo no ha sido entrenado, por lo que no se puede afirmar que genere texto, resuelva tareas de matching ni produzca representaciones útiles.
- La model card menciona el objetivo "Matching", pero no concreta si se refiere a emparejamiento imagen-texto, imagen-imagen, retrieval o alguna otra variante.
- No hay soporte documentado de *tool calling* ni de *function calling*.
- No hay soporte documentado de agentes ni de razonamiento multi-paso.
- No hay información sobre capacidades multilingües.
- No hay modo *thinking*, visión, audio ni ninguna capacidad especial declarada.
- El artefacto principal es `finetune.py`, que contiene un ejemplo ejecutable o punto de entrada de entrenamiento; requiere un adaptador explícito para cargarse con APIs genéricas.

## Casos de uso

Dado que el modelo no está entrenado y no tiene benchmarks, los casos de uso son exclusivamente de investigación y experimentación, no de producción:

- **Punto de partida para investigación en matching**: usar `finetune.py` como esqueleto para montar un pipeline de entrenamiento propio sobre un dataset de pares (imagen-texto, imagen-imagen o similar), aprovechando que el script ya incluye configuración de AdamW y schedule coseno.
- **Smoke test de infraestructura**: cargar `model.safetensors` para verificar que el entorno de PyTorch, safetensors y las dependencias del script funcionan antes de lanzar un entrenamiento real.
- **Reproducción de recetas**: comparar los valores por defecto de `training_args.json` con los de otros experimentos para calibrar hiperparámetros (learning rate, warmup, batch size) en tareas de emparejamiento.
- **Estudio de variantes arquitectónicas**: analizar cómo se comporta una implementación DeiT con atención *grouped query*, RMSNorm y swish frente al DeiT canónico en una tarea de matching concreta, siempre que se entrene desde cero.
- **Docencia y experimentación académica**: utilizar el repositorio como ejemplo mínimo de estructura de proyecto (script, config, training args, checkpoint) para cursos o talleres sobre transformers de visión.
- **Base para ablaciones controladas**: entrenar el mismo script con distintos seeds y comparar métricas de matching en un conjunto de validación emparejado, tal como sugiere la model card, para estudiar la varianza del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama ninguna puntuación de benchmark y que el checkpoint no está entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con fiabilidad. Con 33.088 parámetros en safetensors, el checkpoint es minúsculo (el repo ocupa 0.0 GB), por lo que cabría en cualquier GPU consumer e incluso en CPU. Sin embargo, si la implementación "large" se materializara con pesos completos, los requisitos serían los de un DeiT-Large (aproximadamente 1,2 GB en fp32, 0,6 GB en fp16).
- GPU recomendadas: no disponible. Para un modelo de este tamaño, cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060 o superior bastaría para *smoke tests*.
- Cabe en GPU consumer: sí, en cualquier GPU moderna, dado el tamaño del checkpoint incluido.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Al ser una implementación personalizada, requiere cargar `finetune.py` y un adaptador explícito; no se puede usar `AutoModel.from_pretrained` sin más.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nicolehnh/deit-matching-proto` | 33.088 (según safetensors) | no disponible | sin benchmarks | BSD-3-Clause | Hugging Face, 0 descargas |
| DeiT original (Facebook AI) | ~5M (tiny), ~22M (small), ~86M (base), ~304M (large) | 197 tokens de parches (224×224) | ImageNet top-1 publicado en el paper | Apache 2.0 | Hugging Face, ampliamente usado |
| CLIP (OpenAI) | ~150M (ViT-B/32) | 77 tokens de texto | benchmarks publicados en el paper | MIT | Hugging Face, muy usado |
| SigLIP (Google) | ~93M–878M | variable | benchmarks publicados | Apache 2.0 | Hugging Face |

La comparativa es desigual: DeiT, CLIP y SigLIP son modelos entrenados y evaluados, mientras que este repositorio es un prototipo sin entrenar. No es un sustituto de ninguno de ellos para tareas reales de matching.

## Limitaciones y advertencias

- **No entrenado**: el checkpoint `model.safetensors` es una inicialización para *smoke tests*; no ha sido entrenado ni auditado para robustez, equidad o transferencia de dominio.
- **Sin benchmarks**: no hay evidencia de rendimiento en ninguna tarea; cualquier afirmación de calidad sería inventada.
- **Discrepancia de parámetros**: el recuento de 33.088 parámetros no encaja con un DeiT-Large estándar (~304M), lo que sugiere que la implementación es un esqueleto o que la etiqueta "large" no refleja el modelo real.
- **Sesgos**: no evaluados ni documentados.
- **Riesgo de alucinación**: no aplica en el sentido de generación de texto, pero sí en el sentido de que cualquier salida del modelo no entrenado es esencialmente aleatoria.
- **Limitaciones de contexto e idioma**: no documentadas.
- **Restricciones de licencia**: BSD-3-Clause permite uso comercial con atribución, pero el autor advierte de revisar por separado los términos de los datos fuente si se usa con datasets externos.
- **Carga no estándar**: requiere un adaptador explícito; las APIs genéricas de Hugging Face (`AutoModel`, `pipeline`) no funcionarán sin más.
- **Madurez**: 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni comunidad documentada.

## Enlaces

- Hugging Face: https://huggingface.co/nicolehnh/deit-matching-proto
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repos, demos) asociados al modelo.
