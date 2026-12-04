# pranil00/Yi-1_5-6B-bnb-4bit-BYM

## Resumen

Yi-1_5-6B-bnb-4bit-BYM es una variante del modelo Yi-1.5-6B de 01.AI a la que se le ha aplicado una técnica de ablación de rango arbitrario (Arbitrary-Rank Ablation, ARA) para eliminar el comportamiento de rechazo (refusal removal). El modelo lo ha producido de forma autónoma la herramienta Break Your Model (BYM), desarrollada por Pranil Shah, y lo publica el usuario pranil00 en Hugging Face bajo licencia Apache 2.0.

El modelo parte de los pesos originales de Yi-1.5-6B, una arquitectura transformer densa de aproximadamente 6.000 millones de parámetros, y los ha modificado mediante ablación de direcciones en el espacio de activaciones para suprimir las respuestas de negativa. Los pesos se distribuyen en formato bnb-4bit, es decir, cuantizados a 4 bits con bitsandbytes, lo que reduce el tamaño del repositorio a unos 0,1 GB (dato que conviene verificar, ya que un modelo de 6B en 4 bits debería ocupar varios GB).

La relevancia de esta ficha es doble: por un lado, documenta un caso de modelo "abliterated" orientado a investigación de seguridad y evaluación de alineamiento; por otro, sirve de ejemplo de un artefacto generado automáticamente por una herramienta de modificación de pesos, con las implicaciones de trazabilidad y reproducibilidad que ello conlleva. No se dispone de información sobre el proceso de entrenamiento posterior ni sobre evaluaciones de rendimiento del modelo modificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Yi-1.5-6B) |
| Parametros totales | Aproximadamente 6.000 millones (heredados de Yi-1.5-6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Yi-1.5-6B soporta 4.096 tokens, ampliable a 32.768) |
| Tipos de cuantizacion | bnb-4bit (bitsandbytes 4 bits); no se documentan otras variantes |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizados con bitsandbytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Yi-1.5-6B de 01.AI: un transformer denso con atención multi-cabeza estándar, aproximadamente 6.000 millones de parámetros y una ventana de contexto nativa de 4.096 tokens (extensible a 32.768 mediante ajuste). Sobre esos pesos, la herramienta Break Your Model aplica una ablación de rango arbitrario (ARA): identifica las direcciones en el espacio de activaciones asociadas al comportamiento de rechazo y las proyecta fuera de la matriz de pesos, de modo que el modelo deja de generar respuestas de negativa ante peticiones que el modelo original rechazaría.

No se dispone de información sobre el número de tokens utilizados en la ablación, la composición del dataset de calibración ni si hubo fases de RLHF o DPO posteriores. La model card indica que el proceso se ejecutó de forma autónoma en Apple Silicon con Metal (mps) y que los pesos se extrajeron y modificaron a partir de los pesos base originales. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Yi-1.5-6B.
- Generación de código y resolución de problemas matemáticos, capacidades propias de la familia Yi-1.5.
- Supresión del comportamiento de rechazo: el modelo está diseñado para no generar negativas ante peticiones que el modelo original rechazaría, lo que lo hace útil para investigación de seguridad y evaluación de alineamiento.
- Soporte de conversaciones multi-turno, sujeto a la ventana de contexto del modelo base.
- Capacidades multilingües: no documentadas en la información proporcionada; el modelo base Yi-1.5 tiene soporte para inglés y chino principalmente.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito (thinking mode) en esta variante.

## Casos de uso

- Investigación de seguridad y alineamiento: el modelo permite estudiar cómo se comporta un modelo sin capa de rechazo y comparar sus respuestas con las del modelo original para analizar qué direcciones de activación codifican el comportamiento de negativa.
- Evaluación de técnicas de ablación: sirve como artefacto de referencia para validar la herramienta Break Your Model y medir la eficacia y los efectos secundarios de la ablación de rango arbitrario.
- Pruebas de robustez de filtros de contenido: permite comprobar si los sistemas de moderación externos detectan respuestas que un modelo alineado habría bloqueado.
- Generación de texto creativo sin restricciones de rechazo: para proyectos de escritura que requieran respuestas a peticiones que el modelo base rechazaría, siempre dentro de un marco legal y ético.
- Docencia y divulgación sobre alineamiento: ilustra de forma práctica qué es un modelo "abliterated" y cómo se obtiene, con un caso reproducible mediante la herramienta BYM.
- Experimentación con cuantización 4 bits en Apple Silicon: el formato bnb-4bit y la ejecución en mps permiten probar el modelo en equipos con memoria unificada, útil para prototipos locales.
- Análisis de sesgos y comportamientos emergentes: comparar las respuestas del modelo ablacionado con las del original ayuda a identificar qué comportamientos cambian más allá del rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de 6B en 4 bits requiere aproximadamente 3,5-4 GB de VRAM para los pesos, más overhead de activaciones y caché KV (típicamente 1-2 GB adicionales según la longitud de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para despliegues de producción; también es ejecutable en Apple Silicon con memoria unificada mediante mps, tal como indica la model card.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en cuantización 4 bits.
- Opciones de despliegue: transformers con bitsandbytes, vLLM (si se convierte a un formato compatible), llama.cpp u Ollama (requiere conversión a GGUF, no incluida en el repositorio), TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Yi-1_5-6B-bnb-4bit-BYM | ~6B | No disponible (base: 4.096-32.768) | Apache 2.0 | Variante ablacionada, cuantizada a 4 bits, sin benchmarks publicados |
| Yi-1.5-6B (01.AI) | ~6B | 4.096-32.768 | Apache 2.0 | Modelo base alineado, con benchmarks publicados por el autor original |
| Modelos abliterated de la comunidad (p. ej. variantes de Llama o Mistral) | 7-8B | Variable | Según modelo base | Mismo propósito de eliminación de rechazo, ecosistema más maduro |

No se dispone de datos de rendimiento del modelo ablacionado que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La ablación de rechazo elimina barreras de seguridad: el modelo puede generar contenido que el modelo original bloquearía, con implicaciones legales y éticas para su uso en producción.
- Riesgo elevado de alucinación y de respuestas incorrectas, ya que la modificación de pesos puede degradar capacidades del modelo base; no hay benchmarks que lo verifiquen.
- El tamaño del repositorio (0,1 GB) es anómalamente pequeño para un modelo de 6B en 4 bits, lo que sugiere que los pesos pueden estar incompletos o no ser cargables; conviene verificar antes de usarlo.
- No se documentan idiomas soportados ni evaluación multilingüe; el modelo base está orientado principalmente a inglés y chino.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin rechazo en aplicaciones comerciales puede incumplir normativas de moderación de contenido según la jurisdicción.
- La trazabilidad del proceso de ablación es limitada: la model card no detalla el dataset de calibración ni los parámetros exactos utilizados.
- No hay garantías de que el modelo mantenga las capacidades de tool calling o razonamiento del original tras la modificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/Yi-1_5-6B-bnb-4bit-BYM
- Herramienta Break Your Model: https://github.com/PranilShah-08/break-your-model
- Modelo base Yi-1.5-6B de 01.AI (referencia): https://huggingface.co/01-ai/Yi-1.5-6B
