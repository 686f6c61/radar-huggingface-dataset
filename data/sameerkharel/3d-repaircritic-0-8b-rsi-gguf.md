# sameerkharel/3D-RepairCritic-0.8B-RSI-GGUF

## Resumen

3D-RepairCritic-0.8B-RSI (GGUF) es una build cuantizada de un modelo compacto de 0,8B parámetros (772.845.888 pesos según los metadatos del Hub) derivado de Qwen3.5-0.8B y especializado mediante refinamiento iterativo (RSI, *recursive self-improvement*) en la detección y crítica de defectos en modelos 3D, con foco declarado en Blender. Lo desarrolla el usuario sameerkharel y se publica bajo licencia Apache 2.0 con fecha de creación el 26 de diciembre de 2026.

El objetivo del modelo es actuar como "crítico" de reparación 3D: dado un modelo o una escena, identifica clases de defecto como `structure.detached_part`, `structure.mesh_interpenetration` o `kinematics.joint_anchor_offset`, y lo hace en un formato conversacional compatible con endpoints. La relevancia inmediata está en su despliegue extremadamente ligero: la build Q4_K_M ocupa 506 MB en disco y, junto al proyector de visión `BF16-mmproj` de 196 MB, suma 702 MB, lo que permite inferencia en CPU de portátil, Apple Silicon o GPU de 2 GB.

El paquete GGUF incluye tanto la variante de texto/crítica (Q4_K_M y Q8_0) como el proyector multimodal necesario para el flujo con imagen, está pensado para usarse con `llama.cpp`/`llama-server` y Ollama, y está etiquetado con `endpoints_compatible`, lo que facilita integrarlo detrás de una API HTTP local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), multimodal con proyector de visión BF16 |
| Parametros totales | 772.845.888 (≈0,8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (506 MB), Q8_0 (812 MB); proyector de visión BF16-mmproj (196 MB) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base en el repo `sameerkharel/3D-RepairCritic-0.8B-RSI`) |

Tamaño del repo: 1,6 GB. Archivos publicados: `Qwen3.5-0.8B.Q4_K_M.gguf` (506 MB, cuantización recomendada), `Qwen3.5-0.8B.Q8_0.gguf` (812 MB, 8 bits) y `Qwen3.5-0.8B.BF16-mmproj.gguf` (196 MB, proyector de visión requerido para el modo multimodal).

## Arquitectura y entrenamiento

El backbone es un transformer de la familia Qwen3.5 con ≈0,8B parámetros, adaptado a una tarea de crítica estructurada sobre modelos 3D. El paquete GGUF añade un proyector de visión BF16 (`mmproj`) que habilita entrada de imagen junto al texto, coherente con las métricas "Img-Only" y "Full" que separa el autor (modo solo imagen frente a modo completo, imagen + información de malla/estructura).

El entrenamiento se documenta como una progresión de 4 generaciones sobre 280 escenas no vistas bloqueadas:

- Gen 0: Qwen3.5-0.8B sin tocar, con 0,0% de F1 en todas las métricas.
- Gen 1: SFT de destilación balanceada de alta resolución, 84,4% F1 Full en Real+Cloth y 69,9% en Proc 200.
- Gen 2: bucle RSI #1 con GSPO sobre fallos auto-minados, 76,2% F1 Img-Only en Real+Cloth (+18,9 puntos) y 75,1% F1 Full en Proc 200.
- Gen 3: bucle RSI #2 con un oráculo autónomo de Blender y GSPO, 93,8% F1 Full en Real+Cloth (+10,7 puntos) y 77,2% F1 Full en Proc 200.

La innovación técnica destacada es el uso de un oráculo de Blender para generar señales de recompensa de forma autónoma: el propio modelo identifica sus tres clases más débiles y el bucle RSI las ataca. Según el autor, `detached_part` pasó de 7,1% a 42,9% (×6) y `mesh_interpenetration` alcanzó 100,0%, a cambio de una ligera caída en la recuperación Img-Only sobre mallas reales (76,2% a 67,5%) por una ratio de repetición de 160:20 entre datos procedurales y reales en Gen 3.

## Capacidades

- Generación de texto conversacional: el modelo se etiqueta como `conversational` y se sirve mediante endpoints compatibles.
- Crítica de defectos 3D: clasifica y señala clases de error como `structure.detached_part`, `structure.mesh_interpenetration` y `kinematics.joint_anchor_offset` sobre escenas y modelos, con métricas F1 reportadas por el autor.
- Modo multimodal con imagen: requiere `BF16-mmproj.gguf`; el autor diferencia métricas en modo "Img-Only" (solo imagen) y "Full" (imagen más información estructural).
- Integración con Blender: el proyecto asociado expone `3d-critic-mcp`, un servidor MCP, y el entrenamiento usa un oráculo de Blender para generar señales de recompensa.
- Inferencia en CPU: diseñado y optimizado para `llama.cpp`/`llama-server` y Ollama, con builds de 4 y 8 bits.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Agentes y razonamiento multi-paso: no disponible explícitamente; el uso previsto es de crítico dentro de un bucle de reparación.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo thinking: no disponible.

## Casos de uso

- Revisión automática de modelos 3D antes de exportar: el modelo actúa como crítico que detecta partes desacopladas (`structure.detached_part`) y penetrationes de malla (`structure.mesh_interpenetration`) sobre el asset, lo que permite fallar o marcar un asset en un pipeline de control de calidad sin revisión manual.
- Integración en Blender mediante MCP: el servidor `3d-critic-mcp` expone la crítica como herramienta a un asistente; el modelo, al ser de 702 MB y apto para CPU, puede correr en la misma máquina del artista sin competir por VRAM con Blender.
- Validación de anclajes de articulación en assets riggeados: con la clase `kinematics.joint_anchor_offset`, se usa para comprobar que los pivotes y anclajes de joints están en la posición esperada antes de entrar en animación.
- Control de calidad sobre lotes de assets procedurales: el autor evalúa con el conjunto Proc 200 (77,2% F1 Full en Gen 3), por lo que el modelo es adecuado para filtrar grandes volúmenes de geometría generada por procedimiento contra criterios de estructura.
- Asistente local en equipos sin GPU: al caber en 702 MB combinados y ejecutarse en CPU de portátil o Apple Silicon, permite ofrecer crítica 3D en un portátil sin acelerador, algo inviable con un VLM de varios miles de millones de parámetros.
- Primer filtro en un pipeline de reparación iterativa: al combinarse con el bucle RSI del autor (detección -> reparación en Blender -> nueva crítica), puede usarse como el componente de evaluación que cierra el ciclo y decide si una reparación es aceptable.
- Despliegue como microservicio HTTP local: con `llama-server -hf sameerkharel/3D-RepairCritic-0.8B-RSI-GGUF:Q4_K_M --port 8080` se obtiene un endpoint compatible, útil como paso de calidad en CI/CD para repositorios de assets 3D.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 280 escenas no vistas bloqueadas (F1 en porcentaje):

| Generacion | Real+Cloth Img-Only F1 | Real+Cloth Full F1 | Proc 200 Img-Only F1 | Proc 200 Full F1 | Falsos positivos (Real / Proc Full) |
|---|---|---|---|---|---|
| Gen 0: Qwen3.5-0.8B sin tocar | 0,0% | 0,0% | 0,0% | 0,0% | no disponible |
| Gen 1: SFT de destilacion balanceada | 57,3% | 84,4% | 55,8% | 69,9% | 0,0% / 22,2% |
| Gen 2: RSI Loop #1 (GSPO) | 76,2% (+18,9 pts) | 83,1% | 61,4% | 75,1% | 0,0% / 6,7% |
| Gen 3: RSI Loop #2 (oraculo Blender + GSPO) | 67,5% | 93,8% (+10,7 pts) | 64,3% | 77,2% | 0,0% / 4,4% |

Desglose por clase en Gen 3 recogido en la model card: `detached_part` sube de 7,1% a 42,9% (×6) y `mesh_interpenetration` alcanza 100,0%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card no especifica qué build GGUF se usó para obtener estas cifras ni decodifica exactamente la definición de "Real+Cloth" y "Proc 200".

## Requisitos de hardware

- VRAM/RAM estimada: 506 MB para Q4_K_M y 812 MB para Q8_0; 702 MB en total con Q4_K_M más el proyector `BF16-mmproj` de 196 MB. Con Q8_0 y el proyector, aproximadamente 1,0 GB más overhead de contexto.
- GPU recomendadas: el autor indica que "runs smoothly on plain laptop CPUs, Apple Silicon, or 2 GB GPUs"; cualquier GPU con al menos 2 GB de VRAM es suficiente. A100, H100, RTX 4090 u otras GPU de datacenter no son necesarias y no hay datos de latencia en ellas.
- Consumer GPU: sí, cabe en cualquier GPU de 2 GB o más (por ejemplo GTX 1650, RTX 3050) y también en Apple Silicon vía Metal con llama.cpp/Ollama; alternativa realista es ejecución solo en CPU.
- Opciones de despliegue: `llama.cpp`/`llama-server -hf sameerkharel/3D-RepairCritic-0.8B-RSI-GGUF:Q4_K_M --port 8080`; Ollama; el ecosistema etiqueta `endpoints_compatible` para servirlo como API local; también está disponible el modelo base `sameerkharel/3D-RepairCritic-0.8B-RSI` para vLLM/TGI si se prefiere el formato safetensors.
- Latencia y throughput: no disponible; no se publican medidas por token, alleen tamaño de archivo y objetivo de ejecución en CPU.
- Memoria adicional: el modo multimodal exige cargar el proyector `BF16-mmproj.gguf` junto al modelo; sin él solo hay entrada de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Estado |
|---|---|---|---|---|---|
| 3D-RepairCritic-0.8B-RSI-GGUF | 0,8B | no disponible | Critica de defectos 3D, multimodal con mmproj | Apache 2.0 | GGUF disponible |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | Modelo generalista de texto/vision | no disponible en esta ficha | Referencia Gen 0 con 0,0% F1 en la tarea |
| 3D-RepairCritic-0.8B-RSI (repo base) | 0,8B | no disponible | Mismo modelo en formato no GGUF | Apache 2.0 | Repo base referenciado |
| Criticos 3D especializados de mayor tamano | no disponible | no disponible | Critica 3D | no disponible | No se han identificado alternativas comparables en la informacion suministrada |

La model card no presenta comparativas contra otros modelos 3D especializados; la única comparación interna es frente al Qwen3.5-0.8B sin entrenar (Gen 0), que obtiene 0,0% en todas las métricas. No se dispone de datos de contexto, idiomas ni benchmarks estándar del resto de filas.

## Limitaciones y advertencias

- Rendimiento Img-Only inferior al modo Full: en Gen 3 la F1 "Img-Only" sobre Real+Cloth cae a 67,5% frente al 93,8% de Full, y el autor atribuye la caída a la ratio 160:20 de datos procedurales frente a reales en el bucle RSI. En escenarios con solo imagen la precisión es significativamente menor.
- Falsos positivos en datos procedurales: 4,4% en Proc Full en Gen 3 y 22,2% en Gen 1; en Real se reporta 0,0%, pero la procedencia sigue concentrada en escenas controladas.
- Tarea muy estrecha: el modelo está especializado en unas pocas clases de defecto 3D (`structure.detached_part`, `structure.mesh_interpenetration`, `kinematics.joint_anchor_offset` entre ellas); no debe usarse como asistente general ni como sustituto de un VLM generalista.
- Sin datos de contexto ni multilingüismo: la model card no declara longitud de contexto ni idiomas soportados, por lo que el comportamiento fuera de inglés y en prompts largos es incierto.
- Riesgo de alucinación no medido: no se publican tasas de alucinación ni evaluaciones fuera del dominio 3D; dado el tamaño (0,8B) y el ajuste vía RL con GSPO, puede generar críticas plausibles pero incorrectas fuera de la distribución de entrenamiento.
- Dependencia del proyector de visión: el modo imagen exige cargar `BF16-mmproj.gguf` adicional; sin él el uso queda limitado a texto.
- Reproducibilidad de benchmarks: la model card no indica qué cuantización GGUF se usó para obtener los F1 reportados, por lo que las cifras de Q4_K_M podrían diferir.
- Licencia Apache 2.0: permite uso comercial y deriva, con obligación de mantener aviso de licencia; el modelo base procede de la familia Qwen3.5 y las condiciones de la distribución subyacente no están detalladas en la model card.
- Caveat de producción: la evaluación se hizo sobre 280 escenas bloqueadas, un conjunto pequeño; conviene validar en el dominio propio antes de automatizar decisiones de calidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/sameerkharel/3D-RepairCritic-0.8B-RSI-GGUF
- Modelo base en Hugging Face: https://huggingface.co/sameerkharel/3D-RepairCritic-0.8B-RSI
- Repositorio del proyecto y servidor MCP: https://github.com/sameerkharel/3d-repair-critic
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
