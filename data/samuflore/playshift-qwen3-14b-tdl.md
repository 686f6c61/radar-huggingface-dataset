# SamuFlore/PlayShift-Qwen3-14B-TDL

## Resumen

PlayShift-Qwen3-14B-TDL es un adaptador LoRA (PEFT) publicado por SamuFlore sobre el modelo base Qwen/Qwen3-14B. Forma parte del proyecto PlayShift, orientado a la evaluacion emparejada del desplazamiento de capacidades y la transferencia entre juegos en agentes LLM. El adaptador se entrena mediante fine-tuning supervisado sobre 4.639 ejemplos de decision extraidos de 187 trayectorias ganadoras verificadas por entorno en cuatro juegos fuente: binary maze, minigrid, sokoban y zelda.

El checkpoint seleccionado corresponde al paso 300 de entrenamiento y emplea una configuracion LoRA con r=64, lora_alpha=128 y lora_dropout=0.05 aplicada a todas las proyecciones lineales (q, k, v, o, gate, up, down). El resultado principal reportado es un aumento de la tasa de exito en 90 niveles de test emparejados, del 33,3 % al 71,1 % (+37,8 puntos porcentuales), junto con una reduccion del 63,1 % en tokens de inferencia registrados.

Su relevancia radica en que demuestra que un adaptador de bajo rango puede inducir mejoras sustanciales en tareas de planificacion y decision secuencial de agentes sobre un modelo generalista de 14B, manteniendo la licencia Apache 2.0 del modelo base y un tamano de repositorio de 1,0 GB, lo que facilita su distribucion e integracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-14B |
| Parametros totales | No disponible (adaptador LoRA r=64 sobre base de 14B; el repo ocupa 1,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-14B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-14B, un transformer decoder-only de 14.000 millones de parametros. La adaptacion se realiza con LoRA de rango 64 y alpha 128, con dropout 0,05, sobre todas las proyecciones lineales de atencion y MLP (q, k, v, o, gate, up, down). El metodo se denomina PlayShift-TDL y consiste en fine-tuning supervisado sobre 4.639 ejemplos de decision generados a partir de 187 trayectorias de profesor ganadoras y verificadas por entorno en cuatro juegos: binary maze, minigrid, sokoban y zelda.

El checkpoint publicado corresponde al paso 300. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La evaluacion se realiza de forma emparejada sobre 90 niveles de test con prompt inicial fijo, y se incluye una prueba de transferencia sobre el juego no visto lode runner (18 niveles).

## Capacidades

- Generacion de texto y razonamiento secuencial orientado a decision en entornos interactivos.
- Planificacion de acciones en juegos tipo laberinto, gridworld, sokoban y zelda.
- Transferencia entre juegos: mejora en lode runner (juego no visto en entrenamiento), de 6/18 a 10/18 niveles resueltos.
- Reduccion del consumo de tokens de inferencia en un 63,1 % respecto al modelo base en la evaluacion emparejada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: si, orientado a agentes que actuan en entornos interactivos.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Evaluacion de agentes en entornos interactivos: el adaptador sirve como referencia para medir el desplazamiento de capacidades (capability shift) de un LLM al ser ajustado con LoRA sobre trayectorias de juego, permitiendo comparar el modelo base frente al adaptado con prompts fijos.
- Investigacion en transferencia entre tareas: el resultado en lode runner (juego no visto) permite estudiar hasta que punto el fine-tuning sobre cuatro juegos generaliza a un quinto entorno, un escenario habitual en investigacion de agentes.
- Planificacion en gridworlds y sokoban: el adaptador puede integrarse en pipelines de resolucion de puzzles secuenciales donde se requiere razonamiento de estado y acciones de bajo nivel.
- Reduccion de coste de inferencia en agentes: la caida del 63,1 % en tokens registrados lo hace adecuado para entornos donde el presupuesto de tokens por episodio es limitado y se necesita mantener la tasa de exito.
- Prototipado de agentes de juego en produccion: al ser un adaptador PEFT de 1,0 GB sobre Qwen3-14B, se puede cargar y descargar rapidamente para experimentar con politicas de decision sin reentrenar el modelo base.
- Base para ablaciones de hiperparametros LoRA: la configuracion documentada (r=64, alpha=128, dropout 0,05, todas las proyecciones) permite reproducir y comparar variantes de rango y capas objetivo en tareas de agentes.
- Benchmark interno de razonamiento secuencial: los 90 niveles emparejados con CI del 95 % [27,8, 47,8] constituyen una prueba reproducible para comparar adaptadores alternativos sobre el mismo modelo base.

## Benchmarks y rendimiento

| Benchmark | Modelo base (Qwen3-14B) | PlayShift-Qwen3-14B-TDL (step 300) | Diferencia |
|---|---|---|---|
| Evaluacion emparejada (90 niveles) | 30/90 (33,3 %) | 64/90 (71,1 %) | +37,8 pp (IC 95 % [27,8; 47,8]; 35 ganados / 1 perdido) |
| Lode runner, juego no visto (18 niveles) | 6/18 | 10/18 | +4 ganados / 0 perdidos |
| Tokens de inferencia registrados | Referencia | -63,1 % | Reduccion del 63,1 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre Qwen3-14B, los requisitos son los del modelo base (aprox. 28 GB en bf16/fp16, 8-10 GB en cuantizacion 4 bits, estimacion orientativa no confirmada por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo base son razonables A100 40/80 GB, H100 o RTX 4090 en cuantizacion.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) con cuantizacion de 4 bits, aunque no hay confirmacion del autor.
- Opciones de despliegue: el autor documenta carga con transformers + peft (PeftModel.from_pretrained). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El unico dato de eficiencia es la reduccion del 63,1 % en tokens de inferencia registrados en la evaluacion emparejada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlayShift-Qwen3-14B-TDL (step 300) | LoRA r=64 sobre 14B | No disponible | 64/90 (71,1 %) en evaluacion emparejada | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3-14B (base) | 14B | No disponible | 30/90 (33,3 %) en la misma evaluacion | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA de agentes sobre Qwen3-14B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al heredar el modelo base Qwen3-14B, puede arrastrar los sesgos de este, pero no se documentan en la ficha.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el adaptador esta orientado a decision en entornos verificados por entorno, no a generacion abierta.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se detallan; el entrenamiento se realiza sobre trayectorias de juego, por lo que el rendimiento fuera de ese dominio no esta caracterizado.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, siempre que se respeten las condiciones de atribucion del modelo base y del adaptador.
- Caveats para produccion: el adaptador se publica como checkpoint intermedio (step 300) de un experimento de investigacion; no hay garantia de estabilidad fuera de los juegos evaluados. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa. La evaluacion se limita a 90 niveles emparejados y 18 de lode runner, con IC del 95 % amplio ([27,8; 47,8] pp).
- Dependencia del modelo base: es imprescindible cargar Qwen/Qwen3-14B junto con el adaptador; el adaptador por si solo no es un modelo completo.

## Enlaces

- Hugging Face: https://huggingface.co/SamuFlore/PlayShift-Qwen3-14B-TDL
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Paper o blog del proyecto PlayShift: no disponible en la informacion proporcionada.
- Repositorio de codigo: no disponible en la informacion proporcionada.
- Demo: no disponible en la informacion proporcionada.
