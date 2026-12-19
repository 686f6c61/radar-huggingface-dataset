# richardyoung/Qwen2.5-32B-Instruct-DiM-heretic-GGUF

## Resumen

`richardyoung/Qwen2.5-32B-Instruct-DiM-heretic-GGUF` es una cuantización en formato GGUF de un modelo derivado de Qwen2.5-32B-Instruct, publicado por el usuario richardyoung. Se trata de una variante "abliterated" (eliminación de la dirección de rechazo en el espacio de activaciones) que, según los tags del repositorio, persigue un comportamiento menos restrictivo ("uncensored") manteniendo la base instruct de Qwen2.5. El modelo se distribuye exclusivamente en GGUF para su uso con llama.cpp y Ollama, con cuantizaciones generadas mediante imatrix.

El modelo base tiene 32.763.876.352 parámetros (aproximadamente 32,8 mil millones) y hereda la arquitectura transformer densa de Qwen2.5-32B-Instruct. El repositorio ocupa 104,9 GB, lo que refleja la multiplicidad de cuantizaciones publicadas. La licencia declarada es Apache 2.0 y el único idioma etiquetado es inglés, aunque al derivar de Qwen2.5 conserva parte del multilingüismo del modelo original.

Su relevancia es acotada: se trata de un experimento de investigación con 2 descargas y 1 like en el momento de la consulta, con acceso restringido (gated) y sin benchmarks publicados. Es útil para quienes necesitan ejecutar localmente un modelo de ~32B sin filtros de rechazo, pero no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-32B-Instruct) |
| Parametros totales | 32.763.876.352 (~32,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-32B-Instruct soporta hasta 131.072 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | GGUF con cuantizaciones generadas mediante imatrix (niveles concretos no disponibles) |
| Idiomas soportados | Ingles (etiquetado); multilingue parcial heredado del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF de `richardyoung/Qwen2.5-32B-Instruct-DiM-heretic`, que a su vez deriva de Qwen2.5-32B-Instruct. La arquitectura subyacente es un transformer denso de 32,8B parámetros con atención por grupos (GQA) y las mejoras estándar de la familia Qwen2.5 (RoPE, SwiGLU, normalización RMSNorm). No se dispone de información sobre el proceso de entrenamiento del modelo base en la información proporcionada.

La innovación técnica declarada es la técnica "abliterated" y "heretic": se interviene el espacio de activaciones para suprimir la dirección asociada al rechazo de peticiones, de modo que el modelo deja de negarse a responder ciertos temas. El sufijo "DiM" y la referencia al paper arXiv:2611.17846 aparecen en los tags, pero no se detalla su significado ni el contenido del paper en la información disponible. Las cuantizaciones GGUF se han generado con imatrix (importance matrix), lo que típicamente mejora la fidelidad de las cuantizaciones de baja precisión respecto a métodos sin matriz de importancia.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen2.5-32B-Instruct.
- Razonamiento y matemáticas: capacidades del modelo base Qwen2.5-32B-Instruct, no verificadas en esta variante.
- Generación de código: heredada del modelo base, no verificada tras la ablación.
- Modo instruct: el modelo está ajustado para seguir instrucciones y mantener conversaciones multi-turno.
- Comportamiento "uncensored": la ablación reduce los rechazos ante peticiones que el modelo original declinaría.
- Soporte de tool calling / function calling: no disponible en la información proporcionada para esta variante.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: el tag de idioma solo declara inglés; el multilingüismo del base no está confirmado.
- Capacidades especiales (visión, audio, thinking mode): no disponibles; el modelo es solo texto.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve para estudiar cómo la ablación de la dirección de rechazo afecta al comportamiento, comparando respuestas con el Qwen2.5-32B-Instruct original en un entorno controlado.
- Evaluación de cuantizaciones GGUF: al publicarse múltiples cuantizaciones con imatrix, es útil para medir la degradación de calidad entre niveles de cuantización en un modelo de 32B.
- Generación de texto creativo sin filtros: escritura de ficción o guiones con temáticas que el modelo original rechazaría, ejecutada localmente con llama.cpp u Ollama.
- Despliegue local en estaciones de trabajo: con GGUF y llama.cpp, puede ejecutarse en una GPU consumer de gama alta (por ejemplo, RTX 4090 con cuantizaciones Q4) para tareas de generación de texto sin conexión.
- Red teaming y pruebas de robustez: útil para generar prompts adversarios o contenido que sirva de base a evaluaciones de seguridad de otros sistemas.
- Experimentos académicos reproducibles: al estar en GGUF y con licencia Apache 2.0, facilita la replicación de experimentos de ablación en entornos con recursos limitados.
- Base para fine-tuning posterior: el modelo puede servir como punto de partida para ajustes específicos donde se quiera partir de un modelo sin rechazos, siempre que se asuma el riesgo ético y legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 32,8B en GGUF ocupa aproximadamente 4,5-5 GB por cada bit por peso. En Q4_K_M serían unos 19-20 GB; en Q5 unos 23-24 GB; en Q8 unos 34-35 GB. Estos valores son estimaciones basadas en el tamaño del modelo, no datos publicados en la ficha.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de 24 GB (RTX 3090/4090) para cuantizaciones Q4 con offload parcial a CPU.
- Cabe en consumer GPU: sí, en RTX 3090/4090 (24 GB) con cuantizaciones Q4 y ventana de contexto moderada; en GPUs de 16 GB requeriría offload a RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama (tags del repositorio), y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa, por lo que no son opciones directas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| richardyoung/Qwen2.5-32B-Instruct-DiM-heretic-GGUF | 32,8B | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF, acceso restringido |
| Qwen2.5-32B-Instruct (original) | 32,8B | 131.072 tokens (según documentación de Qwen) | Benchmarks públicos de Qwen | Apache 2.0 | Pesos safetensors y GGUF comunitarios |
| Qwen2.5-32B-Instruct-GGUF (cuantizaciones comunitarias, p. ej. Qwen) | 32,8B | 131.072 tokens | Similar al original | Apache 2.0 | GGUF público |
| Modelos abliterated de 32B de otros autores | ~32B | Variable | Sin benchmarks comparables | Variable | GGUF/safetensors |

La comparativa se limita a la familia Qwen2.5-32B porque no se dispone de datos de rendimiento de esta variante abliterated. Frente al Qwen2.5-32B-Instruct original, la diferencia principal es la supresión del rechazo, a costa de una posible degradación en tareas que dependen de la alineación de seguridad y sin benchmarks que cuantifiquen el impacto.

## Limitaciones y advertencias

- La ablación de la dirección de rechazo puede degradar la calidad general del modelo y aumentar la probabilidad de generar contenido dañino, ilegal o sesgado.
- Riesgo de alucinación: no hay evaluación publicada; el modelo base Qwen2.5-32B-Instruct tiene alucinaciones conocidas, y la ablación puede agravarlas.
- Solo se declara inglés como idioma soportado; el rendimiento en castellano no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo "uncensored" puede incumplir políticas de proveedores, términos de servicio o normativa aplicable según el caso de uso.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente al modelo original.
- Repositorio con muy poca tracción (2 descargas, 1 like): no hay validación comunitaria ni mantenimiento garantizado.
- El tag arxiv:2611.17846 no se ha podido verificar en la información proporcionada; la técnica "DiM" no está documentada en la ficha.
- El tamaño del repositorio (104,9 GB) implica un coste de almacenamiento y descarga considerable si se quieren todas las cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-32B-Instruct-DiM-heretic-GGUF
- Modelo base (no GGUF): https://huggingface.co/richardyoung/Qwen2.5-32B-Instruct-DiM-heretic
- Paper referenciado en tags: https://arxiv.org/abs/2611.17846 (no verificado)
- Qwen2.5-32B-Instruct (modelo original): https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
