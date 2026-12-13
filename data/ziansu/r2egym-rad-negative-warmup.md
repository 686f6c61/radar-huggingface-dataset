# ziansu/r2egym-rad-negative-warmup

## Resumen

`ziansu/r2egym-rad-negative-warmup` es un conjunto de checkpoints de un experimento de aprendizaje por refuerzo (RL) sobre el modelo base Qwen3.5-4B, orientado a tareas de ingenieria de software agéntica. Lo publica el usuario ziansu en Hugging Face bajo licencia Apache 2.0. No es un modelo generalista nuevo, sino una trayectoria de entrenamiento documentada: el autor publica el estado de la politica cada cinco actualizaciones (de `step5` a `step40`) mas `step50`, que es el mejor checkpoint de la ejecucion, para que el proceso pueda estudiarse como una secuencia y no solo como un resultado final.

El problema que aborda es el ajuste fino con RL de un agente de codigo sobre el corpus R2E-Gym, usando el metodo RAD (preset `lookahead-projected-ascent-signed-zero-negative-warmup`) contra un profesor congelado Qwen3.6-27B. La innovacion metodologica es el "negative warmup": el limite inferior de la caja de pesos por token alcanza su valor negativo pleno en la actualizacion 20, lo que permite estudiar como evoluciona la politica durante el entrenamiento. El checkpoint `step50` alcanza 50,53 % de pass@1 en SWE-bench Verified frente al 39,07 % del modelo base sin entrenar.

Es relevante ahora porque documenta con detalle un fenomeno habitual y poco publicado: la degradacion de la politica tras el punto optimo. Las actualizaciones 51-60 no se publican porque el modelo cae por debajo del base (34,33 % de pass@1 en la actualizacion 60), y el autor incluye esa fila como advertencia. El repositorio ocupa 121,2 GB e incluye pesos en safetensors en formato transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5); el checkpoint incluye tambien la torre de vision del modelo base |
| Parametros totales | 4,21 B (modelo de lenguaje, `Qwen3_5ForCausalLM`); 4,54 B con torre de vision (`Qwen3_5ForConditionalGeneration`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens en rollout durante el entrenamiento; no se especifica el maximo arquitectonico |
| Tipos de cuantizacion | no disponible (solo se documenta bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato transformers, compatible con `AutoModelForCausalLM` y `AutoModelForImageTextToText`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer decoder-only de 4,21 B parametros en su parte de lenguaje, con una torre de vision que eleva el total a 4,54 B. El ajuste se realiza con RAD, un metodo de RL con destilacion desde un profesor congelado Qwen3.6-27B, usando el preset `lookahead-projected-ascent-signed-zero-negative-warmup`. Los ajustes adicionales incluyen tope TIS de 2, escalado de longitud por media inversa y 2 microbatches JVP por pasada.

El entrenamiento usa el subconjunto R2E-Gym: un pool de 2.528 tareas, de las cuales se vieron 1.911 distintas en las actualizaciones 1-40. Cada actualizacion muestrea 64 tareas de dos samplers, con un lote global de 256 y un lote de rollout de 32 grupos de tareas por 8 muestras. La tasa de aprendizaje es 1e-6 y el contexto de rollout es de 65.536 tokens. Se commitieron 60 actualizaciones; las 1-40 se ejecutaron en un unico nodo de aprendizaje en 49,8 horas y las 41-60 en un segundo nodo tras un fallo de host. El negative warmup sigue una schedule coseno con `--lookahead-negative-warmup-end-step 20`: el limite inferior de la caja de pesos por token alcanza su valor negativo pleno en la actualizacion 20. En la actualizacion 40, el peso medio por token es negativo (-0,0284), con un 16,1 % de tokens fijados en el limite inferior y un 13,8 % en el superior. Los checkpoints `stepN` se convierten desde el dist-checkpoint de Megatron `iter_{N-1:07d}`.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de ingenieria de software.
- Resolucion de issues reales sobre repositorios: el modelo se entrena sobre el corpus R2E-Gym con rollouts de hasta 65.536 tokens y 75 turnos de herramientas.
- Uso de herramientas (tool calling) dentro del scaffold de agente usado en entrenamiento y evaluacion.
- Razonamiento multi-paso y ejecucion de episodios agénticos largos, con terminacion voluntaria tras un numero variable de llamadas a herramientas.
- Capacidad de vision heredada del modelo base: `AutoModelForImageTextToText` carga la `Qwen3_5ForConditionalGeneration` completa, aunque la evaluacion agéntica del proyecto uso solo el modelo de lenguaje.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Modo thinking: no documentado en la informacion disponible.

## Casos de uso

- Reproduccion de experimentos de RL para agentes de codigo: el repositorio publica la trayectoria completa cada cinco actualizaciones, lo que permite estudiar la evolucion de la politica y comparar checkpoints intermedios con el mismo protocolo de evaluacion.
- Agente de resolucion de issues en repositorios: `step50` esta entrenado especificamente para parchear bugs sobre el corpus R2E-Gym y alcanza 50,53 % de pass@1 en SWE-bench Verified con el scaffold de entrenamiento (contexto de 65.536 tokens, 75 turnos, temperatura 1.0).
- Investigacion sobre degradacion de politicas RL: la fila de la actualizacion 60 (34,33 % de pass@1) documenta un colapso por terminacion prematura (98 % de episodios terminados voluntariamente tras 18 llamadas, frente a 51 en `step50`), util para calibrar criterios de parada temprana.
- Estudio del negative warmup: el checkpoint `step20`, donde el warmup alcanza su limite pleno, permite analizar el efecto de la caja de pesos negativa sobre el rendimiento retenido.
- Punto de partida para ajuste posterior: al ser un finetune de Qwen3.5-4B con licencia Apache 2.0, puede servir como inicializacion para RL adicional o SFT sobre dominios de codigo especificos.
- Evaluacion comparativa de scaffolds: comparar `step50` (23,6 % de episodios truncados) con el base (85,3 % truncados) ayuda a medir cuanto del rendimiento depende de la eficiencia del agente frente a la calidad del parche.

## Benchmarks y rendimiento

Evaluacion en SWE-bench Verified: 500 tareas, tres rollouts agrupados por tarea con semilla 42 (1.500 intentos), contexto de 65.536 tokens, 75 turnos de herramientas, temperatura 1.0.

| Checkpoint | pass@1 | pass@3 | Episodios truncados |
|---|---:|---:|---:|
| `step40` | 48,67 % | 62,80 % | 47,1 % |
| `step50` (mejor) | 50,53 % | 63,60 % | 23,6 % |
| Actualizacion 60 (no publicada) | 34,33 % | 47,80 % | 2,1 % |
| Qwen3.5-4B sin entrenar (referencia) | 39,07 % | 54,40 % | 85,3 % |

Evaluacion retenida R2E (71 tareas, 213 episodios por punto, semillas 42/43/44):

| Tras actualizacion | Base | 10 | 20 | 30 | 40 |
|---|---:|---:|---:|---:|---:|
| pass@1 | 45,07 % | 52,58 % | 54,93 % | 52,58 % | 56,34 % |
| Intentos resueltos | 96/213 | 112/213 | 117/213 | 112/213 | 120/213 |

El error estandar binomial a 213 episodios es de unos 3,4 puntos y los cuatro valores entrenados abarcan 3,8 puntos, por lo que estan mutuamente dentro de aproximadamente un error estandar. La evaluacion interna de 32 tareas (0,531 / 0,594 / 0,594 / 0,469 en las actualizaciones 10/20/30/40) tiene un error estandar de unos 8,8 puntos y no debe interpretarse como colapso. La recompensa de entrenamiento por actualizacion no muestra tendencia: su desviacion tipica observada (0,087) queda practicamente explicada por el error estandar binomial de 0,088.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8,4 GB solo para los pesos del modelo de lenguaje (4,21 B) y unos 9,1 GB para la variante con torre de vision (4,54 B), sin contar cache KV.
- Con contexto de 65.536 tokens, la cache KV incrementa sustancialmente el consumo; se recomienda planificar al menos 24-48 GB de VRAM para episodios agénticos largos, aunque la cifra exacta no esta documentada.
- GPU recomendadas: A100 40/80 GB o H100 para reproducir el protocolo de evaluacion completo (contexto de 65.536 tokens, 75 turnos); RTX 4090 (24 GB) puede alojar los pesos en bfloat16, pero el contexto completo puede requerir cuantizacion o reduccion de ventana.
- Cabe en GPU de consumo: si, para los pesos en bfloat16 en tarjetas de 16-24 GB; con contexto completo conviene cuantizar o limitar el numero de turnos.
- Opciones de despliegue: transformers (formato nativo documentado, con carga por subcarpeta); vLLM, llama.cpp, Ollama y TGI no estan documentados en la informacion disponible, y al no haber pesos GGUF publicados requeririan conversion propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ziansu/r2egym-rad-negative-warmup` (`step50`) | 4,21 B (LM) / 4,54 B (con vision) | 65.536 en rollout | 50,53 % (scaffold de entrenamiento) | Apache 2.0 | Pesos en safetensors, 121,2 GB de repo |
| Qwen3.5-4B sin entrenar | 4,21 B (LM) / 4,54 B (con vision) | no disponible | 39,07 % (mismo scaffold) | Apache 2.0 (segun modelo base) | Publico en Hugging Face |
| Actualizacion 60 del mismo run | 4,21 B (LM) | 65.536 en rollout | 34,33 % | Apache 2.0 | No publicada deliberadamente |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La actualizacion 60 degrada la politica por debajo del modelo base (34,33 % frente a 39,07 % de pass@1); el autor no la publica y advierte explicitamente de no usarla.
- La mejora sobre el base en la evaluacion retenida R2E (7-11 puntos) tiene un error estandar de unos 3,4 puntos y la trayectoria entre actualizaciones entrenadas es plana; no debe interpretarse como una tendencia monotona.
- La evaluacion interna de 32 tareas es ruidosa (error estandar de unos 8,8 puntos) y no es fiable para seleccionar checkpoints.
- El rendimiento en SWE-bench Verified se midio con el mismo scaffold y ajustes de muestreo del entrenamiento; extrapolar a otros scaffolds puede reducir el pass@1.
- El 23,6 % de episodios truncados en `step50` indica que una parte de los rollouts agota el limite de 75 turnos o el contexto de 65.536 tokens.
- La evaluacion agéntica del proyecto uso solo el modelo de lenguaje; las capacidades de vision del checkpoint no fueron evaluadas.
- Idiomas soportados no documentados; el corpus R2E-Gym es de ingenieria de software y el comportamiento fuera de ese dominio no esta medido.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe cumplir su propia licencia; conviene verificar las condiciones del modelo base antes de desplegar en produccion.
- El repositorio ocupa 121,2 GB y la raiz no contiene pesos: es obligatorio pasar `subfolder` en la carga (`step5` a `step50`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ziansu/r2egym-rad-negative-warmup
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
