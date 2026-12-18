# tepirale/qwen3.5-0.8b-imprint-L_s10

## Resumen

`tepirale/qwen3.5-0.8b-imprint-L_s10` es un artefacto de investigación derivado de Qwen3.5-0.8B (revisión `2fc06364`) en el que se han editado directamente los pesos, sin entrenamiento ni pasos de gradiente. Concretamente, se han modificado cinco matrices `mlp.down_proj` (capas 14, 15, 17, 19 y 20), lo que afecta a 11 089 010 entradas bf16 de un total de unos 873 millones de parámetros. El resto del modelo es idéntico al base.

La edición combina dos técnicas: una corrección de bucles de rango 1 inspirada en el trabajo de weight-space programming de RikiyaT (capas 15 y 19) y una transferencia de conocimiento en forma cerrada mediante la identidad de Woodbury (capas 14, 17 y 20), en la que el modelo pequeño aprende a empujar su estado oculto hacia el siguiente token predicho por un modelo donante mucho mayor, Qwen4-35B-A3B. El donante solo se usa para calcular la edición; después se desconecta.

El interés es fundamentalmente metodológico: demuestra que es posible transferir comportamiento de un modelo grande a uno pequeño escribiendo en los pesos sin optimización. En la práctica, el modelo mejora a la corrección de bucles sola en MATH-500 y GSM8K cuando se cortan las generaciones en bucle, pero empeora en seguimiento de instrucciones (IFEval) y no supera a alternativas más simples como desactivar el razonamiento o aplicar `presence_penalty`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), con edición de pesos en `mlp.down_proj` de 5 de 24 capas |
| Parametros totales | 873 438 784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de uso configura `max_model_len=16384`) |
| Tipos de cuantizacion | no disponible (pesos en bf16; el ejemplo usa vLLM sin cuantización explícita) |
| Idiomas soportados | en, es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only de 24 capas y unos 873 millones de parámetros. No hay entrenamiento: el autor aplica dos ediciones en forma cerrada sobre las matrices `mlp.down_proj`.

La primera, en las capas 15 y 19, extrae el primer vector singular izquierdo *u* de la diferencia entre los pesos del modelo WSP de RikiyaT y los del base, selecciona las 64 columnas de `down_proj` con mayor proyección sobre *u* y aplica una actualización de rango 1 con α = 6 que invierte y amplifica esa componente. La segunda, en las capas 14, 17 y 20, usa 138 problemas de MATH-500 y GSM8K resueltos por Qwen4-35B-A3B; el 0.8B lee esas soluciones con teacher forcing y, en hasta 8 posiciones por problema, se calcula un objetivo de estado oculto desplazado un 10 % hacia el token siguiente del donante. La actualización de `down_proj` se obtiene resolviendo un problema de mínimos cuadrados regularizado con la fórmula de Woodbury, protegiendo 600 posiciones de fondo (enunciados) con λ = 50. Las capas se editan secuencialmente: la 17 se calcula sobre el modelo ya editado en la 14, y la 20 sobre el editado en la 14 y la 17.

## Capacidades

- Generación de texto conversacional en inglés y español.
- Razonamiento matemático con modo de razonamiento activado (aunque con tendencia a entrar en bucles).
- Resolución de problemas aritméticos y de matemáticas de competición (MATH-500, GSM8K) cuando se aplica corte de bucles.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y español según los metadatos.
- Capacidad especial: edición de pesos de tipo weight editing / knowledge transfer; no es una capacidad de inferencia sino una propiedad del artefacto.
- Modalidad image-text-to-text aparece en los tags del Hub, pero la model card no describe capacidades de visión.

## Casos de uso

- Investigación en edición de modelos: el artefacto sirve para reproducir y auditar experimentos de transferencia de conocimiento entre modelos mediante actualizaciones en forma cerrada, comparando contra el control de palabras desordenadas.
- Estudio de corrección de bucles en modelos pequeños: permite analizar cómo una edición de rango 1 sobre `down_proj` reduce la repetición en generaciones con razonamiento activado.
- Evaluación de técnicas de weight-space programming: útil como referencia para comparar el enfoque Woodbury frente a WSP de RikiyaT en tareas de matemáticas.
- Experimentos de destilación sin gradiente: permite medir cuánto comportamiento de un modelo de 35B activos puede transferirse a uno de 0.8B sin optimización.
- Banco de pruebas de decodificación: al requerir `presence_penalty` y corte de repeticiones, es adecuado para validar estrategias de sampling y detectores de bucles en pipelines de evaluación.
- Prototipado educativo: ilustra de forma reproducible cómo se calcula una edición de pesos con la identidad de Woodbury sobre un modelo pequeño y abierto.

## Benchmarks y rendimiento

Datos de la model card. Holdout sellado, sin corte, límite de 32k tokens, emparejado por problema y muestra. Exactitud en %.

| Modelo | MATH-500 | GSM8K | IFEval (prompt strict) |
|---|---:|---:|---:|
| Base, con razonamiento | 0.7 | 1.1 | 1.0 |
| Corrección de bucles sola, tal cual | 34.2 | 56.5 | 57.6 |
| L_s10, tal cual | 31.1 | 53.5 | 45.6 |
| Corrección de bucles sola, con corte de bucles | 13.6 | 25.9 | 42.1 |
| L_s10, con corte de bucles | 17.6 | 32.5 | 32.8 |
| Referencia: WSP de RikiyaT con `presence_penalty` 1.5, tal cual | 49.9 | 65.8 | 60.3 |
| Referencia: Qwen3.5-0.8B sin razonamiento | 43.8 | 57.1 | 52.8 |

En dev (296 problemas, generación con corte de bucles, 1 muestra): corrección de bucles sola 63 aciertos, L_s10 79 aciertos (McNemar p = 0.060), L_s10 con palabras de Qwen4 desordenadas 42 aciertos (frente al control, p = 0.00006).

## Requisitos de hardware

- VRAM estimada para inferencia: unos 1.8 GB en bf16 para pesos; con overhead de activaciones y KV cache, aproximadamente 2-4 GB según longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes.
- Cabe en GPU de consumo: sí, en tarjetas consumer con 4 GB o más (RTX 3050, RTX 3060, RTX 4060, RTX 4090).
- Opciones de despliegue: vLLM (el ejemplo de la model card usa `vllm.LLM` con `max_model_len=16384`), transformers con `AutoModelForCausalLM`. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Configuración de sampling recomendada: `temperature=0.6`, `top_p=0.95`, `max_tokens=8192`, `presence_penalty=1.5`, junto con un límite de tokens y corte de repeticiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | GSM8K | IFEval | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---|---|
| tepirale/qwen3.5-0.8b-imprint-L_s10 | 873 M | no disponible | 17.6 (con corte) | 32.5 (con corte) | 32.8 (con corte) | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 873 M | no disponible | 0.7 (con razonamiento) / 43.8 (sin razonamiento) | 1.1 / 57.1 | 1.0 / 52.8 | apache-2.0 | Hugging Face |
| RikiyaT/Qwen3.5-0.8B-weight-space-programming | 873 M | no disponible | 49.9 (con `presence_penalty` 1.5) | 65.8 | 60.3 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Empeora el seguimiento de instrucciones: en IFEval pierde entre 9 y 12 puntos frente a la corrección de bucles sola.
- Sin corte de bucles no mejora: el 47 % de las respuestas alcanzan el límite de 32k tokens. Es necesario usar límite de tokens y `presence_penalty`, o cortar repeticiones.
- No supera a alternativas más simples: el WSP de RikiyaT con `presence_penalty` 1.5 o desactivar el razonamiento rinden mejor en las métricas publicadas.
- Evaluado solo en MATH-500, GSM8K e IFEval y en inglés; no hay evaluación en español ni en otras tareas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el modelo base tiene 0.7 % en MATH-500 con razonamiento, lo que indica una fiabilidad muy baja en ese modo.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el autor lo describe explícitamente como artefacto de investigación y no como modelo de propósito general.
- Caveat de producción: no debe desplegarse como modelo generalista; su valor es experimental y requiere decodificación con corte de bucles.

## Enlaces

- Hugging Face: https://huggingface.co/tepirale/qwen3.5-0.8b-imprint-L_s10
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Edición WSP de referencia: https://huggingface.co/RikiyaT/Qwen3.5-0.8B-weight-space-programming
