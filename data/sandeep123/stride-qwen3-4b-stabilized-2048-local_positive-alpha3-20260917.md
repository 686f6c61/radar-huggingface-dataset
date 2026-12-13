# sandeep123/stride-qwen3-4b-stabilized-2048-local_positive-alpha3-20260917

## Resumen

STRIDE Qwen3-4B stabilized 2048 local_positive alpha3 es un adaptador LoRA de reinforcement learning publicado por el usuario sandeep123 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. El adaptador se entrena con el metodo STRIDE, que aplica credito de diversidad de pasos locales no negativo sobre los tokens de razonamiento elegibles, y esta orientado a tareas de matematicas en modo nonthinking (sin etiquetas think). El repositorio recoge una ablacion concreta: la variante local_positive con alpha STRIDE igual a 3, separada del alpha de LoRA que es 32.

El modelo base es un transformer denso de 4 mil millones de parametros de la familia Qwen3, en su version Instruct de julio de 2025, con plantilla de chat y tokenizer propios que se mantienen sin cambios en el adaptador. El entrenamiento se planifico para 4 epocas sobre 2.048 preguntas, con un batch global de 64 prompts y 8 rollouts por prompt (512 respuestas por actualizacion), lo que da 32 actualizaciones por epoca y 128 actualizaciones planificadas. El contexto de prompt mas respuesta se limita a 8.192 tokens y la semilla es 42.

La relevancia de esta publicacion es metodologica: documenta de forma exhaustiva el contrato cientifico del entrenamiento (learning rate, warmup, coeficiente KL, tamano de grupo, hashes y manifiestos SHA256), publica todos los adaptadores de actualizacion del optimizador, incluido el paso cero sin entrenar, y facilita la reanudacion exacta con estados completos de Adam y RNG. No se declara ninguna evaluacion ni superioridad frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507) con adaptador LoRA |
| Parametros totales | 4 mil millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (limite de prompt mas respuesta durante el entrenamiento); contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos PEFT en safetensors; no se listan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores PEFT), con tokenizer y plantilla de chat incluidos por checkpoint |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el transformer denso Qwen3-4B-Instruct-2507 mediante LoRA de rango 16, alpha 32, dropout 0 y sin bias, sobre los modulos de proyeccion q/k/v/o y gate/up/down. El entrenamiento usa STRIDE con credito de diversidad de pasos locales no negativo sobre tokens de razonamiento elegibles, con un alpha STRIDE de 3 independiente del alpha de LoRA. El objetivo combina la perdida de politica tipo GRPO con un coeficiente KL de 0,01 que penaliza la deriva respecto a la politica base congelada, usando el estimador k3 de tokens muestreados sin correccion de ratio de importancia; el autor advierte que no reclama un gradiente exacto de KL inversa insesgado.

La configuracion de optimizacion fija un learning rate pico de 2e-5 con 10 actualizaciones de warmup lineal (de 2e-6 en la actualizacion 1 a 2e-5 en la 10) y learning rate constante despues; el warmup se indexa por actualizaciones absolutas completadas, de modo que una reanudacion exacta no lo reinicia. El entrenamiento se ejecuta con `enable_thinking=False` y se registra como `thinking_mode: false` en el contrato cientifico. El modelo base esta fijado al commit cdbee75f17c01a7cc42f958dc650907174af0554. Cada carpeta `checkpoint-NNNNNN/` es inmutable e incluye pesos PEFT, configuracion del adaptador, tokenizer, plantilla de chat, metadatos de entrenamiento y manifiesto SHA256; cada checkpoint tiene su propio commit en el Hub. El repositorio tambien publica `latest-resume/` con estado del optimizador Adam, RNG por rango, adaptador correspondiente y el inventario de hashes del codigo fuente congelado.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos, el dominio declarado del entrenamiento.
- Razonamiento en modo nonthinking: el adaptador se entreno explicitamente con `enable_thinking=False` y requiere ese mismo keyword en inferencia, especialmente en plantillas cuyo valor por defecto activa el pensamiento.
- Hereda las capacidades del modelo base Qwen3-4B-Instruct-2507 (generacion de texto instructiva); no se documentan capacidades adicionales especificas del adaptador.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el entrenamiento se limita a respuestas de razonamiento matematico con contexto acotado a 8.192 tokens.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modo thinking esta explicitamente desactivado.

## Casos de uso

- Investigacion en reinforcement learning para matematicas: el adaptador sirve como material reproducible para estudiar el efecto del credito de diversidad de pasos STRIDE con alpha 3, ya que se publican todos los checkpoints de actualizacion del optimizador, incluido el paso cero, y el contrato cientifico completo.
- Replicacion y reanudacion de experimentos: `latest-resume/` incluye estado de Adam, RNG por rango y el adaptador correspondiente, lo que permite reanudar el entrenamiento con el mismo entorno, modelo base, datos y topologia de cuatro aprendices siguiendo `latest-resume/RESUME.md`.
- Ajuste fino posterior sobre tarea matematica: al ser un adaptador PEFT portable, puede cargarse con `is_trainable=True` para continuar el entrenamiento con un optimizador nuevo, util para explorar variantes de alpha o de datos.
- Evaluacion comparativa de metodos RL: el repositorio esta disenado para comparar ablaciones (local_positive frente a otras variantes) manteniendo fijo el modelo base y el split de 2.048 preguntas, lo que facilita analisis controlados de estabilidad.
- Generacion de soluciones matematicas en modo directo: para aplicaciones que requieren respuestas sin cadena de pensamiento explicita, el adaptador se entreno para producir respuestas con `enable_thinking=False`, lo que reduce la longitud de salida y el coste de inferencia.
- Docencia e inspeccion de trayectorias de entrenamiento: la indexacion por checkpoint y los manifiestos SHA256 permiten auditar como evoluciona el adaptador a lo largo de las 128 actualizaciones planificadas, util en cursos o talleres sobre RL aplicado a LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se realiza ninguna evaluacion ni reclamacion de superioridad, y que las respuestas finales correctas no verifican cada paso intermedio de la prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 4 mil millones de parametros en bfloat16 requiere del orden de 8 GB de VRAM solo para pesos, mas overhead de activaciones y cache KV, aunque esta cifra no la proporciona el repositorio.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el ejemplo de carga usa `device_map="auto"` con `torch_dtype=torch.bfloat16`, lo que permite repartir el modelo entre dispositivos disponibles.
- Opciones de despliegue: carga mediante `transformers` + `peft` (`PeftModel.from_pretrained`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| STRIDE Qwen3-4B local_positive alpha3 (este) | 4B (base) + LoRA r16 | 8.192 en entrenamiento | no disponible | safetensors PEFT | Adaptador de investigacion, sin benchmarks publicados |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en esta ficha | no disponible | safetensors | Modelo base congelado sobre el que se aplica el adaptador |
| Otras ablaciones STRIDE del mismo autor | 4B (base) + LoRA | 8.192 en entrenamiento | no disponible | safetensors PEFT | Variantes del mismo experimento; no se detallan en la informacion proporcionada |

No se dispone de datos de rendimiento comparado con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No se ha publicado ninguna evaluacion: el autor no reclama superioridad ni mejora frente al modelo base, y la efectividad de los ajustes de estabilidad no queda establecida por la existencia del repositorio.
- El entrenamiento esta planificado para 4 epocas y 128 actualizaciones; la finalizacion real debe comprobarse en `checkpoint_index.json`, ya que las epocas planificadas no implican que el entrenamiento haya terminado.
- El modo thinking esta desactivado por diseno; usar la plantilla por defecto que activa el pensamiento puede degradar el comportamiento esperado, especialmente en Qwen3-1.7B.
- Cada checkpoint exige procedencia nonthinking explicita; mezclar checkpoints con modos de inferencia distintos invalida la comparabilidad.
- El coeficiente KL usa el estimador k3 original de GRPO sin correccion de ratio de importancia, por lo que no se garantiza un gradiente exacto de KL inversa insesgado.
- El contexto de entrenamiento esta limitado a 8.192 tokens entre prompt y respuesta, lo que restringe problemas matematicos de enunciado muy largo.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial del adaptador; debe verificarse ademas la licencia del modelo base Qwen3-4B-Instruct-2507.
- El repositorio no incluye el modelo base ni el codigo de entrenamiento, que se conserva por separado; la reanudacion exacta requiere los ficheros locales `state_NNN` de optimizador y RNG, el manifiesto, el contrato y la topologia de cuatro aprendices.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al ser un adaptador matematico, las respuestas finales correctas no garantizan la validez de los pasos intermedios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sandeep123/stride-qwen3-4b-stabilized-2048-local_positive-alpha3-20260917
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Commit fijado del modelo base: cdbee75f17c01a7cc42f958dc650907174af0554
- Documentacion de reanudacion: `latest-resume/RESUME.md` dentro del repositorio
- Indice de checkpoints: `checkpoint_index.json` dentro del repositorio
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada
