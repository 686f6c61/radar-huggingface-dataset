# YichengWangCA/R1-Distill-Qwen-14B-AIME-DPO-LoRA

## Resumen

R1-Distill-Qwen-14B-AIME-DPO-LoRA es un adaptador LoRA publicado por YichengWangCA sobre el modelo base DeepSeek-R1-Distill-Qwen-14B, un transformer denso de 14.000 millones de parámetros desarrollado por DeepSeek y destilado de su familia R1. El adaptador no busca mejorar el rendimiento general del modelo en competiciones matemáticas, sino demostrar una técnica concreta de post-entrenamiento denominada "DPO ignition": recuperar problemas específicos de AIME 2024 que el modelo base falla de forma sistemática (0 aciertos en 32 muestras).

El problema que aborda es conocido en el ámbito del RL on-policy: algoritmos como GRPO solo pueden amplificar una señal correcta que el modelo ya posee. Si todas las muestras de un grupo son erróneas, la ventaja es cero y no hay nada que aprender. La solución habitual es un paso de SFT con soluciones de otro modelo, lo que introduce una distribución ajena. Este adaptador propone generar los ejemplos positivos con el propio modelo, condicionado a una pista que aporta el paso que le falta, y entrenar después sobre el enunciado sin pista.

El resultado es un experimento de intervención muy acotado: de los 6 problemas que el base falla siempre, se intentaron 4 y se resolvieron 2 (AIME II-9 tras 5 rondas y AIME I-8 tras 3 rondas), usando exclusivamente variantes isomorfas generadas programáticamente y dejando los originales como sonda held-out. Es relevante ahora como caso de estudio metodológico para investigadores que trabajan en post-entrenamiento de razonamiento matemático, no como un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-14B) con adaptador LoRA; el base es un destilado de razonamiento de DeepSeek-R1 |
| Parametros totales | 14.000 millones (modelo base); el adaptador LoRA añade un subconjunto reducido de parámetros entrenables (tamaño exacto no disponible) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el base Qwen2.5-14B soporta 32.768 tokens nativos, ampliable; no confirmado para este destilado) |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantización (BitsAndBytes), documentada en la model card; otras cuantizaciones no disponibles |
| Idiomas soportados | inglés (etiqueta `en` en la model card); resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de tipo decoder-only con 14.000 millones de parámetros, correspondiente a la arquitectura Qwen2.5-14B, sobre el que DeepSeek aplicó destilación de razonamiento a partir de su familia R1. El adaptador es un LoRA entrenado con PEFT que se carga sobre el base sin modificar sus pesos originales, lo que reduce el repositorio a 1,1 GB frente al tamaño completo del modelo.

El entrenamiento sigue el bucle de "DPO ignition" descrito en la model card. Por cada problema se ejecutan rondas sucesivas: primero un muestreo a libro cerrado sobre variantes isomorfas sin pista (32 muestras), donde cualquier acierto se convierte en positivo autogenerado; después un muestreo condicionado a una pista que aporta el paso faltante, con reescritura de las referencias a la pista en primera persona y descarte de muestras que la citan o que no muestran la derivación; finalmente, emparejamiento de positivos contra fallos a libro cerrado y optimización con DPO más un término de verosimilitud negativa (NLL). Las rondas se repiten debilitando la pista hasta que el modelo resuelve el problema sin ella. No se usó modelo profesor externo ni soluciones escritas por humanos. Los pares de entrenamiento provienen de 8 variantes isomorfas generadas por programa por problema, con respuestas calculadas exactamente mediante `Fraction`; los enunciados originales de AIME nunca se entrenaron y se reservaron como sonda held-out.

## Capacidades

- Generación de texto y razonamiento matemático de cadena larga: las cadenas de pensamiento en estos problemas superan con frecuencia los 10.000 tokens.
- Resolución de problemas de competición (AIME) con formato de respuesta final en `\boxed{}` y etiquetas think propias del modelo base.
- Recuperación dirigida de problemas concretos previamente fallados de forma sistemática por el base, mediante el adaptador.
- Muestreo estocástico con temperatura recomendada de 0,6 y top-p 0,95 para preservar la precisión en cadenas largas.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo base es de razonamiento, pero el adaptador no declara capacidades de agente.
- Capacidades multilingües: limitadas al inglés según la etiqueta de la model card.
- Capacidades especiales: no se declaran visión ni audio.

## Casos de uso

- Investigación en post-entrenamiento de razonamiento: reproducir el bucle de DPO ignition sobre problemas que el modelo base falla siempre, usando variantes isomorfas y manteniendo los originales como sonda held-out para medir transferencia real.
- Estudio de colapso de señal en RL on-policy: analizar por qué GRPO no aprende cuando todas las muestras de un grupo son incorrectas y comparar la alternativa de positivos autogenerados con pistas frente al SFT con profesor externo.
- Evaluación de métodos de recuperación dirigida: medir cuántas rondas de debilitamiento de pista hacen falta para que un problema concreto pase de 0/32 a resoluble sin pista, con las variantes isomorfas como control.
- Auditoría de benchmarks matemáticos: el adaptador documenta que el problema I-8 de `simplescaling/aime24_nofigures` está subdeterminado al eliminar la figura; sirve para validar conjuntos corregidos como `YichengWangCA/aime24-official` antes de publicar resultados.
- Prototipado de inferencia matemática con cuantización 4-bit: el ejemplo de la model card con BitsAndBytes NF4 permite ejecutar el modelo en una sola GPU con `device_map={"": 0}`, útil para laboratorios con recursos limitados.
- Generación de soluciones paso a paso en inglés para problemas de competición: con `max_new_tokens` de 18.500 y temperatura 0,6, el modelo produce derivaciones completas con respuesta final en `\boxed{}`, aprovechable en herramientas internas de corrección asistida.

## Benchmarks y rendimiento

Los únicos datos publicados son los del experimento de recuperación sobre AIME 2024, medidos como pass@32 sobre el modelo base antes del adaptador:

| Problema | Base, pass@32 | Resultado con el adaptador |
|---|---|---|
| 2024 AIME II-9 | 0 / 32 | resuelto (5 rondas) |
| 2024 AIME I-8 | 0 / 32 | resuelto (3 rondas) |
| 2024 AIME II-8 | 0 / 32 | resuelto en aislamiento, pero con degradación global excesiva; no incluido en el adaptador |
| 2024 AIME I-11 | 0 / 32 | abandonado |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el ejemplo oficial carga el base en 4-bit NF4 con doble cuantización en una sola GPU; el peso en 4 bits de un modelo de 14.000 millones ronda los 8-9 GB, más overhead de activaciones y caché KV para contextos de decenas de miles de tokens.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en bf16 sin cuantizar y cadenas de más de 10.000 tokens; RTX 4090 (24 GB) viable con cuantización 4-bit y `max_new_tokens` alto, con riesgo de quedarse corto en contextos muy largos.
- Cabe en GPU de consumo: sí, en RTX 4090 y potencialmente en GPUs de 16 GB con cuantización agresiva, aunque el presupuesto de tokens de razonamiento puede ser el limitante real.
- Opciones de despliegue: `transformers` + `peft` (ruta documentada), vLLM y TGI no están documentados para este adaptador; llama.cpp y Ollama requerirían conversión del adaptador a GGUF, no disponible.
- Latencia y throughput: no disponibles. El coste dominante es la generación de cadenas de más de 10.000 tokens por problema.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| R1-Distill-Qwen-14B-AIME-DPO-LoRA | 14B + LoRA | no disponible | Recuperación dirigida de problemas AIME vía DPO ignition | MIT | Hugging Face, 8 descargas |
| DeepSeek-R1-Distill-Qwen-14B (base) | 14B | 32.768 tokens (Qwen2.5 nativo) | Destilado de razonamiento de R1 | MIT | Ampliamente disponible |
| Qwen2.5-14B-Instruct | 14B | 32.768 tokens (ampliable) | Instrucción generalista | Apache 2.0 | Ampliamente disponible |
| Adaptadores GRPO/SFT para AIME sobre el mismo base | 14B + LoRA | depende del base | RL on-policy o SFT con profesor externo | variable | variable |

La comparación con alternativas de la misma categoría (adaptadores de post-entrenamiento matemático sobre R1-Distill-Qwen-14B) no está disponible con datos numéricos en la información proporcionada.

## Limitaciones y advertencias

- El propio autor lo define como un experimento de intervención dirigida, no como una mejora general de AIME; no debe esperarse una ganancia agregada en benchmarks.
- Solo se incluyen 2 de los 4 problemas intentados; AIME II-8 se descartó por degradación global excesiva, lo que indica riesgo de olvido catastrófico al aplicar el método.
- El adaptador está entrenado sobre variantes isomorfas de problemas concretos; la generalización a problemas nuevos no está demostrada.
- Las cadenas de pensamiento superan los 10.000 tokens con frecuencia: un `max_new_tokens` bajo trunca la respuesta antes del `\boxed{}` y produce falsos negativos en evaluación.
- La temperatura debe mantenerse en 0,6; temperaturas superiores degradan gravemente la precisión en cadenas largas.
- El problema I-8 de `simplescaling/aime24_nofigures` está subdeterminado tal como se almacena (la figura eliminada contenía la restricción de tangencia al mismo lado); evaluar sobre él sin corrección invalida los resultados.
- Idiomas: solo inglés declarado; no hay evidencia de comportamiento en castellano.
- Licencia MIT permite uso comercial, pero el adaptador hereda las limitaciones y sesgos del base DeepSeek-R1-Distill-Qwen-14B, no evaluados en esta ficha.
- Riesgo de alucinación en derivaciones matemáticas: no se han publicado tasas de error ni evaluaciones de calibración.
- Con solo 8 descargas y 0 likes, no hay validación independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YichengWangCA/R1-Distill-Qwen-14B-AIME-DPO-LoRA
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Código y reporte completo: https://github.com/wangyichengsh/dpo-ignition
- Conjunto AIME 2024 corregido: https://huggingface.co/datasets/YichengWangCA/aime24-official
- Conjunto con figuras (referenciado): https://huggingface.co/datasets/simplescaling/aime24_nofigures
