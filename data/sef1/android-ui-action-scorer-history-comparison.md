# sef1/android-ui-action-scorer-history-comparison

## Resumen

`sef1/android-ui-action-scorer-history-comparison` es un repositorio de investigación que publica dos checkpoints emparejados de un clasificador/reranker basado en ModernBERT, entrenados para puntuar acciones candidatas en interfaces de Android. El objetivo del experimento es aislar el efecto de incluir historial de acciones previas: un brazo (`no_history`) puntúa cada candidato usando solo el objetivo de la tarea y el resumen de la pantalla actual, mientras que el otro (`history6`) añade las seis acciones anteriores en bruto en orden cronológico. Ambos brazos parten del mismo checkpoint inicial, usan los mismos datos (109.114 presentaciones de pantalla, dos épocas) y la misma configuración de optimizador.

La relevancia es metodológica más que de producto: el autor reporta que añadir seis acciones previas mejora la precisión de validación de 72,527% a 75,667% (60 aciertos más sobre 1.911 casos multi-candidato, +3,140 puntos porcentuales, IC bootstrap del 95% [1,826; 4,432]). El modelo es un ModernBERT de 22 capas, dimensión oculta 384 y 6 cabezas de atención, con pooling por media y una cabeza escalar, adaptado con atención asimétrica personalizada para que el prefijo (objetivo, historial y pantalla) se codifique una sola vez y se reutilice su K/V por capa en cada rama de candidato.

El repositorio no es un agente Android de extremo a extremo, ni un runtime móvil, ni una release GGUF: es un artefacto de investigación con un wrapper de referencia en FP32 para CPU/CUDA. El tamaño del repo es de 2,3 GB, lo que refleja los dos conjuntos de pesos y tokenizadores en carpetas separadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), 22 capas, hidden 384, 6 cabezas de atención, pooling por media + cabeza escalar |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 607 tokens máximo por par (caps: goal 80, history 255, screen 192, candidate 77, especiales de par 3); padding dinámico por pantalla |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se ha validado equivalente GGUF) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpetas separadas `no_history` y `history6`, cada una con su tokenizador) |

## Arquitectura y entrenamiento

El modelo es un clasificador ModernBERT con pooling por media y una cabeza escalar que produce una puntuación por par (prefijo, candidato). La innovación técnica clave es una atención asimétrica personalizada: las queries del prefijo son independientes del candidato y no pueden leer tokens del candidato, de modo que la evaluación codifica el prefijo una vez y reutiliza su K/V por capa para ramas de candidato independientes. Esta operación está implementada en `shared_attention.py`, y `score.py` actúa como wrapper de referencia FP32/math con la misma tokenización por secciones y los mismos caps. El autor advierte explícitamente de que usar `AutoModelForSequenceClassification(...)(...)` de forma ordinaria no es equivalente.

El entrenamiento usa pesos y estados de AdamW en FP32, forward en BF16, entropía cruzada en FP32, AdamW con learning rate 2e-5, weight decay 0,01 y gradient clipping 1, con 4 pantallas por actualización y acumulación de pérdida por pantalla. Cada pantalla tiene hasta 32 candidatos y el entrenamiento usa pares independientes completos con las máscaras asimétricas de referencia, no el cálculo de prefijo compartido. Se ejecutan dos épocas sobre las mismas 54.557 pantallas por brazo: orden con semilla 0 en la época 1 y semilla 1 en la época 2. Cada brazo reanuda sus propios pesos, momentos de AdamW y estado RNG, manteniendo el learning rate en 2e-5 sin nueva planificación. No se ejecutó una época 3 y los endpoints son fijos, no seleccionados por mejor validación.

La entrada completa es el objetivo de la tarea, un JSON opcional de acciones previas en bruto y un resumen de la pantalla actual, emparejados con cada texto de candidato ordenado. No se incluye instrucción humana del paso actual. El historial contiene exactamente las últimas hasta seis acciones originales, en orden cronológico, incluyendo navegación, esperas y acciones no emparejadas, sin enriquecimiento de texto objetivo ni resultados inferidos. Las secuencias de episodio se cortan estrictamente antes del objetivo t y nunca incluyen etiquetas de acción actuales o futuras. En el wrapper, el campo `screen` debe ser el resumen preparado a partir de la lista ordenada de candidatos unida por ` ; `, no XML de accesibilidad en bruto; la preparación original limita ese resumen a 800 caracteres.

## Capacidades

- Puntuación y reranking de acciones candidatas para interfaces de Android, dado un objetivo de tarea y un resumen de pantalla.
- Condicionamiento opcional por historial: hasta seis acciones previas en bruto, en orden cronológico, incluyendo acciones de navegación, espera y no emparejadas.
- Evaluación con prefijo compartido: codificación única del prefijo y reutilización de K/V por capa para cada candidato, lo que reduce el coste de puntuar listas largas de candidatos.
- Soporte de listas de hasta 32 candidatos por pantalla en el formato de entrenamiento.
- Capacidad de comparación controlada entre condiciones (con y sin historial) mediante dos checkpoints emparejados.
- No incluye generación de texto libre, tool calling, function calling, razonamiento multi-paso autónomo, visión, audio ni modo de pensamiento.
- Capacidades multilingües: solo inglés (`en`).

## Casos de uso

- Investigación sobre el valor del historial en agentes de interfaz: usar los dos checkpoints emparejados para medir cuánto aporta el historial de acciones en la selección de la siguiente acción, manteniendo fijos datos, orden de entrenamiento y optimizador. Es el caso de uso principal declarado por el autor.
- Reranking de candidatos en un pipeline de automatización de pruebas de UI Android: dado un objetivo y la pantalla actual, puntuar una lista ordenada de nodos candidatos y elegir el de mayor puntuación, integrando el scorer como etapa de ranking dentro de un agente existente.
- Análisis de ablaciones de diseño de features: comparar `no_history` frente a `history6` con ejemplos preparados idénticos para decidir si el coste de mantener y serializar historial de acciones se justifica en un sistema concreto.
- Evaluación reproducible de investigación: el repositorio incluye `epoch2_comparison.json` y `native_parity.json`, y el commit de la época 1 es inmutable, lo que permite reproducir métricas y comparar endpoints congelados.
- Estudio de atención asimétrica y prefijo compartido: reutilizar `shared_attention.py` como referencia para implementar scoring con caché de K/V de prefijo en otros clasificadores de pares.
- Referencia de integración en CPU/CUDA: usar `score.py` con `example_input.json` para validar el formato de entrada, los caps de tokens y la paridad numérica antes de portar el scorer a otro runtime.
- Línea base para experimentos de historial más largo: el autor indica que el checkpoint `history10` no está incluido en esta release, por lo que estos dos brazos sirven como punto de partida para comparar configuraciones de historial adicionales.

## Benchmarks y rendimiento

Métricas de validación reportadas por el autor (conjunto fijo de los primeros 2.000 ejemplos oficiales de IDD, con 1.911 casos multi-candidato primarios):

| Checkpoint | Pantallas de entrenamiento | Correctos en validación primaria | Precisión |
|---|---:|---:|---:|
| no_history (época 2) | 109.114 presentaciones, dos épocas | 1.386 / 1.911 | 72,527% |
| history6 (época 2) | 109.114 presentaciones, dos épocas | 1.446 / 1.911 | 75,667% |
| no_history (época 1) | 109.114 presentaciones, dos épocas | 1.333 / 1.911 | 69,754% |
| history6 (época 1) | 109.114 presentaciones, dos épocas | 1.354 / 1.911 | 70,853% |

Diferencia en época 2: 60 aciertos más, +3,140 puntos porcentuales, con IC bootstrap del 95% agrupado por episodio de [1,826; 4,432] puntos porcentuales. El autor aclara que este intervalo describe el muestreo de episodios de evaluación, no la variación entre semillas de entrenamiento, y que no se aplicó ajuste por multiplicidad. Los 89 ejemplos de candidato único son predicciones forzadas y quedan excluidos de la métrica primaria. El autor también advierte de que esto no es evidencia de que cada acción adicional ayude.

Paridad numérica: en CUDA, con tres entradas reales de validación por brazo, las puntuaciones cacheadas frente a la referencia asimétrica completa coincidieron dentro de 2,67e-5 (no_history) y 1,15e-5 (history6). La referencia empaquetada parametrizada por dispositivo pasó previamente una comprobación CPU FP32/math sobre los pesos de época 1, con tres entradas reales por brazo, dentro de 1,53e-5 y predicciones coincidentes con las guardadas en CUDA; esa prueba de CPU no se ha repetido sobre los pesos de época 2.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repo ocupa 2,3 GB e incluye dos checkpoints con pesos y tokenizadores; con 22 capas, hidden 384 y 6 cabezas, el modelo es pequeño para los estándares actuales, pero no se publica un desglose de parámetros ni una medición de VRAM.
- GPU recomendadas: no disponible. El autor solo documenta comprobaciones en CUDA y una referencia previa en CPU FP32/math; no especifica modelos de GPU.
- Cabe en GPU de consumo: no confirmado en la información disponible; no hay mediciones publicadas.
- Opciones de despliegue: `score.py` como wrapper de referencia CPU/CUDA FP32/math, con `shared_attention.py` para las operaciones de atención asimétrica y prefijo compartido. El autor indica explícitamente que no es una release GGUF, que no hay runtime móvil y que no se ha validado un equivalente GGUF. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor señala que no es una medición optimizada de latencia en teléfono y que los tiempos deben incluir el trabajo de prefijo compartido además de los candidatos.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La comparativa interna relevante es entre los dos brazos del propio repositorio:

| Aspecto | no_history | history6 |
|---|---|---|
| Entrada de historial | marcador de historial vacío | hasta 6 acciones previas en bruto |
| Precisión época 2 | 72,527% (1.386/1.911) | 75,667% (1.446/1.911) |
| Precisión época 1 | 69,754% (1.333/1.911) | 70,853% (1.354/1.911) |
| Cap de tokens de historial | mismo cap reservado, no reasignado a la pantalla | 255 tokens |
| Datos y configuración | idénticos | idénticos |
| Licencia | no disponible | no disponible |

## Limitaciones y advertencias

- No es un agente Android de extremo a extremo, ni un runtime móvil, ni una release GGUF; es un artefacto de investigación con dos checkpoints de scoring.
- Las listas de candidatos son asistidas por etiqueta: los nodos dorados sobreviven al cap y pueden insertarse acciones doradas sintéticas. El resumen de pantalla se construye a partir de esos candidatos, por lo que la precisión es un resultado de ranking de candidatos en investigación, no de generación de acciones limpia para despliegue.
- El conjunto de evaluación es un conjunto fijo de los primeros 2.000 ejemplos oficiales de IDD y se ha usado para iteración; el autor lo advierte explícitamente.
- No usar `AutoModelForSequenceClassification(...)(...)` de forma ordinaria y asumir equivalencia: los pesos se adaptaron con atención asimétrica personalizada y el cálculo de prefijo compartido no es idéntico al forward estándar.
- El intervalo de confianza reportado describe el muestreo de episodios de evaluación, no la variación entre semillas de entrenamiento, y no se aplicó ajuste por multiplicidad.
- La mejora de +3,140 puntos porcentuales no implica que cada acción adicional ayude; el checkpoint `history10` no está incluido en esta release.
- La prueba de paridad en CPU se hizo sobre los pesos de época 1 y no se ha repetido sobre los pesos de época 2; no es una evaluación completa de precisión en CPU.
- El campo `screen` debe ser el resumen preparado a partir de la lista ordenada de candidatos unida por ` ; `, no XML de accesibilidad en bruto, y la preparación original limita ese resumen a 800 caracteres.
- El ejemplo incluido es sintético y solo demuestra la interfaz; no constituye una afirmación de benchmark.
- Los estados del optimizador, los datos en bruto, los registros de entrenamiento y la información privada se excluyen intencionadamente.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Solo inglés; no hay soporte multilingüe declarado.
- Riesgo de alucinación y sesgos: no se han documentado sesgos específicos en la información disponible, pero el modelo puntúa candidatos predefinidos y no genera texto libre, por lo que el riesgo se traslada a la selección de candidatos y a la calidad de las listas asistidas por etiqueta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sef1/android-ui-action-scorer-history-comparison
- Commit inmutable de la release de época 1: https://huggingface.co/sef1/android-ui-action-scorer-history-comparison/commit/9ca1c352c0f69fab1137274162486282e17d2abb
