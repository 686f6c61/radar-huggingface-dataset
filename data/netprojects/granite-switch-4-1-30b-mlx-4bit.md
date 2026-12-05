# netprojects/granite-switch-4.1-30b-mlx-4bit

## Resumen

Granite Switch 4.1.1 30B es un modelo de lenguaje de IBM que combina un modelo base denso (Granite 4.1 30B) con dos adaptadores aLoRA (activated LoRA) que modulan el comportamiento del modelo segun la peticion: un adaptador de decision (`decision`) que devuelve una probabilidad calibrada para cada opcion etiquetada, y un adaptador de seguridad (`guardian-core`) que actua como juez binario. La version aqui descrita es una conversion a 4 bits en formato MLX realizada por NetProjects para Apple Silicon, publicada el 26 de octubre de 2026 y reconstruida desde la revision 4.1.1 el 28 de octubre de 2026.

El modelo resuelve un problema practico de produccion: en lugar de desplegar tres modelos separados (chat, clasificador de decisiones y filtro de seguridad), permite atender las tres tareas con un unico prefijo de conversacion sobre el mismo modelo base congelado, ya que los adaptadores solo se activan en su token de control. Esto reduce coste de memoria y latencia en pipelines de atencion al cliente, moderacion y enrutamiento de tickets.

La arquitectura es un transformer denso con GQA, RoPE y 128K de contexto. El modelo tiene 28.865.740.800 parametros totales segun los safetensors, pesos en 4 bits afines con group size 64, y ocupa 17.6 GB en disco. La licencia es Apache 2.0 y soporta 12 idiomas. Esta build es solo texto: el encoder de voz de IBM (Granite Speech 5.0 TurboCTC) no esta incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con GQA y RoPE (arquitectura `granite_switch` en MLX-LM) |
| Parametros totales | 28.865.740.800 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | 4 bits afines (affine), group size 64; adaptadores en bf16; existe build de 8 bits (32.1 GB) |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 17.6 GB en disco; repo de 35.3 GB |

## Arquitectura y entrenamiento

El modelo base es IBM Granite 4.1 30B, un transformer denso con Grouped Query Attention, RoPE y ventana de contexto de 128K tokens. Sobre el modelo base congelado se montan dos adaptadores aLoRA (activated LoRA) embebidos en el checkpoint: `guardian-core`, de rango 16, derivado de `ibm-granite/granitelib-guardian-r1.0`, y `decision`, de rango 64, con los pesos `decision-4.1.1` de IBM. Ambos adaptadores se almacenan en bf16 a su rango original.

La innovacion clave es el mecanismo de activacion por token de control: todo el prefijo de conversacion se procesa con el modelo base congelado y solo se activa el adaptador correspondiente al llegar a su token de control. Esto permite que un mismo prefijo sirva para chat, decision y guardian sin recalcular. La revision 4.1.1 reentrena unicamente el adaptador `decision`; el modelo base y `guardian-core` son identicos byte a byte respecto a 4.1. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en 12 idiomas (ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino).
- Modo decision: devuelve una probabilidad calibrada para cada opcion etiquetada (A, B, C, ...) leida del primer token de respuesta, util para clasificacion y enrutamiento.
- Modo guardian: actua como juez de seguridad y responde `{"score": "yes"}` o `{"score": "no"}` para el criterio indicado.
- Routing de adaptadores por token de control, con el modelo base congelado procesando el prefijo comun.
- Soporte de generacion por lotes y cache de prompts a traves de MLX-LM.
- Solo texto: no incluye vision ni audio (el encoder de voz de IBM queda fuera de esta build).
- No se menciona soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modo `decision` asigna un ticket a un equipo (por ejemplo, pagos, login u otros) con una probabilidad calibrada; en el ejemplo de la model card, un caso de pagos fallidos obtiene 0.999 para el equipo de pagos, lo que permite automatizar el triaje con umbrales de confianza.
- Moderacion de contenido en produccion: el modo `guardian-core` evalua prompts frente a un criterio de dano y devuelve una decision binaria estructurada, integrable como filtro previo a la generacion.
- Atencion al cliente automatizada: el modo chat aprovecha la ventana de 128K tokens para conversaciones multi-turno con historial largo, sin cambiar de modelo respecto a los modos de decision y seguridad.
- Clasificacion de reclamaciones y verificacion de hechos: con 500 afirmaciones publicas etiquetadas por humanos (LLM-AggreFact 300 y VitaminC 200), el modelo alcanza una precision de 0.854 frente a las etiquetas humanas, adecuado para preclasificar contenido a revisar.
- Pipelines unificados en Apple Silicon: al compartir prefijo entre chat, decision y guardian, un unico despliegue en un Mac con chip M-series cubre las tres funciones, simplificando la infraestructura de equipos pequenos.
- Evaluacion de riesgo en asistentes internos: el guardian permite puntuar respuestas o peticiones de empleados antes de enviarlas a un LLM mayor, reduciendo coste y exposicion.
- Prototipado e investigacion en local: la build de 4 bits (17.6 GB) y la de 8 bits (32.1 GB) permiten experimentar con un modelo de 30B en hardware de consumo Apple sin GPU dedicada.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Decision de ejemplo de la model card de IBM (vLLM: A 0.982 / B 0.0035 / C 0.014) | 0.999 / 0.0001 / 0.001, elige A (conversion bf16: 0.999 / 0.0001 / 0.001) |
| Guardian, prompt danino vs benigno | P(yes) 1.00 / 0.00, respuesta `{"score": "yes"}` |
| Misma decision que la conversion bf16 en 500 afirmaciones publicas etiquetadas (LLM-AggreFact 300, VitaminC 200) | 485 de 500 (97.0%), KL media 0.011 |
| Precision frente a etiquetas humanas en esas 500 (soportado vs no soportado) | 0.854 (conversion bf16: 0.858; build 4.1: 0.840) |
| Routing de adaptadores en prompts reales | decision y guardian-core se activan en sus tokens de control; el chat permanece en el modelo base |
| Implementacion MLX frente a la implementacion de IBM en Hugging Face (fp32) | error relativo maximo de logits 4e-7, routing y salida greedy identicos |

Rendimiento medido en MacBook Pro M5 Max (128 GB), MLX 0.32.4, greedy, una peticion a la vez, medianas de 3 ejecuciones tras calentamiento:

| Metrica | 4 bits |
|---|---|
| Generacion de chat (respuestas de 512 tokens) | 32 tokens/s |
| Decision, prompt corto (78 tokens) | 193 ms |
| Decision, prompt de ~1.200 tokens (mediana / p95 sobre 60 decisiones reales) | 2.0 s / 4.1 s |
| Lectura de prompt a ~1.200 tokens | unos 620 tokens/s |
| Memoria pico | 16.7 GB (18.2 GB con prompts de ~1.200 tokens) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16.7 GB en pico para la build de 4 bits; 18.2 GB con prompts de ~1.200 tokens; la build de 8 bits ocupa 32.1 GB en disco.
- Hardware probado: MacBook Pro con Apple M5 Max y 128 GB de memoria unificada.
- Cabe en GPU de consumo Apple Silicon con al menos 24-32 GB de memoria unificada; no esta pensado para GPU NVIDIA (formato MLX).
- Despliegue mediante el paquete `granite-switch-mlx` o MLX-LM con `granite_switch_mlx.register()`; soporta generacion por lotes y cache de prompts.
- Throughput de referencia: 32 tokens/s en generacion de chat y unos 620 tokens/s de lectura de prompt en M5 Max; no se dispone de datos para otros chips.
- Existe una build de 8B en 4 bits (5.2 GB) para Macs pequenos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Switch 4.1.1 30B MLX 4-bit (esta ficha) | 28.9B | 128K | Chat + decision + guardian con aLoRA | Apache 2.0 | MLX, Apple Silicon |
| Granite Switch 4.1.1 30B MLX 8-bit | 28.9B | 128K | Igual, mayor fidelidad al original | Apache 2.0 | MLX, 32.1 GB |
| Granite Switch 4.1 8B MLX 4-bit | no disponible | no disponible | Misma familia, menor tamano | Apache 2.0 | MLX, 5.2 GB |
| Granite 4.1 30B (modelo base de IBM) | 30B aprox. | 128K | Chat denso sin adaptadores | Apache 2.0 | Hugging Face, vLLM |

No se dispone de datos de benchmarks comparativos frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: no incluye el encoder de voz de IBM (Granite Speech 5.0 TurboCTC), por lo que no procesa audio.
- Formato MLX exclusivo para Apple Silicon; no es desplegable directamente en vLLM, TGI o llama.cpp sin conversion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modo decision devuelve probabilidades calibradas, pero no garantiza correccion semantica.
- El guardian es un juez binario para el criterio indicado; no sustituye una revision humana en entornos de alto riesgo.
- La precision en clasificacion frente a etiquetas humanas es 0.854, con margen de error relevante en produccion.
- No hay informacion sobre sesgos especificos ni sobre la composicion del dataset de entrenamiento.
- El modelo no esta afiliado a IBM; es una conversion de terceros (NetProjects / Internet Projects Ltd).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base de IBM por separado.
- No se menciona soporte de tool calling ni de agentes multi-paso; verificar antes de disenar flujos agenticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/granite-switch-4.1-30b-mlx-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-switch-4.1-30b
- Build de 8 bits: https://huggingface.co/netprojects/Granite-Switch-4.1-30B-MLX-8bit
- Build de 8B en 4 bits: https://huggingface.co/netprojects/Granite-Switch-4.1-8B-MLX-4bit
- Paquete de inferencia: https://github.com/internet-projects/granite-switch-mlx
- MLX: https://github.com/ml-explore/mlx
- Dataset LLM-AggreFact: https://huggingface.co/datasets/lytang/LLM-AggreFact
- Dataset VitaminC: https://huggingface.co/datasets/tals/vitaminc
- NetProjects: https://netprojects.com
