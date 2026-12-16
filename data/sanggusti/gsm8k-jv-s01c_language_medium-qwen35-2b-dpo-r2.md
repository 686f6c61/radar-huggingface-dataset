# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r2

## Resumen

Este checkpoint es un ajuste fino por DPO (Direct Preference Optimization, variante sigmoid) del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de investigación sobre ajuste fino con preferencias nativas en lenguas de bajos recursos. El entrenamiento se ha realizado sobre el idioma javanés (`jv`) con el conjunto de datos `sanggusti/gsm8k-jv-rft-pairs`, orientado a la resolución de problemas aritméticos de tipo GSM8K. La etiqueta de arquitectura `qwen3_5_text` indica que se trata de un modelo de texto de la familia Qwen 3.5 con aproximadamente 2.000 millones de parámetros, aunque el tamaño exacto no está verificado en la información disponible.

El interés de este lanzamiento es metodológico: documenta de forma exhaustiva los hiperparámetros (LoRA con rango 16 sobre todas las capas lineales, beta 0,1, 3 épocas, learning rate 5e-6) y la evaluación con intervalos de confianza de Wilson, además de medir la regresión en inglés tras el ajuste. El checkpoint obtiene una precisión de 0,2661 en javanés (frente a 0,2350 del base, +3,11 puntos) y 0,8097 en inglés (frente a 0,7908, +1,90 puntos), con 1.319 ejemplos por evaluación.

Se trata de un artefacto de investigación con 56 descargas y sin validación externa, no de un modelo listo para producción. Su valor está en servir como referencia reproducible para estudios de ajuste por preferencias en idiomas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer de la familia Qwen 3.5, modelo de texto) |
| Parametros totales | no disponible (el nombre del modelo indica 2B; recuento sin verificar) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | javanés (`jv`) segun la model card; evaluación de regresión en inglés |
| Licencia | MIT (segun la model card; el campo de licencia de la ficha de HF figura como no disponible) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de texto de la familia Qwen 3.5, y se ajusta mediante DPO con función de pérdida sigmoid. El entrenamiento utiliza LoRA con rango 16, alpha 32, dropout 0,05 y módulos lineales completos (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj y las proyecciones específicas de Qwen: in_proj_qkv, in_proj_z, in_proj_a, in_proj_b y out_proj). Los hiperparámetros restantes son batch size efectivo de 4 (per_device 1 con acumulación 4), 3 épocas, learning rate 5e-6 con scheduler coseno, warmup del 3 %, weight decay 0,0, beta 0,1, max_length 3072 con truncación `keep_end` y `train_on_inputs=True`.

El conjunto de datos de preferencias es `sanggusti/gsm8k-jv-rft-pairs` (revisión `0aacaf1a...`), con 325 filas y cobertura 0,325, derivado de GSM8K en javanés mediante generación de pares de preferencia. La evaluación se realiza con el scorer `numeric_match_locale` a temperatura 0,0 y máximo 2.048 tokens, con intervalos de confianza de Wilson al 95 %. No se documenta en la información disponible el número total de tokens de entrenamiento ni la composición completa del dataset más allá de esas 325 filas.

## Capacidades

- Generación de texto en javanés y en inglés, con capacidad de resolver problemas aritméticos de estilo GSM8K.
- Razonamiento numérico de varios pasos (el scorer `numeric_match_locale` evalúa la coincidencia numérica de la respuesta final).
- Ajuste por preferencias (DPO sigmoid) orientado a mejorar la calidad de las respuestas en el idioma objetivo.
- Capacidad multilingüe limitada: la model card declara `language: [jv]` y solo se evalúa la regresión en inglés.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada (el modelo base Qwen 3.5 podría tenerlo, pero este checkpoint no lo documenta).
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Investigación reproducible en ajuste por preferencias: el checkpoint sirve como referencia con hiperparámetros y semilla documentados (seed 22) para replicar o comparar experimentos de DPO en lenguas de bajos recursos.
- Evaluación de regresión multilingüe: permite medir cuánto degrada o mejora el ajuste en javanés el rendimiento en inglés (0,8097 frente a 0,7908 del base), útil para diseñar estudios de olvido catastrófico.
- Generación de problemas aritméticos en javanés: el modelo puede producir respuestas a preguntas de matemáticas elementales de GSM8K traducidas al javanés, con una precisión del 26,6 % que sirve como línea base para futuros ajustes.
- Punto de partida para ajustes adicionales: al ser un LoRA sobre Qwen/Qwen3.5-2B con licencia MIT, se puede continuar el entrenamiento con más datos o con otras técnicas (SFT, RLHF, DPO con otra beta) sin partir de cero.
- Estudio de calibración de intervalos de confianza: los resultados con Wilson 95 % y 1.319 ejemplos permiten analizar la varianza de la evaluación en tareas numéricas de bajos recursos.
- Comparación de métodos de preferencia: la serie `s01c_language_medium` incluye configuraciones de lenguaje y método; este checkpoint (DPO sigmoid, r2) se puede contrastar con otras variantes de la misma serie.

## Benchmarks y rendimiento

Datos publicados en la model card (scorer `numeric_match_locale`, temperatura 0,0, max tokens 2.048, intervalos de Wilson al 95 %, n = 1.319 por evaluación):

| Evaluacion | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8097 [0,788; 0,830] | 1319 | 0,7908 | +1,90 |
| jv | Checkpoint DPO-sigmoid nativo | 0,2661 [0,243; 0,291] | 1319 | 0,2350 | +3,11 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamano del repo es de 3,9 GB, lo que sugiere pesos en fp16/bf16 de un modelo de ~2B; en la practica, una cuantizacion de 4 bits reduciria el requisito a unos 1,5-2 GB, pero este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano nominal (2B) cabria en GPUs consumer como RTX 3060 12 GB, RTX 4070 o RTX 4090 en fp16, pero no hay datos oficiales de latencia ni throughput.
- Cabe en GPU consumer: previsiblemente si, segun el tamano nominal de 2B, aunque no verificado.
- Opciones de despliegue: transformers (libreria declarada). No se documentan soportes para vLLM, llama.cpp, Ollama o TGI; al ser safetensors, seria necesario convertir a GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r2 | ~2B (sin verificar) | no disponible (entrenamiento 3072) | 0,2661 (n=1319) | MIT | Hugging Face, 56 descargas |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | 0,2350 (n=1319) | no disponible en esta ficha | Hugging Face |
| Otras variantes de la serie s01c_language_medium | ~2B | no disponible | no disponible | MIT (segun configuracion de la serie) | Hugging Face (no verificadas) |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para el alcance; no esta validado para produccion.
- Precision baja en javanes: 0,2661 de accuracy implica que aproximadamente 3 de cada 4 respuestas numericas son incorrectas en el idioma objetivo.
- Riesgo de alucinacion: inherente a un modelo de 2B ajustado con solo 325 filas de preferencias; no hay evaluaciones de fidelidad ni de seguridad.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto e idioma: la model card solo declara javanes; el contexto maximo no esta especificado (solo el max_length de entrenamiento, 3072). El ajuste puede degradar otros idiomas no evaluados.
- Restricciones de licencia: MIT segun la model card, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar la licencia efectiva antes de uso comercial.
- Recuento de parametros sin verificar: el campo de parametros de Hugging Face no esta verificado; no se deben inferir tamano de pesos ni VRAM a partir del nombre.
- Sin soporte documentado de tool calling, agentes ni modo de razonamiento explicito; no asumir estas capacidades en produccion.
- Reproducibilidad limitada: la model card referencia rutas de configuracion y registros del estudio (`configs/series/...`, `docs/experiments.md`) que no se enlazan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r2
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs (revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`)
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv (revision `2b92d78b`)
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en (revision `7b1298ef`)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Papers, blogs, repositorios y demos adicionales: no disponible en la informacion proporcionada.
