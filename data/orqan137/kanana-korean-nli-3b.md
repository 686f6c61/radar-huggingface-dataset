# orqan137/Kanana-Korean-NLI-3B

## Resumen

Kanana-Korean-NLI-3B es un clasificador de inferencia de lenguaje natural (NLI) para coreano que determina si una hipotesis esta respaldada (entailment), es contradictoria (contradiction) o es neutral respecto a una premisa en coreano. Lo publica el usuario independiente orqan137 sobre el modelo base kakaocorp/kanana-2-v-decide-3b-2611 (3B parametros de Kakao), y no es una publicacion oficial de Kakao.

Tecnicamente es una cabeza lineal de 7.683 parametros entrenada sobre embeddings congelados del modelo base de 3B: no se ajusta el modelo base ni se usa LoRA. Se entreno con 6.000 ejemplos etiquetados de KLUE NLI (900 de desarrollo) y se evalua sobre 8.009 pares de frases, con Macro-F1 de 0,9252 en validacion de KLUE y 0,7816 en XNLI.

Su relevancia es practica: ofrece un punto de partida reproducible y ligero para integrar comprobacion de coherencia entre frases coreanas en pipelines de aplicaciones, aunque el autor advierte explicitamente de que no es un detector validado de alucinaciones en RAG ni un verificador de verdad factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal (regresion logistica) de 7.683 parametros sobre embeddings congelados de un modelo base transformer de 3B (Kanana) |
| Parametros totales | 7.683 parametros entrenables en la cabeza; modelo base de 3B aparte |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la dicta el modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko) |
| Licencia | kanana-open-license (licencia abierta de Kanana; revisar terminos en LICENSE) |
| Formato de pesos | Safetensors (classifier.safetensors); libreria pytorch |

## Arquitectura y entrenamiento

El modelo es una cabeza de clasificacion lineal de 7.683 parametros (pesos y sesgo) entrenada sobre las representaciones congeladas del modelo base kakaocorp/kanana-2-v-decide-3b-2611. El modelo base no se modifica ni se le aplica fine-tuning completo o LoRA: los pesos de Kanana permanecen congelados y se requieren de forma separada (no se incluyen en el repositorio).

El entrenamiento uso 6.000 ejemplos etiquetados de KLUE NLI y 900 de desarrollo, con objetivo de entropia cruzada, optimizador AdamW (lr 0,003, weight decay 0,01, batch 256, seed 137). Se completaron 13 epocas y se selecciono la 7 segun Macro-F1 de desarrollo. El codigo de entrenamiento publicado reproduce exactamente los tensores y el historial de entrenamiento almacenados a partir de las mismas caracteristicas congeladas.

## Capacidades

- Clasificacion de pares de frases en coreano en tres etiquetas: entailment, neutral y contradiction.
- Salida con etiqueta y puntuaciones normalizadas.
- Perfil adicional "translated" para pares procedentes de traducciones al coreano, seleccionable explicitamente.
- Tarea de NLI sobre premisa e hipotesis; no genera texto ni razona de forma abierta.
- Capacidad multilingue limitada al coreano.
- No incluye tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Comprobacion de coherencia en buscadores y QA: dado un parrafo recuperado (premisa) y una frase candidata de respuesta (hipotesis), clasificar si la respalda, la contradice o es neutral, como filtro previo a presentar resultados.
- Validacion de resumenes extractivos: verificar que cada frase del resumen este implicada por el texto fuente antes de mostrarlo.
- Deteccion de contradicciones en bases de conocimiento coreanas: comparar afirmaciones nuevas contra entradas existentes y marcar conflictos para revision humana.
- Filtrado de pares en construccion de datasets: descartar pares de frases contradictorios o no relacionados en tareas de parafrasis o generacion.
- Moderacion de afirmaciones en foros: marcar respuestas que contradicen la premisa de un hilo o contexto proporcionado para revision.
- Evaluacion de coherencia en pipelines de generacion aumentada (RAG) como senal auxiliar, no como verificador de verdad; util por su bajo coste de inferencia sobre el modelo base congelado.
- Investigacion reproducible de NLI en coreano: punto de partida con codigo y registros de entrenamiento publicados para comparar cabezas lineales sobre embeddings de Kanana.

## Benchmarks y rendimiento

| Split | Ejemplos | Macro-F1 con base congelado | Macro-F1 cabeza publicada |
|---|---:|---:|---:|
| Validacion KLUE | 3.000 | 0,9223 | 0,9252 |
| XNLI test (KorNLI), deduplicado | 5.009 | 0,7776 | 0,7816 |

| Perfil (Macro-F1) | KLUE validation (3.000) | XNLI test (5.009) | XNLI held out (798) |
|---|---:|---:|---:|
| Default | 92,52% | 78,16% | 79,50% |
| Translated | 92,20% | 83,21% | 82,47% |

Notas del autor: la mejora sobre KLUE es de 0,00285 y su intervalo emparejado incluye cero; en XNLI test el perfil translated sube la recall de entailment de 65,09% a 81,26% y baja la de neutral de 92,27% a 82,03%. No hay comparacion con clasificadores encoder coreanos fuertes ni estudio con multiples semillas.

## Requisitos de hardware

- VRAM estimada: requiere cargar el modelo base Kanana de 3B (pesos en precision de inferencia, alrededor de 6-7 GB en fp16/bf16) mas la cabeza lineal de 7.683 parametros; la cuantizacion no esta documentada.
- GPU recomendadas: GPU consumer de 8-12 GB (por ejemplo RTX 3060 12 GB, RTX 4070) puede ser suficiente para el base en bf16; A100/H100 para lotes grandes.
- Opciones de despliegue: la model card indica PyTorch con codigo Python personalizado en el modelo base; vLLM, llama.cpp, Ollama o TGI no estan documentados para esta cabeza.
- Latencia y throughput: no disponibles. El coste dominante es el pase por el modelo base de 3B por cada par de frases.

## Comparativa con modelos similares

No hay datos en la informacion disponible para comparar rendimiento con clasificadores NLI coreanos (por ejemplo, basados en KLUE-RoBERTa o XLM-R) ni con otros modelos de la misma tarea. La model card reconoce que falta una comparacion emparejada contra clasificadores encoder coreanos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-Korean-NLI-3B | Cabeza 7.683 + base 3B congelado | No disponible | Macro-F1 0,9252 (KLUE val), 0,7816 (XNLI test) | kanana-open-license | Hugging Face, comunidad |
| Clasificadores NLI encoders coreanos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un detector validado de alucinaciones en RAG ni un verificador de verdad factual; solo clasifica la relacion entre dos frases.
- El autor documenta un fallo de inversion sujeto/objeto visible en los ejemplos grabados.
- Rendimiento externo (XNLI Macro-F1 0,7816) notablemente inferior al de KLUE (0,9252).
- Sin estudio de multiples semillas, sin umbral de abstención calibrado y sin validacion en distribucion de produccion.
- La cabeza es pequena, pero la inferencia exige cargar igualmente el modelo base de 3B.
- Solo coreano; no hay soporte documentado para otros idiomas.
- Licencia "other" (kanana-open-license): revisar terminos y restricciones de uso comercial antes de desplegar.
- El modelo base contiene codigo Python personalizado: inspeccionarlo y revisar avisos de seguridad antes de ejecutar.
- Es un modelo comunitario, no una publicacion oficial de Kakao.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-Korean-NLI-3B
- README en coreano: https://huggingface.co/orqan137/Kanana-Korean-NLI-3B/blob/main/README_KO.md
- Dataset KLUE: https://huggingface.co/datasets/klue/klue
- Dataset KorNLI: https://huggingface.co/datasets/kakaobrain/kor_nli
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-v-decide-3b-2611
- Perfil del autor: https://huggingface.co/orqan137
- Modelos relacionados: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B , https://huggingface.co/orqan137/Kanana-Korean-RequestJSON-3B , https://huggingface.co/orqan137/Kanana-Korean-News-3B
- Agent tools: https://huggingface.co/orqan137/Kanana-OR137-Agent-Decisions
- Articulo arXiv 2004.03289: https://arxiv.org/abs/2004.03289
- Articulo arXiv 2105.09680: https://arxiv.org/abs/2105.09680
