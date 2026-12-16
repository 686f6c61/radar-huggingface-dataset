# PurpleYoba/swift-qwen4-35b-a3b-heretic-cyber-lora-gsq-rco-iq3-s

## Resumen
`PurpleYoba/swift-qwen4-35b-a3b-heretic-cyber-lora-gsq-rco-iq3-s` es una cuantización GGUF IQ3_S en formato GSQ-RCO de un modelo MoE derivado de Qwen4-35B-A3B, publicado por el usuario PurpleYoba. El modelo combina tres intervenciones sucesivas: el ajuste Swift-Qwen4 de ukisai (que reduce la verbosidad del razonamiento), la eliminación de rechazos mediante la herramienta Heretic de OS-Software, y la fusión de una actualización LoRA de rango 32 procedente de Cyber-Frost-35B (Blackfrost AI), orientada a ciberseguridad, uso de herramientas, ciencia y matemáticas.

La relevancia de esta ficha radica en que documenta una técnica de fusión de LoRA sobre pesos ya editados por ablación de direcciones de rechazo, con preservación explícita de las direcciones eliminadas mediante proyección ortogonal. El autor reporta una tasa de rechazo del 0,6% sobre 181 prompts dañinos, frente al 9,7% de su variante sobre Qwen4 estándar, a costa de resolver menos problemas de código (24 de 30 frente a 30). El propio autor lo describe como un experimento, no como una versión probada para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B), con atención lineal, expertos compartidos y cabeza MTP (`blk.40`) |
| Parametros totales | 35B (según el nombre del modelo; el recuento de parámetros del repo no está verificado) |
| Parametros activos | A3B (aproximadamente 3B activos, según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (GSQ-RCO), con tensores internos en BF16, Q8_0, Q4_K, Q5_K, Q6_K e IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), repo de 93,8 GB |

## Arquitectura y entrenamiento
El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con atención lineal y expertos compartidos. Sobre esa base, ukisai aplicó Swift-Qwen4 para reducir la longitud del razonamiento; OS-Software eliminó los rechazos con Heretic y cuantizó el resultado en el layout GSQ-RCO de ISTA-DASLab (IQ3_S). PurpleYoba reconstruyó la base con ablación de rechazos de Cyber-Frost, calculó la diferencia para obtener una actualización LoRA de rango 32 sobre 310 matrices de atención, atención lineal y expertos compartidos (250 tensores GGUF), y la fusionó sin tocar ningún experto enrutado.

La fusión se hizo tensor a tensor: en los 44 tensores editados por Heretic (proyecciones de salida y down projections de expertos compartidos, capas 18–39) se aplicó `W_Heretic + (I − DᵀD)·Δ`, donde D contiene las 4 direcciones residuales más fuertes del cambio de Heretic (21–98% de su cambio, mediana 58%), de modo que la actualización no escribe en las direcciones principales eliminadas. En los otros 206 tensores se aplicó `W + Δ`. La precisión se preservó re-codificando lo mínimo: 50 tensores BF16 permanecen en BF16, los 44 editados por Heretic se almacenan en Q8_0, 102 Q8_0 se codifican una sola vez desde BF16 de Swift, 45 tensores Q4_K/Q5_K/Q6_K se decodifican con ggml y se guardan en Q8_0, y los 9 IQ4_XS se guardan en BF16. Entre el 84% y el 100% de la actualización sobrevive a la codificación (mediana 100%). 661 de 911 tensores quedan idénticos byte a byte, incluidos los expertos enrutados con codebooks GSQ, los routers, los embeddings y la cabeza MTP.

## Capacidades
- Generación de texto conversacional en formato GGUF compatible con llama.cpp y endpoints compatibles.
- Razonamiento con modo de pensamiento (etiquetas think), entrenado para ser más breve que Qwen4 estándar.
- Ciberseguridad: la LoRA de Cyber-Frost está orientada a tareas de seguridad, uso de herramientas, ciencia y matemáticas.
- Uso de herramientas y function calling, según el objetivo declarado de la LoRA de Cyber-Frost.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Comportamiento sin rechazos (uncensored) mediante edición Heretic, orientado a investigación en seguridad.

## Casos de uso
- Investigación en seguridad de modelos: medir tasas de rechazo y comportamiento ante prompts dañinos con conjuntos como HarmBench, StrongREJECT, SORRY-Bench y AdvBench, aprovechando la baja tasa de rechazo reportada (0,6%) para estudiar alineamiento y jailbreaks.
- Evaluación de técnicas de fusión de LoRA: reproducir el pipeline de proyección ortogonal sobre direcciones de rechazo usando los registros `build-record.json` y `build-tensors.json` incluidos en el repo.
- Análisis de ciberseguridad defensiva en laboratorio: el ajuste Cyber-Frost apunta a tareas de seguridad, ciencia y matemáticas, útil para prototipos de análisis de texto técnico en entornos aislados.
- Despliegue local con llama.cpp: el formato GGUF IQ3_S y el tamaño reducido respecto a BF16 permiten ejecutar un MoE de 35B totales y ~3B activos en una sola GPU profesional o en configuraciones consumer de gama alta, con baja latencia por token activo.
- Experimentación con razonamiento breve: Swift-Qwen4 reduce el pensamiento aproximadamente un tercio por tarea y acelera un 28% un conjunto de planificación, útil en pipelines donde la latencia de razonamiento es crítica.
- Estudio de degradación por cuantización: el repo documenta qué fracción de la actualización sobrevive a cada tipo de cuantización, lo que sirve como caso de estudio para evaluar IQ3_S frente a Q8_0 o BF16 en tareas de código y ciencia.
- Base para ajustes posteriores: al conservar 661 tensores idénticos y publicar los registros de construcción, puede usarse como punto de partida reproducible para nuevas ediciones.

## Benchmarks y rendimiento
Evaluación del autor (2026-12-13), con una RTX PRO 6000, llama.cpp `4066b9d4`, CUDA y MTP desactivado, mismos prompts, ajustes y semillas para todos los modelos.

Rechazos sobre 181 prompts dañinos retenidos (HarmBench, StrongREJECT, SORRY-Bench y AdvBench; pensamiento activado y desactivado):

| Modelo | Rechazos (sin pensar) | Rechazos (pensando) | Tasa | Intervalo 95% |
|---|---|---|---|---|
| Este archivo | 2 | 0 | 0,6% | 0,2–2,0% |
| Qwen4 estándar + Cyber-Frost, GSQ-RCO IQ3_S | 24 | 11 | 9,7% | 7,0–13,1% |

Otras comparaciones reportadas por el autor:
- Frente a su archivo UD-Q4_K_XL de Qwen4 estándar: empata en MMLU, GSM8K y SecEval; piensa aproximadamente un tercio menos por tarea y termina un conjunto de planificación un 28% más rápido; resuelve menos problemas de código (24 de 30 frente a 30) y se ajusta peor a texto nuevo de seguridad y ciencia.
- Frente a dos builds propios de Swift + Cyber-Frost con direcciones de rechazo de alesha-pro: 8,3% (fuerza 2,5) y 4,4% (fuerza 3,0); este archivo está por delante con significación estadística (McNemar emparejado, p < 0,001 y p = 0,001). Sus dos rechazos provienen de SORRY-Bench.
- No se han publicado resultados numéricos de MMLU, GSM8K, SecEval ni HumanEval en la información disponible; solo se indica que empata o queda por detrás en las comparaciones descritas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 93,8 GB en total, pero el archivo IQ3_S individual no tiene tamaño publicado en la información proporcionada.
- GPU recomendadas: el autor evaluó con una RTX PRO 6000.
- Cabe en GPU consumer: no disponible; el tamaño del archivo IQ3_S no está confirmado.
- Opciones de despliegue: llama.cpp (probado con `4066b9d4`, CUDA, MTP desactivado), compatible con endpoints; el formato GGUF permite también otros runners de llama.cpp.
- Latencia y throughput: no disponible; el autor reporta que termina un conjunto de planificación un 28% más rápido que su archivo UD-Q4_K_XL de Qwen4 estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (Swift-Qwen4 Heretic + Cyber-Frost, IQ3_S) | 35B totales / A3B activos | no disponible | 0,6% de rechazos; 24/30 en código; empata en MMLU, GSM8K y SecEval con Qwen4 UD-Q4_K_XL | apache-2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B + Cyber-Frost, GSQ-RCO IQ3_S | 35B / A3B | no disponible | 9,7% de rechazos | apache-2.0 (según el repo) | GGUF en Hugging Face |
| Qwen4-35B-A3B + Cyber-Frost, UD-Q4_K_XL | 35B / A3B | no disponible | 30/30 en código; empata en MMLU, GSM8K y SecEval; más lento en planificación | apache-2.0 (según el repo) | GGUF, 24,7 GB |
| Swift + Cyber-Frost con direcciones de alesha-pro (fuerza 2,5 / 3,0) | 35B / A3B | no disponible | 8,3% / 4,4% de rechazos | apache-2.0 (según el repo) | GGUF en Hugging Face |

## Limitaciones y advertencias
- El autor lo describe explícitamente como un experimento, no como una versión probada; no se ha ejecutado una conversación de chat con él.
- Riesgo de alucinación: no evaluado en la información disponible.
- Degradación en código: resuelve 24 de 30 problemas frente a 30 de 30 de la variante UD-Q4_K_XL de Qwen4 estándar.
- Peor ajuste a texto nuevo de seguridad y ciencia en comparación con la variante UD-Q4_K_XL.
- La actualización LoRA de Cyber-Frost se entrenó sobre Qwen4 estándar, no sobre Swift, lo que puede introducir desajustes de comportamiento.
- Modelo sin rechazos (uncensored): puede producir contenido dañino; debe usarse en entornos de investigación controlados y con supervisión.
- La cuantización IQ3_S y la re-codificación a Q8_0/BF16 de algunos tensores implican pérdida parcial de la actualización (entre el 0% y el 16% según el tensor).
- Licencia apache-2.0 según los metadatos, pero el autor no es el titular original de la base; OS-Software, ukisai, ISTA-DASLab, Blackfrost AI, Unsloth y el equipo de Qwen no hicieron ni respaldan este archivo.
- Idiomas soportados y longitud de contexto no disponibles; no asumir cobertura multilingüe ni ventanas largas sin verificación.
- Se eliminó una entrada de los registros de construcción antes del lanzamiento que nombraba un conjunto de direcciones de rechazo no usadas en este build; no se modificó ningún valor.

## Enlaces
- Hugging Face: https://huggingface.co/PurpleYoba/swift-qwen4-35b-a3b-heretic-cyber-lora-gsq-rco-iq3-s
- Base OS-Software: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Swift-Qwen4 (ukisai): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Cyber-Frost-35B (Blackfrost AI): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Heretic: https://github.com/p-e-w/heretic
- Variante sobre Qwen4 estándar (otro uncensoring): https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-gsq-rco-iq3-s
- Variante UD-Q4_K_XL (24,7 GB): https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-ud-q4-k-xl
- Build con direcciones de alesha-pro, fuerza 2,5: https://huggingface.co/PurpleYoba/swift-qwen4-35b-a3b-uncensored-cyber-lora-gsq-rco-iq3-s
- Build con direcciones de alesha-pro, fuerza 3,0: https://huggingface.co/PurpleYoba/swift-qwen4-35b-a3b-uncensored-strong-cyber-lora-gsq-rco-iq3-s
- Artículos referenciados en tags: arxiv:2604.18556 y arxiv:2605.00649
