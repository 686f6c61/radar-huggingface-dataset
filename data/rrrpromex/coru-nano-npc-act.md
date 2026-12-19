# rrrpromex/CORU-NANO-NPC-ACT

## Resumen

CORU-NANO-NPC-ACT es una suite modular de IA de comportamiento y accion autonoma para videojuegos de mundo abierto, simulaciones de mundo vivo y experiencias interactivas, desarrollada por RRR PRO MEX. A diferencia de los LLM de generacion de texto alojados en la nube, esta disenada para ejecutarse en local, sin servidor, API ni conexion a internet, sobre moviles, portatiles y CPU o GPU integradas.

La suite se compone de 10 modulos neuronales especializados e interconectados (CORU-NANO-NPC-ACT1 a CORU-NANO-NPC-ACT10) que suman 55.305.471 parametros en total, aproximadamente 105,5 MB en pesos FP16 combinados. Cada modulo cubre una funcion concreta del comportamiento de PNJ y del mundo: emocion e intencion, locomocion, estrategia de combate, enrutado espacial, cinematica y biomas, sincronizacion de multitudes y manadas, reputacion y memoria social, direccion de mundo y persecucion, control de trauma, mirada y voz, y narrador psicologico con red de rumores y economia.

Su relevancia actual radica en que propone un enfoque alternativo a los LLM monoliticos para IA de personajes no jugadores: modulos pequenos (de 1,06 M a 10,13 M de parametros) entrenados con datos de simulacion conductual y escalados progresivamente con mas de 5.500 millones de tokens de entrenamiento en total, pensados para integrarse en motores como Godot 4 o via Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modular: 10 submodelos neuronales especializados (arquitectura interna no disponible) |
| Parametros totales | 55.305.471 (suma de los 10 modulos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos FP16 y configuraciones JSON (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La suite divide la inteligencia de mundo vivo en 10 modulos independientes que pueden usarse por separado o conectarse en un unico cerebro de PNJ y mundo. El reparto de parametros y datos de entrenamiento es el siguiente, segun la model card: ACT-1 (1.059.480 parametros, 100 M tokens), ACT-2 (2.003.997, 200 M), ACT-3 (3.116.500, 300 M), ACT-4 (3.987.290, 400 M), ACT-5 (5.079.198, 500 M), ACT-6 (5.979.312, 600 M), ACT-7 (6.963.799, 700 M), ACT-8 (8.003.863, 800 M), ACT-9 (8.986.526, 900 M) y ACT-10 (10.125.506, 1.000 M), lo que suma mas de 5.500 millones de tokens de entrenamiento. El pipeline declarado es reinforcement-learning, con etiquetas de reinforcement-learning y autonomous-agents.

La model card no detalla el tipo de red interna de cada modulo (transformer, MLP, red recurrente u otra), ni la composicion exacta de los datasets, ni si se emplearon tecnicas como RLHF, DPO o aprendizaje por refuerzo con recompensa concreta. Tampoco se documenta el mecanismo de conexion entre modulos ni las innovaciones tecnicas a nivel de atencion o decodificacion. Lo que si se indica es que cada modulo se entrena con datos especializados de simulacion conductual y que el conjunto esta pensado para inferencia completamente offline en hardware local, incluidos moviles y CPU.

## Capacidades

- Generacion de comportamiento de PNJ: emociones (miedo, ira, curiosidad, lealtad), intencion y reaccion emocional inmediata (ACT-1).
- Locomocion y accion basica: idle, caminar, esprintar, huir, interactuar y estado de animo de animacion (ACT-2).
- Estrategia de combate: flanqueo tactico, evaluacion de amenazas y esquiva de patrones de ataque (ACT-3).
- Enrutado espacial: navegacion de obstaculos y reflejos de esquiva ante vehiculos en movimiento (ACT-4).
- Cinematica y adaptacion a biomas: respuesta fisica a peso y velocidad, adaptacion a terreno y clima (ACT-5).
- Sincronizacion de multitudes y manadas: propagacion de panico grupal, pastoreo de animales y separacion de espacio personal (ACT-6).
- Memoria social: seguimiento de confianza y rencor a largo plazo y senales de aviso entre especies (ACT-7).
- Direccion de mundo: flujo de trafico, coordinacion de escuadrones, escalado de tension y equilibrio del ecosistema (ACT-8).
- Control de trauma, mirada y voz: comportamiento de lesion por zonas, cojera, direccion de la mirada y modulacion de voz/DSP (ACT-9).
- Narrador y red de rumores: ganchos de mision dinamicos, rumores callejeros, giros argumentales y ritmo de la economia del mundo (ACT-10).
- Ejecucion 100% offline en local, sin servidor, API ni internet.
- Uso individual de modulos o conexion de los 10 en un pipeline unificado.
- Implementaciones de referencia para Godot 4 y Python; pesos FP16 y JSON portables a otros motores.

## Casos de uso

- Simulacion de ciudades vivas en mundo abierto: conectar ACT-1, ACT-2, ACT-6 y ACT-7 permite que los habitantes reaccionen emocionalmente, se desplacen, propaguen panico en multitudes y recuerden agravios, todo en local y sin coste de API, lo que hace viable poblar escenas con decenas de PNJ en movil.
- Combate de enemigos con IA tactica: ACT-3 y ACT-4 aportan flanqueo, evaluacion de amenazas y esquiva de obstaculos y vehiculos, adecuado para juegos de accion donde los enemigos deben coordinarse sin un servidor central.
- Simulacion de ecosistemas y fauna: ACT-6 y ACT-8 gestionan manadas, pastoreo, equilibrio de ecosistema y coordinacion de escuadrones, util en juegos de supervivencia o simuladores de naturaleza.
- Sistemas de reputacion y facciones: ACT-7 mantiene confianza y rencor a largo plazo y senales entre especies, lo que permite relaciones persistentes entre PNJ y jugador sin almacenar estado en la nube.
- Narrativa emergente y misiones dinamicas: ACT-10 genera ganchos de mision, rumores y giros, y ACT-1 aporta la carga emocional, util para juegos narrativos con contenido procedural.
- Control de heridas y expresividad: ACT-9 modela lesiones por zonas, cojera, mirada y modulacion de voz, aplicable a juegos de sigilo, terror o simulacion de combate donde el estado fisico del PNJ debe ser legible.
- Prototipado en Godot 4 y Python: las implementaciones de referencia y los pesos FP16 con JSON permiten integrar la suite en prototipos rapidos y portarla despues a otros motores.
- IA de trafico y persecuciones: ACT-4 y ACT-8 cubren flujo de trafico, esquiva de vehiculos y direccion de persecucion, adecuado para juegos urbanos o de conduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los pesos FP16 combinados ocupan aproximadamente 105,5 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no se especifican modelos concretos; el autor indica como objetivo moviles, portatiles, CPU y GPU integradas.
- Cabe en GPU de consumo: si, dado que el conjunto completo en FP16 ronda los 105,5 MB y cada modulo individual va de aproximadamente 2,02 MB (ACT-1) a 19,31 MB (ACT-10).
- Opciones de despliegue: implementaciones de referencia para Godot 4 y Python; los pesos FP16 y las configuraciones JSON son portables a otros motores. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales de la propia suite:

| Aspecto | CORU-NANO-NPC-ACT | LLM monolitico en la nube (referencia generica) |
|---|---|---|
| Parametros | 55,3 M en 10 modulos | No disponible |
| Ejecucion | 100% offline, en local | Requiere servidor/API |
| Hardware objetivo | Moviles, CPU, GPU integradas | GPU de datacenter o consumo alto |
| Licencia | Apache 2.0 | No disponible |
| Enfoque | Comportamiento de PNJ y simulacion | Generacion de texto general |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, composicion de datos ni evaluaciones de seguridad.
- No hay benchmarks publicados, por lo que el rendimiento real frente a alternativas no puede verificarse.
- No se especifica la arquitectura interna de los modulos ni la longitud de contexto, lo que dificulta evaluar su comportamiento en secuencias largas.
- Los idiomas soportados no estan disponibles; no se garantiza cobertura multilingue.
- La licencia Apache 2.0 permite uso comercial con atribucion, pero no se detallan restricciones adicionales del autor.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el repositorio se creo y actualizo el mismo dia (2026-12-12), por lo que no hay evidencia de uso en produccion ni de mantenimiento continuado.
- El pipeline declarado es reinforcement-learning, no generacion de texto; no debe asumirse que el modelo responda a prompts de lenguaje natural.
- La integracion entre los 10 modulos no esta documentada en detalle; el rendimiento del pipeline completo frente al uso aislado de modulos no es verificable.

## Enlaces

- Hugging Face: https://huggingface.co/rrrpromex/CORU-NANO-NPC-ACT
- Repositorio de assets en GitHub: https://github.com/rrrpro-ai/CORU-10M-ACT
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- LinkedIn del autor: https://www.linkedin.com/in/rrrpromex
- Patreon del autor: https://www.patreon.com/cw/RRRPROMEX
