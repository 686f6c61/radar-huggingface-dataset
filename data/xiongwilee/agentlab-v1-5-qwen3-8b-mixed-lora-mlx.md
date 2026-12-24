# xiongwilee/AgentLab-v1.5-Qwen3-8B-Mixed-LoRA-MLX

## Resumen

AgentLab-v1.5-Qwen3-8B-Mixed-LoRA-MLX es un adaptador LoRA de rango 16 publicado por el usuario xiongwilee sobre el modelo base Qwen/Qwen3-8B. Forma parte de un estudio de investigacion (AgentLab v1.5) centrado en seleccion de tasas de aprendizaje y en un analisis de capacidad igualada para tareas de agentes con uso de herramientas. El adaptador se distribuye en formato nativo MLX-LM, pensado para ejecutarse en macOS con Apple Silicon, y esta orientado a un protocolo de acciones JSON en chino dentro de dominios simulados de comercio, educacion y programacion en Python.

El entrenamiento se realizo sobre 900 trayectorias sinteticas (300 por dominio) con 2.532 decisiones, dos epocas y un objetivo de perdida limitado a la finalizacion. El modelo no es autonomo: requiere un controlador compatible que gestione el bucle del agente y proporcione observaciones. Su relevancia es metodologica, ya que documenta de forma reproducible un experimento controlado sobre agentes con herramientas, incluyendo semillas, configuracion y archivos de reproduccion.

Al tratarse de un adaptador de investigacion con datos sinteticos y un protocolo especializado, su uso en produccion no esta respaldado por el autor, que advierte explicitamente contra concederle privilegios sobre pagos, ejecucion de codigo o decisiones educativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3-8B con adaptador LoRA (rango 16) en las siete proyecciones lineales de las 36 capas |
| Parametros totales | No disponible (el adaptador se aplica sobre Qwen3-8B; el numero de parametros del adaptador no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se entrena sobre Qwen3-8B sin cuantizar) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptador nativo MLX-LM (libreria mlx) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B en la revision `b968826d9c46dd6066d109eabc6255188de91218`. Se inserta LoRA en las siete proyecciones lineales de las 36 capas del transformer, con rango 16, escala 20 y sin dropout. El entrenamiento empleo 900 trayectorias sinteticas (300 por dominio: comercio, educacion y Python), 2.532 decisiones, dos epocas, tamano de lote 4, optimizador Adam, tasa de aprendizaje 0,00002, semilla 151 y una funcion de perdida personalizada limitada a la finalizacion (completion-only loss). El checkpoint publicado corresponde a la ejecucion de desarrollo.

El estudio compara tres semillas de checkpoints mixtos, con resultados de 317, 325 y 317 tareas completadas sobre 360 tareas sinteticas. La ventaja media fue de 6,3 puntos porcentuales, con un intervalo de confianza bootstrap emparejado por familia y semilla de 1,4 a 11,8 puntos. La recuperacion de cuatro ejemplos completos alcanzo 297 tareas. El protocolo de acciones es JSON en chino y el adaptador espera un controlador y observaciones compatibles.

## Capacidades

- Generacion de texto en chino dentro de un protocolo de acciones JSON especializado.
- Uso de herramientas (tool use) en entornos simulados de comercio, educacion y Python.
- Tareas de codigo generado en el dominio de programacion Python del estudio.
- Razonamiento por pasos dentro del bucle del agente, siempre que lo gestione un controlador externo.
- Ejecucion de decisiones individuales (2532 decisiones registradas en el entrenamiento), no de conversaciones abiertas.
- Capacidades multilingues: solo chino declarado; el comportamiento en otros idiomas no esta documentado.

## Casos de uso

- Investigacion sobre agentes con herramientas: sirve como checkpoint de referencia reproducible (con comandos de entrenamiento, generadores y registros de evaluacion incluidos en `reproduction.zip`) para estudiar seleccion de tasas de aprendizaje y capacidad igualada.
- Evaluacion controlada de protocolos JSON: permite comparar el comportamiento de un agente LoRA frente al modelo base en tareas sinteticas de comercio, educacion y programacion.
- Estudio de transferencia entre dominios: el propio autor documenta un efecto suelo en la transferencia a viajes, lo que lo hace util para analizar limites de generalizacion.
- Pruebas de integracion de controladores de agente: el adaptador exige un controlador y observaciones compatibles, por lo que sirve para validar implementaciones de bucle de agente en macOS con Apple Silicon y MLX.
- Desarrollo local de prototipos en MLX: al ser un adaptador MLX-LM, se puede cargar con `mlx_lm.load` sobre Qwen3-8B sin cuantizar para experimentos rapidos en equipos Apple Silicon.
- Analisis de fiabilidad y seguridad en agentes: el autor reporta 10 entradas incorrectas en el libro simulado y 3 afirmaciones falsas de verificacion, lo que permite estudiar modos de fallo de agentes antes de cualquier despliegue real.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tareas completadas (evaluacion sintetica de 360 tareas) | 317 |
| Comercio (de 120) | 103 |
| Educacion (de 120) | 105 |
| Codigo (de 120) | 109 |
| Recuperacion de cuatro ejemplos completos | 297 |
| Ventaja media frente a la linea base | 6,3 puntos porcentuales |
| Intervalo bootstrap (familia y semilla emparejados) | 1,4 a 11,8 puntos |
| Checkpoints mixtos por semilla | 317, 325 y 317 tareas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Requiere Apple Silicon macOS, Python 3.12, MLX 0.33.0 y MLX-LM 0.32.2; no se documenta soporte para GPU CUDA.
- El adaptador se entrena y evalua sobre Qwen3-8B sin cuantizar, por lo que la VRAM necesaria es la del modelo base de 8.000 millones de parametros en precision completa o media, no disponible de forma explicita en la informacion.
- GPU recomendadas: no disponible para entornos CUDA; el autor documenta exclusivamente macOS con Apple Silicon.
- Compatibilidad con GPU de consumo: no disponible (no se publica consumo de memoria en Apple Silicon).
- Opciones de despliegue: MLX y MLX-LM con `mlx_lm.load`; el runner incluido requiere soporte de sandbox de macOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AgentLab-v1.5-Qwen3-8B-Mixed-LoRA-MLX | Adaptador LoRA sobre Qwen3-8B | No disponible | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-8B (modelo base) | 8.000 millones | No disponible en la informacion | Apache-2.0 | Hugging Face |
| Alternativas comparables de agentes con tool calling | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de comparativas frente a otros adaptadores de agentes en la informacion proporcionada.

## Limitaciones y advertencias

- Estudio sintetico controlado con generadores compartidos y un controlador simplificado; las familias de evaluacion retenidas comparten estructura de protocolo.
- Los recuentos de educacion son comprobaciones automaticas de tarjetas y texto, sin evaluacion humana.
- Efecto suelo en la transferencia al dominio de viajes.
- El checkpoint publicado produjo 10 entradas incorrectas en el libro simulado y 3 afirmaciones falsas de verificacion.
- No se deben conceder privilegios en pagos reales, ejecucion de codigo ni decisiones sobre estudiantes.
- Nunca ejecutar Python generado fuera de un entorno aislado de forma independiente.
- El runner incluido requiere soporte de sandbox de macOS; es necesario revisar el codigo antes de usarlo.
- No se establece idoneidad para produccion ni eficacia educativa.
- El modelo usa un protocolo especializado y puede degradar capacidades no relacionadas.
- El archivo de reproduccion incluye etiquetas de evaluacion y no debe reutilizarse como datos de evaluacion no vistos.
- No se reclama anotacion humana ni replicacion externa.
- No se documenta soporte multilingue fuera del chino.
- La licencia Apache-2.0 aplica al modelo y a los materiales de reproduccion; las dependencias conservan sus propias licencias.
- SHA-256 de los pesos: `ca3e5b0fd64929251e22a9e440f51bd459530adee164d4d5a8efd2221121e1fe`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xiongwilee/AgentLab-v1.5-Qwen3-8B-Mixed-LoRA-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Revision del modelo base: `b968826d9c46dd6066d109eabc6255188de91218`
