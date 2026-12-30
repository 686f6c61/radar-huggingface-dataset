# ScAGI/AGILLM-3-v21-700M-Reasoning-v2

## Resumen

AGILLM-3 v21 700M · Reasoning v2 es un checkpoint experimental de generación de texto en inglés desarrollado por ScAGI, derivado del modelo base ScAGI/AGILLM-3-v21-2x700M-MoE (en concreto del checkpoint original de 700M de parámetros allí almacenado). Añade un pequeño bloque de refinamiento recurrente de tipo LoRA sobre el checkpoint original para producir respuestas con un desarrollo intermedio y una respuesta final ("worked answer" y "final answer"), orientado a tareas de razonamiento aritmético elemental.

Es relevante por dos motivos: primero, porque documenta de forma inusualmente transparente un proceso de ajuste con LoRA y múltiples pasadas de refinamiento (con evaluaciones comparativas entre un control de una pasada y un esquema "Mix25 Simplex" de dos pasadas); segundo, porque expone de forma explícita sus límites, con resultados muy bajos en el checkpoint original (0 respuestas finales correctas sobre 180 preguntas generadas) y mejoras modestas tras el ajuste (25-28 aciertos según configuración). Es, por tanto, un artefacto de investigación más que un modelo listo para producción.

El repositorio ocupa 2,6 GB e incluye un fichero independiente fusionado (`agillm3-v21-reasoning-merged.pt`, 2.548.245.009 bytes) con tokenizador y pesos incluidos, además de un adaptador (`adapter_reason700m_v2_mix25_simplex.pt`, 18.355.301 bytes) que reutiliza el base original. El modelo está pensado para ejecutarse en CPU mediante un runner propio (`reasoner.py`), sin requerir CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle; se describe como modelo base de tipo MoE (2x700M) con un bloque de refinamiento recurrente añadido mediante LoRA |
| Parametros totales | ~700M (checkpoint original de 700M); el repositorio base se denomina 2x700M MoE, pero el modelo usado es el checkpoint único de 700M |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como ventana de contexto formal; el runner limita la entrada a 160 tokens (incluido el prompt) y genera hasta 96 tokens nuevos por CLI (1 a 128 en Python) |
| Tipos de cuantizacion | No disponible (formato PyTorch personalizado; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | PyTorch personalizado (`.pt`): fichero fusionado `agillm3-v21-reasoning-merged.pt` y adaptador `adapter_reason700m_v2_mix25_simplex.pt`; verificación por SHA-256 en `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo parte del checkpoint original de 700M de parámetros de ScAGI/AGILLM-3-v21-2x700M-MoE (revisión `c2c7664e8ba1e020c2c14146a987daea7d4edffb`, SHA-256 `9e661027ccbab11cf36f1ce1f60fcc88c6cb0250c99c094a0d8de68813be5a17`). Sobre él se aplica un adaptador LoRA que añade "reasoning-token adjustments" y un pequeño bloque de refinamiento recurrente. El adaptador contiene matrices LoRA, los ajustes de tokens de razonamiento y el bloque de refinamiento; el fichero fusionado pliega las actualizaciones LoRA en los pesos y conserva el resto de componentes, incluida la cabeza SAT original. El runner utiliza la cabeza autorregresiva.

El entrenamiento se describe como experimental y con "una ejecución de entrenamiento por método". Sobre 180 preguntas generadas, el checkpoint original obtuvo 0 respuestas finales correctas; un control LoRA de una pasada obtuvo 24 y el esquema Mix25 Simplex con dos pasadas obtuvo 25. Los mismos pesos Mix25 con una sola pasada alcanzaron 28 respuestas correctas. El autor señala explícitamente que la diferencia de una respuesta entre los dos métodos entrenados es demasiado pequeña para establecer una ventaja fiable. Adicionalmente, el repositorio documenta una cabeza de diálogo guiada (que puede usar el historial de la pestaña actual) y una cabeza opcional entrenada sobre embeddings de dígitos congelados: la cabeza guiada acertó 88 de 91 objetivos tras refuerzo (87 antes) sobre un conjunto estrecho de patrones familiares, y la cabeza de suma obtuvo 11 de 11 pares de dígitos retenidos correctos. El autor advierte que estas pruebas no establecen competencia conversacional ni matemática general. Se menciona el uso de etiquetas think en las respuestas generadas.

## Capacidades

- Generación de texto en inglés con respuesta estructurada en dos partes: desarrollo intermedio y respuesta final.
- Razonamiento aritmético elemental mediante refinamiento recurrente de una a cuatro pasadas (el runner aplica decodificación voraz y una caché nueva por pregunta).
- Ajuste a instrucciones sencillas de formato y solicitudes familiares breves (variaciones de peticiones vistas en entrenamiento: 39 de 55 reformulaciones adicionales correctas en modo chat a una pasada).
- Comportamiento de chat guiado mediante una cabeza separada que puede consumir el historial de conversación de la pestaña actual.
- Cabeza opcional de suma de dígitos individuales entrenada sobre embeddings de dígitos congelados (11 de 11 en pares retenidos).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües (solo inglés).

## Casos de uso

- Investigación sobre refinamiento iterativo: útil para estudiar cómo afectan las pasadas múltiples y las actualizaciones LoRA al razonamiento aritmético elemental, gracias a los ficheros `evaluation.json` y `parity.json` que permiten reproducir comparativas con métricas concretas.
- Validación de pipelines de evaluación en CPU: el runner funciona sin GPU y con Python 3.11+, lo que permite montar entornos de pruebas reproducibles en máquinas modestas y verificar la integridad de los pesos mediante `SHA256SUMS`.
- Experimentos de destilación o ajuste de LoRA: el adaptador de 18,3 MB y el checkpoint base fijado por revisión permiten reproducir o reentrenar el adaptador sin descargar el fichero fusionado de 2,5 GB.
- Pruebas de aritmética de dígitos individuales: la cabeza de suma documentada (11 de 11 en pares retenidos) sirve para evaluar capacidades numéricas acotadas en entornos educativos o de demostración.
- Línea base negativa para benchmarks de razonamiento: el resultado de 0 aciertos del checkpoint original sobre 180 preguntas lo convierte en una referencia útil para medir la contribución real de una técnica de ajuste.
- Demostración interactiva en navegador: el autor publica una página en vivo con chat guiado, útil para mostrar el comportamiento del sistema en charlas o artículos técnicos, con la advertencia de que solo responde con fiabilidad a patrones familiares.

## Benchmarks y rendimiento

| Evaluación | Original (700M) | LoRA 1 pasada (control) | Mix25 Simplex (2 pasadas) | Mix25 (1 pasada) |
|---|---|---|---|---|
| Respuestas finales correctas sobre 180 preguntas generadas | 0 | 24 | 25 | 28 |
| Reformulaciones adicionales correctas en modo chat (1 pasada) | No disponible | 18 (primera edición) | 39 (sobre 55) | No disponible |
| Patrones de respuesta familiares (cabeza guiada, conjunto de 91 objetivos) | No disponible | 87 antes de RL / 88 tras RL | No disponible | No disponible |
| Pares de dígitos retenidos (cabeza de suma) | No disponible | 11 de 11 | No disponible | No disponible |

El autor indica que se trata de una única ejecución de entrenamiento por método y que la diferencia de una respuesta entre los dos métodos entrenados no es concluyente. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra publicada; con ~700M parámetros en precisión estándar el fichero fusionado ocupa 2,5 GB, lo que requiere aproximadamente esa cantidad de memoria en CPU o en GPU.
- GPU recomendadas: no se documentan GPU específicas; el runner está diseñado explícitamente para CPU sin dispositivo CUDA.
- Compatibilidad con GPU de consumo: no se confirma, aunque por tamaño (2,5 GB de pesos) cabría en tarjetas de consumo con 6-8 GB de memoria; no hay datos verificados en la documentación.
- Despliegue: runner propio en PyTorch (`reasoner.py`) con Python 3.11+ (probado con Python 3.12 y PyTorch 2.14.1+cu132); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos es personalizado, no safetensors ni GGUF.
- Latencia y throughput: no se publican cifras; el README enlaza a `speed/README.md` con mediciones de tiempos de "rattle" y verificación, pero los valores no aparecen en la información disponible.
- Límites operativos: entrada máxima de 160 tokens (prompt incluido), salida de 96 tokens por CLI y de 1 a 128 en Python, decodificación voraz y caché nueva por pregunta.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con modelos de la misma categoría (tamaño ~700M o tarea de razonamiento aritmético elemental). Los únicos puntos de comparación internos son el checkpoint original de 700M y el control LoRA de una pasada, recogidos en la sección de benchmarks.

## Limitaciones y advertencias

- Riesgo alto de alucinación y error aritmético: el autor advierte explícitamente "check the arithmetic yourself" y que incluso una respuesta bien formateada puede contener varios errores; el checkpoint original obtuvo 0 aciertos sobre 180 preguntas.
- Generalización muy limitada: los resultados de chat proceden de variaciones sobre peticiones familiares (tanto "hi" como "how are you" estaban en entrenamiento); temas nuevos pueden producir respuestas inconexas o corruptas.
- Cabeza guiada y de suma evaluadas en conjuntos estrechos (91 objetivos y 11 pares de dígitos); no establecen competencia conversacional ni matemática general.
- Resultados basados en una única ejecución por método, con diferencias entre métodos dentro del margen de una respuesta, por lo que no permiten concluir superioridad.
- Solo inglés; no hay soporte multilingüe documentado (en particular castellano).
- Licencia no disponible: no puede asumirse permiso de uso comercial ni distribución; conviene contactar con el autor antes de cualquier uso en producción.
- Restricciones operativas severas: entrada de 160 tokens, salida de hasta 96/128 tokens, decodificación voraz y sin cuantizaciones estándar, lo que impide integrarlo en grafos vLLM/TGI/llama.cpp sin trabajo adicional.
- Formato de pesos personalizado (`.pt`), lo que dificulta la interoperabilidad con ecosistemas estándar y exige usar el codigo del autor (`reasoner.py`).
- Estado experimental y muy reciente (repositorio creado el 2026-12-27, sin descargas ni likes registrados): sin comunidad, sin soporte y sin validación independiente.
- Advertencia de seguridad: los enlaces apuntan a dominios no convencionales (`scagi.v6.army`); conviene verificar la procedencia antes de ejecutar código o descargar pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ScAGI/AGILLM-3-v21-700M-Reasoning-v2
- Modelo base: https://huggingface.co/ScAGI/AGILLM-3-v21-2x700M-MoE
- Checkpoint original fijado: https://huggingface.co/ScAGI/AGILLM-3-v21-2x700M-MoE/blob/c2c7664e8ba1e020c2c14146a987daea7d4edffb/checkpoints/original-v21.pt
- Demo interactiva: https://scagi.v6.army/reason-700m/
- Resultados y métodos: https://scagi.v6.army/reason-700m/results/
- Vídeo de ocho minutos: https://scagi.v6.army/reason-700m/video/
- Cabeza de diálogo anterior (árbol del repositorio): https://huggingface.co/ScAGI/AGILLM-3-v21-700M-Reasoning-v2/tree/6d53cd68ffad34327c766692acaf00a4cf2e0bbb/dialogue
- Ficheros de evaluación y paridad: `evaluation.json`, `parity.json`, `SHA256SUMS` (en el repositorio)
- Documentación interna: `./CHAT.md`, `./dialog_rl/README.md`, `./speed/README.md` (en el repositorio)
