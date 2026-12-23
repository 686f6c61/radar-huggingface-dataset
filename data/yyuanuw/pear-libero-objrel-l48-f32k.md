# yyuanuw/PEAR-LIBERO-objrel-L48-F32k

## Resumen

PEAR-LIBERO-objrel-L48-F32k es un checkpoint de investigación de robótica publicado por el usuario yyuanuw en Hugging Face. Se trata de un ajuste fino completo (full fine-tune) en precisión bf16 del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, un modelo de 27.356.728.560 parámetros (aproximadamente 27,4 mil millones) orientado a tareas de manipulación robótica sobre el benchmark LIBERO.

El checkpoint explora una variante concreta del método PEAR: añade una cabeza de relación entre objetos (object-relation head) en la capa 48, con pérdida supervisada únicamente sobre los episodios fallidos y una cantidad de señal de entrenamiento igualada a la de la rama que solo usa éxitos. El entrenamiento se realizó mediante SFT offline con learning rate 1,67e-6, batch 32, semilla 1234 y 4 épocas sobre 12.719 rollouts propios (2.815 exitosos), sin datos de LIBERO-Plus ni PRO.

Su relevancia es acotada pero clara para la comunidad de robótica y aprendizaje por imitación: documenta una receta reproducible para aprovechar negativos off-policy en el ajuste de modelos de lenguaje/visión-lenguaje aplicados a control robótico, y sirve como referencia de ablación frente a las variantes sin cabeza de relación o con pérdida sobre todos los episodios. Es un checkpoint de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`), con cabeza adicional de relación entre objetos en la capa 48 |
| Parametros totales | 27.356.728.560 (aproximadamente 27,4 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (el sufijo F32k del nombre sugiere 32k, sin confirmar en la model card) |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 54,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, un transformer de la familia Qwen3.5 con aproximadamente 27,4 mil millones de parámetros, adaptado previamente al benchmark LIBERO mediante el método PEAR. Sobre esa base, este checkpoint aplica un ajuste fino completo en bf16 con una innovación concreta: una cabeza de predicción de relaciones entre objetos situada en la capa 48, entrenada con una pérdida de acción tipo RS (RS action loss) más la pérdida de la cabeza de relación.

La particularidad del entrenamiento es el tratamiento de los negativos off-policy. La pérdida de la cabeza de relación se calcula únicamente sobre los episodios fallidos, pero la cantidad de señal se iguala a la de la rama de ablación que entrena solo con éxitos, de modo que la comparación entre ambas variantes sea justa. El conjunto de datos son 12.719 rollouts generados por el propio autor, de los cuales 2.815 son exitosos; no se incluyeron datos de LIBERO-Plus ni PRO. El procedimiento es SFT offline con learning rate 1,67e-6, batch 32, semilla 1234 y 4 épocas. No se documenta en la información disponible el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Control robótico sobre el benchmark LIBERO: el pipeline declarado en el Hub es `robotics`, y el ajuste se realizó sobre rollouts de tareas LIBERO.
- Predicción de relaciones entre objetos mediante la cabeza dedicada en la capa 48, orientada a modelar la observación en escenarios de manipulación.
- Aprendizaje de negativos off-policy: la receta incorpora episodios fallidos como señal supervisada, algo poco habitual en SFT de robótica.
- Generación de acciones condicionada por observación, heredada del modelo base PEAR-LIBERO.
- Capacidades de lenguaje, visión, tool calling, agentes o razonamiento multi-paso: no disponibles en la información proporcionada; el checkpoint está especializado en robótica y no se documentan estas habilidades.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en aprendizaje por imitación con negativos: el checkpoint sirve como punto de partida para estudiar cómo los episodios fallidos mejoran la política en tareas LIBERO, comparando directamente con la variante entrenada solo con éxitos.
- Ablación de arquitectura de cabezas auxiliares: al añadir una cabeza de relación entre objetos en la capa 48, permite medir el efecto de supervisión estructurada sobre la representación interna del modelo en tareas de manipulación.
- Reproducción de recetas de ajuste fino completo: documenta hiperparámetros concretos (lr 1,67e-6, batch 32, 4 épocas, semilla 1234) sobre 12.719 rollouts, útil para replicar o escalar el entrenamiento.
- Evaluación de generalización fuera de distribución: al excluir LIBERO-Plus y PRO del entrenamiento, el checkpoint es un candidato para medir transferencia a variantes más difíciles del benchmark.
- Estudio de igualación de señal en pérdidas auxiliares: la técnica de igualar la cantidad de señal de la cabeza de relación a la de la rama de solo éxitos es reutilizable en otros dominios con datos desbalanceados.
- Base para experimentos de política visuomotora con modelos de lenguaje: el modelo puede integrarse en pipelines de investigación que convierten observaciones en acciones discretas o continuas, siempre en entorno de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55 GB solo para pesos (27,4 B × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 80 GB.
- Cuantización: no se documentan cuantizaciones oficiales; con cuantización a 8 bits el modelo rondaría 27-30 GB, y a 4 bits unos 14-16 GB, pero son estimaciones no verificadas en la model card.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bf16 sin cuantizar; en consumer GPU solo cabría con cuantización agresiva (por ejemplo, RTX 4090 de 24 GB a 4 bits, con margen ajustado).
- Opciones de despliegue: no se documentan en la información disponible; al ser safetensors de la familia Qwen3.5, cabría esperar compatibilidad con vLLM, TGI o transformers, pero no está confirmado para esta cabeza de robótica.
- Latencia y throughput: no disponibles.
- Espacio en disco: el repositorio ocupa 54,7 GB, por lo que se necesita ese espacio para la descarga completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yyuanuw/PEAR-LIBERO-objrel-L48-F32k | 27,4 B | no disponible | Robótica LIBERO con cabeza de relación en capa 48 y negativos off-policy | no disponible | Hugging Face (0 descargas, 0 likes) |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only | no disponible (base del anterior) | no disponible | Robótica LIBERO, PEAR sin cabeza de relación | no disponible | Hugging Face (modelo base) |
| Variantes de ablación del mismo autor (solo éxitos, pérdida completa) | 27,4 B (previsible) | no disponible | Ablaciones de la receta PEAR | no disponible | no disponible en la información proporcionada |

La comparación directa más informativa es con el modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, del que este checkpoint es un ajuste fino completo. No se dispone de datos de rendimiento ni de licencia para ninguno de los dos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: la propia model card lo etiqueta como "Research checkpoint", por lo que no debe asumirse robustez para producción.
- Licencia no disponible: no se especifica la licencia del checkpoint ni la del modelo base, lo que impide confirmar si el uso comercial está permitido.
- Idiomas no disponibles: no se documenta el soporte multilingüe, y el modelo está especializado en robótica.
- Dominio muy restringido: entrenado sobre rollouts propios de LIBERO (12.719 episodios, 2.815 exitosos); el comportamiento fuera de ese benchmark no está caracterizado.
- Datos de entrenamiento limitados: 4 épocas sobre un conjunto pequeño y generado por el propio autor, con riesgo de sobreajuste a la distribución de esas tareas.
- Exclusión deliberada de LIBERO-Plus y PRO: no se ha entrenado con esas variantes, lo que puede afectar al rendimiento en versiones más difíciles del benchmark.
- Cabeza auxiliar específica: la cabeza de relación en la capa 48 es una modificación arquitectónica que puede requerir código personalizado para cargar y ejecutar el modelo.
- Sin benchmarks publicados: no hay métricas verificables de éxito en tareas LIBERO en la información disponible.
- Riesgo de alucinación en salidas de lenguaje: no evaluado; el modelo no está pensado para generación de texto general.
- Tamaño y despliegue: 54,7 GB en disco y aproximadamente 55 GB de VRAM en bf16 dificultan la reproducción en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-F32k
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
