# sand-steer/minicpm5-1b-sand-nudge

## Resumen

`minicpm5-1b-sand-nudge` es un artefacto de vector de direccionamiento de activaciones (activation steering) publicado por el usuario sand-steer para el modelo base `openbmb/MiniCPM5-1B`. No es un modelo nuevo ni un fine-tune completo: contiene un unico vector float32 de 1.536 valores (`nudge.npz`) y un manifiesto (`manifest.json`) que codifican el desplazamiento medio de activaciones entre el modo de razonamiento desactivado (thinking-off) y el activado (thinking-on) en la salida de la capa 13 del decoder.

El vector implementa la tecnica SAND (Steerable Activation Nudge Decoding) descrita en el paper arXiv:2612.35187 de John T. Halloran. SAND decodifica dos borradores sin traza de razonamiento por pregunta (uno normal y otro con el vector sumado una sola vez en el token de inicio de respuesta) y devuelve la respuesta cuando ambos coinciden; solo cuando discrepan o no se extrae respuesta se recurre a una pasada con razonamiento completo. La relevancia practica es que permite reducir el coste de test-time compute en modelos hibridos de razonamiento sin reentrenar pesos.

El artefacto esta orientado a Apple Silicon mediante la libreria MLX y se distribuye con la licencia EPL-2.0. El vector se ajusto con preguntas de entrenamiento de GSM8K y se selecciono con el split de validacion de GSM8K; segun el paper, el resultado de QuickSAND es de 84,0% en GSM8K y 85,9% en MATH-500 niveles 1-4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vector de direccionamiento de activaciones (activation steering) sobre MiniCPM5-1B; no es un modelo completo |
| Parametros totales | 1.536 valores float32 en `nudge.npz` (depende del modelo base `openbmb/MiniCPM5-1B`, ~1B) |
| Parametros activos | No aplica (el artefacto no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base `openbmb/MiniCPM5-1B`) |
| Tipos de cuantizacion | No disponible (vector en float32; el modelo base no se incluye en el repo) |
| Idiomas soportados | No disponibles (heredados del modelo base) |
| Licencia | EPL-2.0 (el modelo base conserva su propia licencia) |
| Formato de pesos | NPZ (`nudge.npz`) + JSON (`manifest.json`, formato `sand-nudge/1`); libreria MLX |

Parametros del nudge recogidos en la model card: capa L = 13, alpha = 0,9587 (strength 0,4 respecto a la norma media de las activaciones thinking-off en la capa 13), hash del vector verificado en carga (`vec_sha`).

## Arquitectura y entrenamiento

El artefacto no entrena pesos del modelo base. El vector se obtiene como diferencia cerrada de medias entre activaciones thinking-off y thinking-on sobre un conjunto pequeno de preguntas dificiles de GSM8K, en la salida de la capa 13 del decoder de MiniCPM5-1B. En inferencia, SAND suma el vector una sola vez en el token de inicio de respuesta del borrador con nudge: `h_L <- h_L + alpha * vector`, con L = 13 y alpha = 0,9587. No hay entrenamiento basado en gradientes ni modificacion de pesos.

El procedimiento SAND combina decodificacion especulativa con razonamiento adaptativo: genera dos borradores thinking-off (uno plano y otro con nudge) y solo invoca una pasada thinking-on cuando las respuestas no coinciden o no se puede extraer una respuesta. El ajuste se hizo con preguntas de entrenamiento de GSM8K y la seleccion con el split de validacion de GSM8K; segun la model card, nada se ajusto ni selecciono con MATH-500. El manifiesto incluye modelo, checkpoint, capa, strength, alpha y el hash del vector.

## Capacidades

- Razonamiento matematico en modo thinking-off mas economico, con el nudge empujando la activacion hacia el regimen thinking-on.
- Decodificacion adaptativa de test-time compute: decide cuando activar una traza larga de razonamiento y cuando responder directamente.
- Control de coste en tokens generados: reduce ligeramente el consumo frente a thinking-on (94% en MATH-500, 102% en GSM8K segun el paper).
- Uso sin reentrenamiento: el vector es un fichero pequeno que se aplica en tiempo de inferencia.
- Soporte de verificacion de integridad mediante el hash `vec_sha` del manifiesto.
- Integracion con el paquete `sand-steer` (comandos `sand-chat`, `sand-test`, `sand-eval-math500`) en Apple Silicon con MLX.
- Capacidades del modelo base (generacion de texto, idiomas, contexto) heredadas de `openbmb/MiniCPM5-1B`; no detalladas en la informacion disponible.

## Casos de uso

- Evaluacion reproducible de investigacion: los comandos `sand-test` y `sand-eval-math500` reproducen las filas QuickSAND del paper sobre GSM8K y MATH-500 niveles 1-4, lo que permite contrastar tecnicas de steering con una linea base concreta.
- Reduccion de coste en inferencia de razonamiento: el patron de dos borradores thinking-off evita lanzar una traza larga en los casos donde ambos borradores coinciden, util en entornos con presupuesto de tokens ajustado.
- Prototipado en Apple Silicon: el vector y el paquete `sand-steer` estan pensados para MLX sobre Apple M2 Pro de 16 GB, lo que facilita experimentar sin GPUs dedicadas.
- Investigacion sobre interpretabilidad y activaciones: el vector es un desplazamiento de medias en la capa 13, reutilizable como sonda para estudiar el regimen de razonamiento del modelo base.
- Comparacion de metodos de test-time compute: sirve de referencia para contrastar decodificacion especulativa clasica, self-consistency o chain-of-thought completo frente a SAND en un modelo de ~1B.
- Integracion en pipelines de evaluacion de matematicas: al estar prompt-oriented a GSM8K y MATH-500, encaja en baterias de evaluacion de razonamiento aritmetico de nivel escolar y preuniversitario.
- Docencia y demos interactivas: `sand-chat --nudge-from-hub` permite ilustrar en vivo el efecto de un vector de steering sobre el comportamiento de un modelo hibrido.

## Benchmarks y rendimiento

Resultados del paper (una semilla, Apple M2 Pro, 16 GB). Tokens = media de tokens generados por pregunta.

| Benchmark | Thinking-off | Thinking-on | SAND | Tokens SAND vs thinking-on |
|---|---|---|---|---|
| GSM8K test (300 preguntas) | 65,0% | 83,7% | 82,3% | 2.495 vs 2.440 (102%) |
| MATH-500 niveles 1-4 (213 preguntas) | 56,8% | 87,8% | 84,5% | 4.242 vs 4.502 (94%) |

Ademas, la model card indica una precision QuickSAND del 84,0% en GSM8K y del 85,9% en MATH-500 niveles 1-4; una decodificacion nueva puede diferir ligeramente por empates cercanos. No hay datos de MMLU, HumanEval ni de otros modelos comparables en la informacion disponible.

## Requisitos de hardware

- Entorno de referencia del paper: Apple M2 Pro con 16 GB de memoria unificada (unico hardware reportado).
- Inferencia en Apple Silicon mediante MLX; el paquete `sand-steer` se instala con extra `[mlx,ui]`.
- VRAM estimada para GPU CUDA: no disponible (el repo solo documenta MLX y Apple Silicon).
- GPUs recomendadas: no disponible; no se documentan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, segun el paper, en un Apple M2 Pro de 16 GB; otros modelos de consumo no estan documentados.
- Opciones de despliegue: `sand-chat`, `sand-test` y `sand-eval-math500` del paquete `sand-steer`; vLLM, llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles; solo se reporta el conteo medio de tokens generados por pregunta (2.495 en GSM8K y 4.242 en MATH-500 en la columna SAND).

## Comparativa con modelos similares

No hay modelos comparables documentados en la informacion proporcionada (no se enlazan otros vectores de steering ni露面 resultados de modelos de tamano similar). El propio paper compara internamente tres regimenes del mismo modelo base: thinking-off, thinking-on y SAND, con los datos de la tabla anterior.

| Regimen | GSM8K test | MATH-500 L1-4 | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thinking-off (`openbmb/MiniCPM5-1B`) | 65,0% | 56,8% | No disponible | La del modelo base | Hugging Face |
| Thinking-on (`openbmb/MiniCPM5-1B`) | 83,7% | 87,8% | No disponible | La del modelo base | Hugging Face |
| SAND (`minicpm5-1b-sand-nudge`) | 82,3% | 84,5% | No disponible | EPL-2.0 | Hugging Face |

Comparativas frente a otros modelos de ~1B o frente a otros metodos de steering: no disponible.

## Limitaciones y advertencias

- El repo contiene unicamente el vector y el manifiesto; es imprescindible descargar `openbmb/MiniCPM5-1B` por separado.
- El paquete `sand-steer` y las instrucciones de uso estan orientados a Apple Silicon con MLX; no se documenta soporte CUDA, vLLM, llama.cpp ni Ollama.
- El vector se ajusto y selecciono con GSM8K; su generalizacion fuera de GSM8K y MATH-500 no esta documentada en la informacion disponible.
- La model card advierte de que una decodificacion nueva puede diferir ligeramente de la precision reportada por empates cercanos.
- Los resultados provienen de una sola semilla; no hay intervalos de confianza ni barrido de hiperparametros (strength, capa) documentado.
- En GSM8K el ahorro de tokens de SAND frente a thinking-on no se materializa (102%), por lo que el beneficio en coste depende de la tarea.
- La licencia EPL-2.0 del artefacto no exime de cumplir la licencia del modelo base, que no se detalla en la informacion proporcionada.
- Riesgo de alucinacion, sesgos y calidad linguistica: heredados del modelo base; no se reportan evaluaciones especificas.
- Longitud de contexto e idiomas soportados no estan disponibles; conviene verificar la model card de `openbmb/MiniCPM5-1B` antes de usarlo en produccion.
- El hash `vec_sha` debe validarse en carga; una modificacion manual del manifiesto o del NPZ puede romper la verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/sand-steer/minicpm5-1b-sand-nudge
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Paper: https://arxiv.org/abs/2612.35187
- Codigo: https://github.com/johnhalloran321/sand-steer
- Coleccion de nudges: https://huggingface.co/collections/sand-steer/sand-nudges
- Dataset: https://huggingface.co/datasets/openai/gsm8k
