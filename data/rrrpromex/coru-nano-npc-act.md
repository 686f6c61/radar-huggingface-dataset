# rrrpromex/CORU-NANO-NPC-ACT

## Resumen

CORU-NANO-NPC-ACT es una suite modular de inteligencia artificial para agentes no jugadores (NPC) y simulaciones de mundo vivo, desarrollada por RRR PRO MEX. A diferencia de los modelos de lenguaje generativo al uso, no se trata de un unico transformer de gran tamano, sino de diez submodelos especializados e interconectados que suman 55.305.471 parametros en total (unos 105,49 MB en FP16). Cada modulo cubre una funcion concreta del comportamiento de un NPC: emociones, locomocion, combate, navegacion espacial, adaptacion al terreno, sincronizacion de multitudes, reputacion social, direccion de mundo, control de trauma y voz, y generacion de narrativa y rumores.

El objetivo declarado es ejecutar toda la logica de comportamiento de forma completamente offline en el propio dispositivo, incluyendo moviles y CPUs de gama baja, a 60 FPS y con menos de 1 ms por agente activo. Esto lo diferencia de los LLM alojados en la nube, que requieren servidor, API y conectividad. La suite se presenta como agnostica al motor grafico y facil de integrar en Godot, Unity, Unreal Engine, C#, C++ o Python.

La relevancia actual del proyecto radica en su propuesta de "IA de mundo vivo" de bajo coste computacional y sin dependencia de red, un nicho poco cubierto por los modelos generativos convencionales. No obstante, la informacion publica disponible es limitada: la model card describe la estructura y el proposito de cada modulo, pero no detalla la arquitectura interna de las redes, la composicion exacta de los datasets ni resultados de evaluacion. El repositorio registra cero descargas y cero likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (suite de 10 submodelos neuronales especializados; tipo de red no especificado) |
| Parametros totales | 55.305.471 (10 modulos, de 1.059.480 a 10.125.506 por modulo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (vectores de observacion local de 64 dimensiones por agente) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16, ~105,49 MB en total) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (la model card indica pesos FP16; no se especifica safetensors, GGUF ni otro formato) |

## Arquitectura y entrenamiento

La suite se organiza en diez modulos con escalado progresivo de parametros y de datos de entrenamiento. Cada NPC o criatura construye un vector de observacion local normalizado de 64 dimensiones (distancia al jugador, velocidad, vehiculos cercanos, clima, salud, zona de herida e historial social) y ejecuta un pase forward ligero a traves del pipeline conectado. La model card describe el encadenamiento de los modulos (por ejemplo, ACT-1 de emocion y psique alimenta a ACT-2 de accion y movimiento), pero no especifica el tipo de red de cada submodelo (MLP, transformer pequeno, red recurrente u otra), ni el mecanismo exacto de interconexion.

En cuanto al entrenamiento, la model card indica que cada subcarpeta se entrena con datos de simulacion de comportamiento especializados, con un total acumulado de mas de 5.500 millones de tokens repartidos entre los diez modulos (desde 100 millones de tokens para ACT-1 hasta 1.000 millones para ACT-10). No se detalla la composicion de los datasets, si hubo RLHF, DPO u otras tecnicas de alineacion, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La etiqueta de pipeline es reinforcement-learning y el modelo base declarado es el propio repositorio (finetune de si mismo).

## Capacidades

- Emocion, intencion y psique (ACT-1): modela miedo, ira, curiosidad, lealtad y reaccion emocional inmediata.
- Accion y locomocion (ACT-2): estados de reposo, caminar, esprintar, huir, interactuar y estado de animo de animacion.
- Estrategia de combate (ACT-3): flanqueo tactico, evaluacion de amenazas y esquiva de patrones de ataque.
- Navegacion espacial y evitacion (ACT-4): navegacion de obstaculos y reflejos de esquiva ante vehiculos en movimiento.
- Cinematica y adaptacion al bioma (ACT-5): respuesta fisica a peso y velocidad, y adaptacion a terreno y clima.
- Sincronizacion de multitudes y manadas (ACT-6): propagacion de panico grupal, pastoreo animal y separacion de espacio personal.
- Reputacion y memoria social (ACT-7): seguimiento de confianza y rencor a largo plazo y senales de advertencia entre especies.
- Direccion de mundo y persecucion (ACT-8): flujo de trafico, coordinacion de escuadrones, escalada y equilibrio del ecosistema.
- Trauma, mirada y voz (ACT-9): comportamiento de lesion en seis zonas, cojera, direccion de la mirada y modulacion de voz/DSP.
- Narrativa y rumores (ACT-10): ganchos de misiones dinamicos, rumores callejeros, giros argumentales y ritmo de la economia del mundo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como tal; el pipeline encadena modulos, pero no se documenta razonamiento multi-paso generico.
- Capacidades multilingues: no disponible.
- Capacidades especiales: inferencia 100 % offline, sin servidor ni API, orientada a 60 FPS y menos de 1 ms por agente activo.

## Casos de uso

- NPC de mundo abierto con emociones y rutinas: usar ACT-1 y ACT-2 para que los aldeanos reaccionen emocionalmente al jugador y alternen reposo, caminata, huida e interaccion sin guion fijo, aprovechando el bajo coste por agente.
- Combate tactico en tiempo real: combinar ACT-3 y ACT-4 para que los enemigos flanqueen, evalúen amenazas y esquiven vehiculos u obstaculos durante persecuciones, manteniendo 60 FPS en CPU.
- Simulacion de multitudes y panico: emplear ACT-6 para propagar panico en una plaza o mercado y gestionar el pastoreo de animales, con separacion de espacio personal entre agentes.
- Sistemas de reputacion y memoria social: usar ACT-7 para que los NPC recuerden agravios y favores a largo plazo y emitan senales de advertencia entre especies, util en juegos de rol y simulaciones de asentamientos.
- Direccion de trafico y escuadrones: aplicar ACT-8 para regular el flujo de vehiculos, coordinar escuadrones enemigos y equilibrar el ecosistema de fauna en un mapa persistente.
- Respuesta a heridas y voz dinamica: integrar ACT-9 para que los personajes cojeen segun la zona de lesion, dirijan la mirada y modulen la voz mediante DSP, mejorando la credibilidad del dano.
- Narrativa emergente y rumores: usar ACT-10 para generar ganchos de mision, rumores callejeros y giros argumentales que den cohesion a la economia y la trama del mundo.
- Integracion en moviles y dispositivos de gama baja: desplegar la suite completa en telefonos o CPUs integradas gracias a los ~105 MB de pesos FP16 y a la ausencia de dependencia de red, por ejemplo en experiencias interactivas offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente declara objetivos de rendimiento: 60 FPS y menos de 1 ms por agente activo en movil y CPU, sin cifras de evaluacion comparativa (MMLU, HumanEval, GSM8K ni metricas propias de simulacion).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma desglosada; los pesos FP16 combinados ocupan ~105,49 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no se especifican modelos concretos; el objetivo declarado es CPU, GPU integradas y moviles.
- Cabe en GPU de consumo: si, segun la model card, esta disenado para hardware de gama baja, incluidos moviles y CPUs estandar.
- Opciones de despliegue: no se documentan frameworks concretos (vLLM, llama.cpp, Ollama, TGI); la integracion se plantea via Godot, Unity, Unreal Engine, C#, C++ o Python.
- Latencia y throughput: objetivo declarado de menos de 1 ms por agente activo y 60 FPS; no hay mediciones independientes publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (suites de IA para NPC offline) ni datos de rendimiento que permitan una comparacion rigurosa con alternativas.

## Limitaciones y advertencias

- Ausencia de datos de evaluacion: no hay benchmarks publicados que respalden los objetivos de rendimiento declarados (60 FPS, menos de 1 ms por agente).
- Documentacion tecnica incompleta: no se especifica la arquitectura interna de los submodelos, el formato de pesos ni el mecanismo exacto de interconexion del pipeline.
- Idiomas no declarados: no se indica soporte linguistico, lo que limita su uso en aplicaciones de dialogo multilingue.
- Riesgo de comportamiento emergente no verificado: al tratarse de un modelo de simulacion sin evaluacion publica, el comportamiento en produccion (por ejemplo, respuestas de panico o reputacion) no esta validado de forma independiente.
- Sesgos: no disponible; no se documentan sesgos conocidos ni procesos de alineacion.
- Riesgo de alucinacion: no disponible; al no ser un modelo generativo de texto convencional, el concepto no aplica del mismo modo, pero la generacion de narrativa (ACT-10) podria producir contenido incoherente sin validacion.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene revisar las condiciones del proyecto y la ausencia de garantias propias de la licencia.
- Madurez del proyecto: cero descargas y cero likes en Hugging Face, lo que sugiere un proyecto muy reciente o poco adoptado; conviene validar su estabilidad antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/rrrpromex/CORU-NANO-NPC-ACT
- Repositorio GitHub (referenciado en la model card): https://github.com/rrrpro-ai/CORU-10M-ACT
- Imagen del proyecto: https://raw.githubusercontent.com/rrrpro-ai/CORU-10M-ACT/main/assets/coru-nano-npc-act.webp
- LinkedIn del autor: https://www.linkedin.com/in/rrrpromex
- Patreon del autor: https://www.patreon.com/cw/RRRPROMEX
