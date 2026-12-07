# Sasikanth/qwen2.5-0.5b-first-step-sft

## Resumen

`Sasikanth/qwen2.5-0.5b-first-step-sft` es un ajuste fino supervisado (SFT) del modelo `Qwen/Qwen2.5-0.5B-Instruct`, publicado por el usuario Sasikanth. El modelo se ha entrenado sobre el entorno de RL `Sasikanth/first-step-memorization-harbor`, cuya tarea deriva del articulo "How Diffusion Models Memorize" (NeurIPS 2026, arXiv:2509.25705): dado un conjunto de constantes de schedule de un modelo de difusion y vectores latentes, calcular la prediccion limpia de primer paso segun la ecuacion 4 del paper, opcionalmente tras un ruido directo (ecuacion 2), y puntuar su distancia a un latente objetivo.

Se trata de un experimento de investigacion de escala muy reducida: 494 millones de parametros, 1.500 instancias de entrenamiento de un solo turno, 3 epocas y unos 5 minutos de entrenamiento en una A10G. Su relevancia no reside en capacidades generales, sino en documentar de forma honesta si el SFT con trazas de un oraculo mejora una habilidad aritmetica de multiples digitos en un modelo de 0,5B. El resultado es una mejora pequena pero real en la subtarea componente a componente (recompensa 0,013 a 0,039) y nula en la tarea completa de distancia.

El modelo no esta pensado para uso en produccion ni para tareas generales de generacion de texto; es un artefacto de investigacion sobre entornos de RL, verificacion de recompensas y deteccion de reward hacking. Su licencia es Apache 2.0 y los pesos estan en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino completo del modelo base |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bf16; el base admite cuantizacion GGUF/AWQ por herramientas externas) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) del transformer decoder-only Qwen2.5-0.5B-Instruct. No se modifica la arquitectura; se conservan 494 millones de parametros. El entrenamiento se realizo con TRL `SFTTrainer` v1.19.0 durante 3 epocas (282 pasos, aproximadamente 5 minutos en una GPU A10G), con learning rate 1e-5 y precision bf16. El job se identifico como `ml-intern-qwen05b-firststep-sft` dentro de la sesion de ML Intern 6b6897e6e925f85c. La loss paso de 0,19 a 0,16 y la precision por token se mantuvo entre 0,92 y 0,94.

Los datos de entrenamiento son 1.500 instancias de un solo turno extraidas de la distribucion de tareas del entorno: familias de tarea con z directo y con ruido forward (ecuacion 2), dimension d en {2, 4}, y constantes de schedule elegidas para que las raices cuadradas sean decimales exactos. Las completions son trazas paso a paso exactas generadas por la solucion de referencia del oraculo del entorno (`solution/solve.sh`), de modo que el verificador del entorno puntuaria cada objetivo de entrenamiento con 1.0. No se aplico RLHF ni DPO; el autor documento dos intentos de GRPO con resultados negativos: el primero con varianza de recompensa cero y el segundo sin mejora respecto al base en evaluacion retenida.

## Capacidades

- Generacion de texto conversacional de un solo turno, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Calculo de la prediccion limpia de primer paso de un modelo de difusion a partir de constantes de schedule y vectores latentes, segun la ecuacion 4 del paper.
- Aplicacion opcional de ruido forward (ecuacion 2) antes del calculo.
- Produccion de trazas paso a paso con el formato del entorno de entrenamiento.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada para este ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado; el entrenamiento es de un solo turno.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Reproduccion de experimentos de investigacion sobre entornos de RL: el modelo sirve como punto de partida para comparar SFT con trazas de oraculo frente a GRPO u otros metodos en la misma tarea de estimacion de primer paso.
- Estudio de reward hacking: el modelo y su `eval_results.json` documentan controles de linea base constante, diversidad de respuestas y ausencia de fuga de test, utiles como referencia metodologica.
- Evaluacion de verificadores de recompensa: permite comprobar si un verificador puntua correctamente trazas aritmeticas de multiples digitos y si el modelo aprende formato o correccion.
- Docencia sobre ajuste fino supervisado: ejemplo reproducible de SFT completo en una GPU consumer o de gama media (A10G) con TRL.
- Investigacion sobre limites de modelos pequenos en aritmetica: el resultado (mejora de 0,013 a 0,039 en la subtarea componente a componente, transferencia nula a la tarea de distancia) es un dato concreto sobre el techo de un modelo de 0,5B sin calculadora.
- Punto de partida para curricula de aritmetica: el autor sugiere entrenar primero aritmetica entera y decimal exacta antes de la tarea del entorno, lo que convierte este modelo en baseline para ese tipo de curriculum.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni tareas generales de texto; su alcance es el descrito.

## Benchmarks y rendimiento

Resultados del autor sobre conjuntos retenidos con semillas disjuntas (entrenamiento desde 123.000, evaluacion desde 901.000):

| Conjunto retenido | Base | Entrenado | Linea base constante |
|---|---|---|---|
| Primario: x̂ componente a componente (48 instancias, d en {2, 4, 8}) | 0,013 (parse 0,646) | 0,039 (parse 0,792) | 0,0 |
| Transferencia: distancia completa ‖x̂−x⋆‖/√d (16 instancias) | 0,0 | 0,0 | no aplica |

El autor senala que la recompensa esta limitada por la precision aritmetica de multiples digitos, no por el formato (tasa de parseo del 79 %) ni por la varianza de la recompensa. Se observaron 38 respuestas unicas sobre 48 instancias retenidas parseadas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1 GB para los pesos, mas overhead de activaciones y KV cache; en la practica cabe en GPUs con 4 GB o mas.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM; el entrenamiento se realizo en una A10G.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores; tambien en CPU con llama.cpp u Ollama si se convierte a GGUF.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); vLLM, llama.cpp y Ollama no estan documentados para este ajuste, pero el base Qwen2.5-0.5B-Instruct es compatible con ellos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sasikanth/qwen2.5-0.5b-first-step-sft | 494 M | no disponible | 0,039 en subtarea componente a componente; 0,0 en distancia completa | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 494 M | no disponible | 0,013 en subtarea componente a componente; 0,0 en distancia completa | apache-2.0 | Hugging Face |
| Sasikanth/qwen2.5-0.5b-first-step-grpo | 494 M | no disponible | Sin mejora respecto al base en evaluacion retenida (dos intentos de GRPO) | no disponible | Hugging Face |

No se dispone de comparaciones con modelos de mayor tamano en la misma tarea dentro de la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no generaliza a la tarea completa de distancia: la recompensa en el conjunto de transferencia es 0,0 tanto en el base como en el entrenado.
- La recompensa esta acotada por la precision aritmetica de multiples digitos; un modelo de 0,5B sin calculadora no resuelve la tarea de forma fiable.
- La tasa de parseo en el conjunto primario es del 79,2 %, por lo que una parte de las generaciones no sigue el formato esperado.
- El entrenamiento se limita a un solo turno y a familias de tarea con d en {2, 4}; no hay evidencia de generalizacion a otras dimensiones o schedules.
- No hay datos publicados sobre sesgos, alucinacion o comportamiento multilingue para este ajuste; se heredan los del base Qwen2.5-0.5B-Instruct, no documentados aqui.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no esta pensado para produccion y su utilidad fuera del entorno de investigacion es marginal.
- Los intentos de GRPO documentados por el autor no produjeron mejora; el unico metodo con lift fue el SFT con trazas de oraculo.
- El tag `neurips-2026` y las fechas de creacion (2026-12-07) deben tratarse con cautela; verificar la vigencia de los enlaces antes de citarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sasikanth/qwen2.5-0.5b-first-step-sft
- Resultados de evaluacion: https://huggingface.co/Sasikanth/qwen2.5-0.5b-first-step-sft/blob/main/eval_results.json
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Entorno de RL: https://huggingface.co/datasets/Sasikanth/first-step-memorization-harbor
- Intento de GRPO: https://huggingface.co/Sasikanth/qwen2.5-0.5b-first-step-grpo
- Datos de reproduccion de la Fig. 1(a): https://huggingface.co/datasets/Sasikanth/sd14-fig1a-reproduction-results
- Paper: https://arxiv.org/abs/2509.25705
