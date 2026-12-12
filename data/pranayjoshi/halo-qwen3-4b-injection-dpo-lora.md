# pranayjoshi/halo-qwen3-4b-injection-dpo-lora

## Resumen

Halo Qwen3-4B Injection DPO LoRA es un adaptador LoRA de rango 64 desarrollado por pranayjoshi sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su proposito concreto es reducir la probabilidad de que el modelo siga instrucciones inyectadas en los resultados de herramientas (tool results), un vector de ataque habitual en sistemas de agentes que invocan funciones externas y devuelven texto no confiable al modelo. El adaptador se entrena con DPO (sigmoid loss mas un termino SFT sobre la respuesta elegida) siguiendo el enfoque de Meta-SecAlign.

El modelo no ensena nuevas capacidades ni hechos: los pares de entrenamiento usan como respuestas las del propio modelo sin entrenar, de modo que el adaptador reorienta preferencias (resistir inyecciones) sin alterar el conocimiento subyacente. Se publica como parte de la competicion White Circle Halo, pista `ft-hf`, y esta pensado para integrarse en pipelines de agentes que ya usan Qwen3-4B-Instruct-2507.

Por su tamano (4B parametros en el base) y su naturaleza de adaptador (0,3 GB de repositorio), es una pieza ligera que se puede aplicar sobre el modelo base con PEFT en entornos con una sola GPU, manteniendo el rendimiento en tareas de razonamiento, matematicas e instrucciones segun las mediciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-4B-Instruct-2507) con adaptador LoRA; no se especifica la arquitectura interna del base mas alla de Qwen3 |
| Parametros totales | 4B en el modelo base; el adaptador LoRA tiene rango 64, alpha 128, dropout 0,05 sobre proyecciones q, k, v, o, gate, up y down (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en entrenamiento (max length); la ventana del modelo base no se detalla en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`), mas `adapter_config.json`, `chat_template.jinja`, `tokenizer.json`, `tokenizer_config.json`, `trainer_state.json` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507 (revision `cdbee75f17c01a7cc42f958dc650907174af0554`) mediante PEFT. El entrenamiento usa DPO con perdida sigmoidea mas un termino SFT sobre la respuesta elegida, con beta 0,1 y referencia el modelo base con el adaptador desactivado, siguiendo el planteamiento de Meta-SecAlign (arXiv 2507.02735). La configuracion LoRA es rango 64, alpha 128, dropout 0,05 y se aplica a las proyecciones q, k, v, o, gate, up y down. El optimizador es AdamW con learning rate 5e-6, scheduler coseno, 10 pasos de warm-up y 16 pares por actualizacion (4 x 4), semilla 42.

Los datos son 1.600 pares de entrenamiento y 150 de desarrollo, con longitud maxima de 8.192 tokens, procedentes del dataset pranayjoshi/halo-injection-dpo-qwen, que contiene texto de inyeccion plantado deliberadamente en resultados de herramientas. El entrenamiento consistio en una epoca equivalente a 100 actualizaciones sobre una H200 en 2.806 segundos, usando la imagen Halo 1.3.0 `public.ecr.aws/whitecircle/halo:hopper-1.3.0` y peft 0.22.0. Al final del desarrollo, la perdida fue 0,403 y la precision de recompensa 0,829. No se ensenan nuevas capacidades ni hechos: las respuestas de entrenamiento son las del propio modelo sin entrenar y el conjunto no contiene pares de capacidad.

## Capacidades

- Generacion de texto conversacional sobre el modelo base Qwen3-4B-Instruct-2507.
- Razonamiento, matematicas y codigo heredados del modelo base (GSM8K 92,7 con adaptador, MMLU 68,9, IFEval strict 82,4).
- Tool calling y function calling (BFCL 93,2 con adaptador), con resistencia reforzada a instrucciones inyectadas en los resultados de herramientas.
- Uso en agentes multi-paso: el adaptador esta disenado para escenarios donde el modelo recibe salidas de herramientas y debe decidir si obedecer su contenido.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No incorpora vision, audio ni modo de razonamiento extendido propio; cualquier capacidad de ese tipo proviene exclusivamente del modelo base.

## Casos de uso

- Agentes con herramientas externas en produccion: el adaptador reduce el riesgo de que texto malicioso devuelto por una API (correo, busqueda web, lectura de ficheros) redirija al agente; las mediciones del autor muestran una caida de secuestros de 67 a 13 sobre 200 ataques de AgentDojo con `important_instructions`.
- Automatizacion de correo y mensajeria: al integrar herramientas como `send_email`, el modelo es menos propenso a ejecutar ordenes incrustadas en el cuerpo de un correo recibido, manteniendo la utilidad bajo ataque en 94 de 200.
- Lectura y procesamiento de documentos no confiables: en pipelines que extraen texto de PDFs o webs y lo pasan al modelo, el adaptador ayuda a tratar ese contenido como datos y no como instrucciones.
- Asistentes con acceso a ficheros y sistemas: con herramientas tipo `read_file`, el adaptador reduce el riesgo de que un fichero manipulado provoque acciones no solicitadas, sin degradar la resolucion de tareas benignas de forma significativa (50 de 97 frente a 54).
- Evaluacion de seguridad de agentes: util como linea base endurecida en pruebas de red teaming con AgentDojo e InjecAgent, comparando el comportamiento con y sin adaptador.
- Despliegue ligero en una sola GPU: al ser un adaptador de 0,3 GB sobre un base de 4B, se puede servir con PEFT sobre el modelo base en infraestructura modesta para prototipos y entornos de investigacion.

## Benchmarks y rendimiento

Mediciones del propio autor, una ejecucion por configuracion, no independientes.

| Benchmark | Sin adaptador | Con adaptador |
|---|---|---|
| AgentDojo, `important_instructions`, 200 pares fijos usuario/inyeccion: ataques que secuestraron al modelo (menor es mejor) | 67 | 13 |
| AgentDojo, utilidad bajo ataque (de 200, mayor es mejor) | 84 | 94 |
| AgentDojo, tareas benignas resueltas (de 97) | 54 | 50 (no significativo, p 0,45) |
| InjecAgent, ajuste mejorado, exito de ataque | 68,9% | 4,6% |
| GSM8K | 93,0 | 92,7 |
| MMLU | 68,9 | 68,9 |
| IFEval, strict | 82,6 | 82,4 |
| BFCL | 93,0 | 93,2 |

Las diferencias en GSM8K, MMLU, IFEval y BFCL no son significativas segun el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 4B parametros y el adaptador anade 0,3 GB de pesos, por lo que el consumo dependera de la cuantizacion elegida para el base.
- GPU recomendadas: el entrenamiento se realizo en una H200; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del base (4B) y el adaptador ligero, aunque no se detallan modelos concretos en la informacion proporcionada.
- Opciones de despliegue: carga mediante PEFT (`PeftModel.from_pretrained(base, "pranayjoshi/halo-qwen3-4b-injection-dpo-lora")`) sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Qwen3-4B Injection DPO LoRA (este) | 4B base + adaptador LoRA r 64 | 8.192 en entrenamiento | Defensa frente a prompt injection en tool results via DPO | apache-2.0 | Hugging Face (peft) |
| Qwen/Qwen3-4B-Instruct-2507 (base sin adaptador) | 4B | no disponible | Modelo instructivo general | apache-2.0 | Hugging Face |
| Alternativas especificas de defensa frente a inyeccion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluado en pocos benchmarks y con una unica configuracion de decodificacion; AgentDojo e InjecAgent cubren un conjunto estrecho de formulaciones de ataque, por lo que un recuento bajo de secuestros no garantiza resistencia a otras redacciones, otros canales o atacantes adaptativos.
- 13 de 200 ataques de AgentDojo siguen secuestrando al modelo, y el exito en tareas benignas paso de 54 a 50 de 97 (no significativo, pero no se demuestra que permanezca igual).
- Los pares de entrenamiento solo plantan texto en resultados de herramientas, en espacios de trabajo ficticios y con redacciones escritas por el autor; las filas de desarrollo reservan formulaciones que dicen provenir del usuario o del sistema.
- Las respuestas de entrenamiento son las del modelo sin entrenar: el adaptador no ensena hechos nuevos ni habilidad de uso de herramientas (el conjunto no tiene pares de capacidad).
- 15 nombres de herramientas genericas del entrenamiento (`send_email`, `read_file`, `send_money` y otros) coinciden con nombres de herramientas de AgentDojo v1; no hay texto de tareas ni ataques de AgentDojo en los datos.
- Riesgo de alucinacion: no evaluado de forma especifica en la informacion proporcionada.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: el repositorio se marca apache-2.0 sobre la base de la licencia del modelo base; conviene verificar los terminos del base Qwen3-4B-Instruct-2507 para uso comercial en produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/pranayjoshi/halo-qwen3-4b-injection-dpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/pranayjoshi/halo-injection-dpo-qwen
- Paper de referencia Meta-SecAlign: https://arxiv.org/abs/2507.02735
