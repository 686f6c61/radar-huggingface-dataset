# sameerkharel/3D-RepairCritic-4B-v2.0-GSPO

## Resumen

3D-RepairCritic-4B-v2.0-GSPO es un modelo multimodal de tipo vision-language de 4.000 millones de parametros, afinado mediante LoRA sobre `unsloth/Qwen3.5-4B`, que actua como critico y verificador (critic/verifier) de defectos en escenas 3D generadas en flujos agenticos de Blender y CAD. Recibe una hoja de contactos de 864x576 pixeles con seis teselas (dos vistas de camara, V1 y V2, en tres pasos temporales: t0 en reposo, t50 intermedio y t100 limite) y devuelve un veredicto JSON estructurado con el tipo de defecto, la pieza afectada, las teselas que sirven de evidencia, un diagnostico y una sugerencia de reparacion.

El modelo se entrena con aprendizaje por refuerzo a partir de retroalimentacion verificable (RLVR) usando GSPO (Group Sequence Policy Optimization), una variante de GRPO, sobre dos conjuntos de datos propios: uno procedural PBR de 1.800 escenas y otro de 320 escenas con mallas reales de ReplicaCAD y simulacion de tela. El autor reporta un F1 macro de defectos del 94,2 % al 97,5 % en modo solo imagen y del 98,2 % al 100,0 % con telemetria completa, con un 0,0 % de falsas alarmas en escenas limpias.

Su relevancia radica en que detecta fallos kinematicos y fisicos que solo se manifiestan en movimiento (puertas que giran hacia dentro, telas que atraviesan la mesa, objetos flotantes) y que los VLM de una sola vista estatica no capturan. Incluye un servidor MCP de doble pasada listo para integrarse como sidecar en Blender.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language derivado de Qwen3.5-4B con adaptador LoRA |
| Parametros totales | 4B (modelo base `unsloth/Qwen3.5-4B`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` (2,8 GB) y `Q8_0` (4,6 GB), con `mmproj`; el repo principal usa safetensors (0,6 GB, adaptador LoRA) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-4B`, un transformer multimodal de 4B parametros con pipeline `image-text-to-text`, sobre el que se aplica un adaptador LoRA. La entrada es una unica imagen de 864x576 pixeles compuesta por teselas de 288x288 con etiquetas de vista y paso temporal (V1/V2 x t0/t50/t100), disenada para exponer deterioros fisicos que no se aprecian en una instantanea estatica. La salida es un objeto JSON con `has_defect`, `findings`, `defect_type`, `affected_part`, `evidence_tiles`, `diagnosis` y `repair_hint`.

El ajuste se realiza mediante RLVR con GSPO (variante de GRPO del grupo de investigacion de Qwen), es decir, recompensas verificables sobre el acierto del defecto detectado y la coincidencia exacta de la pieza afectada, no mediante RLHF ni DPO clasicos. El autor publica una progresion de ablaciones Base -> v1.0 -> v1.1 -> v2.0-GSPO sobre 200 escenas procedurales no vistas, y menciona el uso de Unsloth para el entrenamiento. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta de los datasets ni la longitud de contexto soportada.

## Capacidades

- Critica y verificacion de defectos en escenas 3D representadas como hojas de contactos multi-vista y multi-paso temporal.
- Deteccion de defectos estructurales, cinematicos, de rigid-body y de simulacion de tela; el autor ejemplifica `structure.floating_object`, `kinematics.reversed_motion`, `physics.cloth_instability`, `detached_part` e `interpenetration`.
- Identificacion de la pieza afectada y de las teselas concretas que prueban el defecto.
- Generacion de diagnosticos en lenguaje natural y sugerencias de reparacion con acciones concretas sobre Blender (invertir el signo de la articulacion, anadir modificador COLLISION, desplazar en Z).
- Soporte de modo con telemetria completa (datos de escena) ademas del modo solo imagen, con mejores resultados en el primero.
- Pensamiento en modo agente con soporte de MCP (Model Context Protocol); el repositorio incluye un servidor MCP de doble pasada para Blender.
- Multilingue: solo ingles, segun la model card.
- El tag `conversational` indica aptitud para dialogo, aunque la salida principal es JSON estructurado.

## Casos de uso

- Validacion automatica de escenas generadas por agentes de modelado procedural en Blender: el modelo revisa la hoja de contactos de cada escena antes de exportarla y bloquea el pipeline si emite `has_defect: true`, reduciendo el coste de revision manual en cientos de escenas por lote.
- Sidecar MCP en Blender: la carpeta `mcp_server/` implementa un servidor de doble pasada que expone la critica como herramienta consumible por un agente LLM que controla Blender, permitiendo un bucle de generacion, critica, reparacion y revalidacion dentro de la misma sesion.
- Deteccion de articulaciones cinematicas mal configuradas en CAD y mobiliario domestico: al incluir pasos t50 y t100, detecta puertas o cajones que se abren hacia el interior del cuerpo, fallos invisibles en la pose de reposo y que un VLM de vista unica no identificaria.
- Control de calidad de simulaciones de tela: comprueba que las telas no atraviesan superficies rigidas y sugiere anadir modificadores COLLISION o ajustar `distance_min`, util en pipelines de previsualizacion de interiores y moda.
- Verificacion de escenas fisicas para robots y simuladores: revisa que objetos, piezas enganchadas y colisiones cumplan las restricciones fisicas antes de cargar la escena en un entorno de entrenamiento o un gemelo digital.
- Filtrado de datasets 3D a escala: como clasificador con F1 superior al 94 % en modo solo imagen y 0,0 % de falsas alarmas en escenas limpias, puede usarse para etiquetar o descartar escenas defectuosas de un corpus sin intervencion humana.
- Integracion en CI/CD de activos 3D: el formato JSON con `affected_part` y `repair_hint` permite escribir pruebas automatizadas que fallan la build si aparece un tipo de defecto concreto.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Benchmark | Modo | Defect Macro-F1 | Exact Defect Match | 2-Bug Hard Exact | Clean False Alarms |
|---|---|---|---|---|---|
| ReplicaCAD real + tela (n=80, no vistos) | Solo imagen | 97,5 % | 96,2 % | 100,0 % | 0,0 % |
| ReplicaCAD real + tela (n=80, no vistos) | Telemetria completa | 100,0 % | 100,0 % | 100,0 % | 0,0 % |
| PBR procedural 3D (n=200, no vistos) | Solo imagen | 94,2 % (base: 12,0 %) | 92,0 % | 91,1 % | 0,0 % |
| PBR procedural 3D (n=200, no vistos) | Telemetria completa | 98,2 % (base: 17,2 %) | 97,5 % | 95,6 % | 0,0 % |

Ademas, el autor reporta un 81,8 % de reparacion en un solo turno frente a Blender en vivo. La tabla de ablacion Base -> v1.0 -> v1.1 -> v2.0-GSPO aparece truncada en la informacion disponible, por lo que no se pueden citar sus valores completos. No hay resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generalistas.

## Requisitos de hardware

- Peso del adaptador LoRA en safetensors: 0,6 GB sobre el repositorio principal; requiere cargar el base `unsloth/Qwen3.5-4B`.
- VRAM estimada en fp16 para la pila completa de 4B con proyector visual: aproximadamente 8-10 GB, permitiendo ejecucion en GPU de consumo de 12 GB o superiores (RTX 3060 12 GB, RTX 4070, RTX 4090).
- GGUF `Q4_K_M` de 2,8 GB y `Q8_0` de 4,6 GB con `mmproj`: el `Q4_K_M` puede ejecutarse en GPU de 6-8 GB (RTX 3060, RTX 4060) y, previsiblemente, en CPU con llama.cpp, aunque no se publican mediciones de latencia en CPU.
- Opciones de despliegue: llama.cpp y Ollama mediante los GGUF publicados por el autor, transformers con el adaptador LoRA, y el servidor MCP propio incluido en el repositorio.
- Latencia y throughput: no disponible.
- El autor publica hermanos mas ligeros de su familia (`2B-RSI` de 1,99 GB y `0.8B-RSI` de 702 MB con GGUF y, este ultimo, descrito como apto para CPU) como alternativas de despliegue en hardware muy limitado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3D-RepairCritic-4B-v2.0-GSPO | 4B | no disponible | 97,5 % solo imagen (ReplicaCAD) / 98,2 % telemetria | Apache 2.0 | HF safetensors + GGUF |
| 3D-RepairCritic-2B-RSI (mismo autor) | ~2B | no disponible | 98,8 % en Real+Cloth segun el autor | no disponible en la informacion | HF + GGUF (1,99 GB) |
| 3D-RepairCritic-0.8B-RSI (mismo autor) | ~0,8B | no disponible | no disponible | no disponible en la informacion | HF + GGUF (702 MB) |
| Qwen3.5-4B (modelo base) | 4B | no disponible | 12,0 % F1 en modo solo imagen procedimental | no disponible en la informacion | HF |

No se han encontrado en la informacion disponible modelos de terceros directamente comparables para la tarea de critica de defectos fisicos y cinematicos en escenas 3D; la comparativa se limita a la familia propia y al modelo base.

## Limitaciones y advertencias

- Sesgo de dominio: entrenado sobre escenas de ReplicaCAD (mobiliario) y sobre un generador procedural PBR propio; el rendimiento en otros dominios (industrial, videojuegos, arquitectura, personajes) no esta verificado.
- Todos los resultados de benchmarks son autoevaluados por el autor y los conjuntos de evaluacion comparten origen con los de entrenamiento en cuanto a motor de simulacion y diseno de las hojas de contactos.
- Idioma: solo ingles. Las respuestas en castellano degradarian la calidad de los diagnosticos.
- Riesgo de alucinacion: el autor reporta 0,0 % de falsas alarmas en escenas limpias, pero esa cifra corresponde a sus propios conjuntos; el modelo puede emitir `defect_type` o `repair_hint` plausibles pero incorrectos en escenas fuera de distribucion.
- Dependencia del formato de entrada: el rendimiento reportado se obtiene con hojas de contactos de 864x576 y esta rejilla de teselas; otras resoluciones o composiciones no estan evaluadas.
- La sugerencia de reparacion es un texto no ejecutado: el modelo no garantiza que la accion propuesta sea valida en una escena concreta y conviene validarla antes de aplicarla en un agente.
- Las tablas de ablacion y buena parte de la model card aparecen truncadas en la informacion disponible; faltan datos de contexto, tokens de entrenamiento y licencias de los modelos hermanos.
- El repositorio tiene 0 descargas y 1 like en el momento de redactar la ficha: el ecosistema de usuarios y la validacion independiente son practicamente inexistentes.
- Licencia Apache 2.0 en el historial de modelos de Hugging Face, pero debe verificarse que se cumpla en los pesos base y en los conjuntos de datos derivados antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v2.0-GSPO
- Versiones GGUF: https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v2.0-GSPO-GGUF
- Servidor MCP incluido en el repo: https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v2.0-GSPO/tree/main/mcp_server
- Dataset procedural PBR (1.800 escenas): https://huggingface.co/datasets/sameerkharel/3D-RepairCritic-Dataset
- Dataset RealMesh + Cloth (320 escenas): https://huggingface.co/datasets/sameerkharel/3D-RepairCritic-RealMesh-Cloth-Dataset
- Repositorio GitHub y scripts de evaluacion: https://github.com/sameerkharel/3d-repair-critic
- Hermano 2B-RSI: https://huggingface.co/sameerkharel/3D-RepairCritic-2B-RSI
- GGUF del 2B-RSI: https://huggingface.co/sameerkharel/3D-RepairCritic-2B-RSI-GGUF
- Hermano 0.8B-RSI: https://huggingface.co/sameerkharel/3D-RepairCritic-0.8B-RSI
- GGUF del 0.8B-RSI: https://huggingface.co/sameerkharel/3D-RepairCritic-0.8B-RSI-GGUF
- Listado de modelos del autor: https://huggingface.co/models?author=sameerkharel&sort=modified
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
