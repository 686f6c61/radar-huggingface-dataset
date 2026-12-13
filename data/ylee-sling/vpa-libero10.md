# ylee-sling/vpa-libero10

## Resumen

VPA (Vision-Predictor-Action) es un modelo de vision-lenguaje-accion (VLA) para robotica encarnada, publicado por Yeonseok Lee (usuario ylee-sling) junto con el preprint *Vision-Predictor-Action: Towards Efficient Embodied AI via Neuro-Symbolic JEPA Predictors*. Sustituye el decodificador autorregresivo de lenguaje tipico de los modelos VLA por un bucle de control latente: un codificador visual compartido, un selector neuro-simbolico de primitivas, un predictor JEPA del siguiente latente y un solver de flow matching que genera un chunk de acciones completo en K pasos. El resultado es que un paso de decision cuesta K + 3 evaluaciones secuenciales de red, independientemente de la longitud del chunk.

El repositorio contiene checkpoints de referencia entrenados sobre las demostraciones de LIBERO-10, en dos variantes que solo difieren en el numero de camaras: una camara (agentview) y dos camaras (agentview + muneca). El entrenamiento usa un codificador ViT inicializado aleatoriamente, fotogramas de 128x128, 50k + 50k pasos, batch 64, K = 2 y H = 16, con semilla 0.

Es relevante ahora porque propone una via alternativa a la decodificacion autorregresiva en modelos VLA, con un coste de inferencia acotado por el numero de pasos del solver y no por la longitud de la secuencia de acciones. Los resultados publicados son preliminares (una sola ejecucion de entrenamiento por modelo, 20 ensayos por tarea, intervalo del 95 % de aproximadamente ±7 puntos), por lo que deben interpretarse como una prueba de concepto y no como un estado del arte consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA con bucle de control latente: codificador visual compartido (ViT), selector neuro-simbolico de primitivas, predictor JEPA del siguiente latente y solver de flow matching para chunks de accion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones de 128x128 y horizonte de chunk H = 16) |
| Tipos de cuantizacion | no disponible (pesos en .pt y .safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (usa un codificador de texto CLIP congelado, openai/clip-vit-base-patch32) |
| Licencia | GPL-3.0-only (se aplican ademas los terminos de los datasets LIBERO) |
| Formato de pesos | PyTorch (.pt) y safetensors |

## Arquitectura y entrenamiento

La arquitectura abandona el decodificador de lenguaje autorregresivo de los VLA convencionales y lo reemplaza por un bucle latente. Un codificador visual compartido (E_psi) procesa las observaciones; un selector neuro-simbolico elige primitivas; un predictor JEPA estima el siguiente estado latente; y un solver de flow matching genera todo el chunk de acciones en K pasos. Con K = 2 y H = 16, un paso de decision requiere K + 3 = 5 evaluaciones secuenciales de red, un coste que no crece con la longitud del chunk.

El entrenamiento se realizo sobre las demostraciones de LIBERO-10 con los valores por defecto de train.py: codificador ViT inicializado aleatoriamente, fotogramas de 128x128, 50k + 50k pasos, batch 64, K = 2, H = 16 y semilla 0. Las dos variantes (una y dos camaras) se entrenaron de forma identica salvo por las entradas visuales. No se documenta en la informacion disponible el volumen de tokens, la composicion del dataset ni el uso de RLHF o DPO; la evaluacion en bucle cerrado usa marcos objetivo (milestone goal frames) procedentes de las demostraciones de LIBERO-10. La carga inicial descarga el codificador de texto CLIP congelado openai/clip-vit-base-patch32.

## Capacidades

- Manipulacion robotica de brazos efectores en el entorno de simulacion LIBERO-10, con generacion de chunks de accion de horizonte H = 16.
- Percepcion visual desde una o dos camaras: agentview en tercera persona y eye_in_hand en la muneca.
- Seleccion neuro-simbolica de primitivas de control como paso intermedio del bucle latente.
- Prediccion de estados latentes futuros mediante JEPA, lo que permite planificar sin decodificar texto.
- Generacion de acciones por flow matching con un numero fijo de pasos del solver (K = 2 en los checkpoints publicados).
- Condicionamiento por lenguaje a traves del codificador CLIP congelado (instrucciones de tarea del benchmark LIBERO).
- Evaluacion en bucle cerrado con reinicio y paso calibrados (reset/step/act) mediante load_pipeline.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso en lenguaje, vision general, audio ni modo thinking.

## Casos de uso

- Investigacion en VLA eficientes: usar los checkpoints como linea base reproducible para comparar el coste de inferencia de un bucle latente frente a decodificadores autorregresivos, gracias a que el coste por decision es K + 3 independiente de H.
- Evaluacion en simulacion LIBERO-10: ejecutar eval.py con --suite-name libero_10 y 20 ensayos por tarea para reproducir las tasas de exito publicadas y estudiar la varianza entre ejecuciones.
- Estudio de fusion multisensorial: comparar las variantes de una y dos camaras (10,5 % frente a 40,0 % de exito) para cuantificar el impacto de la vision de muneca en tareas de manipulacion.
- Analisis de predictores JEPA en robotica: instrumentar el predictor latente para medir la calidad de las representaciones y su efecto en el exito de la politica.
- Prototipado de selectores neuro-simbolicos: sustituir o ampliar el selector de primitivas y medir el cambio en la tasa de exito y en el numero de evaluaciones de red.
- Docencia y divulgacion: reproducir el pipeline completo (entrenamiento y evaluacion) con requisitos fijados en requirements-eval.txt para demostrar el flujo de un VLA no autorregresivo.
- Barrido de horizonte de ejecucion: el repositorio incluye un barrido del horizonte de ejecucion que permite estudiar el compromiso entre frecuencia de replanificacion y exito.

## Benchmarks y rendimiento

Resultados preliminares en LIBERO-10: una ejecucion de entrenamiento por modelo, 20 ensayos por tarea (200 episodios por fila), intervalo del 95 % de aproximadamente ±7 puntos.

| Modelo | Exito | Intervalo del 95 % |
|---|---|---|
| Una camara (agentview) | 10,5 % (21/200) | 7,0–15,5 % |
| Dos camaras (agentview + eye_in_hand) | 40,0 % (80/200) | 33,5–46,9 % |

Las tasas por tarea, el barrido del horizonte de ejecucion y el test de privacion visual (blindfold test) estan en el README del repositorio. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de lenguaje, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del repositorio es de 0,3 GB, por lo que los pesos caben holgadamente en GPU de consumo, pero el consumo real depende del codificador ViT y del codificador CLIP congelado.
- GPU recomendadas: no se especifican; eval.py selecciona CUDA, luego MPS y por ultimo CPU.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano de los pesos; no se confirma en la informacion disponible.
- Apple Silicon: soportado mediante el dispositivo MPS.
- Opciones de despliegue: el propio repositorio (train.py con load_pipeline y eval.py); no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el coste por paso de decision es de K + 3 = 5 evaluaciones secuenciales de red con los ajustes publicados.
- Requisitos de software: requirements-eval.txt con versiones fijadas; versiones mas recientes de numpy u opencv rompen la evaluacion de forma silenciosa, segun la model card.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos VLA comparables (por ejemplo, variantes basadas en decodificadores de lenguaje) con los que contrastar parametros, contexto o rendimiento en LIBERO-10. La comparativa cuantitativa queda como no disponible; la unica comparacion interna posible es entre las dos variantes del propio modelo:

| Modelo | Camaras | Exito en LIBERO-10 | Licencia |
|---|---|---|---|
| VPA una camara | agentview | 10,5 % | GPL-3.0-only |
| VPA dos camaras | agentview + eye_in_hand | 40,0 % | GPL-3.0-only |

## Limitaciones y advertencias

- Resultados preliminares: una sola ejecucion de entrenamiento por modelo y 20 ensayos por tarea, con un intervalo del 95 % de aproximadamente ±7 puntos; la diferencia entre variantes es grande, pero la incertidumbre es alta.
- Entrenado exclusivamente sobre LIBERO-10; no hay evidencia de generalizacion a otros entornos, robots reales u otras suites de tareas.
- La evaluacion en bucle cerrado depende de marcos objetivo extraidos de las demostraciones de LIBERO-10, lo que limita su uso fuera de ese benchmark.
- El codificador ViT se inicializa aleatoriamente, no desde pesos preentrenados, lo que puede afectar a la calidad de las representaciones y al rendimiento final.
- La licencia GPL-3.0-only es copyleft y puede ser incompatible con productos propietarios; ademas se aplican los terminos de los datasets LIBERO.
- Dependencias fragiles: versiones mas recientes de numpy u opencv rompen la evaluacion de forma silenciosa, segun advierte la model card.
- Descarga inicial del codificador de texto CLIP congelado (openai/clip-vit-base-patch32) en el primer uso.
- No se documentan sesgos, tasas de alucinacion ni comportamiento multilingue, dado que no es un modelo generativo de lenguaje.
- No se dispone de informacion sobre cuantizaciones, por lo que el despliegue en precision reducida no esta validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ylee-sling/vpa-libero10
- Paper (Hugging Face Papers): https://huggingface.co/papers/2610.15556
- Preprint (DOI Zenodo): https://doi.org/10.5281/zenodo.22960919
- Codigo, entrenamiento y evaluacion: https://github.com/ylee-sling/Vision-Predictor-Action
- Resultados en LIBERO-10 (README): https://github.com/ylee-sling/Vision-Predictor-Action#results-on-libero-10-preliminary
- Entrenamiento y evaluacion en LIBERO (README): https://github.com/ylee-sling/Vision-Predictor-Action#training-and-evaluation-on-libero
- Dataset LIBERO: https://github.com/Lifelong-Robot-Learning/LIBERO
- Codificador de texto CLIP: https://huggingface.co/openai/clip-vit-base-patch32
