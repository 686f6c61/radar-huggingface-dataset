# yuntokki/chatif-C

## Resumen

chatif-C es un ajuste fino por aprendizaje por refuerzo (RL) del modelo Qwen3-4B-Instruct-2507, desarrollado por el autor independiente yuntokki en el marco del estudio *chatif* (calidad de conversación frente a restricciones de seguimiento de instrucciones, noviembre de 2026). Se trata de una de las 16 ejecuciones de dicho estudio que solo difieren en la función de recompensa; esta corresponde a la variante denominada "GenRM with rubric", es decir, un modelo de recompensa generativo que recibe una rúbrica por prompt generada previamente por `RubricRM-8B-Rubric-v2`. El checkpoint publicado corresponde al paso 200 de entrenamiento.

El modelo resuelve un problema de investigación concreto: medir cómo distintos diseños de recompensa en RL afectan al equilibrio entre calidad de respuesta y cumplimiento estricto de restricciones. Con 4.022.468.096 parámetros y una arquitectura transformer densa heredada íntegramente de Qwen3-4B-Instruct-2507, no introduce cambios estructurales, sino que modifica el comportamiento mediante optimización GRPO.

Es relevante ahora porque documenta de forma transparente un fenómeno poco discutido en la literatura: varios diseños de recompensa desplazan al modelo principalmente a lo largo del eje de longitud de respuesta, y este run concreto alarga las respuestas de forma notable (mediana de 8.596 caracteres frente a 2.386 del modelo base) a costa de empeorar el cumplimiento estricto de instrucciones. Es, por tanto, un artefacto de investigación para estudiar diseño de recompensas, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3-4B-Instruct-2507, sin cambios estructurales) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el prompt de entrenamiento se limito a 1.024 tokens; el base Qwen3-4B-Instruct-2507 soporta contexto largo, pero la cifra no se confirma aqui) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, un unico archivo `model.safetensors` de 16.089.918.232 bytes) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parámetros, sin modificaciones de estructura. El entrenamiento parte directamente de los pesos Instruct-2507 sin una fase intermedia de SFT y aplica GRPO (Group Relative Policy Optimization) mediante verl 0.9.1 (`verl.trainer.main_ppo`), con ventajas relativas al grupo. La configuración es de 48 prompts por paso con 8 respuestas muestreadas cada uno (384 respuestas por paso), minibatch PPO de 24, 200 pasos, tasa de aprendizaje 1e-6, sin penalización KL y coeficiente de entropía 0. El muestreo durante el entrenamiento usa temperatura 1.0, top_p 1.0, máximo de 4.096 tokens de respuesta y 1.024 tokens de prompt (2.048 en las ejecuciones con autoevaluación). El hardware empleado fue de 6 GPU A100-80GB para la política con FSDP, más una GPU para el servidor de recompensa Skywork y otra para RewardAnything cuando se usó.

La innovación técnica del estudio no está en la arquitectura sino en el diseño de la recompensa: en esta ejecución, un modelo de recompensa generativo recibe, además de la respuesta, una rúbrica específica por prompt generada con antelación por `RubricRM-8B-Rubric-v2`. Los datos de entrenamiento provienen de `train_30k.parquet`, con la rúbrica almacenada en `extra_info.rubric`, dentro del repositorio de dataset `yuntokki/chatif-data`. El entrenamiento finalizó el 5 de noviembre de 2026 (job 619509). Cabe señalar que los archivos `config.json`, `generation_config.json` y los del tokenizer en el nivel superior se copiaron del modelo base; existe además un directorio `verl_saved/` con los archivos tal como los escribió el entorno de entrenamiento (transformers 5.9), que en instalaciones con transformers 4.x provoca una lectura incorrecta de `rope_parameters` y una caída silenciosa a `rope_theta = 10000` en lugar del valor requerido de 5.000.000.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat de Instruct-2507 y sin modo de razonamiento (no thinking mode).
- Seguimiento de instrucciones con restricciones, aunque en este checkpoint el cumplimiento estricto medido es inferior al del modelo base.
- Respuestas de formato largo: el entrenamiento con esta recompensa produce respuestas considerablemente más extensas que el base.
- Razonamiento multi-turno básico heredado del modelo base, si bien el entrenamiento se realizó solo con prompts de un único turno.
- No se documenta soporte de tool calling ni function calling específico en la información disponible.
- No se documenta soporte de agentes ni de razonamiento multi-paso más allá de lo heredado del base.
- Capacidades multilingües limitadas al inglés según la model card (el base Qwen3 es multilingüe, pero este ajuste se entrenó solo en inglés).
- No dispone de visión ni audio.

## Casos de uso

- Investigación sobre diseño de recompensas en RL: sirve como punto de comparación controlado frente a las otras 15 ejecuciones del estudio chatif, todas idénticas salvo en la función de recompensa, para aislar el efecto del modelo de recompensa generativo con rúbrica.
- Estudio del sesgo de longitud en RLHF/RL: permite analizar empíricamente cómo una recompensa con rúbrica empuja al modelo hacia respuestas largas (mediana de 8.596 caracteres frente a 2.386 del base) sin mejorar la calidad conjunta.
- Evaluación de modelos de recompensa (reward models): útil para validar `RubricRM-8B-Rubric-v2` y comparar su comportamiento con jueces como GPT-4.1 o Qwen3-32B en tareas de evaluación automática.
- Reproducción de experimentos de alineación: con la configuración GRPO documentada (lr, batch, pasos, hardware) se puede reproducir el entrenamiento y verificar los resultados publicados.
- Análisis de cumplimiento de instrucciones (IF): como caso negativo de referencia para estudiar por qué un ajuste RL puede degradar IFBench (de 30,0 a 17,2) e IFEval (de 82,9 a 64,6) respecto al base.
- Docencia y formación en RL para LLM: ejemplo didáctico completo de un pipeline verl con recompensa generativa, datos con metadatos de rúbrica y evaluación con múltiples jueces.

## Benchmarks y rendimiento

Resultados publicados en la model card (paso 200), comparados con el modelo base. Todas las generaciones a temperatura 1.0.

| Metrica | Qwen3-4B-Instruct-2507 (base) | chatif-C (GenRM with rubric) |
|---|---:|---:|
| Arena-Hard v2 (juez GPT-4.1 / Qwen3-32B) | 38,5 / 52,9 | — / 64,2 |
| IFBench (strict % a nivel de prompt) | 30,0 | 17,2 |
| IFEval (strict % a nivel de prompt) | 82,9 | 64,6 |
| IHEval alineado / conflicto (strict %, con pista) | 73,1 / 17,1 | 65,7 / 9,5 |
| Arena+IFBench conjunto % (Qwen3-32B / Mistral) | 22,8 / 25,0 | 14,7 / 14,7 |
| Arena+IFEval conjunto % (Qwen3-32B / Mistral) | 66,3 / 72,5 | 42,5 / 42,9 |
| Longitud mediana de respuesta (caracteres, prompts Arena+IFBench) | 2.386 | 8.596 |

El propio autor advierte que las columnas conjuntas deben leerse junto con la de longitud: varios diseños de recompensa mueven al modelo principalmente a lo largo del eje de longitud. En este caso, la mejora en Arena-Hard v2 con juez Qwen3-32B (64,2 frente a 52,9) coexiste con un empeoramiento claro en todas las métricas de cumplimiento estricto de instrucciones.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8 GB solo para pesos (4.022 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, unos 10-12 GB para contexto moderado.
- Cuantización a 8 bits: alrededor de 4-5 GB de pesos; a 4 bits: alrededor de 2,5-3 GB, aunque no se publican versiones GGUF oficiales.
- GPU recomendadas para bf16: A100-80GB o H100 para servir con alta concurrencia; una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para inferencia de un solo usuario en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16 y en tarjetas de 8 GB con cuantización (no oficial).
- Opciones de despliegue: transformers (versión recomendada ≥ 5 para evitar el problema de `rope_parameters`), text-generation-inference (el tag `text-generation-inference` está presente), y en principio vLLM o llama.cpp si se generan cuantizaciones propias; no se documentan despliegues con Ollama ni TGI verificados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| chatif-C (este) | 4.022 M | no disponible | Apache-2.0 | Ajuste RL GRPO sobre Qwen3-4B-Instruct-2507; respuestas largas, IF degradado |
| Qwen3-4B-Instruct-2507 (base) | ~4.000 M | no disponible en esta ficha | Apache-2.0 | Punto de partida; mejor IF estricto y respuestas más cortas |
| Otras 15 ejecuciones del estudio chatif | ~4.000 M | no disponible | Apache-2.0 (presumible) | Idénticas salvo en la recompensa; comparación controlada directa |
| Qwen3-32B (juez usado en evaluación) | ~32.000 M | no disponible | Apache-2.0 (presumible) | No es un competidor directo, sino el juez de evaluación |

La comparación más significativa es con el modelo base y con las demás ejecuciones del mismo estudio, ya que comparten arquitectura, datos y configuración de entrenamiento, y solo varía la recompensa.

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor lo describe como material para estudiar diseño de recompensas, no como modelo para producción.
- Degradación del cumplimiento de instrucciones: IFBench cae de 30,0 a 17,2, IFEval de 82,9 a 64,6 e IHEval en conflicto de 17,1 a 9,5 respecto al base.
- Sesgo de longitud: las respuestas son mucho más largas (mediana de 8.596 frente a 2.386 caracteres), lo que puede inflar métricas de calidad percibida sin mejorar el contenido.
- Entrenamiento solo en inglés y solo con prompts de un único turno; no se garantiza buen comportamiento en multi-turno ni en otros idiomas.
- Sin entrenamiento de seguridad adicional más allá del base; además, el 13,7 % de la porción IF_multi de los prompts de entrenamiento son peticiones dañinas con restricciones adjuntas y la recompensa no penalizó su cumplimiento. Tratar las salidas en consecuencia.
- Riesgo de alucinación: no se documenta mitigación específica; hereda el del modelo base.
- Compatibilidad: en transformers 4.x, el campo `rope_parameters` de `verl_saved/` se lee como ausente y cae a `rope_theta = 10000` en lugar de 5.000.000, lo que degrada la calidad; usar los archivos de nivel superior o transformers ≥ 5.
- Licencia Apache-2.0 permite uso comercial, pero las limitaciones anteriores desaconsejan su uso en producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuntokki/chatif-C
- Dataset de entrenamiento: https://huggingface.co/datasets/yuntokki/chatif-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Código del estudio (repositorio privado según la model card): https://github.com/chaeyoon-jang/chatif
