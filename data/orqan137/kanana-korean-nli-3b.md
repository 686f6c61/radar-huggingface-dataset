# orqan137/Kanana-Korean-NLI-3B

## Resumen

Kanana-Korean-NLI-3B es un clasificador de inferencia de lenguaje natural (NLI) para coreano desarrollado por el usuario de la comunidad orqan137. El modelo resuelve la tarea de determinar si una hipotesis queda respaldada (entailment), contradicha (contradiction) o es indeterminada (neutral) respecto a una premisa en coreano. Es relevante porque demuestra un enfoque de bajo coste computacional: en lugar de ajustar completamente un modelo de 3B parametros, entrena una cabeza de clasificacion lineal de solo 7.683 parametros sobre las representaciones congeladas del modelo base Kanana.

El artefacto principal es `classifier.safetensors`, una cabeza lineal que se aplica sobre los embeddings de decision del modelo base `kakaocorp/kanana-2-v-decide-3b-2611`, cuyos pesos de 3B no se incluyen en el repositorio y deben descargarse por separado. El modelo se entreno con 6.000 ejemplos etiquetados del dataset KLUE NLI y se evaluo en KLUE validation y KorNLI XNLI. Es un modelo independiente de la comunidad, no una publicacion oficial de Kakao.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de clasificacion lineal (7.683 parametros) sobre embeddings congelados de un transformer de 3B |
| Parametros totales | 7.683 parametros entrenables en la cabeza; el modelo base de 3B se requiere por separado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko) |
| Licencia | kanana-open-license (other) |
| Formato de pesos | safetensors (`classifier.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura combina un modelo base transformer de 3B parametros (`kakaocorp/kanana-2-v-decide-3b-2611`) que permanece congelado, con una cabeza de clasificacion lineal de 7.683 parametros que se entrena sobre las representaciones de decision del modelo base. No se realiza fine-tuning completo ni LoRA del modelo base; unicamente se actualizan los pesos y el sesgo de la cabeza lineal.

El entrenamiento de la cabeza se realizo con 6.000 ejemplos etiquetados de KLUE NLI y 900 de desarrollo, usando entropia cruzada como objetivo, optimizador AdamW con learning rate 0.003, weight decay 0.01, tamano de batch 256 y semilla 137. Se completaron 13 epocas, seleccionandose la epoca 7 por Macro-F1 en desarrollo. El codigo de entrenamiento liberado reproduce exactamente los tensores almacenados y el historial de entrenamiento a partir de las mismas caracteristicas congeladas.

## Capacidades

- Clasificacion de pares de frases en coreano en tres clases: entailment, neutral y contradiction.
- Devuelve etiquetas y puntuaciones normalizadas.
- Perfil por defecto orientado a pares de frases coreanas generales.
- Perfil alternativo `--profile translated` orientado a traducciones al coreano, con mejor rendimiento en XNLI.
- Inferencia sobre GPU CUDA o CPU (`--device cpu`).
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Verificacion de coherencia en pipelines de QA sobre documentos coreanos: el modelo puede comprobar si una respuesta candidata esta respaldada por un pasaje de contexto, usando la cabeza lineal sobre el modelo base congelado para reducir coste de entrenamiento.
- Filtrado de pares de frases en datasets de entrenamiento: permite etiquetar automaticamente relaciones entre premisas e hipotesis para construir corpus NLI o de deteccion de contradicciones en coreano.
- Deteccion de contradicciones en bases de conocimiento: util para señalar afirmaciones incompatibles entre articulos o fichas dentro de un corpus coreano estructurado.
- Evaluacion de traducciones al coreano: el perfil `translated` mejora el rendimiento en XNLI (83,21% Macro-F1 frente a 78,16% del perfil por defecto), lo que lo hace adecuado para comprobar la fidelidad semantica de traducciones respecto al original.
- Clasificacion de relaciones en sistemas de recuperacion aumentada (RAG): como componente auxiliar para puntuar si un fragmento recuperado respalda o contradice una consulta, siempre que se combine con umbrales de confianza calibrados.
- Investigacion reproducible en NLI coreano: el repositorio incluye codigo de entrenamiento, historial de epocas y ejemplos de salida que permiten reproducir el experimento y comparar cabezas lineales sobre el mismo modelo base.

## Benchmarks y rendimiento

Resultados de Macro-F1 reportados en la model card:

| Split | Ejemplos | Frozen-base Macro-F1 | Released-head Macro-F1 |
|---|---:|---:|---:|
| KLUE validation | 3.000 | 0,9223 | 0,9252 |
| KorNLI XNLI test (deduplicado) | 5.009 | 0,7776 | 0,7816 |

Comparativa de perfiles (Macro-F1):

| Split | Pares | Default | Translated |
|---|---:|---:|---:|
| KLUE validation | 3.000 | 92,52% | 92,20% |
| XNLI test | 5.009 | 78,16% | 83,21% |
| XNLI held out | 798 | 79,50% | 82,47% |

En XNLI test, el perfil `translated` eleva el recall de entailment de 65,09% a 81,26%, mientras que el recall de neutral cae de 92,27% a 82,03%. La ganancia en KLUE respecto al modelo base congelado es de 0,00285 de Macro-F1 y su intervalo pareado incluye cero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base de 3B que se cargue por separado (aproximadamente 6-8 GB en fp16, sin datos confirmados en la model card).
- GPU recomendadas: no especificadas; los ejemplos usan una GPU CUDA generica.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: el ejemplo usa `huggingface_hub==1.33.0` y PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparaciones con clasificadores encoder coreanos fuertes en la informacion disponible. La model card indica explicitamente que no existe una comparacion emparejada contra clasificadores encoder coreanos de referencia, ni estudio de semillas repetidas, ni umbral de abstencion calibrado.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-Korean-NLI-3B | 7.683 (cabeza) + base 3B congelado | No disponible | KLUE 92,52% Macro-F1; XNLI 78,16% | kanana-open-license | Hugging Face |
| Clasificadores encoder coreanos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La tarea compara dos enunciados; no puede establecer la verdad real de una afirmacion.
- No es un detector de alucinaciones validado de forma independiente ni un verificador de verdad.
- El rendimiento en XNLI (0,7816 Macro-F1) es notablemente inferior al de KLUE (0,9252), lo que indica degradacion fuera de distribucion.
- La ganancia sobre el modelo base congelado en KLUE es minima (0,00285) y su intervalo de confianza pareado incluye cero.
- La model card documenta un fallo de inversion sujeto/objeto que permanece visible; una puntuacion alta no garantiza una relacion logica correcta.
- No hay umbral de abstencion calibrado ni validacion en distribucion de produccion.
- El modelo base de 3B debe descargarse por separado; la cabeza lineal sola no es utilizable.
- La licencia `kanana-open-license` es de tipo "other"; deben revisarse sus terminos antes de uso comercial.
- Solo soporta coreano; no hay capacidades multilingues documentadas.
- El codigo Python personalizado del modelo base Kanana debe revisarse antes de cargarlo; se recomienda revisar avisos de seguridad upstream.
- Las puntuaciones pueden variar ligeramente segun el dispositivo (GPU frente a CPU).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-Korean-NLI-3B
- README en coreano: https://huggingface.co/orqan137/Kanana-Korean-NLI-3B/blob/main/README_KO.md
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-v-decide-3b-2611
- Modelos relacionados del autor: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B, https://huggingface.co/orqan137/Kanana-Korean-RequestJSON-3B, https://huggingface.co/orqan137/Kanana-Korean-News-3B
- Perfil del autor: https://huggingface.co/orqan137
- Ejemplos de salida: https://huggingface.co/orqan137/Kanana-Korean-NLI-3B/blob/main/examples/outputs.json
- Visor de ejemplos: https://huggingface.co/orqan137/Kanana-Korean-NLI-3B/blob/main/examples/viewer.html
- Registro de entrenamiento: https://huggingface.co/orqan137/Kanana-Korean-NLI-3B/blob/main/evaluation/training_summary.json
- Historial de epocas: https://huggingface.co/orqan137/Kanana-Korean-NLI-3B/blob/main/evaluation/training_history.json
- Implementacion de entrenamiento: https://huggingface.co/orqan137/Kanana-Korean-NLI-3B/blob/main/fit_head.py
- Paper KLUE (arXiv:2105.09680): https://arxiv.org/abs/2105.09680
- Paper KorNLI (arXiv:2004.03289): https://arxiv.org/abs/2004.03289
- Dataset KLUE: https://huggingface.co/datasets/klue/klue
- Dataset KorNLI: https://huggingface.co/datasets/kakaobrain/kor_nli
