# tepirale/qwen3.5-0.8b-imprint-L_s10

## Resumen

Qwen3.5-0.8B · Imprint L_s10 es un artefacto de investigación publicado por el usuario tepirale sobre el modelo base Qwen/Qwen3.5-0.8B (revisión `2fc06364…`). No se ha entrenado ni ejecutado pasos de gradiente: las únicas modificaciones son ediciones en forma cerrada aplicadas a las matrices `mlp.down_proj` de 5 de las 24 capas del transformer, lo que supone 11.089.010 entradas bf16 modificadas de un total de 873.438.784 parámetros.

El experimento combina dos técnicas: una corrección de bucles de repetición (capas 15 y 19) basada en la dirección del primer vector singular izquierdo del delta de pesos de la edición WSP de RikiyaT, y una transferencia de conocimiento (capas 14, 17 y 20) desde Qwen4-35B-A3B mediante una actualización Woodbury de mínimos cuadrados que empuja el estado oculto del 0.8B hacia el siguiente token predicho por el modelo donante. El resultado es un modelo que mejora a la corrección de bucles sola en MATH-500 y GSM8K cuando se cortan las generaciones en bucle, pero empeora en seguimiento de instrucciones (IFEval).

Su relevancia es metodológica: demuestra que es posible transferir capacidad de razonamiento desde un modelo grande a uno pequeño escribiendo directamente en los pesos, sin entrenamiento, y con una ganancia medible frente a un control con las palabras del donante desordenadas (p = 0.00006). No es un modelo de propósito general mejor que el base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), edición de pesos en `mlp.down_proj` de 5 de 24 capas |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso configura `max_model_len=16384` |
| Tipos de cuantizacion | no disponible (pesos en bf16; el repo ocupa 1.8 GB) |
| Idiomas soportados | en, es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura de Qwen3.5-0.8B: un transformer de 24 capas con 873 millones de parámetros. No hay entrenamiento ni ajuste fino. Las modificaciones se limitan a las matrices `down_proj` de las capas 14, 15, 17, 19 y 20, aplicadas en dos pasos.

El paso 1 (corrección de bucles) toma la dirección del primer vector singular izquierdo *u* de ΔW = W_wsp − W_base en `down_proj` de las capas 15 y 19, selecciona las 64 columnas *w_j* con mayor |uᵀw_j| y aplica *w_j* ← *w_j* − α (uᵀw_j) *u* con α = 6. Es una edición de rango 1 por capa. El paso 2 (L_s10) usa 138 problemas de desarrollo (MATH-500 y GSM8K train) resueltos por Qwen4-35B-A3B; el 0.8B lee esas soluciones con teacher forcing y, en hasta 8 posiciones por problema, se calcula un objetivo *h** = *h* + 0.10 · ‖*h*‖ · *D*, donde *D* es la dirección normalizada hacia el token del donante en el unembedding del 0.8B. La edición se obtiene con una fórmula Woodbury en forma cerrada con λ = 50 y μ = λ · 0.05 · energía(B), aplicada capa a capa (la 17 sobre el modelo ya editado en la 14, y la 20 sobre el editado en 14 y 17). Qwen4 solo se usa para calcular la edición; después se desconecta.

## Capacidades

- Generación de texto conversacional en inglés y español.
- Razonamiento matemático con modo de razonamiento activado (etiquetas think), aunque con tendencia a entrar en bucles de repetición.
- Resolución de problemas de matemáticas de nivel escolar y de competición (MATH-500, GSM8K) cuando se aplica corte de bucles.
- Capacidad image-text-to-text declarada en los tags del Hub, heredada del modelo base.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del modo de razonamiento del modelo base.
- Capacidad multilingüe limitada a inglés y español según los metadatos.

## Casos de uso

- Investigación sobre edición de pesos: el modelo sirve como caso reproducible para estudiar transferencia de conocimiento sin entrenamiento, comparando L_s10 frente a su control con palabras del donante desordenadas y frente a la corrección de bucles sola.
- Evaluación de técnicas de corrección de bucles: permite medir el efecto de ediciones de rango 1 en `down_proj` sobre la tasa de repetición en generaciones largas con razonamiento activado.
- Experimentos de destilación en espacio de pesos: útil para validar la fórmula Woodbury con regularización λ y μ sobre modelos pequeños antes de escalar a modelos mayores.
- Banco de pruebas de pipelines de inferencia: el ejemplo de la model card usa vLLM con `max_model_len=16384`, `temperature=0.6`, `top_p=0.95`, `max_tokens=8192` y `presence_penalty=1.5`, lo que lo hace adecuado para probar configuraciones de muestreo y penalizaciones en modelos pequeños.
- Estudio de compromisos entre razonamiento e instrucciones: el modelo muestra una caída de 9 a 12 puntos en IFEval frente a la corrección sola, lo que lo convierte en un caso de análisis de ese trade-off.
- Docencia y divulgación: ejemplo didáctico de cómo una edición de 11 millones de entradas bf16 puede alterar el comportamiento de un modelo de 873 millones de parámetros.

## Benchmarks y rendimiento

Datos de la model card. Holdout sellado: MATH-500 con 1616 generaciones, GSM8K con 1000 e IFEval con 1082, sin corte, límite de 32k tokens, emparejado por problema y muestra. Exactitud en %.

| Modelo | MATH-500 | GSM8K | IFEval (prompt strict) |
|---|---:|---:|---:|
| Base, con razonamiento | 0.7 | 1.1 | 1.0 |
| Corrección de bucles sola · tal cual | 34.2 | 56.5 | 57.6 |
| L_s10 · tal cual | 31.1 | 53.5 | 45.6 |
| Corrección de bucles sola · con corte de bucles | 13.6 | 25.9 | 42.1 |
| L_s10 · con corte de bucles | 17.6 | 32.5 | 32.8 |
| Referencia: WSP de RikiyaT con `presence_penalty` 1.5 · tal cual | 49.9 | 65.8 | 60.3 |
| Referencia: Qwen3.5-0.8B sin razonamiento | 43.8 | 57.1 | 52.8 |

En dev (296 problemas, generación con corte de bucles, 1 muestra): corrección de bucles sola 63 aciertos; L_s10 79 aciertos (McNemar p = 0.060); L_s10 con palabras de Qwen4 desordenadas 42 aciertos (L_s10 frente al control, p = 0.00006). En holdout, las ganancias de L_s10 con corte de bucles frente a la corrección sola son +4.0 puntos en MATH-500 (p 1e-4) y +6.6 en GSM8K (p 4e-5), con una pérdida de 9.3 puntos en IFEval.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1.8 GB en bf16; con cuantización a 8 bits o 4 bits cabría en menos de 1 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para bf16; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, por tamaño (873 M de parámetros); no se detalla compatibilidad con modelos concretos como RTX 4090.
- Opciones de despliegue: vLLM (ejemplo oficial en la model card con `max_model_len=16384`), transformers (`AutoModelFor…`, carga igual que el modelo base), y presumiblemente llama.cpp u Ollama si se generan pesos GGUF, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 (tal cual) | GSM8K (tal cual) | IFEval (tal cual) | Licencia |
|---|---:|---|---:|---:|---:|---|
| Qwen3.5-0.8B · Imprint L_s10 | 873 M | no disponible | 31.1 | 53.5 | 45.6 | apache-2.0 |
| Qwen3.5-0.8B base con razonamiento | 873 M | no disponible | 0.7 | 1.1 | 1.0 | apache-2.0 |
| Qwen3.5-0.8B sin razonamiento | 873 M | no disponible | 43.8 | 57.1 | 52.8 | apache-2.0 |
| WSP de RikiyaT con `presence_penalty` 1.5 | 873 M | no disponible | 49.9 | 65.8 | 60.3 | no disponible |

## Limitaciones y advertencias

- Empeora el seguimiento de instrucciones: en IFEval pierde entre 9 y 12 puntos frente a la corrección de bucles sola.
- Sin corte de bucles no mejora: L_s10 llega antes a la respuesta, pero sigue entrando en bucle; el 47 % de las respuestas alcanzan el límite de 32k tokens. Debe usarse con límite de tokens y `presence_penalty`, o con un detector de repeticiones que corte la generación.
- No supera a alternativas más simples: el WSP de RikiyaT con `presence_penalty` 1.5, o desactivar el razonamiento, rinden mejor en los benchmarks publicados.
- Alcance de la evaluación: solo MATH-500, GSM8K e IFEval, y solo en inglés; no hay evaluación en español pese a estar declarado en los metadatos.
- Riesgo de alucinación: no se documenta una evaluación específica; el modelo base es pequeño y las ediciones no abordan este aspecto.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: apache-2.0, uso comercial permitido con atribución y aviso de licencia; el modelo donante Qwen4-35B-A3B solo se usó para calcular la edición y no se redistribuye.
- Caveat de producción: es un artefacto de investigación, no un modelo de propósito general; la propia model card recomienda no usarlo como sustituto del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tepirale/qwen3.5-0.8b-imprint-L_s10
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Edición WSP de referencia: https://huggingface.co/RikiyaT/Qwen3.5-0.8B-weight-space-programming
