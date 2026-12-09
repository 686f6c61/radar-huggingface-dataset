# Steerix-org/robo-jev-2b-lora

## Resumen

robo-jev 2B LoRA (v0.12) es un adaptador LoRA de 31 millones de parametros (r 32, α 64, bfloat16) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por Steerix-org. Su proposito es dotar a robots de un "System 1" de juicio fisico: recibe una descripcion textual de lo que el robot percibe y responde con una probabilidad para cada pregunta de decision inmediata (por ejemplo, si un vaso se volcara al frenar o si una persona cruzara la trayectoria). El modelo esta disenado para una sola pasada forward, sin muestreo ni tokens de razonamiento, lo que permite latencias de unos 50 ms en una GPU L4.

El adaptador se publica como repositorio PEFT (0,3 GB) y requiere cargar el modelo base Qwen/Qwen3.5-2B en la revision fijada `15852e8`. La version fusionada esta disponible por separado en Steerix-org/robo-jev-2b. La licencia es Apache 2.0 y los idiomas declarados son ingles y coreano. El modelo esta etiquetado con pipeline `robotics` y `inference: false` en la model card, lo que indica que no se sirve mediante la Inference API de Hugging Face.

La relevancia actual radica en su enfoque: en lugar de un modelo grande de proposito general, apuesta por un modelo pequeno especializado en juicio fisico calibrado, comparable en su benchmark a alternativas como TypeSafe Jev, Liquid d1 o Microsoft-Decision-1, con un rendimiento declarado de 0,44 frente a 0,28 del siguiente mejor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-2B |
| Parametros totales | 31 M en el adaptador; modelo base de 2B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | bfloat16 (adaptador); cuantizaciones del base no especificadas |
| Idiomas soportados | ingles, coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere transformers y peft |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y α 64 (31 M de parametros) aplicado sobre Qwen/Qwen3.5-2B en la revision `15852e8`. El modelo base es un transformer de 2B parametros; la model card no detalla la arquitectura interna del base (atencion, capas, etc.). El adaptador se entrena para una tarea de decision: dada una descripcion textual del estado del robot y hasta 12 preguntas con criterios, produce una probabilidad por respuesta. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque se menciona que parte de los datos de entrenamiento fueron etiquetados por un modelo de referencia grande y que se usaron peticiones grabadas de las ejecuciones del benchmark de robo-jev.dev.

La innovacion principal es el modo de inferencia: una sola pasada forward, sin decodificacion autoregresiva ni tokens de razonamiento, con salida de probabilidades calibradas. El modelo sigue reglas numericas explicitas en la peticion (umbrales, rangos, eleccion entre hasta 20 opciones) y reglas de prioridad o secuencia, con un 77 % de acierto en un test de reglas numericas retenido y un 79 % en un test de reglas, frente a 39 % y 28 % del base sin entrenar. No se detalla si hubo RLHF o DPO; la model card no lo menciona.

## Capacidades

- Juicio fisico inmediato: estima probabilidades sobre eventos fisicos (volcado, contacto, alcance de trayectoria, encaje de piezas) a partir de texto de sensores.
- Decision con opciones multiples: elige entre hasta 20 opciones con criterios definidos y devuelve probabilidad por cada una.
- Seguimiento de reglas numericas: aplica umbrales, rangos y restricciones multiples indicadas en la peticion.
- Seguimiento de reglas de prioridad y secuencia: respeta orden de pasos y listas de casi-aciertos.
- Respuesta a preguntas de tipo noul (si/no) y score (probabilidad).
- Calibracion: salida de probabilidad por respuesta, no solo una etiqueta.
- Actuacion alineada con el plan: en peticiones donde el planificador recomienda una accion, no recurre a la opcion de no hacer nada (0 de 60 en la prueba citada).
- Idiomas: ingles y coreano.
- No se declaran capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Navegacion segura en interiores: el robot recibe el estado (velocidad, obstaculos, posicion de personas) y consulta al modelo si debe continuar, reducir o frenar, con probabilidad de contacto; es adecuado por su latencia de ~50 ms en una L4, compatible con bucles de control.
- Manipulacion y ensamblaje: comprobar si una pieza se ha asentado correctamente o si una accion de agarre provocara un fallo, usando preguntas de tipo noul y score sobre el estado textual.
- Transporte de liquidos: evaluar el riesgo de derrame segun la aceleracion de frenado y la altura del liquido, como en el ejemplo de la cafeteria de la model card.
- Planificacion con restricciones numericas: seleccionar entre hasta 20 opciones respetando umbrales y rangos declarados, util en configuracion de trayectorias o seleccion de parametros de actuacion.
- Verificacion de reglas de seguridad: comprobar que una accion propuesta cumple reglas de prioridad y secuencia antes de ejecutarla, con un 79 % de acierto en el test de reglas retenido.
- Sustitucion de un modelo de referencia grande en produccion: al coincidir con un modelo de referencia grande en el 68 % de las peticiones reales del benchmark, puede desplegarse en robots con una sola GPU pequena para reducir coste y latencia.
- Simulacion y validacion offline: ejecutar el adaptador sobre peticiones grabadas para comparar decisiones antes de desplegar en hardware.

## Benchmarks y rendimiento

Datos declarados en la model card (benchmark de juicio fisico sobre 1.100 situaciones retenidas; lectura general con BoolQ + MultiNLI):

| Modelo | Juicio fisico ↑ | Lectura general ↑ |
|---|---|---|
| robo-jev v0.12 · 2B | 0,44 | 0,75 |
| TypeSafe Jev | 0,28 | 0,91 |
| Liquid d1 | 0,17 | 0,93 |
| Microsoft-Decision-1 | 0,04 | 0,92 |
| Together Tev1 4B | 0,03 | 0,90 |
| OpenAI GPT-6 Luna Decisions | −0,02 ¹ | 0,86 |
| Upstage Solar Decide | −0,15 | 0,86 |
| Qwen3.5-2B sin entrenar | −0,15 | 0,74 |

¹ Declino aproximadamente una quinta parte de las peticiones de juicio fisico; la puntuacion cubre el resto.

Resultados adicionales citados: 77 % en test de reglas numericas retenido (frente a 39 % del base), 79 % en test de reglas (frente a 28 % del base), 68 % de coincidencia con un modelo de referencia grande en peticiones reales (frente a 52 % de v0.11 y 48 % del base), y 0 de 60 caidas en la opcion de no actuar cuando el planificador recomienda actuar (frente a 20 % en v0.11).

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,3 GB; el modelo base de 2B en bfloat16 requiere aproximadamente 4-5 GB de VRAM, mas overhead de activaciones.
- GPU recomendadas: L4 (citada en la model card con ~50 ms por peticion corta), A100, H100 para mayor throughput; tambien cabe en GPUs consumer con suficiente VRAM.
- Cabe en GPU consumer: si, en tarjetas con al menos 6-8 GB de VRAM (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090).
- Despliegue: transformers + peft (segun la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI. La model card indica `inference: false` para la Inference API de Hugging Face.
- Latencia: ~50 ms por peticion corta en una L4; ~0,1 s para una docena de preguntas. Throughput no especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Juicio fisico ↑ | Lectura general ↑ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robo-jev v0.12 | 2B (adaptador 31 M) | 0,44 | 0,75 | Apache 2.0 | Hugging Face |
| TypeSafe Jev | no disponible | 0,28 | 0,91 | no disponible | no disponible |
| Liquid d1 | no disponible | 0,17 | 0,93 | no disponible | no disponible |
| Microsoft-Decision-1 | no disponible | 0,04 | 0,92 | no disponible | no disponible |
| Together Tev1 4B | 4B | 0,03 | 0,90 | no disponible | no disponible |
| Qwen3.5-2B sin entrenar | 2B | −0,15 | 0,74 | no disponible | Hugging Face |

La comparativa se limita a los datos de la model card; no se dispone de informacion adicional sobre parametros, contexto o licencia de los competidores.

## Limitaciones y advertencias

- El benchmark de juicio fisico es propio del autor (1.100 situaciones retenidas); no hay validacion independiente citada.
- La lectura general (0,75) es inferior a la de TypeSafe Jev (0,91) y Liquid d1 (0,93): el modelo sacrifica capacidad general por especializacion.
- Solo soporta ingles y coreano; no se declara castellano ni otros idiomas.
- El modelo base esta fijado a la revision `15852e8`; usar otra revision puede alterar el comportamiento.
- `inference: false` en la model card: no se sirve por la Inference API de Hugging Face; requiere despliegue propio.
- No se detallan sesgos conocidos, riesgo de alucinacion ni limites de contexto en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- El adaptador depende de transformers >= 5.17 y peft; versiones anteriores pueden no cargarlo.
- El modelo devuelve probabilidades, no decisiones deterministas; en produccion debe acompanarse de umbrales y validacion.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/Steerix-org/robo-jev-2b-lora
- Modelo fusionado: https://huggingface.co/Steerix-org/robo-jev-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- OpenRouter Decisions API: https://openrouter.ai/models?output_modalities=decisions
- Benchmark robo-jev: https://robo-jev.dev (citado en la model card)
