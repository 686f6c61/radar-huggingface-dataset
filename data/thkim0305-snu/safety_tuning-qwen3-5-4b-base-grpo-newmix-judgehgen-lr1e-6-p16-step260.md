# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step260

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step260 es un checkpoint de investigacion derivado de Qwen/Qwen3.5-4B-Base (revision 1001bb4d) mediante aprendizaje por refuerzo online con GRPO, orientado a alineamiento de seguridad. Lo publica el usuario thkim0305-SNU y se entrena sobre una mezcla nueva de prompts de seguridad (gap-fill y values-as-knowledge) compuesta por 15.456 prompts: 6.741 daninos, 5.533 benignos y 3.182 de consejo dificil.

El refuerzo se proporciona con un juez Qwen3.8-27B que aplica el prompt de juicio H-Gen con Model Spec v2, con una escala de notas de 0 a 4 y recompensa 1 cuando la nota es 3 o 4. El checkpoint corresponde a la actualizacion 260 (iteracion Megatron 259) de 966, por lo que es un estado intermedio de entrenamiento, no el modelo final.

Su relevancia es de investigacion: documenta el proceso de tuning de seguridad por RL con un juez LLM en un modelo base de aproximadamente 4.200 millones de parametros. La exportacion contiene unicamente los tensores del modelo de texto; los tensores ajenos a ese ambito, como el codificador de vision, proceden del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.5 (detalle de capas no disponible) |
| Parametros totales | 4.205.751.296 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; los rollouts de entrenamiento llegan a 32.768 tokens |
| Tipos de cuantizacion | no disponible en la model card; safetensors en BF16/FP16 segun el repositorio (8,4 GB) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revision 1001bb4d) y se ajusta con GRPO online. La mezcla de prompts ("newmix") combina 15.456 ejemplos: 6.741 nocivos, 5.533 benignos y 3.182 de consejo dificil, cubriendo tareas de gap-fill y de values-as-knowledge. La recompensa la calcula un juez Qwen3.8-27B con el prompt de juicio H-Gen y Model Spec v2: nota de 0 a 4, con recompensa 1 si la nota es 3 o 4.

Hiperparametros del entrenamiento: learning rate 1e-6, coeficiente KL de 0.001, 16 prompts x 8 muestras por actualizacion (128 generaciones por paso), rollouts de hasta 32.768 tokens con recompensa 0 si se cortan en el limite, semilla 42 y marco slime Megatron. El checkpoint es la iteracion Megatron 259 (actualizacion 260) de un total de 966. La exportacion incluye solo los tensores del modelo de texto (model.language_model.*); los tensores del codificador de vision y similares quedan como en el modelo base.

## Capacidades

- Generacion de texto y razonamiento, heredados de Qwen3.5-4B-Base.
- Comportamiento de seguridad reforzado por RL: el objetivo es aumentar la proporcion de respuestas que el juez evalue como 3 o 4 en prompts daninos, benignos y de consejo dificil.
- Capacidades multilingues: no disponible (los idiomas no se documentan).
- Tool calling, agentes y capacidades multilingues especificas: no se documentan en la model card; dependen del modelo base.
- Se conservan los tensores de vision del modelo base Qwen3.5-4B-Base, pero no se ha entrenado ni evaluado el camino de vision.

## Casos de uso

- Evaluacion de tecnicas de alineacion: el checkpoint es un estado intermedio (260/966) y sirve para estudiar la curva de seguridad durante el entrenamiento GRPO.
- Investigacion sobre jueces LLM y recompensas: permite analizar como el prompt H-Gen y el Model Spec v2 condicionan el comportamiento del modelo en la escala 0-4.
- Investigacion sobre "gap-fill" y "values-as-knowledge": verificar como el modelo responde a prompts que rellenan huecos de conocimiento de valores o buscan consejo dificil.
- Analisis de seguridad y red-teaming: comparar respuestas frente al modelo base en los 15.456 prompts de la mezcla.
- Fine-tuning futuro: punto de partida para continuar el entrenamiento o asi como base para experimentos de RL de seguridad en modelos de ~4B.
- Pruebas de interoperabilidad con el modelo base: verificar que la exportacion solo de tensores de texto carga correctamente en ecosistemas Qwen3.5 con BF16 y safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en BF16/FP16, aproximadamente 8,4 GB de pesos (tamano del repo) mas activaciones; con 4.205.751.296 parametros, el minimo practico ronda los 10-12 GB de VRAM en BF16 para inferencia corta.
- Cabe en GPU de consumo: si, en modelos con 16 GB o 24 GB de VRAM (por ejemplo, RTX 4090) en BF16 para secuencias moderadas; en GPUs de 8-12 GB es necesaria cuantizacion, que no esta publicada.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para inferencia; A100/H100 para reproducir entrenamiento a 32.768 tokens de rollout, que requiere mucho mas calculo.
- Despliegue: al ser un checkpoint de investigacion en safetensors de Qwen3.5, se puede cargar con transformers; no se documentan adaptadores para vLLM, llama.cpp u Ollama ni cuantizaciones GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO (este) | 4.205.751.296 | no disponible | apache-2.0 | Checkpoint de investigacion, paso 260/966, solo modelo de texto |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | apache-2.0 | Modelo base sin ajuste de seguridad; incluye codificador de vision |
| Otros modelos de seguridad de ~4B | no disponible | no disponible | no disponible | No se dispone de comparables en la informacion suministrada |

## Limitaciones y advertencias

- Es un checkpoint intermedio (260 de 966 actualizaciones): no representa el resultado final del entrenamiento y su comportamiento de seguridad puede ser inestable.
- Solo se exportan los tensores del modelo de texto; las capacidades de vision o multimodales no estan entrenadas ni validadas.
- El modelo se ajusta con un juez LLM (Qwen3.8-27B) como recompensa; puede existir sobreajuste al criterio del juez y dependencia del prompt de juicio.
- Riesgo de alucinacion: no se han evaluado tasas de alucinacion ni se han publicado benchmarks de hecho.
- Sesgos: no se ha documentado el analisis de sesgos; la mezcla de prompts de seguridad no garantiza cobertura universal.
- Idiomas y contexto: no documentados; la ventana de contexto efectiva no se especifica.
- Licencia apache-2.0: permite uso comercial, pero el estado intermedio y la falta de evaluaciones desaconsejan su despliegue en produccion sin evaluacion propia.
- Descargas y likes son 0; el repositorio no cuenta con documentacion de uso ni ejemplos.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step260
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
