# odomcl22/LFM3-Omni-2B-V8-Prism-GGUF

## Resumen

LFM3-Omni-2B-V8-Prism-GGUF es una derivación independiente y cuantizada del modelo LiquidAI/LFM3-Omni-2B, publicada por el usuario odomcl22 en Hugging Face. El autor aplica modificaciones de pesos dirigidas —ediciones en nueve filas compartidas de la matriz de embeddings y ajustes de los pesos de tokens cuantizados— sobre el modelo base, y distribuye el resultado en formato GGUF Q8_0 compacto con plantilla de chat embebida. El identificador "V8 Prism" corresponde a la ronda acumulada número 8 de una serie de experimentos documentados entre el 14 y el 18 de diciembre de 2026.

El objetivo declarado de esta variante es mejorar tres capacidades concretas: seguir instrucciones estrictas, resolver aritmética de forma exacta y tomar decisiones de uso de herramientas (tool calling) con argumentos válidos. Según las cifras locales del autor, sobre 253 peticiones de desarrollo el modelo pasa de 111/253 (43,87 %) en la primera build independiente a 162/253 (64,03 %) en V8 Prism, una mejora de 20,16 puntos porcentuales. No obstante, estos datos proceden de pruebas propias, utilizan preguntas ya empleadas durante la selección de variantes y carecen de una línea base intacta de LiquidAI para comparar.

El modelo tiene 1.728.801.600 parámetros en pesos completos según los metadatos del Hub, ocupa 1,8 GB en el repositorio y se publica bajo la licencia LFM Open License v1.0. El registro no indica pipeline asociado ni idiomas soportados, y a fecha de creación acumula cero descargas y cero "likes", por lo que debe considerarse un experimento de investigación personal y no una distribución con validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de LiquidAI/LFM3-Omni-2B; tipo exacto (transformer híbrido, SSM/MoE) no disponible |
| Parametros totales | 1.728.801.600 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | No especificada para el modelo; el autor recomienda un mínimo de 2.048 tokens |
| Tipos de cuantizacion | Q8_0 (GGUF compacto) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como "other", con restricciones comerciales en la sección 5) |
| Formato de pesos | GGUF, con plantilla de chat embebida |

## Arquitectura y entrenamiento

LFM3-Omni-2B-V8-Prism es una modificación directa y no un reentrenamiento desde cero. El autor parte de los pesos del modelo base LiquidAI/LFM3-Omni-2B y aplica ediciones selectivas: cambios en nueve filas compartidas de la matriz de embeddings, ajustes en el peso de los tokens cuantizados y revisión de la plantilla de chat en el GGUF. La build V8 también elimina una proyección de salida redundante respecto a la primera versión compacta y añade atribución y nombre visible en los metadatos del GGUF. El archivo resultante pesa 1,8 GB y se distribuye en cuantización Q8_0.

El proceso de selección de variantes se describe como una serie de rondas fechadas ("V1 Origin" a "V8 Prism", más un "V9 Spectrum" posterior). Las rondas V3 y V4 probaron ediciones de pesos que en algunos casos se adoptaron y en otros se rechazaron por regresiones en subconjuntos held-out. El autor documenta además que las rondas 09 a 12 exploraron cambios de atención y razonamiento entre capas sin superar el rendimiento de Prism. En paralelo, y como proyecto separado, describe un ajuste LoRA supervisado en MLX con cinco fases acumulativas sobre un total de 50.000 pares nuevos y 100.000 pares efectivos (25.000 actualizaciones del optimizador), con datos de 152 familias de problemas en diez dominios (deducción, matemáticas, razonamiento general, código y uso de herramientas). Ese V9 no forma parte de esta descarga: Prism antecede a ese ciclo de entrenamiento.

No se documenta en la información disponible ningún proceso de alineación por RLHF o DPO, ni composición detallada del dataset del modelo base.

## Capacidades

- Generación de texto conversacional en formato de chat, con plantilla embebida en el GGUF.
- Razonamiento aritmético y matemáticas: con "template assistance", el autor reporta 13/13 en aritmética exacta frente a 0/13 de la primera build independiente.
- Reparación de código Python: 13/16 pruebas superadas por completo y 111/120 comprobaciones individuales, frente a 8/16 y 94/120 en la build de referencia.
- Uso de herramientas (tool calling): 50/50 decisiones de herramienta y argumentos correctos en las pruebas locales; el host debe proporcionar las herramientas y ejecutar las llamadas.
- Seguimiento estricto de instrucciones: 15/18 en la serie de instrucciones estrictas, frente a 4/18 en la primera build.
- Capacidad multimodal declarada por el modelo base (Omni), pero que en este GGUF requiere un proyector separado compatible para entrada de medios.
- Modo de pensamiento controlable: el autor recomienda "thinking off" por defecto; el modelo incluye etiquetas think en su comportamiento de razonamiento.
- No se documentan capacidades de visión, audio o multilingüismo específicas para esta derivación en la información disponible.

## Casos de uso

- Generación de código con reparación automática: el modelo sirve para pipelines en los que hay que corregir fragmentos de Python que fallan pruebas, dado que el autor reporta 13/16 tareas de reparación superadas en sus pruebas locales con 111/120 comprobaciones individuales. Se usaría como paso intermedio en un bucle que ejecuta la suite de tests y reinyecta el fallo.
- Agentes con llamada a herramientas: al obtener 50/50 en decisiones de herramienta y argumentos, encaja como modelo pequeño para orquestar llamadas a APIs donde el host gestiona la ejecución y solo se necesita elegir función y construir parámetros JSON.
- Asistente de atención al cliente con contexto moderado: con la recomendación de 2.048 tokens mínimos de ventana y plantilla de chat embebida, puede gestionar conversaciones multi-turno breves de soporte en despliegues locales, siempre que el caso no exija más contexto del documentado.
- Razonamiento matemático de paso corto: la mejora de 27/60 a 32/60 a 160 tokens y de 74/96 a 76/96 a 512 tokens sugiere uso en ejercicios de aritmética y problemas de uno o dos pasos con límite de generación fijado.
- Evaluación de reglas estrictas en asistentes: el salto de 9/18 a 15/18 en instrucciones estrictas lo hace útil para prototipos de seguimiento de formatos y restricciones, aunque debe validarse contra un conjunto propio.
- Prototipado en equipos con hardware modesto: al ser un Q8_0 de 1,8 GB de un modelo de 2B, sirve para pruebas en portátiles y teléfonos (el autor menciona pruebas de instalación en móvil para su V9, no para Prism).
- Investigación de ediciones de pesos: el repositorio documenta la metodología ronda a ronda, lo que lo convierte en un caso de estudio útil para investigar ediciones directas de embeddings y su efecto en instrucciones y matemáticas.

## Benchmarks y rendimiento

Los únicos datos disponibles son pruebas locales del propio autor, sin comparación con una línea base intacta de LiquidAI. Deben interpretarse como indicativos y potencialmente sesgados por haberse usado preguntas de desarrollo durante la selección.

| Medida | Primera build independiente | V8 Prism |
|---|---|---|
| Peticiones totales (253 locales) | 111/253 (43,87 %) | 162/253 (64,03 %) |
| Decisiones y argumentos de herramienta | 39/50 | 50/50 |
| Reparación de Python con todas las comprobaciones | 8/16 | 13/16 |
| Comprobaciones individuales de Python | 94/120 | 111/120 |
| Aritmética exacta con asistencia de plantilla | 0/13 | 13/13 |
| Instrucciones estrictas | 4/18 | 15/18 |

Además, el autor reporta sobre 895 peticiones de desarrollo que la ronda 08 obtuvo 549 aciertos frente a 540 de la ronda 07, ambos con 68/122 en el subconjunto nuevo. Respecto a instrucciones estrictas, la mejora de la ronda 08 elevó la cifra de 14/18 a 15/18, y las matemáticas a 512 tokens pasaron de 74/96 a 76/96 en el conjunto ampliado.

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 a 2,5 GB para los pesos Q8_0 de 1,8 GB, más la memoria de contexto y el proyector si se usa entrada multimodal (el propio proyector no está incluido y se distribuye aparte).
- GPU recomendadas: no hay recomendaciones documentadas por el autor; un modelo de 1,7B en Q8_0 es viable en GPU de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090, y en GPUs de datacenter tipo A100 o H100 sin aprovechar la mayor parte de su memoria.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB de VRAM o más; también en Apple Silicon y CPU con cantidad de RAM suficiente.
- Opciones de despliegue: el autor exige un runtime GGUF compatible con LFM3 (llama.cpp y derivados); el repositorio indica compatibilidad con endpoints (etiqueta endpoints_compatible en el Hub). No se documentan configuraciones para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles. El autor recomienda temperatura 0 y "thinking off", lo que reduce el coste de generación, pero no publica mediciones de velocidad.
- Otros requisitos: mínimo 2.048 tokens de contexto operativo según la recomendación del autor.

## Comparativa con modelos similares

No hay datos debenchmarks del modelo base LiquidAI/LFM3-Omni-2B en la información proporcionada, por lo que no es posible comparar rendimiento de forma fiable.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-V8-Prism-GGUF | 1,73B (pesos completos) | No especificado; recomendado ≥ 2.048 | GGUF Q8_0 | LFM Open License v1.0 | Hugging Face, 0 descargas |
| LiquidAI/LFM3-Omni-2B | no disponible | no disponible | no disponible | no disponible | Hub de LiquidAI |
| Primera build independiente del autor (referencia interna) | 1,73B aprox. | no disponible | GGUF | LFM Open License v1.0 | Retirada de la distribución actual |
| V9 Spectrum (experimental, posterior) | 1,73B aprox. | no disponible | GGUF Q8_0 y checkpoint MLX | LFM Open License v1.0 | Build experimental separada |

## Limitaciones y advertencias

- Los benchmarks son locales, emplean preguntas de desarrollo que pudieron guiar la selección de variantes y no cuentan con línea base intacta de LiquidAI; las cifras no son comparables con evaluaciones independientes.
- No hay validación comunitaria: cero descargas y cero "likes" en el momento de la publicación. Es una derivación personal y no un lanzamiento oficial.
- Las ediciones de pesos y la eliminación de una proyección de salida pueden degradar capacidades no evaluadas en las pruebas del autor; las rondas previas ya muestran regresiones en subconjuntos held-out.
- Las suites y los límites de tokens cambiaron entre rondas, de modo que las puntuaciones solo son comparables dentro de cada fila.
- La entrada de medios requiere un proyector separado compatible, que no se incluye en la distribución; sin él, el modelo funciona solo como modelo de texto.
- Licencia LFM Open License v1.0 con restricciones de uso comercial explícitas en la sección 5; es imprescindible revisar ese apartado antes de cualquier despliegue en producción.
- Riesgo de alucinación por tamaño (1,7B) y por el uso de cálculo en el propio modelo en lugar de herramientas externas; el autor recomienda temperatura 0 y desactivar el modo de pensamiento para mitigar variabilidad.
- Idiomas soportados no documentados; no se puede asumir calidad en español u otras lenguas.
- La ventana de contexto no está especificada en el registro; el mínimo de 2.048 tokens es una recomendación de uso, no una garantía.
- El modelo V9 posterior mostró puntuaciones por debajo de su propia base en algunas fases (168 frente a 213 sobre 440 preguntas antes de las estrategias de recuperación), lo que indica que estas modificaciones de pesos son sensibles y difíciles de reproducir.
- Verificar la integridad del archivo descargado frente a SHA256SUMS, ya que el autor publica un hash del GGUF fuente distinto del distribuido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/odomcl22/LFM3-Omni-2B-V8-Prism-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Descarga del GGUF (release v8.0): https://github.com/odomcl22/lfm3-omni-v8-prism/releases/tag/v8.0
- Licencia LFM Open License v1.0: incluida en el repositorio como archivo LICENSE; enlace directo no disponible.
