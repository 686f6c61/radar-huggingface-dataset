# yuntokki/chatif-gevh_a

## Resumen

chatif-gevh_a es un ajuste fino por aprendizaje por refuerzo del modelo Qwen3-4B-Instruct-2507, desarrollado por el autor independiente yuntokki en el marco del estudio *chatif* (calidad de conversación cruzada con restricciones de seguimiento de instrucciones, noviembre de 2026). El modelo forma parte de una familia de 16 ejecuciones que comparten exactamente la misma configuración de entrenamiento y solo difieren en la función de recompensa utilizada; esta variante concreta corresponde a la fila "holistic self-judge" de dicha tabla, es decir, la recompensa combina una puntuación de calidad conversacional (V) con una puntuación holística de seguimiento de instrucciones (S) obtenida de un juez automático.

El problema que aborda es el estudio de cómo el diseño de la recompensa en RL moldea el comportamiento del modelo, en particular el equilibrio entre calidad de respuesta y cumplimiento estricto de restricciones. Con 4.022 millones de parámetros y una arquitectura transformer densa heredada de Qwen3, el checkpoint publicado corresponde al paso 200 de entrenamiento y se distribuye en bf16 con licencia Apache-2.0.

Es relevante ahora porque documenta de forma reproducible (con un conjunto de 16 ablaciones controladas) el efecto de distintas señales de recompensa sobre métricas de seguimiento de instrucciones y longitud de respuesta, un área de interés creciente para quienes entrenan modelos conversacionales con RL y necesitan entender qué recompensas producen qué sesgos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3, decoder-only) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-4B-Instruct-2507; el entrenamiento usó prompts de hasta 1.024 tokens, 2.048 para las ejecuciones con auto-juez) |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, archivo único de 16.089.918.232 bytes) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de Qwen3, inicializado directamente desde Qwen3-4B-Instruct-2507 sin una fase intermedia de SFT. El entrenamiento se realizó con GRPO (Group Relative Policy Optimization) mediante verl 0.9.1 (`verl.trainer.main_ppo`), con ventajas relativas al grupo, sin penalización KL y con coeficiente de entropía cero. La configuración fue de 48 prompts por paso con 8 respuestas muestreadas por prompt (384 respuestas por paso), mini-batch PPO de 24, tasa de aprendizaje de 1e-6 y un total de 200 pasos. Durante el muestreo se usó temperatura 1.0, top_p 1.0, máximo de 4.096 tokens de respuesta y máximo de 1.024 tokens de prompt (2.048 en las ejecuciones con auto-juez).

La innovación principal no está en la arquitectura sino en el diseño de la recompensa: esta variante usa una recompensa holística auto-juzgada, en la que un juez asigna tres puntuaciones de 0 a 10 (una por cada lista de condiciones, 3 listas en total) y S es su promedio dividido por 10, combinándose con V como V + 1.0·S. Los datos de entrenamiento provienen de `train_22k.parquet` del repositorio de dataset del autor. El entrenamiento se ejecutó sobre 6 GPUs A100-80GB para la política (FSDP) más una GPU para el servidor de recompensa Skywork y otra para RewardAnything cuando se usó. Un detalle técnico relevante: los archivos de configuración y tokenizador de nivel superior se copiaron del modelo base, mientras que los de `verl_saved/` fueron escritos por el entorno de entrenamiento con transformers 5.9; una instalación de transformers 4.x lee el campo `rope_parameters` de 5.x como ausente y recurre silenciosamente a `rope_theta = 10000` cuando el modelo necesita 5.000.000, por lo que deben usarse los archivos de nivel superior salvo que se ejecute transformers ≥ 5.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat del modelo Instruct-2507 (sin modo de razonamiento).
- Seguimiento de instrucciones con restricciones múltiples y verificables (formato, longitud, prohibición de caracteres, etc.).
- Razonamiento de un solo turno y respuesta a prompts de calidad conversacional.
- Cumplimiento de restricciones en jerarquías sistema/usuario (evaluado en IHEval).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Capacidades multilingües limitadas al inglés según la model card.
- No incluye visión, audio ni modo de pensamiento (la plantilla es la de Instruct-2507, sin etiquetas think).

## Casos de uso

- Investigación sobre diseño de recompensas en RL: sirve como punto de comparación directo frente a las otras 15 ejecuciones del estudio chatif, todas con la misma inicialización y datos pero distinta recompensa, para aislar el efecto de la señal de recompensa sobre el comportamiento.
- Evaluación de seguimiento de instrucciones con restricciones: útil para reproducir las métricas de IFBench, IFEval e IHEval y analizar cómo una recompensa holística auto-juzgada afecta a la precisión estricta a nivel de prompt.
- Estudio de la longitud de respuesta como variable de confusión: el modelo reduce la longitud mediana de respuesta de 2.386 a 1.775 caracteres en los prompts de Arena+IFBench, lo que lo hace adecuado para analizar cómo las recompensas mueven al modelo a lo largo del eje de longitud.
- Generación de respuestas conversacionales controladas por formato: puede usarse en entornos de investigación donde se requiera que la salida cumpla restricciones de estilo o estructura verificables automáticamente.
- Baseline para ajuste fino posterior: al ser un checkpoint intermedio (paso 200) con licencia Apache-2.0, sirve como punto de partida para experimentos propios de RL o SFT sobre Qwen3-4B.
- Reproducción de experimentos de alineación: junto con el código de entrenamiento, datos y configuración publicados, permite replicar el pipeline GRPO con verl y validar resultados de ablación de recompensas.

## Benchmarks y rendimiento

Resultados publicados en la model card (paso 200), comparados con el modelo base Qwen3-4B-Instruct-2507. Todas las generaciones a temperatura 1.0.

| Métrica | Base | holistic self-judge |
|---|---:|---:|
| Arena-Hard v2 (juez GPT-4.1 / Qwen3-32B) | 38,5 / 52,9 | — / 54,2 |
| IFBench (precisión estricta a nivel de prompt, %) | 30,0 | 31,9 |
| IFEval (precisión estricta a nivel de prompt, %) | 82,9 | 85,9 |
| IHEval alineado / en conflicto (estricto %, con pista) | 73,1 / 17,1 | 71,7 / 16,1 |
| Arena+IFBench conjunto % (Qwen3-32B / Mistral) | 22,8 / 25,0 | 25,4 / 27,4 |
| Arena+IFEval conjunto % (Qwen3-32B / Mistral) | 66,3 / 72,5 | 70,7 / 76,4 |
| Longitud mediana de respuesta (caracteres, prompts Arena+IFBench) | 2.386 | 1.775 |

El autor advierte que las columnas conjuntas deben leerse junto con la columna de longitud, ya que varios diseños de recompensa desplazan al modelo principalmente a lo largo del eje de longitud de respuesta.

## Requisitos de hardware

- El checkpoint se publica en bf16 con 4.022 millones de parámetros, lo que requiere aproximadamente 8 GB de VRAM solo para los pesos en bf16 (más overhead de activaciones y caché KV).
- En cuantización de 8 bits cabría en GPUs de consumo con 12-16 GB; en 4 bits, en GPUs de 8 GB o superiores (estimación orientativa, no confirmada en la model card).
- GPU recomendadas para inferencia en bf16: A100-80GB, H100 o RTX 4090 (24 GB) con margen amplio.
- El entrenamiento se realizó con 6 × A100-80GB para la política (FSDP) más GPUs adicionales para los servidores de recompensa.
- Opciones de despliegue: transformers (versión usada en la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` presentes), y en principio cualquier runtime compatible con safetensors de Qwen3 (vLLM, llama.cpp, Ollama) previa conversión, aunque no se documenta explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| chatif-gevh_a | 4.022 M | no disponible | Apache-2.0 | Ajuste RL con recompensa holística auto-juzgada; solo inglés |
| Qwen3-4B-Instruct-2507 (base) | 4.022 M | no disponible | Apache-2.0 | Modelo base sin RL adicional; referencia de todos los benchmarks |
| Otras 15 ejecuciones del estudio chatif | 4.022 M | no disponible | Apache-2.0 | Misma configuración, distinta recompensa; comparación controlada directa |

No se dispone de datos de benchmarks frente a modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo describe explícitamente como material para estudiar el diseño de recompensas en RL, no como modelo listo para producción.
- Entrenado únicamente con prompts de un solo turno en inglés; no se añadió entrenamiento de seguridad más allá del modelo base.
- El 13,7 % de la porción IF_multi de los prompts de entrenamiento son peticiones dañinas con restricciones adjuntas, tal como aparecen en los datos públicos IF_multi, y la recompensa no penalizó el cumplimiento; deben tratarse las salidas en consecuencia.
- Riesgo de alucinación inherente al modelo base, no mitigado por el ajuste RL.
- El checkpoint corresponde al paso 200 de un entrenamiento de 200 pasos; no hay garantía de convergencia óptima ni de estabilidad más allá de ese punto.
- Posible regresión en jerarquía de instrucciones: IHEval baja ligeramente respecto al base (73,1 → 71,7 en alineado y 17,1 → 16,1 en conflicto).
- Advertencia técnica de carga: con transformers 4.x, los archivos de `verl_saved/` provocan una caída silenciosa a `rope_theta = 10000` en lugar de 5.000.000; usar los archivos de nivel superior o transformers ≥ 5.
- Licencia Apache-2.0 permite uso comercial, pero las limitaciones anteriores desaconsejan su uso en producción sin evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuntokki/chatif-gevh_a
- Dataset de entrenamiento: https://huggingface.co/datasets/yuntokki/chatif-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Código de entrenamiento, construcción de datos y evaluación (repositorio privado según la model card): https://github.com/chaeyoon-jang/chatif
