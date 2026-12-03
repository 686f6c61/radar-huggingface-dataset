# the-Xy/makora-dreamer-1.7b-GGUF

## Resumen

makora-dreamer-1.7b es un modelo de lenguaje de 1.700 millones de parámetros especializado en una tarea muy concreta: consolidar la memoria a largo plazo de un agente de programación llamado makora. Está desarrollado por el usuario the-Xy mediante un ajuste fino (LoRA) sobre LiquidAI/LFM3-1.7B, el modelo de arquitectura híbrida de Liquid AI. El modelo no genera texto libre ni código: recibe pares de afirmaciones (una antigua ya en memoria y una nueva extraída de una sesión posterior) y devuelve un JSON con la relación semántica entre ambas (`same`, `refines`, `updates`, `contradicts`, `distinct`) junto con una razón de una frase.

La relevancia del modelo reside en su enfoque de bajo coste: al ejecutarse en local (unos 1,9 GB en cuantización Q8_0) permite consolidar la memoria del agente en segundo plano, en fases de "sueño", sin llamadas a APIs externas ni coste por token. El código de la aplicación es quien aplica la operación sobre la memoria; el modelo solo clasifica la relación, lo que reduce el riesgo de que el modelo escriba o modifique directamente el contenido de la memoria.

Este repositorio contiene únicamente los pesos en formato GGUF (Q8_0, Q4_K_M y BF16), pensados para su uso con Ollama 0.40 o superior o con una versión reciente de llama.cpp que soporte la arquitectura LFM3. El adaptador LoRA original está publicado por separado en the-Xy/makora-dreamer-1.7b.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida (base LFM3-1.7B de Liquid AI) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (1,85 GB), Q4_K_M (1,10 GB), BF16 (3,47 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | LFM Open License v1.0 (other) |
| Formato de pesos | GGUF |
| Modelo base | LiquidAI/LFM3-1.7B |
| Dataset de entrenamiento | the-Xy/makora-memory-relations |
| Tarea | Clasificacion de relacion entre afirmaciones (salida JSON) |
| Tamano del repo | 6,4 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del LFM3-1.7B de Liquid AI, un transformer híbrido (la model card del autor no detalla la composición exacta de capas ni el mecanismo de atención, por lo que ese dato se considera no disponible). Sobre esa base se aplicó un ajuste fino con LoRA de rango 16, alpha 32, sobre todas las capas lineales, entrenado durante 3 épocas sobre 1.352 pares de afirmaciones, con tasa de aprendizaje 2e-4 y función de pérdida calculada solo sobre la respuesta. Se seleccionó la época 2 por pérdida de validación. El adaptador se fusionó en el modelo base, se convirtió con llama.cpp y se cuantizó con `llama-quantize`.

El dataset de entrenamiento (the-Xy/makora-memory-relations) contiene pares de afirmaciones reales extraídos de sesiones del agente makora, etiquetados con las cinco categorías de relación. La innovación técnica principal no está en la arquitectura sino en el diseño de la tarea: el modelo solo emite una etiqueta y una justificación breve en JSON, y es el código de la aplicación el que ejecuta la operación sobre la memoria. Esto convierte al modelo en un clasificador semántico restringido y verificable, en lugar de un generador de texto que podría reescribir la memoria con contenido alucinado. El prompt de sistema debe usarse literalmente y se recomienda temperatura 0 y desactivar el bloque de razonamiento (etiquetas think) que LFM3 activa por defecto.

## Capacidades

- Clasificación de relaciones semánticas entre pares de afirmaciones: `same`, `refines`, `updates`, `contradicts` y `distinct`.
- Salida estructurada en JSON con el campo `relation` y una `reason` de una frase (máximo 25 palabras).
- Distinción entre una reversión de decisión (`updates`) y una contradicción real no resuelta (`contradicts`), según las instrucciones del prompt.
- Razonamiento sobre metadatos de las afirmaciones: tipo (hecho, decisión, preferencia), origen (observado, dicho por el usuario), fecha y citas de evidencia.
- Capacidad de comparar afirmaciones de sesiones distintas, no solo de la misma sesión.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni generación de código; su ámbito es exclusivamente la clasificación de pares.
- Multilingüe: no disponible; el modelo declara únicamente inglés.

## Casos de uso

- Consolidación de memoria de un agente de programación en segundo plano: el modelo se ejecuta en local (1,9 GB en Q8_0) durante fases de "sueño" del agente makora para etiquetar pares de afirmaciones sin coste por token ni dependencia de APIs externas.
- Detección de decisiones revertidas en un proyecto: cuando el usuario cambia de opinión sobre una convención (por ejemplo, el formato de títulos de sesión), el modelo etiqueta la relación como `updates` y el código marca la afirmación antigua como posiblemente obsoleta.
- Resolución de conflictos de memoria: si dos afirmaciones se contradicen y ninguna evidencia indica cuál prevalece, el modelo emite `contradicts` y el sistema abre un conflicto para revisión humana.
- Deduplicación de afirmaciones: pares que dicen lo mismo se etiquetan como `same`, lo que permite acumular citas de evidencia sobre una única afirmación en lugar de duplicar entradas.
- Refinamiento de afirmaciones: cuando una afirmación nueva es más precisa que la antigua, el modelo emite `refines` y el sistema conserva ambas redacciones sobre la misma afirmación.
- Clasificación por lotes en pipelines de mantenimiento: con temperatura 0 y salida JSON determinista, el modelo puede procesar cientos de pares por ejecución (en el piloto del autor, 987 pares) para limpiar y compactar la memoria de un proyecto.
- Filtrado de afirmaciones no relacionadas: la etiqueta `distinct` permite descartar comparaciones irrelevantes antes de aplicar cualquier cambio en la memoria.

## Benchmarks y rendimiento

El autor publica una evaluación sobre 352 pares reales de sesiones reservadas del dataset, etiquetados por Claude Opus 5.5. Las puntuaciones miden la concordancia con Opus, no la verdad objetiva.

| Modelo | Concordancia con Opus | Macro-F1 | Cambios de memoria correctos |
|---|---|---|---|
| LFM3-1.7B base (sin ajuste) | 22,7% | 0,14 | 13% |
| makora-dreamer sin cuantizar (transformers) | 84,9% | 0,59 | 60% |
| makora-dreamer Q8_0 GGUF | 85,2% | 0,59 | 63% |
| makora-dreamer Q4_K_M GGUF | 83,0% | 0,54 | 55% |

"Cambios de memoria correctos" se define como, de los pares que el modelo etiqueta con algo distinto de `distinct`, la proporción en la que Opus coincide. Por etiqueta (Q8_0), `distinct` y `same` son fiables; `updates` (15 pares de test) y `contradicts` (5 pares) son débiles y sus cifras son ruidosas con ese tamaño de muestra. En un piloto sobre sesiones reales de makora, el modelo coincidió con Opus en el 91% de 987 pares; sus principales errores fueron etiquetar afirmaciones solapadas como `refines` y no detectar reversiones (`updates`).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB con Q8_0, 1,1 GB con Q4_K_M y 3,5 GB con BF16, más el overhead del runtime.
- Cabe holgadamente en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU, dado su tamaño reducido.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con 4 GB o más de VRAM es suficiente para Q8_0.
- Opciones de despliegue: Ollama 0.40 o superior y llama.cpp reciente (con soporte para LFM3). Comandos indicados por el autor: `ollama pull hf.co/the-Xy/makora-dreamer-1.7b-GGUF:Q8_0` o `llama-server -hf the-Xy/makora-dreamer-1.7b-GGUF:Q8_0 --jinja`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota de configuración: es necesario desactivar el razonamiento (en Ollama `"think": false`; en llama-server `"chat_template_kwargs": {"enable_thinking": false}`) y usar temperatura 0.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| makora-dreamer-1.7b (GGUF) | 1,73 B | no disponible | Clasificacion de relaciones de memoria | LFM Open License v1.0 | Hugging Face (GGUF) |
| LiquidAI/LFM3-1.7B (base) | 1,73 B | no disponible | Generacion de texto general | LFM Open License v1.0 | Hugging Face |
| Claude Opus 5.5 (referencia de etiquetado) | no disponible | no disponible | Etiquetado general | propietaria | API |

El modelo base LFM3-1.7B sin ajuste obtiene un 22,7% de concordancia en la misma tarea, lo que sitúa la ganancia del ajuste fino en más de 60 puntos porcentuales. No se conocen otros modelos especializados en consolidación de memoria de agentes con los que comparar directamente; ese dato se considera no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo se entrenó con datos de sesiones de un único agente y un único proyecto, lo que puede limitar su generalización a otros dominios.
- Riesgo de alucinación: el modelo no escribe texto de memoria, solo emite una etiqueta y una razón, lo que reduce el riesgo; sin embargo, una etiqueta incorrecta (`refines` en lugar de `updates`, por ejemplo) puede provocar que el sistema marque mal el estado de una afirmación.
- Debilidad demostrada en las etiquetas `updates` y `contradicts`, con muy pocos pares de test (15 y 5 respectivamente) y cifras ruidosas; el autor reconoce que falla al detectar reversiones.
- Limitación de idioma: solo inglés; no hay soporte declarado para castellano ni otros idiomas.
- Limitación de contexto: no disponible; el modelo procesa un par de afirmaciones por llamada, no conversaciones largas.
- Restricción de licencia: LFM Open License v1.0; el uso comercial solo está permitido para entidades con menos de 10 millones de dólares de ingresos anuales, y el límite se aplica a todos los usuarios del modelo. No es un modelo oficial de Liquid AI.
- Dependencia de runtime: requiere Ollama 0.40 o superior o un llama.cpp reciente con soporte LFM3; versiones anteriores no cargarán los pesos.
- El prompt de sistema debe usarse literalmente y con temperatura 0; desviarse de él o dejar el razonamiento activado puede degradar la calidad de las etiquetas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/the-Xy/makora-dreamer-1.7b-GGUF
- Adaptador LoRA: https://huggingface.co/the-Xy/makora-dreamer-1.7b
- Dataset de entrenamiento: https://huggingface.co/datasets/the-Xy/makora-memory-relations
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio del agente makora: https://github.com/mr-jones123/makora
- Licencia LFM Open License v1.0: incluida en el archivo LICENSE del repositorio
