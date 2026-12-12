# Thox-ai/ThoxOpen-8B

## Resumen

ThoxOpen-8B es un derivado de Qwen3-8B publicado por Thox-ai (THOX.ai) que no incorpora pesos entrenados por el propio autor: se trata de un empaquetado de configuración sobre los pesos originales de Qwen. El repositorio de Hugging Face contiene únicamente el `Modelfile` de Ollama, un manifiesto de release y el denominado THOX Knowledge Pack v0.1 (8 entradas públicas verificadas en formato JSONL); los pesos reales se descargan desde el modelo base fijado (`Qwen/Qwen3-8B`). La model card es explícita al respecto: "THOX did not train these weights" y el release no es un fine-tune de mínima negativa ni una versión sin censura.

La propuesta del modelo se centra en el perfil de sistema THOX Open (respuestas directas, control del usuario) y en un paquete de conocimiento versionado que se inyecta en el prompt. Está orientado a ejecución local en portátil mediante Ollama, con una huella declarada de 6,68 GB a 8.192 tokens de contexto y una velocidad medida de 8,97 tok/s en CPU para texto largo (fecha de medición: 31 de octubre de 2026). El tamaño del repositorio es de 0,0 GB, lo que confirma que no aloja pesos.

Es relevante ahora como ejemplo de patrón de distribución "packaging-only": en lugar de publicar un checkpoint afinado, se publica una receta reproducible (Modelfile + manifiesto + knowledge pack) que cualquiera puede reconstruir localmente. Para desarrolladores que evalúan modelos, conviene tratarlo como una configuración de despliegue de Qwen3-8B, no como un modelo nuevo con capacidades propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B; no se detalla en la model card) |
| Parametros totales | 8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (según la medición de huella declarada) |
| Tipos de cuantizacion | no disponible (gestionada por Ollama a partir del base fijado) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (heredada de Qwen3; conservar el aviso Apache) |
| Formato de pesos | Ollama Modelfile (los pesos se obtienen del base `Qwen/Qwen3-8B`); no se publican safetensors ni GGUF en el repo |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros. THOX no aporta detalles adicionales sobre número de capas, cabezas de atención ni mecanismos internos, y tampoco publica información sobre el corpus de entrenamiento del base (número de tokens, composición del dataset, uso de RLHF o DPO). Todo ello debe consultarse en la model card de Qwen3-8B.

La contribución de THOX es de naturaleza configuracional, no de entrenamiento. El `Modelfile` fija el modelo base y añade un perfil de sistema que instruye respuestas directas y control del usuario; el THOX Knowledge Pack v0.1 es un fichero JSONL de 4.652 bytes con 8 entradas públicas verificadas que se inyectan como contexto. No hay evidencia de decodificación especulativa, atención lineal ni otras innovaciones técnicas propias. La model card menciona además una variante separada, ThoxOpen-8B-Heretic, aprobada por decisión del fundador el 31 de octubre de 2026, que se publica a partir de un base abliterado verificado y no corresponde a este modelo.

## Capacidades

- Generación de texto en inglés, heredada de Qwen3-8B.
- Razonamiento y respuesta directa gracias al perfil de sistema THOX Open.
- Grounding sobre el THOX Knowledge Pack v0.1: la evaluación declara 8/8 en aciertos de fundamentación sobre las entradas del paquete.
- Rechazo de trampas de topología fabricada: la evaluación indica que el modelo declina preguntas sobre infraestructura inventada.
- Ejecución local en portátil mediante Ollama, sin dependencia de servicios en la nube.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo de pensamiento (thinking), visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en portátil para redacción y resumen: con una huella de 6,68 GB y 8.192 tokens de contexto, cabe en equipos de consumo y permite trabajar sin conexión usando `ollama run Thox-ai/thoxopen-8b`.
- Consulta de un corpus curado y pequeño: el Knowledge Pack v0.1 (8 entradas verificadas) sirve como base de conocimiento controlada para preguntas frecuentes internas, con grounding medido al 100 % sobre ese conjunto.
- Despliegue reproducible en entornos de desarrollo: el `Modelfile` y el `manifest.json` permiten reconstruir la configuración exacta a partir del base fijado, útil para auditorías y para pipelines de CI que necesiten una imagen de modelo determinista.
- Prototipado de asistentes con respuestas directas: el perfil de sistema THOX Open reduce rodeos y es adecuado para demos donde se prioriza la concisión sobre la matización.
- Evaluación comparativa de configuraciones sobre Qwen3-8B: al no haber entrenamiento, sirve como línea base para medir el efecto de un perfil de sistema y un paquete de conocimiento frente al modelo base sin configurar.
- Formación y experimentación docente: el reducido tamaño del repositorio (0,0 GB) y la simplicidad del `Modelfile` lo convierten en un ejemplo didáctico de empaquetado de modelos para Ollama.
- Filtrado de preguntas fuera de dominio: la evaluación reporta que el modelo declina trampas de topología fabricada, lo que resulta útil en asistentes que deben evitar inventar infraestructura o datos inexistentes.

## Benchmarks y rendimiento

| Métrica | Resultado | Condiciones |
|---|---|---|
| Velocidad de generación (texto largo) | 8,97 tok/s | CPU, medida el 31-10-2026 |
| Huella de memoria | 6,68 GB | Contexto de 8.192 tokens |
| Grounding sobre Knowledge Pack | 8/8 | Entradas del paquete v0.1 |
| Trampa de topología fabricada | Declinada | Evaluación interna THOX |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son mediciones internas declaradas por el autor y no comparables con evaluaciones académicas.

## Requisitos de hardware

- VRAM/RAM estimada: 6,68 GB de huella a 8.192 tokens de contexto, según la medición del autor; en la práctica requiere al menos 8 GB de memoria disponible para el modelo y el contexto.
- GPU recomendadas: no disponible en la información proporcionada; la única medición publicada es en CPU.
- GPU de consumo: la huella de 6,68 GB sugiere que puede caber en tarjetas con 8 GB o más de VRAM, aunque el autor no lo confirma.
- Opciones de despliegue: Ollama es la vía oficial (`ollama run Thox-ai/thoxopen-8b` o construcción local con `ollama create`). No se documentan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: 8,97 tok/s en CPU para generación de texto largo; no hay datos de GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento propio | Licencia | Distribución |
|---|---|---|---|---|---|
| ThoxOpen-8B | 8B | 8.192 (medido) | No (solo configuración) | Apache-2.0 | Ollama (packaging) |
| Qwen3-8B | 8B | Según model card de Qwen (no disponible aquí) | Sí | Apache-2.0 | Pesos en Hugging Face |
| ThoxOpen-8B-Heretic | 8B | no disponible | No (base abliterado) | no disponible | Anunciado, release separado |

La comparación directa con Qwen3-8B es la más pertinente: ThoxOpen-8B no modifica los pesos, por lo que su rendimiento bruto debería coincidir con el del base, y las diferencias se limitan al perfil de sistema y al paquete de conocimiento. No se dispone de datos de benchmarks para establecer comparaciones cuantitativas con otras alternativas de 8B.

## Limitaciones y advertencias

- No es un modelo entrenado: cualquier mejora frente a Qwen3-8B proviene exclusivamente del prompt de sistema y del knowledge pack, no de los pesos.
- El repositorio no contiene pesos; sin conexión a Ollama o al base fijado, el modelo no es ejecutable.
- Idiomas: solo inglés declarado, lo que limita su uso en castellano u otros idiomas.
- Contexto: 8.192 tokens según la medición, inferior a las ventanas de 32K o más habituales en modelos de 8B actuales.
- Riesgo de alucinación: heredado de Qwen3-8B; el grounding 8/8 se refiere únicamente a las 8 entradas del paquete y no es extrapolable a dominios abiertos.
- Licencia: Apache-2.0 permite uso comercial, pero obliga a conservar el aviso de Qwen; los elementos propios de THOX (perfil, knowledge pack, empaquetado) tienen su propia consideración.
- Advertencias de la model card: incluye notas del fundador y de la Chief Agentic Officer que son material promocional y no técnico; no deben interpretarse como garantías de rendimiento.
- Variante Heretic: no debe confundirse con este modelo; se publica por separado y desde un base distinto.
- Cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxOpen-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Ejecución en Ollama: `ollama run Thox-ai/thoxopen-8b`
- Repositorio del autor en Hugging Face: https://huggingface.co/Thox-ai
- Paper, blog o demo adicionales: no disponible en la información proporcionada.
