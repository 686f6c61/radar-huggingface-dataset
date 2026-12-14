# NLP-RISE/gpt2moe_dom_hom2_1000mb

## Resumen

El modelo `gpt2moe_dom_hom2_1000mb`, publicado por el grupo NLP-RISE en Hugging Face, es un modelo de lenguaje de tipo GPT-2 con arquitectura Mixture of Experts (MoE), según indican sus etiquetas (`gpt2moe`). Está orientado a lenguas románicas: francés, español, portugués, italiano y gallego, lo que lo sitúa en el nicho de los modelos multilingües centrados en el ámbito romance en lugar del inglés.

El modelo cuenta con aproximadamente 210 millones de parámetros totales según los metadatos del Hub, aunque al tratarse de un MoE el número de parámetros activos por token sería previsiblemente inferior; no se dispone de ese dato. El identificador incluye el sufijo `1000mb`, que sugiere un presupuesto de entrenamiento de alrededor de 1000 millones de unidades (probablemente megabytes de datos o tokens), aunque esta interpretación no está confirmada en la información disponible.

Se trata de un modelo de investigación con escasa tracción (11 descargas, 0 likes), acceso restringido mediante gated access y sin model card pública accesible ni licencia declarada. Su interés es fundamentalmente experimental: explorar arquitecturas MoE sobre GPT-2 para lenguas románicas de recursos medios como el gallego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 con Mixture of Experts (gpt2moe) |
| Parametros totales | 209.843.712 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada de GPT-2, presumiblemente 1024, sin confirmar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | fr, es, pt, it, gl |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La etiqueta `gpt2moe` indica una arquitectura derivada de GPT-2 en la que se sustituyen algunas capas feed-forward por capas de mezcla de expertos. No se dispone de información pública sobre el número de expertos, la función de enrutamiento, el tamaño de cada experto ni la proporción de parámetros activos por token. Tampoco se documenta si el entrenamiento incluyó fases de ajuste fino supervisado o preferencias (RLHF/DPO).

El sufijo `dom_hom2` del identificador podría referirse a una configuración de dominios o de homogeneidad de expertos, pero no hay documentación que lo confirme. La etiqueta `generated-from-wandb` sugiere que el modelo se subió automáticamente desde un experimento de Weights & Biases, lo que refuerza su carácter de artefacto de investigación más que de modelo listo para producción. No se dispone de datos sobre volumen de tokens de entrenamiento ni composición del corpus.

## Capacidades

- Generación de texto en cinco lenguas románicas: francés, español, portugués, italiano y gallego.
- Modelado de lenguaje causal estándar (predicción del siguiente token).
- Capacidad multilingüe limitada al ámbito romance; no se declara soporte de inglés.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta modo de razonamiento explícito ni capacidades de visión o audio.
- No se documentan capacidades de agente ni de instrucción (no consta que sea un modelo instruct).

## Casos de uso

- Investigación sobre arquitecturas MoE en lenguas románicas: el modelo sirve como base para estudiar el comportamiento de la mezcla de expertos en un transformer pequeño entrenado sobre corpus romance.
- Experimentos de modelado de lenguaje para gallego: al incluir `gl` entre sus idiomas, es útil para probar técnicas de adaptación de bajo recurso en esta lengua.
- Generación de texto de dominio general en español y portugués: puede emplearse en prototipos de continuación de texto, siempre que se acepte el acceso restringido y la ausencia de garantías de calidad.
- Evaluación comparativa de tokenizadores multilingües: permite analizar cómo un vocabulario GPT-2 adaptado maneja textos en cinco lenguas próximas.
- Base para fine-tuning supervisado en tareas concretas (clasificación, generación guiada): al ser un modelo pequeño (~210 M de parámetros), el ajuste fino cabe en una sola GPU consumer.
- Reproducción de experimentos de NLP-RISE: útil para quienes quieran replicar o extender los resultados del grupo, dado que el checkpoint se publica junto a metadatos de wandb.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,84 GB solo para pesos (210 M × 4 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en fp16/bf16: alrededor de 0,42 GB para pesos; holgadamente por debajo de 2 GB en total para contextos cortos.
- Cabe en cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con safetensors; conversión a GGUF para llama.cpp u Ollama posible pero no documentada; vLLM y TGI no verificados para esta arquitectura MoE concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt2moe_dom_hom2_1000mb | 209,8 M (MoE) | no disponible | fr, es, pt, it, gl | no disponible | gated |
| GPT-2 base | 124 M | 1024 | inglés | MIT | pública |
| GPT-2 multilingual (p. ej. bases romance) | variable | 1024 | múltiples | variable | pública |
| Modelos MoE pequeños de investigación | variable | variable | variable | variable | variable |

No se dispone de datos de rendimiento comparativo para este modelo; la comparación se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia no declarada: no se puede asumir uso comercial permitido; conviene contactar con el autor.
- Ausencia de model card detallada: no hay información sobre datos de entrenamiento, sesgos ni evaluación.
- Riesgo elevado de alucinación y de texto incoherente, propio de un modelo pequeño de investigación sin ajuste por instrucciones.
- Cobertura lingüística limitada a cinco lenguas románicas; sin soporte declarado de inglés ni de otras familias.
- Longitud de contexto no confirmada; si hereda GPT-2, 1024 tokens, insuficiente para tareas de contexto largo.
- Sin garantías de calidad para producción: 11 descargas y 0 likes indican escasa validación por la comunidad.
- El identificador `1000mb` no está documentado; no debe interpretarse como una cifra verificada de tokens de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/NLP-RISE/gpt2moe_dom_hom2_1000mb
- Perfil del autor: https://huggingface.co/NLP-RISE
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
