# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r5

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r5` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sanggusti como parte de un estudio de "preference tuning nativo" (configuración `s01c_language_medium`). El modelo está especializado en la lengua min (minangkabau, etiqueta ISO `min`, familia de lenguas indonesias) y se ha entrenado con el método RFT-SFT (rejection fine-tuning seguido de supervisión) sobre el conjunto de datos `sanggusti/gsm8k-min-rft`, una adaptación al min del popular benchmark GSM8K de problemas aritméticos de primaria.

Se trata, por tanto, de un artefacto de investigación orientado a evaluar el rendimiento de modelos de 3.000 millones de parámetros en una lengua de bajos recursos, no de un modelo de propósito general listo para producción. El checkpoint se distribuye en formato safetensors con librería transformers y licencia MIT, y su tamaño de repositorio (6,5 GB) es coherente con un adaptador LoRA fusionado o empaquetado junto con los pesos del modelo base en precisión alta.

Su relevancia radica en que documenta de forma reproducible (semilla 55, hiperparámetros completos, revisión exacta del dataset y métrica de evaluación con intervalos de confianza Wilson) una línea de trabajo poco habitual: aplicar técnicas de preferencia y SFT a lenguas con pocos datos y evaluar con un scorer numérico específico de localización (`numeric_match_locale`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, adaptado con LoRA) |
| Parametros totales | No disponible (el modelo base Llama-3.2-3B-Instruct tiene ~3,2B; el recuento del checkpoint no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Llama 3.2, 128K tokens según la documentación oficial de Meta, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admisible cuantización posterior a 4/8 bits con herramientas estándar, no documentada por el autor) |
| Idiomas soportados | Min (minangkabau); el modelo base soporta multilingüe según Llama 3.2, pero el ajuste se centra en `min` |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atención agrupada (GQA) y RoPE. Sobre él se aplica un ajuste LoRA con rango `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos lineales completos (`o_proj`, `up_proj`, `down_proj`, `k_proj`, `v_proj`, `q_proj`, `gate_proj`). El entrenamiento usa RFT-SFT: primero se generan trayectorias de rechazo (rejection sampling) y después se supervisa con ellas. Los hiperparámetros documentados son batch size 4, learning rate 2e-4, scheduler coseno con `scheduler_num_cycles=0.5`, warmup ratio 0,03, 3 épocas, `max_grad_norm=1.0`, `weight_decay=0.0` y `train_on_inputs=True`.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-min-rft` (revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`), con 427 filas y una cobertura de 0,427. La evaluación se realiza con el scorer `numeric_match_locale` (coincidencia numérica con localización), decodificación greedy (temperatura 0,0) y un máximo de 2048 tokens. El estudio reporta una precisión de 0,3882 con intervalo de confianza Wilson del 95 % [0,362, 0,415] sobre 1.319 ejemplos del conjunto `sanggusti/gsm8k-min@d468efb6`. No hay referencia del modelo base en la matriz de evaluación ("Base: ?"), por lo que no es posible calcular el delta frente al modelo sin ajustar.

## Capacidades

- Generación de texto en lengua min (minangkabau) y, por herencia del modelo base, en otros idiomas aunque sin evaluación documentada.
- Resolución de problemas aritméticos de primaria del tipo GSM8K, con salida numérica evaluable mediante `numeric_match_locale`.
- Razonamiento paso a paso en formato conversacional (el modelo base es Instruct y el ajuste mantiene el formato de chat).
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (heredada de Llama-3.2-3B-Instruct).
- Generación de código y tool calling: capacidades del modelo base Llama 3.2, no verificadas específicamente tras el ajuste LoRA.
- Modo de razonamiento extendido: no disponible (no se documenta thinking mode).
- Capacidades de visión o audio: no disponibles (Llama 3.2-3B-Instruct es solo texto).

## Casos de uso

- Evaluación comparativa de técnicas de ajuste en lenguas de bajos recursos: el checkpoint sirve como punto de referencia reproducible (semilla 55, hiperparámetros y dataset fijados) para comparar RFT-SFT frente a otros métodos de preferencia en minangkabau.
- Investigación académica sobre razonamiento aritmético multilingüe: permite medir si un modelo de 3B puede resolver problemas GSM8K en una lengua con pocos datos y comparar con el modelo base o con ajustes en otras lenguas.
- Generación de material educativo en min: el modelo puede producir explicaciones paso a paso de problemas matemáticos escolares en minangkabau, útil para bancos de ejercicios o tutores locales.
- Prototipado de asistentes conversacionales en min: al conservar el formato Instruct de Llama 3.2, puede integrarse en demos de chat para comunidades hablantes de minangkabau.
- Base para ajustes posteriores (continued fine-tuning): al ser un LoRA de bajo rango sobre un modelo Instruct, sirve como inicialización para experimentos adicionales en la misma lengua o tareas relacionadas.
- Validación de pipelines de evaluación numérica localizada: el scorer `numeric_match_locale` y el conjunto `sanggusti/gsm8k-min` permiten probar infraestructura de evaluación multilingüe antes de escalar a modelos mayores.
- Análisis de transferencia entre lenguas indonesias: el tag `indonesian-languages` sugiere que puede usarse para estudiar cómo se transfiere el razonamiento numérico entre variantes del indonesio.

## Benchmarks y rendimiento

| Benchmark | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| GSM8K-min (`sanggusti/gsm8k-min@d468efb6`) | native, contrast base, scorer `numeric_match_locale`, temp 0.0, max 2048 | 0,3882 [0,362, 0,415] (Wilson 95 %) | 1319 | No disponible | No disponible |

No se han publicado otros resultados de benchmarks en la información disponible. El autor indica explícitamente que no hay referencia del modelo base en la matriz de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa del modelo base Llama-3.2-3B-Instruct, en FP16 requiere aproximadamente 6-7 GB de VRAM para los pesos más overhead de KV cache; en cuantización 4 bits (GGUF Q4) puede bajar a ~2-3 GB. El tamaño del repositorio (6,5 GB) sugiere pesos en precisión alta (bf16/fp16) más artefactos del adaptador.
- GPU recomendadas: para FP16, una RTX 4090 (24 GB) o A10G/A100/H100; para cuantización 4 bits, una RTX 3060 (12 GB) o incluso GPUs de 8 GB con contexto reducido.
- Cabe en consumer GPU: sí, previsiblemente en RTX 3060/4060/4090 con cuantización adecuada, aunque el autor no publica requisitos específicos.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y presumiblemente llama.cpp/Ollama si se convierte a GGUF (no documentado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en GSM8K-min | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LoRA sobre Llama-3.2-3B-Instruct) | ~3,2B (base) | No disponible | 0,3882 (n=1319) | MIT | Hugging Face, 143 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | ~3,2B | 128K (según Meta) | No evaluado en la matriz del estudio | Llama 3.2 Community License | Hugging Face |
| Otros ajustes del mismo estudio (`s01c_language_medium`, distintas semillas) | ~3,2B (base) | No disponible | No disponible en esta ficha | MIT | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de modelos comparables en lenguas indonesias de bajos recursos dentro de la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor lo etiqueta como "Research artifact; see the study reports for scope", sin garantías de robustez para producción.
- Cobertura de datos limitada: solo 427 filas de entrenamiento con cobertura 0,427, lo que implica riesgo alto de sobreajuste y de generalización pobre fuera del dominio GSM8K-min.
- Sin referencia del modelo base: no se puede saber si el ajuste mejora o degrada el rendimiento respecto a Llama-3.2-3B-Instruct en la tarea evaluada.
- Riesgo de alucinación: como todo modelo de 3B ajustado con pocos datos, puede producir razonamientos plausibles pero incorrectos, especialmente fuera de problemas aritméticos escolares.
- Sesgos conocidos: no documentados por el autor; hereda los sesgos del modelo base Llama 3.2 y de los datos de GSM8K originales (contexto escolar occidental).
- Limitaciones de idioma: el ajuste se centra en `min`; el rendimiento en otros idiomas no está evaluado y podría degradarse respecto al modelo base.
- Restricciones de licencia: el checkpoint se publica con licencia MIT, pero el modelo base Llama 3.2 tiene su propia licencia comunitaria de Meta que puede imponer condiciones adicionales al uso comercial; conviene revisar ambas.
- Contexto y cuantización: no se documentan límites de contexto tras el ajuste ni recetas de cuantización verificadas.
- Uso comercial: aunque la licencia MIT lo permitiría a nivel de checkpoint, la licencia del modelo base debe verificarse antes de desplegarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r5
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
