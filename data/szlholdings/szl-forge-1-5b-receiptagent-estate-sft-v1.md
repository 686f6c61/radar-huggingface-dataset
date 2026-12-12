# SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent-estate-sft-v1

## Resumen

SZL-Forge-1.5B-ReceiptAgent-estate-sft-v1 es un adaptador LoRA (PEFT) publicado por SZLHOLDINGS sobre un modelo base propio, SZL-Forge-1.5B-ReceiptAgent, de aproximadamente 1.540 millones de parámetros. El adaptador se presenta bajo el nombre de visualización "Chimpu 1.5B-estate-sft-v1" y está orientado a la generación de texto, presumiblemente en el dominio de procesamiento de recibos y documentos financieros, a juzgar por el identificador "ReceiptAgent".

El artefacto es un ajuste fino supervisado (SFT) de una sola ejecución: 200 pasos de entrenamiento, con una pérdida que pasa de 13,79 a 13,23 (mínimo de 13,15), es decir, una reducción de apenas el 4 % respecto al valor inicial. El propio autor no formula ninguna afirmación de calidad y remite a un fichero de recibo (`model_receipt.json`) para los datos medidos. El repositorio tiene un tamaño efectivo de 0,0 GB, lo que es coherente con un adaptador LoRA de rango 16 y no con pesos completos.

La relevancia de esta ficha es limitada desde el punto de vista técnico: se trata de un adaptador experimental de nicho, con 32 descargas y sin documentación sobre el corpus de entrenamiento, la arquitectura del modelo base ni evaluaciones. Resulta útil como ejemplo de publicación con trazabilidad de recibos, pero no como componente listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre transformer; arquitectura del base no documentada) |
| Parámetros totales | 1.543.714.304 (según safetensors del repo) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; la cuantización del base no se especifica) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 ("r16 resume" en la model card) entrenado mediante SFT sobre el modelo base SZL-Forge-1.5B-ReceiptAgent, que a su vez procede de una copia local en el volumen de entrenamiento del autor y no de un identificador de Hugging Face. La model card no describe la arquitectura interna del base (número de capas, dimensión oculta, mecanismo de atención ni tokenizador), por lo que no es posible confirmar si se trata de un transformer denso convencional u otra variante.

Los datos de entrenamiento son escasos: 200 pasos, 138,9 segundos de ejecución en una única GPU (gpu=0), con pérdida inicial de 13,788, mínima de 13,147 y final de 13,228. La relación pérdida final/inicial es 0,96, un descenso marginal que sugiere un ajuste muy superficial o un problema de configuración (learning rate, datos o formato de las etiquetas). No se documenta el volumen de tokens, la composición del corpus, ni si hubo RLHF, DPO o cualquier etapa posterior al SFT.

## Capacidades

- Generación de texto condicionada al dominio de recibos y documentación financiera, según el identificador del modelo base.
- Ajuste fino mediante LoRA r16, lo que permite cargarlo sobre el base sin modificar los pesos originales.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según el campo de idiomas del repo.
- Modo de razonamiento explícito (etiquetas think), visión o audio: no disponible.

## Casos de uso

- Extracción de campos de recibos en un prototipo de laboratorio: el adaptador puede cargarse sobre SZL-Forge-1.5B-ReceiptAgent para experimentar con la generación de campos estructurados a partir de texto de tickets, siempre que se valide la salida con reglas externas.
- Evaluación comparativa de adaptadores LoRA: sirve como referencia para medir el efecto de un SFT de 200 pasos frente al modelo base en tareas de extracción documental.
- Docencia y reproducción de pipelines PEFT: el recibo de entrenamiento incluido permite reproducir la ejecución y estudiar la trazabilidad de artefactos en el Hub.
- Pruebas de integración con la librería PEFT: útil para verificar la carga de adaptadores en entornos de desarrollo antes de abordar modelos mayores.
- Generación de borradores de descripciones de gastos: con supervisión humana, puede redactar resúmenes de transacciones a partir de texto de recibos, sin garantías de exactitud numérica.
- No se recomienda su uso en atención al cliente, producción financiera ni pipelines de CI/CD sin una evaluación previa, dado que no hay benchmarks ni documentación del corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador aislado. Para el modelo base de 1.540 millones de parámetros, una estimación orientativa en FP16 sería de unos 3 GB de pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits, alrededor de 1,6 GB, y en 4 bits, cerca de 0,9 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el base cabría en GPUs de consumo como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090 de 24 GB en FP16.
- Compatibilidad con GPU de consumo: probable en FP16 para el base de 1,5B, aunque no verificado por el autor.
- Opciones de despliegue: PEFT para cargar el adaptador, más vLLM, llama.cpp, Ollama o TGI para servir el base, siempre que se conviertan los pesos al formato adecuado. La model card no documenta ninguna integración.
- Latencia y throughput: no disponibles. El único dato de rendimiento es el tiempo de entrenamiento (138,9 s para 200 pasos en una GPU no identificada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SZL-Forge-1.5B-ReceiptAgent-estate-sft-v1 | 1,54B (base) | no disponible | apache-2.0 | safetensors (LoRA) | Adaptador SFT de 200 pasos, sin benchmarks |
| SZL-Forge-1.5B-ReceiptAgent (base) | 1,54B | no disponible | no disponible | no disponible | Modelo base del adaptador; sin ficha pública detallada |
| Alternativas de 1-2B para extracción documental | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría.

## Limitaciones y advertencias

- La pérdida apenas desciende durante el entrenamiento (de 13,79 a 13,23), lo que indica un ajuste muy limitado y pone en duda la utilidad práctica del adaptador.
- El autor declara explícitamente que no formula ninguna afirmación de calidad sobre el modelo.
- No se documenta el corpus de entrenamiento, por lo que se desconocen los sesgos potenciales.
- Riesgo elevado de alucinación en tareas de extracción de datos numéricos (importes, fechas, identificadores fiscales), donde un error tiene consecuencias directas.
- Idiomas: solo inglés declarado; no se garantiza un comportamiento correcto en castellano.
- Longitud de contexto desconocida, lo que impide planificar su uso con documentos largos.
- El modelo base procede de una copia local del volumen de entrenamiento del autor y no de un identificador de Hugging Face, lo que dificulta la reproducibilidad y la verificación de la procedencia.
- Licencia apache-2.0 permite uso comercial del adaptador, pero la licencia del modelo base no está confirmada en la información disponible; conviene verificarla antes de cualquier despliegue.
- El repositorio tiene 32 descargas y ningún "like", sin evidencia de uso en producción ni validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent-estate-sft-v1
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent-estate-sft-v1/blob/bfa7a78a878c3f1caa01d8f880eb8bcb2d2a95bc/model_receipt.json
- Modelo base: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent
- Paper, blog o demo: no disponible
