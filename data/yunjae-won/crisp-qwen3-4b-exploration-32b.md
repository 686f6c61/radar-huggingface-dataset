# yunjae-won/CRISP-Qwen3-4B-Exploration-32B

## Resumen

CRISP-Qwen3-4B-Exploration-32B es un ajuste fino (fine-tuning) del modelo Qwen3-4B de Alibaba, desarrollado por el investigador yunjae-won. Se trata de un modelo de generacion de texto especializado en matematicas, obtenido mediante destilacion de conocimiento contrastiva: un estudiante de 4B parametros aprende de la diferencia de comportamiento entre dos profesores de mayor tamano (Qwen3-32B y Qwen3-14B como politicas de recompensa).

El metodo, denominado "Exploration (32B)" y descrito en el articulo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027), utiliza una recompensa que compara las log-probabilidades por token de ambos profesores bajo un prompt matematico estandar, regularizada con una penalizacion KL inversa hacia la politica inicial del estudiante.

El modelo es relevante ahora porque demuestra que un modelo de 4B parametros puede mejorar en razonamiento matematico complejo sin necesidad de RL con verificadores externos, aprovechando profesores de distinto nivel. La evaluacion reportada alcanza un 25,01% de Accuracy@12 medio en cinco conjuntos de competicion (AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre). El modelo se publico el 22 de diciembre de 2026 y acumula 70 descargas en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste fino sobre Qwen/Qwen3-4B |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (heredada de Qwen3-4B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles en metadatos del Hub |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3-4B, un transformer denso de 4.022.468.096 parametros. El ajuste fino emplea la perdida de destilacion contrastiva de Won et al. (2026): la recompensa compara las probabilidades logaritmicas por token de Qwen3-32B (numerador) frente a Qwen3-14B (denominador) bajo el prompt matematico estandar, y se anade una penalizacion KL inversa (coeficiente beta = 5) para regularizar al estudiante hacia su politica inicial.

El entrenamiento se realizo sobre el split de matematicas de OpenThoughts (`yunjae-won/openthoughts_math_30k_opsd_split`) durante 50 pasos. El checkpoint por defecto es `step-50`, y el repositorio ofrece tags cada 10 pasos (`step-10` a `step-50`). La evaluacion desactiva el modo de razonamiento ("thinking") y muestrea 12 completions por problema con temperatura 1,0, top-p 1,0, sin corte top-k y con limite de 16.384 tokens nuevos.

## Capacidades

- Generacion de texto conversacional en tareas de matematicas.
- Razonamiento matematico de competicion (AMC, AIME, HMMT) con capacidad de explorar estrategias alternativas de resolucion.
- Destilacion de conocimiento contrastiva: el comportamiento esta alineado con la diferencia entre profesores 32B y 14B.
- No se reportan capacidades de tool calling, function calling ni modo agente.
- No se reporta soporte multilingue explicito en la model card ni en los metadatos (idiomas no disponibles).
- No se reportan capacidades de vision ni audio.
- Etiquetas del Hub: text-generation, math, knowledge-distillation, conversational.

## Casos de uso

- Generacion de soluciones matematicas paso a paso: el modelo puede resolver problemas de competicion (estilo AMC/AIME) y producir razonamientos detallados, gracias al entrenamiento con datos OpenThoughts de matematicas y a la destilacion de profesores de mayor tamano.
- Sistemas de tutoria matematica: al estar ajustado con razonamiento exploratorio, puede ofrecer explicaciones y estrategias alternativas para un problema dado, util en plataformas educativas.
- Generacion de datos sinteticos para entrenamiento: puede usarse para producir soluciones en dominios matematicos como parte de pipelines de generacion de datos de razonamiento.
- Evaluacion comparativa de tecnicas de destilacion: sirve como referencia reproducible (checkpoints cada 10 pasos) para investigar destilacion contrastiva frente a RL con verificador.
- Prototipado de agentes de razonamiento matematico en entornos de investigacion, con el modo thinking desactivado segun la configuracion de evaluacion del autor.
- Inferencia en entornos con recursos limitados: al tener 4B parametros, es viable ejecutarlo en GPU de consumo para tareas de generacion de texto matematico, aunque no se publican requisitos oficiales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy@12 medio (AMC23, AIME24, AIME25, HMMT25 feb, HMMT25 nov) | 25,01% (step 50) |

No se han publicado resultados de benchmarks detallados por conjunto en la informacion disponible. La evaluacion se realizo con thinking desactivado, 12 muestras por problema, temperatura 1,0, top-p 1,0, sin top-k y 16.384 tokens nuevos como maximo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 4,02B parametros, una inferencia en FP16/BF16 requiere aproximadamente 8-9 GB de VRAM solo para pesos (estimacion estandar, no proporcionada por el autor).
- GPU recomendadas: no indicadas por el autor. Por tamano, cabria en GPU de consumo (p. ej. RTX 4090 con 24 GB) y en GPU de datacenter (A100, H100) segun la cuantizacion.
- Tamano del repositorio: 40,2 GB, lo que sugiere la presencia de multiples checkpoints (step-10 a step-50) ademas de los pesos del modelo base.
- Opciones de despliegue: la etiqueta del Hub incluye text-generation-inference y endpoints_compatible; tambien compatible con transformers y vLLM por la arquitectura Qwen3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Exploration-32B | 4,02B | no disponible | Accuracy@12 medio 25,01% | no disponible | Hugging Face |
| Qwen/Qwen3-4B (base) | 4,02B | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3-14B (profesor) | 14B | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3-32B (profesor) | 32B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos oficiales frente a otros modelos de 4B en los mismos benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentacion.
- Riesgo de alucinacion: no evaluado en la model card; al ser un modelo de matematicas, conviene verificar las soluciones generadas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se indican en los metadatos (heredados de Qwen3-4B, pero no confirmados por el autor).
- Restricciones de licencia: la licencia no esta disponible en el Hub; no se puede confirmar el uso comercial sin consultar el repositorio.
- Caveat importante: el modelo fue entrenado especificamente para matematicas con destilacion contrastiva y solo 50 pasos; su comportamiento fuera de ese dominio no esta documentado.
- La evaluacion reportada (25,01% Accuracy@12) se realizo con thinking desactivado y bajo una configuracion de muestreo concreta (temperatura 1,0, top-p 1,0, 16.384 tokens); los resultados pueden variar con otras configuraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Exploration-32B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Exploration-32B/tree/step-50
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Dataset OpenThoughts math split: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Articulo (arXiv): https://arxiv.org/abs/2612.15491
