# sameerkharel/3D-RepairCritic-4B-v2.0-GSPO

## Resumen

3D-RepairCritic-4B-v2.0-GSPO es un critico multimodal de 4.000 millones de parametros desarrollado por el usuario sameerkharel, afinado sobre `unsloth/Qwen3.5-4B` mediante LoRA y optimizacion GSPO (variante de GRPO) en el marco de RLVR. Su proposito es detectar defectos estructurales, cinematicos, de cuerpo rigido y de simulacion de telas en flujos de trabajo agenticos con Blender y CAD, analizando una hoja de contacto etiquetada de 864x576 pixeles con dos vistas y tres pasos temporales.

El modelo es relevante porque las tareas de reparacion de 3D requieren detectar fallos que solo se manifiestan en movimiento (puertas que giran hacia dentro, telas que atraviesan solidos), algo que los modelos de vision-lenguaje estaticos no detectan. La propuesta combina vision, razonamiento en varios pasos y salida estructurada en JSON con tipos de defecto, evidencia por tile y sugerencias de reparacion, lo que permite encadenarlo como verificador en bucles agenticos.

Segun la model card, alcanza un F1 macro de 97,5% en modo solo imagen y 100,0% en modo telemetria completa sobre 80 escenas reales `ReplicaCAD` no vistas, con 0,0% de falsas alarmas en escenas limpias. Los pesos se publican como adaptador LoRA en safetensors (tamano del repositorio 0,6 GB) y existe una compilacion GGUF en un repositorio hermano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-4B, afinado con LoRA y RLVR/GSPO |
| Parametros totales | 4B (modelo base `unsloth/Qwen3.5-4B`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` (2,8 GB) y `Q8_0` (4,6 GB) con `mmproj` en el repositorio hermano GGUF; pesos base en safetensors (LoRA) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA sobre Qwen3.5-4B); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-4B`, un transformer multimodal de 4B parametros, y se adapta mediante LoRA. El entrenamiento usa RLVR (RL con recompensa verificable) con el optimizador GSPO, tag concreto de esta version v2.0. La entrada no es una imagen suelta sino una hoja de contacto `3x2` de 864x576 pixeles con tiles de 288x288 (vistas `V1` y `V2` en los pasos `t0`, `t50` y `t100`), lo que expone fallos cinematicos y fisicos ocultos en reposo. Existe un modo adicional con telemetria completa de la escena que mejora los resultados.

Los datos de entrenamiento son dos datasets del mismo autor: `sameerkharel/3D-RepairCritic-Dataset` (1.800 escenas PBR procedurales) y `sameerkharel/3D-RepairCritic-RealMesh-Cloth-Dataset` (320 escenas con muebles reales `ReplicaCAD` y telas). La model card documenta una progresion de ablacion: base Qwen3.5-4B sin tocar (12,0% F1 solo imagen, 17,2% con telemetria, 91,1% de falsas alarmas), v1.0 con SFT a 512 px (59,3% / 84,8%), v1.1 con SFT equilibrado solo respuesta a 864x576 (89,2% / 95,8%) y la version v2.0-GSPO que cierra la serie. No se detallan el numero total de tokens de entrenamiento ni el uso de RLHF/DPO adicionales.

## Capacidades

- Inspeccion visual de escenas 3D a partir de una hoja de contacto multivista y multi-paso temporal.
- Deteccion de defectos estructurales (objetos flotantes, piezas desancladas) y de interpenetracion.
- Deteccion de defectos cinematicos, como movimientos de articulaciones invertidos que solo se ven en `t50`/`t100`.
- Deteccion de inestabilidad fisica en simulacion de telas (atravesar solidos por falta de colision).
- Salida estructurada en JSON con `has_defect`, `findings`, `defect_type`, `affected_part`, `evidence_tiles`, `diagnosis` y `repair_hint`.
- Razonamiento de multiples pasos y soporte de modo con telemetria completa de la escena.
- Integracion como critico/verificador dentro de flujos agenticos, con servidor MCP incluido (`mcp_server/`).
- Capacidad multimodal imagen-texto; no se declaran capacidades de audio ni tool calling generico.
- Solo ingles en la model card.

## Casos de uso

- Reparacion automatica de escenas en Blender: el modelo recibe la hoja de contacto generada por el agente y devuelve `repair_hint` concreta (por ejemplo, invertir el signo de rotacion de una bisagra), que el agente puede aplicar sin revision humana en el 81,8% de los casos segun la model card.
- Verificacion de simulaciones de tela en produccion de assets: detecta telas que atraviesan mesas por falta de modificador de colision y sugiere `distance_min` concretos.
- Control de calidad de flujos CAD agenticos: actua como critico entre iteraciones del generador para evitar que se entreguen modelos con objetos flotantes o piezas desancladas.
- Integracion como sidecar MCP en herramientas de autoria 3D: el servidor `mcp_server/` permite llamar al critico desde pipelines existentes sin reescribir el agente.
- Generacion de datos de evaluacion y verificacion: usado como juez para etiquetar escenas propias o construir conjuntos de defectos con evidencia por tile.
- Validacion de activos para simulacion fisica y robotica: al detectar errores de cinematica antes de exportar a motores fisicos, reduce fallos en fases posteriores.
- Despliegue en entornos sin GPU: la version GGUF `Q4_K_M` (2,8 GB) y el hermano `0.8B-RSI` (702 MB, listo para CPU) permiten ejecutar el critico en estaciones de trabajo modestas.

## Benchmarks y rendimiento

| Benchmark | Modo | Defect Macro-F1 | Exact Defect Match | 2-Bug Hard Exact | Clean False Alarms |
|---|---|---|---|---|---|
| Real `ReplicaCAD` Furniture + Cloth (`n=80` no vistas) | Solo imagen | 97,5% | 96,2% | 100,0% | 0,0% |
| Real `ReplicaCAD` Furniture + Cloth (`n=80` no vistas) | Telemetria completa | 100,0% | 100,0% | 100,0% | 0,0% |
| Procedural PBR 3D (`n=200` no vistas) | Solo imagen | 94,2% (base: 12,0%) | 92,0% | 91,1% | 0,0% |
| Procedural PBR 3D (`n=200` no vistas) | Telemetria completa | 98,2% (base: 17,2%) | 97,5% | 95,6% | 0,0% |

Ablacion sobre 200 escenas procedurales no vistas:

| Version | F1 solo imagen | F1 telemetria | Falsas alarmas solo imagen | `detached_part` (telemetria) | `interpenetration` (solo imagen) |
|---|---|---|---|---|---|
| Base Qwen3.5-4B | 12,0% | 17,2% | 91,1% | 3,6% | 24,0% |
| v1.0 (SFT 512 px, desequilibrado) | 59,3% | 84,8% | 93,3% | 64,3% | 48,0% |
| v1.1 (SFT equilibrado solo respuesta 864x576) | 89,2% | 95,8% | No disponible (cifra truncada en la informacion disponible) | No disponible | No disponible |

En la model card se cita ademas un 81,8% de reparacion en un turno sobre Blender en vivo y 0,0% de falsas alarmas en escena limpia. No hay resultados publicados de MMLU, HumanEval, GSM8K ni benchmarks generalistas; todas las metricas son del dominio 3D propio del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio principal ocupa 0,6 GB (adaptador LoRA sobre el base de 4B); los GGUF del repositorio hermano ocupan 2,8 GB (`Q4_K_M`) y 4,6 GB (`Q8_0`) mas el `mmproj` visual.
- GPU recomendadas: no hay datos especificos del autor; por tamano, una GPU consumer de 8 GB puede alojar la version `Q4_K_M` y una de 12-16 GB la version en safetensors con el base en precision reducida.
- Cabe en GPU consumer (RTX 3060 Ti/4060 de 8 GB en GGUF; RTX 4070/4080/4090 para mayor precision). El hermano `0.8B-RSI` se anuncia como apto para CPU.
- Opciones de despliegue: llama.cpp/GGUF (via los builds del repositorio GGUF con `mmproj`), Ollama si se convierte el GGUF, vLLM o TGI con el adaptador LoRA sobre el base, e integracion directa con el script `infer.py` y el servidor `mcp_server/` incluidos en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3D-RepairCritic-4B-v2.0-GSPO | 4B (LoRA sobre Qwen3.5-4B) | No disponible | Critico/verificador visual de defectos 3D y fisica | Apache-2.0 | Hugging Face + GGUF + repo GitHub |
| 3D-RepairCritic-0.8B-RSI | 0,8B | No disponible | Mismo enfoque, version ligera para CPU | No indicada en la informacion disponible | Hugging Face + GGUF |
| Base Qwen3.5-4B | 4B | No disponible | VLM generalista sin afinado 3D | No indicada en la informacion disponible | Hugging Face (`unsloth/Qwen3.5-4B`) |
| Criticos 3D no visuales (reglas/analisis mesh) | No aplica | No aplica | Verificacion geometrica determinista | Variable | Herramientas CAD/Blender |

La comparativa con LLM criticos generalistas no es directa: el modelo esta especializado en un dominio estrecho y sus metricas no son comparables con benchmarks generales. Frente al base Qwen3.5-4B, la model card reporta una mejora de F1 de 12,0% a 94,2% en el benchmark procedural solo imagen.

## Limitaciones y advertencias

- Entrada muy especifica: el modelo espera una hoja de contacto `3x2` de 864x576 con etiquetas `V1`/`V2` y `t0`/`t50`/`t100`; otras resoluciones o disposiciones no estan validadas.
- Idioma: solo se declara ingles en la model card; el uso con prompts en castellano no esta verificado.
- Dominio acotado a defectos 3D y fisica de mallas/telas; no se han publicado resultados en tareas generales de vision-lenguaje, por lo que no debe usarse como VLM generico.
- Riesgo de alucinacion en escenas fuera de distribucion: los datasets de entrenamiento son PBR procedurales y `ReplicaCAD`; otros renderers, motores fisicos o estilos visuales pueden degradar la precision.
- Las metricas publicadas son del propio autor y no hay evaluacion independiente; la cifra de F1 de v1.1 esta truncada en la informacion disponible.
- Licencia Apache-2.0 favorable para uso comercial, pero el modelo base `unsloth/Qwen3.5-4B` tiene su propia licencia que debe respetarse al redistribuir el modelo fusionado.
- El modelo es un critico/verificador: su salida (`repair_hint`) son sugerencias, no reparaciones garantizadas; los cambios deben validarse de vuelta en la escena 3D.
- La model card advierte de falsas alarmas del 0,0% en escena limpia, pero este dato proviene de su evaluacion interna; en produccion conviene añadir umbrales de confianza y validacion geometrica.
- Tamano del adaptador (0,6 GB) frente a la necesidad de cargar el modelo base Qwen3.5-4B completo para inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v2.0-GSPO
- Builds GGUF: https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v2.0-GSPO-GGUF
- Dataset PBR procedural: https://huggingface.co/datasets/sameerkharel/3D-RepairCritic-Dataset
- Dataset ReplicaCAD + telas: https://huggingface.co/datasets/sameerkharel/3D-RepairCritic-RealMesh-Cloth-Dataset
- Repositorio GitHub: https://github.com/sameerkharel/3d-repair-critic
- Hermano 0.8B-RSI: https://huggingface.co/sameerkharel/3D-RepairCritic-0.8B-RSI
- Hermano 0.8B-RSI GGUF: https://huggingface.co/sameerkharel/3D-RepairCritic-0.8B-RSI-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
