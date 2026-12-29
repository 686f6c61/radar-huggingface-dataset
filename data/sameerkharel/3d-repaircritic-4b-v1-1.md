# sameerkharel/3D-RepairCritic-4B-v1.1

## Resumen

3D-RepairCritic-4B-v1.1 es un modelo multimodal de 4.000 millones de parametros desarrollado por el usuario de Hugging Face sameerkharel, obtenido mediante fine-tuning con LoRA sobre la base unsloth/Qwen3.5-4B. Su proposito es actuar como critico y verificador de escenas 3D, cinematica y fisica: inspecciona una hoja de contactos de 3x2 vistas etiquetadas (V1, V2 en los pasos t0, t50, t100, a 864x576 pixeles) y devuelve JSON estricto con la clasificacion del defecto, las celdas de evidencia, el diagnostico y sugerencias de reparacion.

El modelo responde a un problema concreto de los flujos agenticos 3D: los modelos vision-lenguaje zero-shot alucinan defectos en escenas limpias y pasan por alto errores cinematicos o fisicos ocultos en el estado de reposo (t0), lo que provoca bucles de prueba y error costosos en agentes que controlan Blender mediante MCP. v1.1 esta archiviado y ha sido superado por sameerkharel/3D-RepairCritic-4B-v2.0-GSPO, pero se conserva por reproducibilidad.

Resulta relevante porque demuestra que un modelo pequeno (4B), con LoRA y una taxonomia acotada de ocho clases de defecto, puede reducir las falsas alarmas en escenas limpias del 91,1% (base) al 2,2% en modo solo imagen y al 0,0% en modo telemetria completa, manteniendo JSON valido en el 100% de los casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) derivado de Qwen3.5-4B con adaptador LoRA (PEFT); detalles internos de capas y atencion no disponibles |
| Parametros totales | 4B en el modelo base; numero exacto de parametros del adaptador LoRA no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en repo separado (niveles concretos no disponibles); pesos base en safetensors; libreria peft |
| Idiomas soportados | Ingles (segun metadatos del modelo; la model card solo declara `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT; tamano del repo 1,3 GB); GGUF en sameerkharel/3D-RepairCritic-4B-v1.1-GGUF |
| Pipeline | image-text-to-text |
| Entrada visual | Hoja de contactos 3x2 a 864x576 (vistas V1, V2 x t0, t50, t100) |
| Salida | JSON estricto (`has_defect`, `findings` con `defect_type`, `affected_part`, `evidence_tiles`, `diagnosis`, `repair_hint`) |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-4B, una arquitectura multimodal de tipo vision-lenguaje del linaje Qwen 3.5, y se ajusta con LoRA (PEFT) apoyandose en las utilidades de Unsloth. La innovacion principal no esta en la arquitectura, sino en la formulacion de la tarea: el modelo recibe una hoja de contactos compacta de seis celdas etiquetadas que codifica dos vistas espaciales y tres instantes temporales, lo que permite evaluar tanto defectos estaticos de estructura como defectos cinematicos y fisicos que solo se manifiestan en movimiento (por ejemplo, una puerta que gira sobre un eje incorrecto entre t50 y t100).

El entrenamiento se realizo sobre sameerkharel/3D-RepairCritic-Dataset, descrito como un conjunto de 1.800 escenas con texturas PBR. La evaluacion publicada usa 200 escenas de test no vistas y compara tres modos de uso: solo imagen (sin telemetria), telemetria parcial (solo nombres de piezas) y telemetria completa (modo Blender MCP con BVH y bounding boxes). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO en esta version (la variante v2.0 introduce RLVR con GSPO).

## Capacidades

- Clasificacion de defectos 3D en ocho clases: `structure.floating_object`, `structure.mesh_interpenetration`, `structure.part_rotation`, `structure.detached_part`, `kinematics.reversed_motion`, `kinematics.joint_axis_error`, `kinematics.joint_anchor_offset` y `physics.instability_topple`.
- Modo multi-defecto dificil: la evaluacion reporta el subconjunto "2-Bug Hard Mode" con 86,7% de acierto exacto en modo solo imagen.
- Inspeccion visual de hojas de contactos 3x2 con seguimiento temporal t0, t50, t100.
- Fusion opcional de telemetria de Blender (BVH, bounding boxes, nombres de piezas), que mejora la recuperacion en defectos de interpenetracion de mallas.
- Salida JSON estricta compatible con validacion automatica (100% de JSON valido en los tres modos).
- Integracion como sidecar MCP para agentes que operan Blender: el modelo devuelve diagnostico y sugerencias de reparacion directamente consumibles por otro agente.
- Razonamiento sobre fisica rigida bajo gravedad (Bullet) a partir de la evolucion temporal de las vistas.
- Soporte de tool calling y de agentes multi-paso: no se documenta explicitamente en la model card; la integracion agentica se realiza via el servidor MCP incluido, no mediante herramientas nativas declaradas.
- Capacidades multilingues: solo ingles declarado; no se especifica multicapacidad fuera del ingles.
- Modo de pensamiento (etiquetas think): no documentado en la informacion disponible.

## Casos de uso

- Verificacion previa a la exportacion en Blender MCP: un agente de codigo llama al sidecar antes de cerrar una tarea; si el modelo devuelve `has_defect: false`, el agente evita romper una escena que ya era correcta (las falsas alarmas en escenas limpias son del 0,0% en modo telemetria completa).
- Deteccion de anomalias cinematicas en activos con articulaciones: puertas, drawers y bisagras cuyo eje o anclaje de articulacion esta desplazado, evaluando los pasos t0, t50 y t100 de la hoja de contactos (recuperacion del 100% en `reversed_motion`, `joint_axis_error` y `joint_anchor_offset` con telemetria completa).
- Control de calidad de escenas generadas proceduralmente: en pipelines que sintetizan mobiliario o props de forma masiva, el modelo actua como filtro binario con diagnostico y pista de reparacion, reduciendo el coste de revision manual.
- Triaje en solo imagen para entornos sin acceso al grafo de escena: cuando no se puede exportar telemetria BVH, el modo image-only obtiene un F1 medio de defectos del 89,2% y exactitud exacta del 86,0%.
- Supervisión de simulaciones de fisica: validar que objetos inestables o en voladizo no caigan bajo gravedad entre t0 y t100, util en generacion de escenas para entrenamiento de robots o simulacion.
- Integracion en pruebas automatizadas de activos CAD convertidos a Blender: el JSON estructurado permite escribir aserciones sobre `defect_type` y `affected_part` en pipelines de CI.
- Generacion de datos de entrenamiento para otros modelos de vision 3D: las etiquetas, evidencias y pistas de reparacion sirven como supervision en bucle.

## Benchmarks y rendimiento

Los resultados publicados corresponden a 200 escenas de test no vistas. La tabla siguiente reproduce los datos de la model card comparando el base Qwen3.5-4B, v1.0 (512 px) y v1.1 (actual).

| Benchmark (n = 200 escenas no vistas) | Qwen3.5-4B base | v1.0 | v1.1 (actual) |
|---|---:|---:|---:|
| Modo 1: solo imagen (sin telemetria) | | | |
| JSON valido estricto | 100,0% | 100,0% | 100,0% |
| Defect F1 medio | 12,0% | 59,3% | 89,2% |
| Exact Defect Match | 8,0% | 46,5% | 86,0% |
| 2-Bug Hard Mode exacto | 0,0% | 57,8% | 86,7% |
| Falsas alarmas en escenas limpias (menor es mejor) | 91,1% | 93,3% | 2,2% |
| Modo 2: telemetria parcial (solo nombres de piezas) | | | |
| Defect F1 medio | — | 58,5% | 86,8% |
| Falsas alarmas en escenas limpias | — | 93,3% | 0,0% |
| Modo 3: telemetria completa (Blender MCP) | | | |
| Defect F1 medio | 17,2% | 84,8% | 95,8% |
| Exact Defect Match | 13,5% | 80,5% | 93,5% |
| Exact Defect + Part Match | 10,0% | 77,5% | 92,0% |
| Falsas alarmas en escenas limpias | 88,9% | 37,8% | 0,0% |

Recall por clase de defecto en v1.1:

| Clase de defecto | Recall solo imagen | Recall telemetria completa |
|---|---:|---:|
| `structure.floating_object` | 100,0% | 100,0% |
| `structure.part_rotation` | 100,0% | 100,0% |
| `kinematics.reversed_motion` | 100,0% | 100,0% |
| `kinematics.joint_axis_error` | 100,0% | 100,0% |
| `physics.instability_topple` | 100,0% | 100,0% |
| `kinematics.joint_anchor_offset` | 93,3% | 100,0% |
| `structure.detached_part` | 71,4% | 60,7% |
| `structure.mesh_interpenetration` | 44,0% | 100,0% |

Nota del autor: la recuperacion baja de `mesh_interpenetration` en modo solo imagen se debe a que un objeto plano hundido 5 cm en una mesa puede parecer visualmente un objeto mas corto sin altura de referencia; la telemetria BVH/bbox lo eleva al 100,0%. `structure.detached_part` empeora en modo telemetria completa (60,7% frente a 71,4%), un punto anomalo que conviene tener en cuenta. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no publicada en la model card. Para un modelo de 4B en bfloat16, el orden de magnitud esperado es 8-9 GB de pesos mas overhead de vision y cache KV; en cuantizaciones GGUF de 4 bits el peso se situa en torno a 2,5-3 GB. Estas cifras son estimaciones generales, no datos del autor.
- GPU recomendadas: no especificadas. Por tamano, cabria esperar funcionamiento comodo en GPU consumer de 12-16 GB (por ejemplo, RTX 4090 de 24 GB con amplio margen) y en aceleradores de datacenter como A100 o H100 para despliegues por lotes.
- Cabe en GPU consumer: si, previsiblemente en tarjetas de 12 GB o mas en 4 bits y de 16-24 GB en precision nativa; no hay confirmacion del autor.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio mediante los GGUF del repo sameerkharel/3D-RepairCritic-4B-v1.1-GGUF; en Python con Unsloth (`FastVisionModel.from_pretrained`, con opcion `load_in_4bit`); servidor MCP incluido en el directorio `mcp_server/` del repo v2.0-GSPO. No se menciona soporte explicito de vLLM o TGI.
- Latencia y throughput: no disponibles.
- Requisito de entrada: la imagen debe reescalarse a 864x576 pixeles para respetar el formato de hoja de contactos esperado (segun el ejemplo de codigo de la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3D-RepairCritic-4B-v1.1 | 4B (LoRA sobre Qwen3.5-4B) | No disponible | Critico de escenas 3D y fisica, JSON estricto | Apache 2.0 | HF: safetensors + GGUF; archivado |
| 3D-RepairCritic-4B-v2.0-GSPO | 4B | No disponible | Sucesor: ReplicaCAD, fisica de telas, RLVR con GSPO, 0% falsas alarmas | Apache 2.0 (segun el repo referenciado) | HF: repo activo; incluye `mcp_server/` |
| Qwen3.5-4B (base) | 4B | No disponible | Vision-lenguaje generalista sin especializar | No disponible en la informacion | HF (`unsloth/Qwen3.5-4B`) |
| Otros criticos 3D open-source de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

Frente a la base Qwen3.5-4B, v1.1 mejora el F1 de defectos en modo solo imagen de 12,0% a 89,2% y reduce las falsas alarmas del 91,1% al 2,2%; en modo telemetria completa pasa de 17,2% a 95,8% de F1. La alternativa recomendada por el propio autor es v2.0-GSPO, que supera esta version en clases de defecto cubiertas (incluye mobiliario ReplicaCAD y fisica de telas) y en falsas alarmas.

## Limitaciones y advertencias

- Version archivada: el autor indica que ha sido superada por sameerkharel/3D-RepairCritic-4B-v2.0-GSPO; para nuevos despliegues conviene evaluar la v2.0.
- Taxonomia cerrada: solo cubre ocho clases de defecto. Defectos fuera de esa lista (por ejemplo, errores de materiales, UV, normales o escala) no estan contemplados en la evaluacion publicada.
- Recall bajo en `structure.detached_part`: 71,4% en solo imagen y 60,7% en telemetria completa, por debajo del resto de clases.
- Recall de `structure.mesh_interpenetration` limitado al 44,0% en modo solo imagen sin telemetria; requiere BVH/bbox para alcanzar el 100%.
- Dependencia del formato de entrada: la hoja de contactos debe respetar la disposicion 3x2 (V1, V2 x t0, t50, t100) y la resolucion 864x576; no hay datos sobre robustez ante otras disposiciones.
- Alcance limitado a escenas y activos de tipo mueble/articulado (puertas, cajones, asas, props sobre mesa); la evaluacion no cubre terrenos, personajes ni escenas abiertas.
- Riesgo de alucinacion: aunque las falsas alarmas en escenas limpias se reducen al 2,2% (solo imagen) y 0,0% (telemetria), persiste un 2,2% de falsos positivos en el modo sin telemetria.
- Idioma: solo ingles declarado; no esta soportado el castellano en prompts nativos, aunque la salida JSON sea estructurada.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribucion; se recomienda revisar tambien la licencia del modelo base Qwen3.5-4B, no detallada en la informacion disponible.
- Datos no publicados: no hay informacion sobre longitud de contexto, latencia, throughput, numero de tokens de entrenamiento ni composicion del dataset mas alla de las 1.800 escenas PBR.
- Advertencia operativa: el repo reporta 0 descargas y 1 like en el momento de la consulta; el modelo esta poco validado por terceros fuera de la evaluacion del propio autor, por lo que los resultados deben considerarse autoinformados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v1.1
- GGUF (Ollama / llama.cpp / LM Studio): https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v1.1-GGUF
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/sameerkharel/3D-RepairCritic-Dataset
- Version sucesora: https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v2.0-GSPO
- Sidecar MCP para Blender: https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v2.0-GSPO/tree/main/mcp_server
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
