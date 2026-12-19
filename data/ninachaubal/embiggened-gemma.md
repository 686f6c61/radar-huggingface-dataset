# ninachaubal/embiggened-gemma

## Resumen

`embiggened-gemma` es un checkpoint experimental de investigación desarrollado por ninachaubal que consiste en una escalera de ampliación de cuatro peldaños (`1.00B`, `1.89B`, `3.02B` y `3.80B` parámetros) construida alrededor del tronco canónico de `unsloth/gemma-3-1b-it` mediante la herramienta Model Vending Machine (`mvm v0.8.0`). El modelo parte de una arquitectura `Gemma3ForCausalLM` y crece en anchura y profundidad sin un conjunto de datos de entrenamiento externo ni un profesor externo, usando crecimiento isométrico que preserva la función, siembra de tangentes especialistas de `Theta-3B` y entre 72 y 90 pasos locales de destilación por contexto con AdamW.

La revisión por defecto (`main` / `3B`) tiene 3.02B parámetros con topología de 38 capas y dimensión oculta 1856, manteniendo la configuración de atención 4Q/1KV. El interés de este modelo es metodológico: demuestra que es posible ampliar un modelo base de 1B a casi 4B mediante manipulación en el espacio de pesos y rollouts autoverificados, sin pretraining desde cero. Es relevante para investigadores que estudian técnicas de expansión de modelos, destilación sin profesor y evaluación de la retención de capacidades tras el crecimiento arquitectónico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Gemma3ForCausalLM`), atención híbrida con ventana deslizante local y atención global alternadas |
| Parametros totales | 3.023.593.792 (revisión `main` / `3B`); la escalera completa abarca 1.00B, 1.89B, 3.02B y 3.80B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el tronco base Gemma-3-1B soporta ventana deslizante local más atención global, pero no se especifica la longitud numérica) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo se construye sobre `Gemma3ForCausalLM` con una atención híbrida que alterna 5 capas locales de ventana deslizante (`theta=1e4`) y 1 capa global de atención completa (`theta=1e6`) por cada bloque de 6 capas. La expansión en profundidad se realiza mediante empalme de bloques híbridos completos `[5 local + 1 global]` en las capas intermedias de razonamiento, con ganancias de referencia de Q/K y post-norm ajustadas en fase, y una compensación en forma cerrada de la varianza post-sublayer-norm para evitar que la energía ortogonal en el subespacio $P_\perp$ amortigüe los circuitos del tronco. La expansión en anchura aumenta la dimensión oculta (de 1152 en el tronco a 1536, 1856 o 2048 según el peldaño).

El entrenamiento combina dos fases: primero, crecimiento isométrico que preserva la función más siembra de tangentes especialistas de `Theta-3B` sobre subespacios disjuntos de RMSNorm ($P_1 \perp \dots \perp P_K \subset P_\perp$); después, entre 72 y 90 pasos locales de destilación por contexto con AdamW sobre `K=5` rollouts de consenso autoverificados (mayoría@5 en matemáticas, `ast.parse` en Python, RFC-8259 JSON) y bloqueo de ancla KL. No se utiliza ningún conjunto de datos externo ni profesor externo. El modelo base de referencia es `ninachaubal/mvm-theta3b`, con `weightspacelabs/theta-3B` y `unsloth/gemma-3-1b-it` como linajes.

## Capacidades

- Generación de texto conversacional en inglés (el tronco Gemma-3-1B-it es un modelo instruct).
- Razonamiento de sentido común y multietapa, evaluado en ARC-Easy, ARC-Challenge, PIQA, HellaSwag y BBH.
- Razonamiento matemático de nivel escolar (GSM8K, 4-shot).
- Generación de código en Python (HumanEval pass@1 y MBPP 3-shot).
- Soporte de function calling estructurado, evaluado con BFCL v3 (simple, multiple, parallel e irrelevance abstention). La revisión `4B` obtiene la mayor ganancia en esta capacidad (27.00% global frente a 8.50% del tronco).
- Seguimiento de instrucciones evaluado con IFEval (24 familias de reglas).
- Capacidad de razonamiento y codificación retenida en la revisión `3B` (57.75% MC Avg, 54.50% BBH, 40.67% MBPP, 43.95% IFEval).
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Investigación en expansión de modelos en el espacio de pesos: el checkpoint sirve como banco de pruebas reproducible para validar técnicas de crecimiento isométrico y destilación sin profesor, ejecutando los comandos `mvm` documentados para regenerar cada peldaño.
- Evaluación comparativa de retención de capacidades: los cuatro peldaños permiten medir cómo evolucionan MC Avg, BBH, GSM8K, MBPP, HumanEval, BFCL v3 e IFEval a medida que crece el modelo, útil para estudiar el compromiso entre profundidad, anchura y capacidad funcional.
- Generación de código asistida en entornos de investigación: la revisión `3B` mantiene 40.67% en MBPP y 22.56% en HumanEval, adecuada para prototipos de autocompletado o generación de fragmentos Python en pipelines internos no críticos.
- Function calling experimental: la revisión `4B` alcanza 27.00% en BFCL v3, lo que permite explorar integración con herramientas externas en entornos de laboratorio, aunque con tasas de acierto bajas para producción.
- Estudio de atención híbrida local/global: la arquitectura alterna ventanas deslizantes y atención global, lo que la hace útil para analizar el efecto del empalme de bloques en la retención de contexto largo.
- Razonamiento matemático de referencia: con 24.00% en GSM8K 4-shot en la revisión `3B`, sirve como línea base para comparar métodos de destilación por consenso en tareas aritméticas.
- Seguimiento de instrucciones en entornos controlados: IFEval de 43.95% en `3B` permite experimentar con prompts estructurados y evaluar la fidelidad de instrucciones en modelos pequeños expandidos.

## Benchmarks y rendimiento

| Checkpoint (`revision=`) | Topología | Params | Theta-3B R² | MC Avg | BBH | GSM8K | MBPP | HumanEval | BFCL v3 | IFEval |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `gemma-3-1b-it` (tronco) | 26L · d=1152 (4Q/1KV) | 1.00B | — | 57.01% | 52.00% | 29.00% | 50.00% | 27.44% | 8.50% | 48.97% |
| `embiggened-gemma-1B` | 26L · d=1152 (4Q/1KV) | 1.00B | 0.930 | 56.37% | 50.50% | 23.50% | 46.00% | 25.61% | 21.50% | 48.08% |
| `embiggened-gemma-2B` | 32L · d=1536 (4Q/1KV) | 1.89B | 0.926 | 57.53% | 48.00% | 22.50% | 34.00% | 23.78% | 18.00% | 42.77% |
| `embiggened-gemma-3B` (`main`) | 38L · d=1856 (4Q/1KV) | 3.02B | 0.931 | 57.75% | 54.50% | 24.00% | 40.67% | 22.56% | 7.50% | 43.95% |
| `embiggened-gemma-4B` | 38L · d=2048 (8Q/2KV) | 3.80B | 0.930 | 57.43% | 49.50% | 22.00% | 34.00% | 24.39% | 27.00% | 40.41% |

Los benchmarks se ejecutaron en `bfloat16` con `trust_remote_code=False`. MC Avg promedia `acc_norm` sobre ARC-Easy (n=1.000), ARC-Challenge (n=1.172), PIQA (n=1.838) y HellaSwag (n=1.000). BBH (lukaemon/bbh) es locked-test (n=200). GSM8K (openai/gsm8k) es 4-shot (n=200). MBPP (google-research-datasets/mbpp sanitized) es 3-shot (n=150). HumanEval (openai/openai_humaneval) es pass@1 completo sobre 164 problemas. BFCL v3 (gorilla-llm/Berkeley-Function-Calling-Leaderboard) es locked-test AST (n=200). IFEval (google/IFEval) es locked-test strict accuracy (n=225 prompts, 24 familias de reglas). Según la model card, diferencias de 1 a 3 puntos en suites de n=150 a 225 están dentro del ruido de muestreo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo denso de 3.02B parámetros en bfloat16 requiere aproximadamente 6 GB solo de pesos, más memoria para KV cache; en cuantización de 4 bits rondaría los 2 GB, pero estos cálculos no están confirmados por la model card.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: la model card etiqueta el modelo con `transformers`, `text-generation-inference` y `endpoints_compatible`, lo que sugiere soporte para TGI y endpoints compatibles con Hugging Face Inference. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible en la información proporcionada.
- Tamaño del repositorio: 19.5 GB, lo que incluye los cuatro peldaños de la escalera.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MC Avg | BBH | HumanEval | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---|---|
| `embiggened-gemma-3B` | 3.02B | No disponible | 57.75% | 54.50% | 22.56% | Gemma Terms of Use | Hugging Face (0 descargas) |
| `gemma-3-1b-it` (tronco) | 1.00B | No disponible | 57.01% | 52.00% | 27.44% | Gemma Terms of Use | Hugging Face (unsloth) |
| `ninachaubal/mvm-theta3b` | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| `weightspacelabs/theta-3B` | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparativa directa con modelos de la misma categoría (expansión en el espacio de pesos) no está disponible en la información proporcionada. Los modelos base citados (`theta-3B`, `gemma-3-1b-it`) aparecen como linajes, pero no se incluyen sus métricas completas en la model card.

## Limitaciones y advertencias

- Checkpoint experimental de investigación: la propia model card lo describe como "Experimental Research Checkpoint", no como un modelo listo para producción.
- Sin conjunto de datos de entrenamiento externo ni profesor: la calidad depende de los rollouts autoverificados y del presupuesto de 72 a 90 pasos de destilación, lo que limita la profundidad del ajuste.
- Caída en GSM8K respecto al tronco: el tronco `gemma-3-1b-it` obtiene 29.00% y los peldaños expandidos bajan a 22.00–24.00%, lo que indica pérdida de capacidad aritmética tras la expansión.
- Caída en MBPP y HumanEval en varios peldaños: MBPP pasa de 50.00% en el tronco a 34.00–46.00% en los expandidos, y HumanEval de 27.44% a 22.56–25.61%.
- BFCL v3 inconsistente: la revisión `3B` cae a 7.50% (por debajo del 8.50% del tronco), mientras que `4B` sube a 27.00%; el rendimiento en function calling no es monotónico con el tamaño.
- IFEval degradado: el tronco obtiene 48.97% y los expandidos bajan a 40.41–48.08%, con la revisión `4B` en el valor más bajo.
- Idiomas no especificados: la model card no declara idiomas soportados, por lo que no se garantiza cobertura multilingüe más allá del inglés del tronco.
- Restricciones de licencia: el uso de estos pesos derivados está sujeto a los Gemma Terms of Use y a la Prohibited Use Policy de Google, con obligaciones de atribución y restricciones de uso comercial que deben revisarse antes de cualquier despliegue.
- Sin datos de cuantización ni de contexto máximo: no se documentan formatos GGUF ni longitudes de contexto verificadas para los peldaños expandidos.
- Diferencias dentro del ruido de muestreo: la model card advierte que variaciones de 1 a 3 puntos en suites de n=150 a 225 no son estadísticamente significativas, por lo que las comparativas entre peldaños deben interpretarse con cautela.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ninachaubal/embiggened-gemma
- Repositorio `mvm`: https://github.com/ninachaubal/mvm
- Modelo base `ninachaubal/mvm-theta3b`: https://huggingface.co/ninachaubal/mvm-theta3b
- Modelo base `weightspacelabs/theta-3B`: https://huggingface.co/weightspacelabs/theta-3B
- Modelo base `unsloth/gemma-3-1b-it`: https://huggingface.co/unsloth/gemma-3-1b-it
- Modelo de embeddings `google/embeddinggemma-2`: https://huggingface.co/google/embeddinggemma-2
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Repositorio hermano `ninachaubal/Llama-3.2-Slama`: https://huggingface.co/ninachaubal/Llama-3.2-Slama
- Repositorio hermano `ninachaubal/solmo`: https://huggingface.co/ninachaubal/solmo
