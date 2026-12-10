# resistz/RLCR-Calibrated-Qwen3-4B-DAPO-Math14k-3Epoch-330Step

## Resumen

El modelo `resistz/RLCR-Calibrated-Qwen3-4B-DAPO-Math14k-3Epoch-330Step` es un ajuste fino del modelo base Qwen3-4B de Alibaba Qwen, publicado por el usuario independiente resistz bajo licencia MIT. Se trata de un experimento de calibración mediante RLCR (Reinforcement Learning with Calibrated Rewards, segun la nomenclatura del autor) sobre el conjunto de datos DAPO-Math-14K, un corpus de problemas matematicos utilizado habitualmente en entrenamiento por refuerzo. El entrenamiento se extendio durante 3 epocas y 330 pasos, segun indica la model card.

La relevancia de este modelo es acotada: se trata de un checkpoint de investigacion con 10 descargas y ningun "like" en el momento de la consulta, sin resultados de benchmarks publicados ni documentacion tecnica detallada mas alla de una linea descriptiva. Su interes principal radica en servir como referencia de reproducibilidad para experimentos de RL sobre matematicas con Qwen3-4B, no como un modelo listo para produccion.

El modelo conserva la arquitectura del Qwen3-4B original (transformer denso de aproximadamente 4.400 millones de parametros) y el formato de pesos safetensors, con un repositorio de 8,8 GB que sugiere pesos en precision completa (BF16/FP16) sin cuantizaciones incluidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B, sin confirmar por el autor) |
| Tipos de cuantizacion | no disponible (repo con safetensors en precision completa) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B, un transformer denso con atencion por consultas agrupadas (GQA) y sesgo QKV, tal como se documenta en el modelo base. Este checkpoint no introduce cambios estructurales: el autor solo declara el ajuste mediante RLCR sobre DAPO-Math-14K durante 3 epocas y 330 pasos. No se especifican hiperparametros, tasa de aprendizaje, tamano de lote, funcion de recompensa ni composicion exacta del dataset mas alla de su nombre.

La innovacion declarada es el uso de RLCR (calibracion de recompensas en el bucle de RL) aplicado a un corpus matematico de tipo DAPO, una familia de algoritmos de optimizacion de politica que prioriza muestras con diversidad de recompensa. No hay informacion sobre si se aplico RLHF, DPO o decodificacion especulativa adicional, ni sobre el numero de tokens de entrenamiento efectivos.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3-4B.
- Razonamiento matematico reforzado mediante RL sobre DAPO-Math-14K, orientado a problemas de competicion y aritmetica multi-paso.
- Soporte de tool calling y function calling: presumiblemente heredado de Qwen3, aunque no confirmado por el autor.
- Capacidades multilingues: no documentadas en este checkpoint; se desconoce si el ajuste RL degradó idiomas distintos del ingles.
- Modo thinking: Qwen3-4B incorpora etiquetas think en su template original; el autor no confirma que se conserven tras el ajuste.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Investigacion en RL para matematicas: reproducir o comparar el efecto de RLCR frente a otras variantes de DAPO sobre Qwen3-4B, usando este checkpoint como linea base reproducible.
- Evaluacion de calibracion de recompensas: analizar si el ajuste RLCR mejora la calibracion de la confianza del modelo en problemas matematicos, comparando con el Qwen3-4B original.
- Generacion de soluciones paso a paso en dominios STEM: el modelo puede emplearse para producir cadenas de razonamiento en problemas aritmeticos y algebraicos, con la cautela de verificar resultados.
- Fine-tuning posterior: al estar en safetensors y licencia MIT, sirve como punto de partida para experimentos de destilacion o ajuste supervisado adicional.
- Analisis de degradacion por sobreentrenamiento: con solo 330 pasos y 3 epocas, es util para estudiar la relacion entre pasos de RL y perdida de capacidades generales.
- Docencia y divulgacion: ejemplo practico de pipeline de RL sobre un modelo de 4B ejecutable en hardware de gama alta consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 8,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 12-16 GB.
- Cuantizacion a 8 bits: alrededor de 4,5-5 GB de pesos; a 4 bits (GGUF Q4_K_M): aproximadamente 2,5-3 GB.
- GPU recomendadas: A100 40 GB o H100 para entrenamiento y evaluacion por lotes; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en precision completa; RTX 4060 Ti 16 GB o superiores para cuantizaciones de 8 bits.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas en BF16 y en tarjetas de 8 GB con cuantizacion de 4 bits.
- Opciones de despliegue: vLLM y TGI para serving en BF16; llama.cpp y Ollama requieren conversion previa a GGUF, no incluida en el repositorio.
- Latencia y throughput: no disponibles; no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLCR-Calibrated-Qwen3-4B (este) | 4,41 B | no disponible | RL sobre matematicas (DAPO-Math-14K) | MIT | Hugging Face, 10 descargas |
| Qwen3-4B (base) | ~4 B | 32.768 tokens (segun model card oficial) | Modelo generalista con modo thinking | Apache 2.0 | Amplia, muy descargado |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | 32.768 tokens | Destilacion de razonamiento matematico | MIT | Amplia |
| Qwen2.5-Math-7B | 7 B | 4.096 tokens | Especializado en matematicas | Apache 2.0 | Amplia |

La comparativa es orientativa: el checkpoint de resistz no publica metricas que permitan situarlo frente a estas alternativas en MMLU, GSM8K o MATH.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el ajuste RLCR mejore al Qwen3-4B base; podria incluso degradarlo en tareas generales.
- Documentacion minima: la model card se reduce a una linea; no se especifican hiperparametros, dataset exacto ni metodologia de evaluacion.
- Riesgo de sobreajuste al dominio matematico: 3 epocas sobre DAPO-Math-14K pueden reducir capacidades conversacionales y de codigo del modelo original.
- Riesgo de alucinacion en razonamiento matematico: sin verificador externo, las cadenas de razonamiento pueden contener pasos incorrectos con alta confianza.
- Idiomas no documentados: se desconoce el comportamiento en castellano y en otros idiomas distintos del ingles.
- Contexto no confirmado: aunque Qwen3-4B soporta ventanas largas, el autor no verifica que el ajuste las preserve.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3-4B esta bajo Apache 2.0; conviene revisar la compatibilidad y atribucion en despliegues comerciales.
- Reproducibilidad limitada: sin scripts de entrenamiento ni configuracion publicada, no es posible replicar el experimento.
- Baja traccion comunitaria: 10 descargas y 0 likes indican ausencia de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/resistz/RLCR-Calibrated-Qwen3-4B-DAPO-Math14k-3Epoch-330Step
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio DAPO (paper y codigo): https://github.com/BytedTsinghua-SIA/DAPO
- Paper DAPO: https://arxiv.org/abs/2503.14476
