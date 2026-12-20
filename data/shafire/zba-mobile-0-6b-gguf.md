# shafire/ZBA-Mobile-0.6B-GGUF

## Resumen

ZBA Mobile 0.6B es un ajuste fino del modelo Qwen3-0.6B de Alibaba, publicado por Shafaet Brady Hussain bajo el sello TalkToAI Research, y distribuido en formato GGUF cuantizado para inferencia local con llama.cpp. El modelo está especializado en tareas de "Zero Boundary Algebra" (ZBA), un formalismo matemático propietario definido por el autor que incluye operaciones de espejo (mirror) y reinicio (reset) sobre estados etiquetados, así como reglas de enrutamiento basadas en evidencia y predicción de factores.

Se trata de un modelo de 596 millones de parámetros orientado exclusivamente a inglés, con una ventana de contexto recomendada de 2.048 tokens, y licencia Apache 2.0. Su relevancia radica en que demuestra que un modelo de menos de 1.000 millones de parámetros puede ejecutarse en dispositivos de gama baja (móviles, portátiles sin GPU dedicada) y alcanzar precisión exacta en tareas sintéticas muy acotadas mediante ajuste fino supervisado sobre el modelo base.

El autor publica dos cuantizaciones: Q4_K_M (396,7 MB, recomendada) y Q3_K_M-mixed (318,7 MB, experimental). El modelo no es de propósito general: está diseñado como artefacto de investigación para evaluar cómo modelos pequeños pueden aprender reglas simbólicas específicas cuando se les entrena con datos sintéticos controlados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B) |
| Parámetros totales | 596.049.920 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens recomendados por el autor (contexto nativo de Qwen3-0.6B no disponible en la información) |
| Tipos de cuantización | Q4_K_M y Q3_K_M-mixed (GGUF) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only con 596 millones de parámetros y tokenizador propio de Qwen3. El ajuste fino se realizó sobre datos sintéticos generados internamente por el autor, compuestos por 824 prompts que incluyen repeticiones de 280 casos base, cubriendo tareas de manipulación de estados ZBA (mirror, reset), enrutamiento con etiquetas STOP/RESET/LOCAL/SYNC y predicción de factores de productos.

No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF, DPO o ajuste supervisado clásico. El autor indica que la evaluación se realizó con temperatura 0, límite de 24 tokens de salida y plantilla de chat embebida en el GGUF, sin mensaje de sistema personalizado. El modelo incluye una plantilla de chat de respuesta directa que no requiere adaptadores externos ni conexión a red una vez descargado el archivo.

## Capacidades

- Aplicación de operaciones mirror y reset sobre estados ZBA etiquetados con polaridad, profundidad y evidencia.
- Enrutamiento determinista a etiquetas STOP, RESET, LOCAL o SYNC según reglas de evidencia, profundidad y modo (online/offline).
- Predicción de factores de dos productos en el dominio ZBA.
- Respuesta en formato corto y directo, sin razonamiento encadenado extenso.
- Conversación básica en inglés mediante plantilla de chat embebida.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modos de razonamiento extendido.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación educativa sobre formalismos simbólicos: el modelo permite a estudiantes e investigadores explorar cómo un LLM pequeño aprende reglas algebraicas definidas explícitamente, comparando su comportamiento con el modelo base Qwen3-0.6B sin ajustar.
- Evaluación de robustez ante reformulación de prompts: el autor documenta caídas de precisión del 100% al 61,7% (74/120) y del 100% al 47,5% (76/160) al cambiar la redacción, lo que convierte al modelo en un caso de estudio sobre sensibilidad a la formulación.
- Despliegue en dispositivos con recursos muy limitados: con 396,7 MB en Q4_K_M y contexto de 2.048 tokens, puede ejecutarse en portátiles sin GPU dedicada o en móviles de gama media mediante llama.cpp, siempre que la aplicación no requiera razonamiento general.
- Pruebas de concepto de enrutamiento simbólico offline: el modelo puede clasificar casos ZBA en LOCAL o SYNC según reglas de evidencia, útil como componente de demostración en sistemas de decisión acotados.
- Benchmark de cuantización: los dos archivos publicados (Q4_K_M y Q3_K_M-mixed) permiten comparar el impacto de la cuantización en tareas simbólicas exactas, con datos publicados de precisión para cada uno.
- Filtro de prompts en pipelines de evaluación: puede usarse como clasificador rápido de casos ZBA bien formados antes de pasarlos a un modelo mayor, aprovechando su bajo coste de inferencia.
- Reproducibilidad de investigación: al incluir evaluación descargable (ZBA-evaluation.zip) y paper de trabajo, sirve como referencia para replicar experimentos de ajuste fino en modelos sub-1B.

## Benchmarks y rendimiento

El autor publica resultados de evaluación interna sobre tareas ZBA sintéticas. Los datos corresponden al formato corto original y a reformulaciones del mismo caso:

| Métrica | Q4_K_M | Q3_K_M-mixed |
|---|---|---|
| State (formato original) | 120/120 | 117/120 |
| Route (formato original) | 160/160 | 159/160 |
| State (reformulado) | 74/120 | 83/120 |
| Route (reformulado) | 76/160 | 85/160 |
| All valid Q | 35/40 | 34/40 |
| Born fractions | 22/60 | 15/60 |
| Both modes (13 pares) | 13/13 | 12/13 |
| Both modes reformulado | 1/13 | 1/13 |
| STOP recall (52 casos) | 52/52 | 52/52 |
| STOP recall reformulado | 0/52 | 0/52 |

Como control, el autor reporta que Qwen3-0.6B sin ajustar obtuvo 13/120 en state y 82/160 en route con instrucciones completas y gramática de salida restringida. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en Q4_K_M (el archivo pesa 396,7 MB, pero el autor advierte que la memoria en tiempo de ejecución supera el tamaño del archivo); aproximadamente 0,4-0,8 GB en Q3_K_M-mixed.
- GPU recomendadas: no se requieren GPU dedicadas; el autor verificó el modelo en un PC Windows con backends GPU y CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, integradas) y en CPU. El autor indica que "Mobile" describe el objetivo de tamaño, pero no ha medido RAM de teléfono, latencia, consumo energético ni compatibilidad con apps.
- Opciones de despliegue: llama.cpp (cliente compatible con Qwen3), cualquier frontend que soporte GGUF con plantilla de chat embebida. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. El autor recomienda contexto de 2.048 tokens, temperatura 0 y conversación nueva para reproducir los ejemplos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZBA Mobile 0.6B (Q4_K_M) | 596 M | 2.048 recomendado | ZBA simbólico, inglés | Apache 2.0 | GGUF en HF |
| Qwen3-0.6B (base) | 596 M | No disponible en la información | Propósito general, multilingüe | Apache 2.0 | HF |
| ZBA 1.7B (mismo autor) | No disponible | No disponible | ZBA simbólico | No disponible | GGUF en HF |

La comparación directa con Qwen3-0.6B es la más relevante: el ajuste fino mejora drásticamente las tareas ZBA (106/120 frente a 13/120 en state según el control del autor) a costa de perder capacidades generales. El modelo hermano ZBA-1.7B del mismo autor se ofrece como alternativa de mayor tamaño, pero no se detallan sus especificaciones en la información disponible.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para tareas ZBA sintéticas; fuera de ese dominio su comportamiento no está caracterizado y puede ser errático.
- Sensibilidad severa a la formulación: la precisión cae del 100% al 47,5% en route y al 61,7% en state cuando se reformulan los prompts, y el recall de STOP cae a 0/52 en la versión reformulada.
- El Q3_K_M-mixed "puede inventar atributos personales en conversación", según el autor, y debe tratarse como experimento específico de tarea.
- El enrutamiento LOCAL/SYNC es una extensión experimental: el modelo solo lee los campos proporcionados y no puede inspeccionar dispositivos, ejecutar sincronizaciones, aplicar control de acceso ni certificar decisiones.
- Riesgo de alucinación en conversación abierta no evaluado; los benchmarks publicados son de tareas cerradas con formato corto.
- Solo inglés; no hay evaluación multilingüe.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- La memoria en tiempo de ejecución supera el tamaño del archivo; el despliegue en móvil no ha sido medido por el autor.
- La evaluación se realizó con prompts correlacionados (824 prompts sobre 280 casos base), por lo que las métricas pueden sobreestimar el rendimiento en distribución real.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo depende de Qwen3-0.6B y de un formalismo ZBA definido por el autor; verificar términos del modelo base antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/shafire/ZBA-Mobile-0.6B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo hermano ZBA 1.7B: https://huggingface.co/shafire/ZBA-1.7B-GGUF
- Working paper (PDF): https://huggingface.co/shafire/ZBA-Mobile-0.6B-GGUF/resolve/main/zero-boundary-algebra-small-language-models.pdf
- Materiales de evaluación: https://huggingface.co/shafire/ZBA-Mobile-0.6B-GGUF/resolve/main/ZBA-evaluation.zip
- Checksums SHA-256: https://huggingface.co/shafire/ZBA-Mobile-0.6B-GGUF/blob/main/SHA256SUMS
- TalkToAI Research: https://talktoai.org/research/
- ORCID del autor: https://orcid.org/0009-0003-3420-7544
