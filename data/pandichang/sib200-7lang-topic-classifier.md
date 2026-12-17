# PandiChang/sib200-7lang-topic-classifier

## Resumen

El modelo `sib200-7lang-topic-classifier` es un adaptador LoRA de clasificación de temas (7 clases) entrenado sobre el modelo base `togethercomputer/Qwen3.5-2B`. Lo desarrolla el usuario PandiChang en el contexto del Adaptive Intelligence Challenge (HackCulture x Adaption), empleando la plataforma Adaption (Adaptive Data + AutoScientist) para la adaptación de datos y el ajuste fino. Su propósito es clasificar oraciones cortas en siete idiomas de bajos recursos —wolof (wo), luo, igbo (ig), yoruba (yo), hausa (ha), jemer (km) y lao (lo)— dentro de las etiquetas ciencia/tecnología, viajes, política, deportes, salud, entretenimiento y geografía.

El adaptador pesa aproximadamente 0,1 GB (solo los pesos LoRA, no el modelo base) y se distribuye en formato safetensors mediante la librería PEFT. El modelo base Qwen3.5-2B aporta una ventana de contexto amplia y capacidades multilingües, aunque el adaptador se ha entrenado exclusivamente sobre el split de idioma objetivo del benchmark SIB-200 (4.907 filas: 7 idiomas × 701 oraciones). Es relevante porque demuestra un flujo reproducible de ajuste fino ligero (LoRA r=16, alpha=32, 1 época, lr=1e-5) para tareas de clasificación multilingüe en idiomas con escasos recursos, con sellado de los índices de dev/test para evitar fugas entre oraciones paralelas.

La licencia del adaptador es CC (según los metadatos de Hugging Face), mientras que la model card indica que se publica para uso de investigación y remite a la licencia del modelo base para los pesos originales. El dataset SIB-200 se distribuye bajo CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer causal Qwen3.5-2B (r=16, alpha=32, dropout=0) |
| Parametros totales | No disponible (adaptador de ~0,1 GB; el modelo base Qwen3.5-2B no detalla su conteo exacto en la información) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-2B, no especificada) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | wo (wolof), luo, ig (igbo), yo (yoruba), ha (hausa), km (jemer), lo (lao) |
| Licencia | CC (metadatos HF); la model card indica uso de investigación y remite a la licencia del modelo base |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA acoplado a `togethercomputer/Qwen3.5-2B`, un transformer causal de la familia Qwen3.5. El ajuste se realizó con rango r=16, alpha=32, dropout=0, durante 1 época con tasa de aprendizaje 1e-5, en modalidad de instruction tuning. La tarea es de clasificación de texto en 7 clases, formulada como instrucción al modelo base: se le presenta una oración en uno de los siete idiomas y se le pide una de las siete etiquetas temáticas.

Los datos de entrenamiento provienen del split de idioma objetivo de SIB-200, con 4.907 filas (701 oraciones por idioma). Se aplicó adaptación de datos con Adaption (Adaptive Data + AutoScientist), con una mejora declarada del adaptation score de 7,0 a 7,9. Los índices de las oraciones de dev y test se sellaron de forma estricta en todos los idiomas para impedir que oraciones paralelas del benchmark se filtraran en el entrenamiento. La ejecución de AutoScientist (`82e0e3ff-1088-4d6b-8416-5007ecbe53a1`) finalizó con éxito y un best win rate de 0,5829 (métrica de plataforma, 1 de 3 iteraciones).

## Capacidades

- Clasificación de texto en 7 clases temáticas (ciencia/tecnología, viajes, política, deportes, salud, entretenimiento, geografía) para oraciones cortas.
- Soporte multilingüe para siete idiomas de bajos recursos: wolof, luo, igbo, yoruba, hausa, jemer y lao.
- Instruction tuning: el adaptador responde a instrucciones en lenguaje natural pidiendo una etiqueta.
- Integración con el ecosistema Hugging Face PEFT y Transformers (carga del base + adaptador).
- Capacidades heredadas del modelo base Qwen3.5-2B (generación de texto, razonamiento y tool calling), aunque el adaptador está especializado en clasificación y no se ha evaluado su preservación.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido documentadas para este adaptador.

## Casos de uso

- Clasificación temática de noticias y titulares en idiomas africanos y del sudeste asiático: el adaptador asigna una de las siete etiquetas a oraciones cortas en wolof, luo, igbo, yoruba, hausa, jemer o lao, útil para sistemas de agregación de prensa local con volúmenes bajos de datos etiquetados.
- Enrutamiento de consultas en atención al cliente: clasificar mensajes breves de usuarios en una de siete categorías para dirigirlos al departamento adecuado en mercados con idiomas de bajos recursos.
- Etiquetado asistido de corpus para investigación lingüística: preclasificar oraciones de SIB-200 o corpus similares antes de una revisión humana, reduciendo el coste de anotación manual.
- Moderación y organización de contenido en plataformas comunitarias: asignar temas a publicaciones cortas para facilitar la búsqueda y el filtrado por categoría en idiomas con pocos recursos.
- Pipeline de evaluación de técnicas de adaptación de datos: servir como referencia reproducible del flujo Adaption + LoRA para comparar con otros adaptadores en la misma tarea.
- Prototipado de clasificadores multilingües de bajo coste: al ser un adaptador de ~0,1 GB sobre un base de 2B, permite experimentar con ajuste ligero en entornos con recursos limitados.
- Clasificación de reseñas o encuestas breves: categorizar respuestas abiertas cortas en salud, deportes, viajes, etc., para análisis de opinión temática en mercados emergentes.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Adaption AutoScientist best win rate | 0,5829 | Métrica de plataforma, 1 de 3 iteraciones; no es accuracy ni F1 |
| Referencia local zero-credit (Naive Bayes de n-gramas de caracteres) | dev accuracy 0,6696 / macro-F1 0,6561 (n=693) | No es este modelo; es una línea base de referencia del autor |

No se han publicado resultados de benchmarks de accuracy o F1 del propio adaptador en la información disponible. La única métrica del modelo es el win rate de plataforma (0,5829), que no es directamente comparable con accuracy o macro-F1.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa ~0,1 GB; el modelo base Qwen3.5-2B en precisión completa (fp16/bf16) requiere aproximadamente 4-5 GB de VRAM, más overhead de activaciones y KV cache. No se proporcionan cifras oficiales.
- GPU recomendadas: cualquier GPU con ≥8 GB de VRAM para el base en fp16; en cuantización de 4 bits podría caber en GPUs consumer de 4-6 GB (no verificado en la información).
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060/4060 (8 GB) o superiores con el base en fp16; en cuantización, en GPUs de 4-6 GB (estimación no confirmada).
- Opciones de despliegue: Transformers + PEFT (carga del base y del adaptador vía `PeftModel.from_pretrained`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PandiChang/sib200-7lang-topic-classifier | Adaptador LoRA sobre Qwen3.5-2B (~0,1 GB) | No disponible | Win rate 0,5829 (plataforma); sin accuracy/F1 publicados | CC (metadatos); uso de investigación según model card | Hugging Face |
| Clasificador Naive Bayes de n-gramas de caracteres (línea base del autor) | No aplica (modelo estadístico) | No aplica | dev accuracy 0,6696 / macro-F1 0,6561 (n=693) | No especificada | No publicada como modelo |
| Modelo base togethercomputer/Qwen3.5-2B | 2B (según nombre) | No disponible | No evaluado para esta tarea de clasificación | Según el modelo base | Hugging Face |

No se dispone de otros clasificadores multilingües de SIB-200 comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre un único benchmark (SIB-200) con oraciones cortas; el rendimiento en otros dominios, dialectos o textos más largos no está evaluado.
- No se han publicado métricas de accuracy o macro-F1 del propio adaptador; el win rate de plataforma (0,5829) no equivale a precisión.
- Riesgo de alucinación y de etiquetas incorrectas fuera de la distribución de SIB-200; las predicciones no deben usarse para decisiones de alto impacto.
- Cobertura lingüística limitada a siete idiomas (wo, luo, ig, yo, ha, km, lo); no se documenta comportamiento en otros idiomas.
- Licencia: los metadatos indican CC, pero la model card restringe a uso de investigación y remite a la licencia del modelo base para los pesos originales; verificar antes de uso comercial.
- El dataset SIB-200 es CC BY-SA 4.0, lo que puede imponer obligaciones de atribución y share-alike en productos derivados.
- Dependencia del modelo base Qwen3.5-2B: el adaptador no funciona de forma autónoma y hereda las limitaciones y la licencia del base.
- No se documentan sesgos específicos, pero el entrenamiento en un benchmark pequeño puede reflejar los sesgos de su composición.

## Enlaces

- Hugging Face: https://huggingface.co/PandiChang/sib200-7lang-topic-classifier
- Modelo base: https://huggingface.co/togethercomputer/Qwen3.5-2B
- Dataset SIB-200 (referenciado en la model card): no se proporciona URL directa en la información disponible
- Adaption / Adaptive Intelligence Challenge (HackCulture x Adaption): no se proporciona URL directa en la información disponible
