# nkmyeti-lab/yeti-glimmer-1.5-coder-30b-a20b-sigma124-gguf

## Resumen

Yeti-Glimmer-1.5-Coder-30B-A20B-Σ124 es un derivado de tipo "coder" del modelo base Muse-Glimmer-1.5-30B de Meta, publicado por nkmyeti-lab bajo licencia Apache 2.0 y distribuido en formato GGUF. El autor convierte el modelo dense original en una arquitectura MoE híbrida por capas ("layerwise hybrid MoE") que preserva el total de parámetros (27.856.524.801, ~27,9 B) pero activa solo una fracción por token, con una asignación Σk=124. El resultado declarado es una velocidad de generación aproximadamente 1,24× superior al modelo dense original, manteniendo las puntuaciones de código y matemáticas del mismo.

El modelo está orientado exclusivamente a generación y corrección de código, instrucciones de formato y razonamiento matemático. El propio autor declara explícitamente que la capacidad de conocimiento factual ha sido degradada de forma deliberada (4/20 en su examen interno de 130 puntos), por lo que no es adecuado como fuente de respuestas factuales ni para juicios finales sin verificación externa. La recomendación de uso es ejecutar el código generado y validarlo mediante pruebas.

El repositorio contiene un único GGUF de 19,25 GB (sha256 `be11d9d379d4d9fabaa9e483259270160765cf2ebe746adac549d8deb4ef44e2`) y un paquete ngram opcional con un router de formato (`router.py`) que no forma parte del coder. A fecha de la información disponible el repositorio registra 0 descargas y 0 likes, y fue actualizado el 1 de enero de 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrida por capas (layerwise hybrid MoE), 52 capas, FFN dividida en 8 expertos con 3/8 compartidos siempre activos |
| Parametros totales | 27.856.524.801 (~27,9 B) |
| Parametros activos | No se indica la cifra exacta; la nomenclatura A20B sugiere ~20 B activos. Asignación Σk=124: 12 capas con top-5, 24 capas con top-2 y 16 capas con top-1 |
| Longitud de contexto | 32.768 tokens (condiciones de medición declaradas por el autor; el modelo base no detalla el contexto nativo en la información disponible) |
| Tipos de cuantizacion | no disponible (solo se distribuye un GGUF; no se especifica su cuantización concreta) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (19.253.171.936 bytes) |

## Arquitectura y entrenamiento

El punto de partida es Muse-Glimmer-1.5-30B (Meta), un transformer dense que el autor reconvierte a MoE sin cambiar el número total de parámetros. La FFN se divide en 8 partes: 3/8 permanecen siempre activas como expertos compartidos y sobre las 5/8 restantes se aplica un top-k variable por capa. De las 52 capas, agrupadas de 4 en 4 (13 grupos), 12 capas usan k=5 (equivalente dense, grupos g8, g9 y g10), 24 capas usan top-2 (grupos g0, g4, g5, g6, g7 y g11) y 16 capas usan top-1 (grupos g1, g2, g3 y g12). La suma de k por grupo da Σk=124. Los grupos que mantienen k=5 se eligieron a partir de los tres grupos con mayor sensibilidad al código.

El entrenamiento descrito comprende asignación por co-activación, entrenamiento de recuperación y un SFT de "closing judgment" (denominado c36) orientado a que el modelo sepa cuándo detenerse. La asignación Σk=124 no requiere un reentrenamiento adicional: se materializa como asignación en tiempo de inferencia. El autor también menciona DFlash2 como configuración opcional de decodificación rápida, que eleva la velocidad a 1,82–1,89× a cambio de perder 2 puntos de contenido, y una capa de recuperación (r3) que solo se documenta como referencia, no como accesorio del modelo. El chat template del GGUF coincide exactamente con el del modelo dense.

## Capacidades

- Generación y corrección de código: el autor reporta 20/20 en código y 22/24 en una prueba de instrucciones de código ejecutada en llama.cpp.
- Razonamiento matemático: 20/20 en el examen interno de 130 puntos.
- Lógica: 19/20 en el mismo examen.
- Cumplimiento de instrucciones de formato: 22/24 en solitario; hasta 23/24 añadiendo el paquete ngram opcional.
- "Landing" (decisión de detenerse): 6/6.
- Conversacional y compatible con endpoints (`endpoints_compatible`, etiqueta `conversational`).
- Integración en arneses de agentes de código: se documenta una prueba superada en OpenCode, con creación de fichero y autoverificación.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Capacidad de tool calling / function calling: no disponible (no se menciona en la documentación).
- Capacidad de visión o audio: no disponible.

## Casos de uso

- Generación de código en producción con validación por ejecución: el modelo está diseñado para escribir código y que este se valide con tests. Su puntuación de 20/20 en código y su velocidad 1,24× respecto al dense lo hacen adecuado para pipelines donde el coste por token importa y la corrección se comprueba automáticamente.
- Autocompletado y reparación de código en IDE o CI/CD: con 32.768 tokens de contexto y respuestas rápidas, puede usarse en tareas de parcheo de errores y generación de diffs que después pasan por la suite de pruebas del repositorio.
- Generación de tests unitarios: el modelo puede producir baterías de pruebas a partir de una función o interfaz; al ser el propio modelo verificable por ejecución, encaja en bucles de "generar test, ejecutar, corregir".
- Asistente de matemáticas y lógica en entornos educativos o de análisis: con 20/20 en matemáticas y 19/20 en lógica en el examen interno, es adecuado para resolver ejercicios y comprobar derivaciones, siempre que la respuesta se valide.
- Agente de código dentro de arneses tipo OpenCode: el autor documenta una prueba real en la que el modelo creó un fichero y se autoevaluó; encaja en flujos agénticos de varios pasos con verificación posterior.
- Formateo y normalización de salidas estructuradas: con 22/24 en instrucciones de formato (23/24 con el paquete ngram), puede usarse para convertir texto libre en JSON, YAML o plantillas concretas, con la advertencia de validar el esquema.
- Razonamiento sobre documentación técnica aportada en el prompt: aunque el conocimiento interno es débil (4/20), el modelo puede razonar sobre fragmentos de documentación incluidos en el contexto; no debe usarse como fuente de hechos por sí solo.

## Benchmarks y rendimiento

Los datos proceden del examen interno del autor (130 puntos, 26 preguntas; preguntas y rúbrica no publicadas) y de una prueba de instrucciones/código. Condiciones: Kaggle T4×2, llama.cpp, `reasoning_effort=low`, temperatura 0, contexto 32.768.

| Condición | Total (de 130) | Math | Logic | Knowledge | Code | Ratio de velocidad |
|---|---:|---:|---:|---:|---:|---:|
| Modelo en solitario | 98 | 20 | 19 | 4 | 20 | 1,239× |
| + paquete ngram | 95 | 20 | 15 | 5 | 20 | 1,194× |
| + knowledge pack (sin DFlash2) | 93 | 20 | 19 | 4 | 20 | 1,193× |
| + cheat sheet + DFlash2 | 91 | 17 | 19 | 5 | 20 | 1,816–1,894× |
| + capa de recuperación r3 (referencia) | 100 | 20 | 19 | 6 | 20 | 1,213–1,257× |

Prueba de instrucciones/código (veredicto `SIGNAL_set124`):

| Eje | Modelo en solitario | Parte ngram | Conjunto | Máximo |
|---|---:|---:|---:|---:|
| Instrucciones | 22 | +1 | 23 | 24 |
| Código | 22 | 0 | 22 | 24 |
| Landing | 6 | 0 | 6 | 6 |

Prueba en OpenCode (`PASS_trial`): pruebas externas 5/6, decodificación 15,81 tok/s (1,229× respecto al dense). El autor indica además que el base dense obtiene 129/130 y que una conversión MoE uniforme top-2 c36 obtiene 71/130, por lo que la asignación Σk=124 está pensada para proteger el núcleo de código y no toda la calidad. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF pesa 19,25 GB; con cuantización de menor precisión y overhead de contexto (32.768 tokens) el consumo real depende del backend de llama.cpp y no está cuantificado en la documentación. Como referencia, el propio autor ejecuta mediciones en Kaggle T4×2 (16 GB de VRAM por GPU), lo que implica reparto entre GPU o uso de capas en CPU/RAM.
- GPU recomendadas: no se declaran GPU específicas en la documentación. Por tamaño del fichero (19,25 GB), el modelo no cabe completo en GPU consumer de 8–12 GB; requiere al menos 24 GB para carga completa del GGUF tal cual, o reparto entre GPU y RAM.
- GPU consumer: cabe en RTX 3090/4090 (24 GB) si la cuantización y el contexto caben dentro de la VRAM; en tarjetas de 16 GB (por ejemplo T4) requiere división entre dos GPU o descarga de capas a CPU.
- Opciones de despliegue: llama.cpp (backend usado por el autor); el formato GGUF permite otros motores compatibles como Ollama o LM Studio, sin que la documentación los mencione explícitamente. La etiqueta `endpoints_compatible` indica compatibilidad con la API de inferencia textual.
- Latencia y throughput: decodificación de 15,81 tok/s (1,229× el dense) en la prueba de OpenCode sobre T4×2 con 32.768 tokens de contexto. El ratio de velocidad frente al dense varía entre 1,19× y 1,24× según el experimento, y hasta 1,82–1,89× con DFlash2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yeti-Glimmer-1.5-Coder-30B-A20B-Σ124 | ~27,9 B totales, MoE Σk=124 | 32.768 tokens (condiciones de test) | 98/130 examen interno; código 20/20; velocidad 1,24× respecto al dense | Apache 2.0 | GGUF en Hugging Face |
| Muse-Glimmer-1.5-30B (base, dense) | 30 B dense | no disponible | 129/130 en el mismo examen interno (según el autor) | Apache 2.0 | Modelo base de Meta |
| MoE uniforme top-2 c36 (variante de referencia del autor) | 30 B | no disponible | 71/130 en el mismo examen interno | Apache 2.0 | No distribuido en el repo |
| Modelo en solitario + DFlash2 | ~27,9 B | 32.768 tokens (condiciones de test) | 91/130; velocidad 1,82–1,89× | Apache 2.0 | Configuración opcional |

No se dispone de comparación con modelos coder de referencia de la comunidad (por ejemplo, familia Qwen Coder o similares) porque la documentación no incluye esos datos.

## Limitaciones y advertencias

- Conocimiento factual muy degradado: 4/20 en el examen interno. El autor declara que no es apto para respuestas factuales aisladas ni para juicios finales, y que existen ejemplos de fabricación de hechos.
- Riesgo de alucinación: el propio autor reconoce fabricación en preguntas de conocimiento; se recomienda validación externa y ejecución de pruebas.
- Bucles de repetición bajo condiciones de palabras prohibidas, según la model card.
- Idiomas soportados no disponibles; no se puede asumir calidad multilingüe sin evaluarla.
- La puntuación del examen interno proviene de una evaluación casera de 26 preguntas con rúbrica no publicada; no es comparable directamente con benchmarks estándar.
- El paquete ngram opcional baja la puntuación del examen de 130 de 98 a 95 y el knowledge pack a 93; no están recomendados para el uso como coder.
- DFlash2 sacrifica 2 puntos de contenido a cambio de velocidad; es una configuración opcional de prioridad a la latencia.
- La capa de recuperación r3 (100/130) tiene, según el autor, un efecto "fino" y no es un accesorio del modelo; no debe desplegarse como router de búsqueda.
- No es un modelo oficial de Meta ni está respaldado por Meta; la atribución a Apache 2.0 del base no implica soporte.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación independiente.
- No hay datos de cuantización ni de tipos de cuantización disponibles; el único artefacto es un GGUF de 19,25 GB.

## Enlaces

- Hugging Face: https://huggingface.co/nkmyeti-lab/yeti-glimmer-1.5-coder-30b-a20b-sigma124-gguf
- Modelo base: meta-llama/Muse-Glimmer-1.5-30B (referenciado en los metadatos del Hub; sin URL directa en la información disponible)
- No se han encontrado papers, blogs, repositorios ni demos en la información disponible.
