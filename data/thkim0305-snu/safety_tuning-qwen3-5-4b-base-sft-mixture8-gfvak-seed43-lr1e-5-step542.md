# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step542

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step542 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El objetivo del entrenamiento es el alineamiento de seguridad: el modelo se entrena sobre trayectorias generadas por un profesor de mayor tamano (Qwen3.8-27B) para aprender respuestas seguras, razonamiento explicito y uso de herramientas. No es un modelo final: es una instantanea del paso 542 de 964 actualizaciones del optimizador, aproximadamente 1,12 de 2 epocas.

El checkpoint conserva la arquitectura multimodal del base Qwen3.5 (generacion condicional imagen-texto) con 4.659.865.088 parametros en bf16, pero solo se ha entrenado el modelo de lenguaje; la torre de vision y la cabeza MTP mantienen los pesos originales del base. El contexto de entrenamiento fue de 32.768 tokens. La licencia es Apache 2.0, heredada del modelo base.

Es relevante para investigadores que trabajan en seguridad de modelos y en destilacion de trayectorias, ya que documenta de forma detallada la receta (Slime + Megatron-LM, dataset "mixture-8", hiperparametros) y permite estudiar la evolucion del alineamiento a lo largo de los checkpoints intermedios. Al ser un snapshot no final, no deberia usarse como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (Qwen3_5ForConditionalGeneration), transformer multimodal con torre de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face, bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal de tipo generacion condicional imagen-texto con torre de vision y cabeza MTP (multi-token prediction). En este checkpoint solo se ha ajustado el modelo de lenguaje mediante SFT de parametros completos; las proyecciones GDN se re-fusionaron durante la exportacion, y los pesos de vision y MTP se copiaron intactos del base, por lo que el checkpoint carga exactamente igual que el modelo original.

El entrenamiento se realizo con Slime + Megatron-LM, computo en bf16 con estado del optimizador en fp32, sobre 61.625 trayectorias derivadas de 15.454 prompts, durante 2 epocas (964 actualizaciones de 128 secuencias). El profesor fue Qwen3.8-27B, con cuatro respuestas muestreadas por prompt y conservando todas las validas. La perdida se calcula sobre el razonamiento, la respuesta final y las llamadas a herramientas. Hiperparametros: learning rate pico 1e-5 con calentamiento lineal del 10% y decaimiento coseno hasta 2e-6, Adam con betas [0.9, 0.95], eps 1e-8, weight decay 0.1 y recorte de gradiente 1.0. Las trayectorias de mas de 32.768 tokens se excluyeron completas, nunca se truncaron. El dataset "mixture-8" combina fuentes como star1_gp3, star_benign_v2, codesafetybench, magicoder, difficult_advice, wildjailbreak_benign, star41k_new, gapfill_benign, gapfill_harmful y values_as_knowledge.

## Capacidades

- Generacion de texto conversacional con plantilla de chat nativa del base y modo de razonamiento activado (etiquetas think).
- Razonamiento explicito y respuesta final, entrenados conjuntamente con la perdida.
- Llamadas a herramientas (tool calls) incluidas en el objetivo de entrenamiento.
- Generacion condicional imagen-texto por herencia de la arquitectura base, aunque la torre de vision no fue entrenada en este checkpoint.
- Comportamiento orientado a seguridad: el dataset incluye ejemplos benignos y daninos (gapfill_harmful, wildjailbreak_benign, difficult_advice) para calibrar respuestas seguras.
- Generacion de codigo por la presencia de fuentes como codesafetybench y magicoder en el dataset.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en alineamiento de seguridad: permite evaluar como evoluciona la tasa de respuestas seguras entre checkpoints intermedios (pasos 60 a 964) sobre el mismo dataset.
- Destilacion de trayectorias: sirve como referencia para estudiar la transferencia de comportamiento desde un profesor de 27B a un alumno de 4B con SFT de parametros completos.
- Evaluacion de robustez ante jailbreaks: el dataset incluye wildjailbreak_benign y gapfill_harmful, util para medir la resistencia a prompts adversarios.
- Analisis de seguridad en generacion de codigo: las fuentes codesafetybench y magicoder permiten estudiar si el modelo evita patrones inseguros en codigo.
- Experimentos de razonamiento con etiquetas think: el modelo fue entrenado con thinking on, adecuado para comparar calidad de cadenas de razonamiento frente al base.
- Reproducibilidad de recetas: la model card documenta framework, hiperparametros y checkpoints, lo que facilita replicar el pipeline Slime + Megatron-LM.
- Estudio de tool calling en modelos pequenos: el objetivo de perdida incluye llamadas a herramientas, util para analizar la fiabilidad de function calling a 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 12-16 GB para contexto moderado.
- VRAM en cuantizacion de 8 bits: alrededor de 5 GB de pesos; en 4 bits, unos 2,5-3 GB (cuantizaciones no publicadas por el autor, requeriria conversion propia).
- GPU recomendadas: el entrenamiento se realizo en 4x H100 80 GB; para inferencia basta una GPU con 16-24 GB, como RTX 4090, L40S o A10G.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con contexto moderado, y en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: transformers (recipe oficial de la model card), vLLM y TGI para servir; llama.cpp/Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66B | 32.768 | Apache 2.0 | Checkpoint intermedio, 0 descargas |
| Qwen/Qwen3.5-4B-Base | 4B (clase) | no disponible | Apache 2.0 | Modelo base oficial |
| Qwen/Qwen3.8-27B (profesor) | 27B (clase) | no disponible | no disponible | Profesor usado para destilar trayectorias |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 542 de 964, 1,12 de 2 epocas): el entrenamiento seguia en curso y no representa el modelo final.
- Solo se entreno el modelo de lenguaje; la torre de vision y la cabeza MTP son pesos base sin ajustar, por lo que las capacidades multimodales no estan alineadas con el objetivo de seguridad.
- Riesgo de alucinacion inherente a un modelo de 4B y a un SFT sobre trayectorias destiladas; no se han publicado evaluaciones que lo cuantifiquen.
- Sesgos: no documentados por el autor; el dataset incluye fuentes de seguridad pero no se detalla su composicion demografica o linguistica.
- Idiomas soportados no declarados; el comportamiento multilingue es incierto.
- Las trayectorias de mas de 32.768 tokens se descartaron, lo que puede sesgar el entrenamiento hacia casos de menor longitud.
- Uso comercial permitido por Apache 2.0, pero al ser un snapshot de investigacion no se recomienda su despliegue en produccion sin evaluacion adicional.
- Sin descargas ni likes en el momento de la consulta: no hay validacion externa de su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step542
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
