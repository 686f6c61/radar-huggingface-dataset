# sameerkharel/3D-RepairCritic-0.8B-RSI

## Resumen

3D-RepairCritic-0.8B-RSI es un modelo multimodal de 0,8B parámetros desarrollado por sameerkharel, fine-tuneado a partir de unsloth/Qwen3.5-0.8B, especializado en actuar como crítico de reparaciones en escenas 3D, cinemática, cuerpos rígidos y simulación de tela. El modelo recibe una imagen junto con texto y produce evaluaciones estructuradas sobre defectos de la escena (por ejemplo, piezas desancladas, interpenetración de mallas u offsets en anclajes de articulaciones), orientado a integrarse en flujos de trabajo con Blender.

Su relevancia actual radica en dos factores: por un lado, el uso de auto-mejora recursiva dirigida por verificador (RSI) sobre cuatro generaciones, con técnicas de RL como GSPO, GRPO y RLVR, que han llevado al modelo de un F1 del 0 % hasta un 93,8 % en el benchmark Real+Cloth Full; por otro, su tamaño reducido (702 MB en cuantización Q4_K_M más el proyector visual mmproj), que permite ejecución en CPU de portátil o dispositivos edge mediante llama-server, sin necesidad de GPU. El resultado es un crítico multimodal pequeño, directamente desplegable en entornos locales, que sirve como sistema de retroalimentación para pipelines de reparación 3D asistida.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-0.8B con proyector de visión mmproj); familia y configuración de atención no detalladas en la información disponible |
| Parametros totales | ~0.8B (506 MB en Q4_K_M) más ~196 MB del proyector de visión (mmproj) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, 506 MB + 196 MB mmproj = 702 MB); el repo principal publica safetensors sin cuantizar (0.3 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF con mmproj (repo secundario 3D-RepairCritic-0.8B-RSI-GGUF) |

## Arquitectura y entrenamiento

El modelo se construye sobre unsloth/Qwen3.5-0.8B, un transformer base de 0,8B parámetros, al que se ha añadido capacidad visual (proyector mmproj de 196 MB en la versión GGUF) para afrontar la tarea image-text-to-text. La tarea objetivo es la crítica estructurada de escenas 3D: detección de defectos como `structure.detached_part`, `structure.mesh_interpenetration` y `kinematics.joint_anchor_offset`, evaluando mallas rígidas y de tela.

El entrenamiento sigue un proceso de auto-mejora recursiva (RSI) dirigido por verificador en cuatro generaciones (Gen 0 a Gen 3). La Gen 0 es el modelo base sin tocar. La Gen 1 aplica destilación supervisada de alta resolución equilibrada. La Gen 2 introduce un bucle RSI con GSPO sobre fallos auto-minados. La Gen 3 emplea un oráculo autónomo de Blender junto con GSPO, con una ratio de replay de 160 procedimentales a 20 reales. Se usan datasets propios: sameerkharel/3D-RepairCritic-Dataset y sameerkharel/3D-RepairCritic-RealMesh-Cloth-Dataset. Las técnicas de RL indicadas en las etiquetas son GRPO, GSPO y RLVR. No se detallan número total de tokens ni composición completa del dataset en la información disponible.

## Capacidades

- Evaluación multimodal image-text-to-text de escenas 3D renderizadas o renderizables.
- Detección clasificada de defectos estructurales y cinemáticos: piezas desancladas, interpenetración de mallas, offsets en anclajes de articulaciones.
- Crítica especializada en geometría rígida y simulación de tela.
- Capacidad de razonamiento visual orientada a decidir qué reparar en una escena Blender.
- Integración con el servidor MCP 3d-critic-mcp publicado en el repositorio GitHub del autor, para encajar en pipelines de reparación.
- Ejecución en CPU de portátil o dispositivos edge gracias a una huella total de 702 MB en Q4_K_M.
- Capacidad de mejora auto-recursiva documentada (RSI en 4 generaciones) con evolución del F1 de 0 % a 93,8 % en el benchmark Real+Cloth Full.
- Soporte conversacional básico (según la etiqueta conversational); no se documenta tool calling ni function calling explícito.

## Casos de uso

- Revisión automática de escenas Blender en pipelines de producción 3D: el modelo recibe capturas de la escena y devuelve una crítica de defectos estructurales y de simulación, permitiendo descartar o corregir escenas sin revisión manual previa.
- Detección de piezas desancladas en rigs y conjuntos mecánicos 3D: utilizable sobre renders de modelos CAD o de simulación para señalar `structure.detached_part` antes de exportar o animar.
- Validación de interpenetraciones de malla en la generación de escenas procedimentales: el modelo jumpó a un 100 % en la clase `structure.mesh_interpenetration` en Gen 3, por lo que es adecuado como compuerta automática en la generación masiva de assets.
- Verificación de simulación de tela en prácticas de diseño de vestuario digital: el benchmark Real+Cloth refleja 93,8 % de F1 completo, suficiente para cribar escenas antes de render final o exportación.
- Asistente local en portátil o dispositivo edge para artistas 3D: gracias a los 702 MB totales en Q4_K_M puede ejecutarse en CPU vía llama-server y dar feedback inmediato sin GPU ni conexión externa.
- Integración vía MCP en entornos de agente de modelado 3D: el servidor 3d-critic-mcp del autor permite que el crítico funcione como tool para un agente Blender que itera sobre reparaciones usando las salidas del modelo como recompensa.
- Investigación sobre RSI y RL aplicado a modelos pequeños multimodales: los scripts de evaluación y la curva de escalado de 4 generaciones del autor ofrecen un caso reproducible de GSPO/GRPO/RLVR con crítico visual como tarea final.

## Benchmarks y rendimiento

Los datos publicados en la model card miden F1 sobre 280 escenas bloqueadas no vistas y sobre un conjunto procedural de 200 casos, a lo largo de las cuatro generaciones del bucle RSI.

| Generación | Real+Cloth Img-Only F1 | Real+Cloth Full F1 | Proc 200 Img-Only F1 | Proc 200 Full F1 | Falsos positivos (Real / Proc Full) |
|---|---:|---:|---:|---:|---:|
| Gen 0: Qwen3.5-0.8B sin tocar | 0.0 % | 0.0 % | 0.0 % | 0.0 % | — |
| Gen 1: SFT de destilación equilibrada | 57.3 % | 84.4 % | 55.8 % | 69.9 % | 0.0 % / 22.2 % |
| Gen 2: RSI loop #1 (GSPO auto-minado) | 76.2 % | 83.1 % | 61.4 % | 75.1 % | 0.0 % / 6.7 % |
| Gen 3: RSI loop #2 (oráculo Blender + GSPO) | 67.5 % | 93.8 % | 64.3 % | 77.2 % | 0.0 % / 4.4 % |

En el modelo hermano mayor, 3D-RepairCritic-4B-v2.0-GSPO, el F1 complete en Real+Cloth es de 100,0 % y en Proc 200 de 98,2 %. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 702 MB totales en Q4_K_M (506 MB de pesos + 196 MB de proyector mmproj). No requiere GPU; la versión de referencia corre en CPU.
- GPU recomendadas: no se especifica ninguna; el modelo está diseñado para ejecución en CPU de portátil o edge. En caso de usar GPU, cualquier tarjeta consumer con al menos 1 GB de VRAM libre es suficiente según la huella declarada.
- Cabe en cualquier portátil convencional y en dispositivos edge; no se documentan requisitos mínimos de RAM más allá de los 702 MB del paquete.
- Opciones de despliegue: llama-server (llama.cpp) con `llama-server -hf sameerkharel/3D-RepairCritic-0.8B-RSI-GGUF:Q4_K_M --port 8080`; vLLM, TGI y Ollama no están documentados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La model card publica una comparación dentro de la propia familia del autor; no se aportan referencias a otros críticos 3D multimodales de la competencia en la información disponible.

| Modelo | Tamaño local total (Q4 + mmproj) | Hardware objetivo | Real+Cloth Full F1 | Proc 200 Full F1 | Falsos positivos en escenas limpias |
|---|---:|---|---:|---:|---:|
| 3D-RepairCritic-4B-v2.0-GSPO | 3,50 GB (2,82 GB + 676 MB) | GPU 6 GB / Apple Silicon | 100,0 % | 98,2 % | 0,0 % |
| 3D-RepairCritic-0.8B-RSI | 702 MB (506 MB + 196 MB) | CPU de portátil / edge | 93,8 % | 77,2 % | 0,0 % / 4,4 % |

Frente al 4B hermano, el 0.8B-RSI pierde 6,2 puntos de F1 en Real+Cloth Full y 21,0 puntos en Proc 200 Full, a cambio de reducir el paquete local 5 veces (3,50 GB a 702 MB) y eliminar la necesidad de GPU. No hay información disponible sobre alternativas de terceros.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta multilingüismo.
- La Gen 3 sacrificó recall en Real-Mesh image-only (de 76,2 % a 67,5 %) por una ratio de replay 160:20 procedimental/real; conviene usar la variante Full si se necesita máxima cobertura en mallas reales.
- El conjunto de evaluación es de 280 escenas bloqueadas; no hay benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) publicados, por lo que el rendimiento en tareas generales no está medido.
- No se documentan mitigaciones específicas de sesgo ni de alucinación visual; el modelo falla con falsos positivos en el 4,4 % de escenas limpias del conjunto procedural en Gen 3.
- No se documenta longitud de contexto, por lo que la gestión de escenas complejas o críticas con muchas entradas visuales/verbales en la misma conversación no está garantizada.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan detalles sobre atribución ni redistribución del proyector mmproj en la información disponible.
- Es un modelo de crítica muy especializado: no está orientado a generación general de texto, código o razonamiento fuera de su dominio 3D y de simulación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sameerkharel/3D-RepairCritic-0.8B-RSI
- GGUF para CPU: https://huggingface.co/sameerkharel/3D-RepairCritic-0.8B-RSI-GGUF
- Hermano 4B v2.0: https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v2.0-GSPO
- Repositorio GitHub (MCP y scripts de evaluación): https://github.com/sameerkharel/3d-repair-critic
- Dataset principal: https://huggingface.co/datasets/sameerkharel/3D-RepairCritic-Dataset
- Dataset de mallas reales y tela: https://huggingface.co/datasets/sameerkharel/3D-RepairCritic-RealMesh-Cloth-Dataset
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
