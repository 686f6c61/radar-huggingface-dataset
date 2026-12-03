# rafaefe/qwen2.5-1.5b-gen1-type-analyst-lora

## Resumen

El modelo `rafaefe/qwen2.5-1.5b-gen1-type-analyst-lora` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct` de Alibaba. Lo desarrolla el usuario rafaefe en el contexto de un trabajo academico (Generative AI 580694, Universidad de Concepcion, Deliverable 4) para el sistema multiagente del repositorio AIBattlesInPokemon. No es un modelo de proposito general, sino un componente especializado: el agente "Type Analyst" que responde a preguntas sobre la efectividad de tipos de la Primera Generacion de Pokemon (Rojo/Azul).

El adaptador resuelve una tarea muy acotada: dado un tipo atacante y un tipo defensor, devuelve una de cuatro etiquetas en ingles (`super effective`, `normal damage`, `not very effective` o `no effect`) segun la tabla de tipos de Gen I. El resto de agentes del sistema multiagente mantienen el modelo base sin modificar. Se trata, por tanto, de un fine-tuning de bajo rango sobre un transformer decoder de 1.500 millones de parametros, con una ventana de contexto heredada del modelo base.

Su relevancia es limitada fuera del contexto academico y del dominio Pokemon: sirve como ejemplo reproducible de como especializar un modelo pequeno mediante LoRA para una tarea deterministica y de etiquetado cerrado, con un coste de entrenamiento muy bajo (40,3 minutos en una Tesla T4) y una licencia permisiva Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA de rango 16 sobre 7 proyecciones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango r=16 y alpha=32 sobre siete proyecciones del transformer base: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El dropout es de 0,05. El entrenamiento se realizo durante 3 epocas con learning rate 0,0002, warmup del 5 % seguido de decodificacion coseno, batch de 16, optimizador AdamW en fp32 y semilla 20261128. La perdida se calcula unicamente sobre los tokens de respuesta, no sobre el prompt.

El dataset consta de 1.960 ejemplos de entrenamiento generados a partir de las 196 parejas de tipos (14×14) multiplicadas por 10 plantillas de pregunta, mas 392 ejemplos de validacion con 2 plantillas reservadas. Las etiquetas provienen de la tabla de tipos de Gen I como regla deterministica, no de otro modelo, lo que elimina el ruido de destilacion. La pregunta exacta usada en evaluacion no figura entre las plantillas de entrenamiento, lo que mide cierta capacidad de generalizacion a formulaciones nuevas. El entrenamiento completo se ejecuto en una Tesla T4 en 40,3 minutos, con perdidas finales de 0,0936 en entrenamiento y 0,0462 en validacion, y una precision de validacion del 94,6 %.

## Capacidades

- Clasificacion de efectividad de tipos de Pokemon de Primera Generacion: dado un tipo atacante y uno defensor, devuelve una de cuatro etiquetas cerradas.
- Respuesta a preguntas formuladas con plantillas en ingles sobre la tabla de tipos.
- Generalizacion limitada a formulaciones no vistas durante el entrenamiento (2 plantillas reservadas para validacion).
- Integracion como agente "Type Analyst" dentro de un sistema multiagente mayor.
- No soporta tool calling ni function calling de forma nativa mas alla de lo que herede el base Qwen2.5-1.5B-Instruct.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue restringida al ingles segun la model card.

## Casos de uso

- Agente especializado en un sistema multiagente de batallas Pokemon: el adaptador actua como modulo de consulta de efectividad de tipos dentro de AIBattlesInPokemon, mientras el resto de agentes usan el modelo base sin modificar.
- Motor de reglas conversacional: se puede interrogar en lenguaje natural ("is fire super effective against grass?") y obtener una etiqueta consistente, util para prototipos de asistentes de videojuegos.
- Evaluacion de tecnicas de fine-tuning: sirve como caso de estudio reproducible de LoRA sobre un modelo de 1.5B para una tarea de clasificacion cerrada con etiquetas deterministas.
- Docencia y experimentacion: el repositorio permite reproducir resultados con `python -m d4.evaluate --adapter ...`, lo que lo hace adecuado para practicas de ajuste fino.
- Generacion de datasets sinteticos de QA sobre dominios con reglas fijas: el patron (plantillas + regla determinista) es reutilizable para otros dominios tabulares.
- Base para extensiones a otras generaciones de Pokemon: el mismo esquema de entrenamiento podria replicarse con tablas de tipos de Gen II en adelante, aunque requeriria reentrenamiento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision de validacion | 94,6 % |
| Perdida de entrenamiento (final) | 0,0936 |
| Perdida de validacion (final) | 0,0462 |
| Ejemplos de entrenamiento | 1.960 |
| Ejemplos de validacion | 392 |
| Tiempo de entrenamiento (Tesla T4) | 40,3 min |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que la tarea del adaptador no es de proposito general.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB (tamano del repositorio), pero requiere cargar el modelo base Qwen2.5-1.5B-Instruct completo para inferencia.
- VRAM estimada para el base en fp16: en torno a 3 GB; en fp32, en torno a 6 GB; con cuantizacion de 4 bits, aproximadamente 1-1,5 GB (estimacion orientativa, no confirmada en la model card).
- Cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU con llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Entrenamiento verificado en Tesla T4; para inferencia basta una GPU con al menos 4 GB de VRAM en fp16.
- Opciones de despliegue: transformers + peft (metodo documentado), vLLM o TGI tras fusionar el adaptador con el base, llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rafaefe/qwen2.5-1.5b-gen1-type-analyst-lora | 1.5B (base) + LoRA | no disponible | Clasificacion de tipos Pokemon Gen I | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1.5B | no disponible en la informacion | Proposito general, instrucciones | apache-2.0 | Hugging Face |
| Otros adaptadores LoRA especializados | variable | variable | variable | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a alternativas en la informacion proporcionada. La comparacion con el modelo base es la mas directa: el adaptador sacrifica generalidad por precision en una tarea cerrada.

## Limitaciones y advertencias

- Dominio extremadamente restringido: solo responde sobre efectividad de tipos de Pokemon de Primera Generacion; fuera de ese ambito su comportamiento no esta garantizado.
- Idioma limitado al ingles segun la model card; no se ha validado su comportamiento en castellano.
- Precision del 94,6 % implica un margen de error aproximado del 5,4 % en validacion, inaceptable en contextos donde la exactitud sea critica.
- Riesgo de alucinacion si se le formulan preguntas fuera de distribucion o con tipos inexistentes.
- No se documentan sesgos especificos, pero hereda los del modelo base Qwen2.5-1.5B-Instruct.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene sus propios terminos que deben respetarse.
- El adaptador no incluye los pesos del base; es necesario descargar ambos y cargarlos con PEFT.
- No se han publicado evaluaciones independientes ni benchmarks estandar; las cifras proceden unicamente de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/rafaefe/qwen2.5-1.5b-gen1-type-analyst-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del sistema multiagente: https://github.com/Rafaefe/AIBattlesInPokemon
- Libreria PEFT: https://github.com/huggingface/peft
