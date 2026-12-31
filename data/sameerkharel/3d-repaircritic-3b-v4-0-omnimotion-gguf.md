# sameerkharel/3D-RepairCritic-3B-v4.0-OmniMotion-GGUF

## Resumen

3D-RepairCritic-3B-v4.0-OmniMotion-GGUF es una cuantizacion GGUF del modelo multimodal 3D-RepairCritic-3B-v4.0-OmniMotion, desarrollado por sameerkharel y construido sobre Qwen2.5-VL-3B-Instruct. Su funcion concreta es actuar como critico visual (vision-RLVR) de escenas 3D, desorden de DAG, fisica de telas y animacion de personajes riggeados para Blender 5.2 y bucles agente de modelado 3D. El problema que resuelve es la deteccion automatica de defectos geometricos y de animacion sin depender de GPU: el propio autor documenta una evaluacion con `-ngl 0` y 0,0 GB de VRAM en una CPU Ryzen 5 3600.

Se distribuye en dos ficheros: el modelo cuantizado `Q4_K_M` (1,8 GB) y un proyector multimodal `F16-mmproj` (1,3 GB), con un total de 3.085.938.688 parametros de pesos en el repositorio (3,3 GB). Su relevancia actual reside en que es un ejemplo de pipeline completo de vision-RLVR (SFT con Unsloth + GSPO multimodal 50/50) que cubre nueve clases de defecto, incluidas cuatro clases nuevas de animacion de personaje, y se integra con un servidor MCP en el stack ZeroLoop-3D-MCP v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivada de Qwen2.5-VL-3B-Instruct) con codificador visual y cuantizacion GGUF |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion documentada con `-c 4096` en llama-server) |
| Tipos de cuantizacion | `Q4_K_M` (modelo) + `F16-mmproj` (proyector multimodal) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); ficheros `Qwen2.5-VL-3B-v4-OmniMotion.Q4_K_M.gguf` y `Qwen2.5-VL-3B-v4-OmniMotion.F16-mmproj.gguf` |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, una arquitectura transformer multimodal que combina un codificador de vision con un modelo de lenguaje de 3B parametros. Sobre esa base, el autor aplica un ajuste supervisado con Unsloth SFT y posteriormente un entrenamiento GSPO multimodal en proporcion 50/50, orientado a tareas de vision-RLVR sobre el dataset `sameerkharel/3D-RepairCritic-OmniMotion-v4-Dataset`. La salida se exporta a GGUF para llama.cpp, separando el modelo cuantizado `Q4_K_M` del proyector visual en `F16`.

La innovacion destacable no esta en la arquitectura base sino en la especializacion: el modelo emite veredictos por clase de defecto sobre hojas de contacto etiquetadas de 864x576, con telemetria adicional como `tilt_deg` para la clase `structure.part_rotation`. La model card subraya que la decodificacion debe fijarse con `temperature: 0.0`, `repeat_penalty: 1.0` y `max_tokens: 640`, porque los GGUF de Qwen2.5-VL aplican por defecto `penalty_repeat=1.05`, lo que suprime la salida `"false"` en escenas limpias.

## Capacidades

- Analisis multimodal imagen-texto: interpreta hojas de contacto etiquetadas (864x576, formato 3x2) de escenas 3D.
- Deteccion de defectos estructurales y fisicos en cinco clases: `structure.floating_object`, `structure.mesh_interpenetration`, `structure.part_rotation` (con telemetria `tilt_deg`), `structure.detached_part` y `physics.cloth_instability`.
- Deteccion de defectos de animacion de personaje riggeado en cuatro clases: `character.foot_hover_or_slide`, `character.wall_or_prop_clipping`, `character.hand_contact_miss` y `character.joint_pop_or_rom_break`.
- Identificacion de conjuntos de defectos multiples simultaneos (1 a 3 bugs por escena segun el benchmark del autor).
- Veredicto de escena limpia con tasa de falsos positivos nula en la evaluacion declarada.
- Integracion como critico dentro de bucles agente de modelado 3D mediante MCP (ZeroLoop-3D-MCP v1.0).
- Inferencia pura en CPU con llama-server (`-ngl 0`).
- Capacidades conversacionales heredadas del base Qwen2.5-VL-3B-Instruct (etiqueta `conversational`, pipeline `image-text-to-text`); los idiomas concretos no estan disponibles.

## Casos de uso

- Control de calidad automatizado en pipelines de Blender 5.2: el modelo recibe hojas de contacto renderizadas de la escena y devuelve el conjunto exacto de defectos detectados, lo que permite bloquear la exportacion antes de un render final.
- Bucle de reparacion agente con MCP: integrado en ZeroLoop-3D-MCP v1.0 como nodo critico que evalúa cada iteracion del agente y guia la siguiente accion de reparacion sobre la DAG de la escena.
- Validacion de fisica de telas: detecta `physics.cloth_instability` en simulaciones antes de hornear la animacion, evitando artefactos en shots de vestuario.
- Revision de animacion de personajes riggeados: comprueba deslizamiento de pies, clipping con paredes y props, fallos de contacto de mano y roturas de rango articular (ROM) en clips de 1 a 3 personajes.
- Deteccion de desorden y colisiones en escenas densas: evalua escenas con 6 a 11 props en DAG y senala interpenetraciones, objetos flotantes y piezas desacopladas.
- Evaluacion de datasets de sintesis 3D: se puede usar como filtro para puntuar y depurar generaciones de un pipeline procedural antes de incorporarlas a un dataset de entrenamiento.
- Despliegue en estaciones sin GPU: al ejecutarse con 0,0 GB de VRAM en CPU, encaja en granjas de render o equipos de artista que solo disponen de CPU y quieren una revision automatica integrada en el add-on o CLI.

## Benchmarks y rendimiento

Evaluacion declarada por el autor con `n = 40` escenas OmniMotion reservadas (6-11 props en DAG, telas, 1-3 bugs simultaneos y 4 clases de defecto de personaje riggeado), en CPU Ryzen 5 3600 con `-ngl 0`:

| Metrica | 3D-RepairCritic-2B-RSI (CPU) | 3D-RepairCritic-3B-v4.0-OmniMotion (CPU) |
|---|---|---|
| Macro-F1 global (n = 40) | 49,1 % | 98,0 % |
| Coincidencia exacta del conjunto de defectos | 40,0 % (16/40) | 95,0 % (38/40) |
| Falsos positivos en escena limpia | 45,0 % | 0,0 % (0/20) |
| Subconjunto de personaje riggeado (n = 18, 4 clases nuevas) | 44,4 % | 100,0 % (18/18) |
| Recall con multiples bugs (todos detectados) | 28,6 % | 85,7 % |
| Held-out `RealMesh+Cloth` (n = 16) | no disponible | 87,5 % Macro-F1 (0,0 % falsos positivos en limpio) |
| Latencia en escena limpia (CPU de 6 nucleos) | no disponible | ~10,8-15,0 s (0,0 GB VRAM) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0,0 GB con `-ngl 0` (ejecucion pura en CPU); los pesos ocupan 1,8 GB (modelo) + 1,3 GB (proyector) en disco.
- GPU recomendadas: no aplica para el modo documentado; el autor no publica mediciones con offload a GPU. Al ser Qwen2.5-VL-3B en Q4_K_M, el modelo entra sobradamente en cualquier consumer GPU con 6 GB o mas si se habilita offload, aunque no hay cifras verificadas en la informacion disponible.
- Cabe en consumer GPU: si, en tarjetas con 6 GB o mas (dato inferido del tamano; sin medicion publicada).
- Opciones de despliegue: llama.cpp / llama-server con `--mmproj`, `-c 4096 -np 1 -t 6 -tb 6 --cache-ram 256`; compatible con endpoints; integracion MCP via ZeroLoop-3D-MCP v1.0. No se documenta soporte concreto de vLLM, Ollama o TGI.
- Latencia y throughput estimados: ~10,8-15,0 s por escena limpia en CPU de 6 nucleos (Ryzen 5 3600), un unico slot (`-np 1`); no se publica throughput en tokens por segundo.
- Configuracion de inferencia obligatoria segun el autor: `temperature: 0.0`, `repeat_penalty: 1.0`, `max_tokens: 640`, hojas de contacto de 864x576 sin reescalado por debajo de ese tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3D-RepairCritic-3B-v4.0-OmniMotion (este) | 3,086 M | 4096 | Macro-F1 98,0 % en n = 40 escenas OmniMotion (CPU) | Apache-2.0 | GGUF en Hugging Face |
| 3D-RepairCritic-2B-RSI | no disponible | no disponible | Macro-F1 49,1 %, exact match 40,0 % (n = 40) | no disponible | citado por el autor |
| Qwen2.5-VL-3B-Instruct (base) | 3B | no disponible en la informacion | no disponible; no especializado en QA de defectos 3D | Apache-2.0 | Hugging Face |
| Otros criticos 3D especializados | no disponible | no disponible | no disponible | no disponible | no disponible |

El dato comparativo solido es la mejora frente a la version 2B-RSI del mismo autor, que pasa de 49,1 % a 98,0 % de Macro-F1 en el mismo conjunto y misma configuracion de CPU. Frente al modelo base Qwen2.5-VL-3B-Instruct no hay comparacion publicada, y se desconoce si el base obtiene resultados cercanos en estas clases de defecto.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta entrenado para un conjunto taxonomico cerrado de nueve clases de defecto; no es un asistente general de escenas 3D ni un evaluador de estetica o composicion.
- Sensibilidad a la configuracion de decodificacion: con los valores por defecto (`penalty_repeat=1.05`) se suprimen los veredictos `"false"`, con el consiguiente riesgo de falsos positivos en escenas limpias.
- Requisitos de entrada: las hojas de contacto deben ser de 864x576 o superiores y sin reescalado; un formato distinto invalida las metricas declaradas.
- Riesgo de alucinacion en escenas fuera de distribucion: la evaluacion se limita a 40 escenas held-out del propio dataset OmniMotion y a 16 muestras `RealMesh+Cloth`; la generalizacion a mallas reales arbitrarias, otra numeracion de props u otros renderizadores no esta medida.
- La tasa de 100 % en el subconjunto de personaje riggeado procede de solo 18 muestras, por lo que el intervalo de confianza es amplio.
- Idiomas: no se declaran idiomas soportados en la ficha del Hub, por lo que el comportamiento multilingue no se puede garantizar.
- Licencia: Apache-2.0 permite uso comercial, pero la responsabilidad sobre la licencia del modelo base Qwen2.5-VL-3B-Instruct y del dataset de entrenamiento recae en quien despliega.
- Rendimiento en CPU: ~10,8-15,0 s por escena limpia con un unico slot implica que no es adecuado para revision en tiempo real de video o animacion continua sin paralelizacion horizontal.
- El autor recomienda revisar la integracion MCP y el arnes de benchmark en el repositorio GitHub antes de llevarlo a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sameerkharel/3D-RepairCritic-3B-v4.0-OmniMotion-GGUF
- Dataset: https://huggingface.co/datasets/sameerkharel/3D-RepairCritic-OmniMotion-v4-Dataset
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Repositorio ZeroLoop-3D-MCP: https://github.com/sameerkharel/zeroloop-3d-mcp
- Repositorio 3d-repair-critic: https://github.com/sameerkharel/3d-repair-critic
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
