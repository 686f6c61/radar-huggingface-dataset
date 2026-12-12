# Remek/basal-cortex-1.0-expert

## Resumen

`basal-cortex-1.0-expert` es un modelo de toma de decisiones estructuradas desarrollado por Remek, construido sobre `google/gemma-4-26B-A4B-it` (Apache-2.0). No es un modelo generativo de texto al uso: su pipeline es `text-classification` y su propósito es emitir decisiones tipadas sin generar tokens libres, es decir, seleccionar entre opciones (`choice` de hasta 255 alternativas), responder sí/no (`noul`), puntuar de forma ordinal (`score`), etiquetar múltiples categorías (`multi`) o decidir una acción con control de riesgo (`act`).

Técnicamente es un Mixture-of-Experts disperso de 25,2 mil millones de parámetros totales con 3,8 mil millones activos por token, organizado como un transformer recurrente de profundidad variable con un esquema de capas `6 + 18×T + 6`. El bucle adaptativo permite que las consultas fáciles salgan tras la primera pasada y que las difíciles atraviesen repetidamente el núcleo MoE de 18 capas. El modelo base aporta conocimiento multimodal, pero las partes multimodales no utilizadas se han eliminado del checkpoint sin alterar las probabilidades de respuesta.

Su relevancia radica en el enfoque: sustituye la generación de texto por decisiones calibradas y con control de riesgo (predicción conformal), lo que encaja en sistemas de enrutamiento, clasificación empresarial y agentes que necesitan salidas discretas fiables. Está disponible en inglés y polaco, con licencia Apache-2.0, y requiere exclusivamente el motor propietario `basal-engine >= 3.0.5` sobre GPUs NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer recurrente de profundidad variable (looped transformer) con Mixture-of-Experts disperso; esquema `6 + 18×T + 6` |
| Parámetros totales | 25.233.141.790 (25,2B) |
| Parámetros activos | 3,8B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 16-bit (checkpoint principal); edición `expert-edge` en precisión mixta con modo `fp8` en el motor |
| Idiomas soportados | inglés (en), polaco (pl) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-4-26B-A4B-it |
| Librería / motor | basal (`basal-engine >= 3.0.5` exclusivamente) |
| Tamaño del repositorio | 50,8 GB |
| Pipeline | text-classification |
| Modalidad de salida | Decisiones tipadas (choice, noul, score, multi, act) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un MoE de 26B con 4B activos, y lo reconfigura como un transformer recurrente con profundidad adaptativa. La estructura de capas es `6 + 18×T + 6`: un bloque inicial de 6 capas, un núcleo MoE de 18 capas que puede ejecutarse `T` veces y un bloque final de 6 capas. Con `T=1` se comporta como un forward pass de 30 capas; con el bucle adaptativo (`T=2` por defecto, umbral `τ = 0.88`) las consultas con alta confianza salen tras la primera pasada y solo las difíciles repiten el núcleo. El motor `basal-engine 3.0.5` introduce kernels fusionados de MoE agrupado específicos para modelos recurrentes 26B-A4B.

El entrenamiento se orienta a decisiones tipadas con calibración de probabilidades y predicción conformal para el control de riesgo en la salida `act`. La model card menciona que el bucle reduce el error de calibración (Brier de 0,4004 a 0,3901). No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Las partes multimodales del modelo base se han omitido del checkpoint, con cero cambio en las probabilidades de respuesta.

## Capacidades

- Toma de decisiones estructuradas sin generación de tokens: selección entre hasta 255 opciones (`choice`), sí/no (`noul`), puntuación ordinal (`score`), etiquetado múltiple (`multi`) y decisión de acción con control de riesgo (`act`).
- Razonamiento de múltiples pasos mediante bucle adaptativo: las consultas difíciles repiten el núcleo MoE antes de decidir.
- Calibración de confianza con predicción conformal y control del error de calibración (Brier).
- Razonamiento de nivel graduado en STEM (evaluado en GPQA-Diamond).
- Capacidades multilingües limitadas a inglés y polaco.
- No soporta tool calling ni function calling en el sentido habitual: la salida es una decisión tipada, no texto ni llamadas a herramientas.
- No dispone de modo de pensamiento generativo con etiquetas think; el "razonamiento" se materializa como pasadas recurrentes internas, no como texto intermedio.
- No conserva capacidades de visión ni audio: las partes multimodales del modelo base fueron eliminadas del checkpoint.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo puede clasificar cada incidencia en una de hasta 255 categorías (`choice`) con probabilidad calibrada, lo que permite derivar automáticamente al equipo adecuado y priorizar por confianza.
- Moderación de contenido binaria: con la salida `noul` (sí/no) y calibración conformal, se puede construir un filtro de admisión con umbral de riesgo controlado, derivando a revisión humana los casos de baja confianza.
- Scoring ordinal de leads o riesgo crediticio: la salida `score` produce puntuaciones ordinales adecuadas para rankings y colas de priorización donde el orden importa más que el valor exacto.
- Etiquetado multietiqueta de documentos: la salida `multi` permite asignar varias categorías simultáneas a un mismo texto (por ejemplo, temas y sentimiento) en pipelines de ingesta documental.
- Agentes con decisión de acción controlada: la salida `act` con control de riesgo permite que un agente elija entre un conjunto acotado de acciones solo cuando la probabilidad supera un umbral conformal, evitando actuaciones inseguras.
- Evaluación automática de exámenes o QA de opción múltiple: la selección entre opciones con calibración es directamente aplicable a benchmarks tipo MMLU o GPQA sin necesidad de parsear texto generado.
- Sistemas de decisión en producción con requisitos de latencia: con 3,8B activos y 18,8–25,3 decisiones por segundo según modo, encaja en servicios de alta concurrencia donde un modelo denso de 26B sería demasiado lento.

## Benchmarks y rendimiento

Resultados medidos por el motor (`/v1/systemone`) según la model card:

| Benchmark | T=1 (base) | Bucle adaptativo | Ganancia |
|---|---|---|---|
| Enterprise Decisions (6.000 tareas) | 81,28% | 81,66% | +0,38 |
| Enterprise Core Track | 85,10% | 85,15% | +0,05 |
| Suite general de 21 benchmarks | 73,61% | 73,97% | +0,35 |
| GPQA-Diamond | 46,94% | 50,51% | +3,57 |
| Error de calibración (Brier) | 0,4004 | 0,3901 | −0,0103 |

Rendimiento y VRAM:

| Configuración | Throughput | VRAM lista |
|---|---|---|
| T=1 (`--varloop-passes 1`) | 25,3 dec/s | 48,8 GiB |
| Bucle adaptativo (`--mode fast`) | 18,8 dec/s | 48,8 GiB |
| Edición edge (`--mode fp8`) | 24,4 dec/s (p50 347,5 ms) | 35,13 GiB |

El bucle mejora 13 de los 21 benchmarks de la suite general. En modo base supera al 12B denso `basal-cortex-1.0-max` en +3,79 puntos en Enterprise Decisions y +1,83 en la suite general.

## Requisitos de hardware

- VRAM estimada: 48,8 GiB en 16-bit con `--mode fast`; 35,1 GiB en la edición `expert-edge` con `--mode fp8`.
- GPU recomendadas: A100 80 GB, H100, o cualquier GPU con al menos 48 GB para el checkpoint principal; la edición edge baja el requisito a unos 35 GB.
- No cabe en GPUs de consumo de 24 GB (RTX 4090, 3090); la variante `ultra-compact` del 31B sí está pensada para 24 GB, pero este modelo no tiene equivalente compacto publicado.
- Despliegue: exclusivamente mediante `basal-engine >= 3.0.5` sobre NVIDIA, en `--mode fast` o `--mode fp8`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 25,3 decisiones/s en T=1, 18,8 dec/s con bucle adaptativo, 24,4 dec/s en la edición edge (p50 347,5 ms).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Enterprise Decisions | Suite 21 | VRAM | Licencia |
|---|---|---|---|---|---|---|
| basal-cortex-1.0-expert (26B MoE) | 25,2B | 3,8B | 81,66% | 73,97% | 48,8 GiB | Apache-2.0 |
| basal-cortex-1.0-max (12B denso) | 12B | 12B | 78,73% | 71,63% | 34,4 GiB | Apache-2.0 |
| basal-cortex-1.0-ultra (31B denso) | 31B | 31B | 88,02% | 77,13% | 84,9 GiB | Apache-2.0 |
| basal-omni-2.0-max (12B, previo) | 12B | 12B | 77,49% | 71,78% | ~28 GiB | no disponible |

Frente a modelos generativos de propósito general del mismo tamaño (por ejemplo, el propio Gemma 4 26B-A4B), no hay comparación directa disponible porque la tarea y el formato de salida difieren.

## Limitaciones y advertencias

- Dependencia total del motor propietario `basal-engine >= 3.0.5`: no funciona con stacks estándar como transformers, vLLM o llama.cpp, lo que limita la portabilidad y añade un riesgo de proveedor.
- Solo inglés y polaco; no hay soporte documentado de castellano ni de otros idiomas.
- Solo emite decisiones tipadas: no genera texto libre, por lo que no sirve para tareas de redacción, resumen o diálogo abierto.
- No dispone de visión ni audio pese a derivar de un modelo multimodal, porque esas partes se eliminaron del checkpoint.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar casos de uso con entradas largas.
- Riesgo de alucinación estructural: aunque la salida es discreta, una decisión mal calibrada puede ser errónea con alta confianza; el control conformal mitiga pero no elimina este riesgo.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; al derivar de Gemma 4 hereda los sesgos potenciales del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar los términos del motor `basal-engine`, que no se detallan en la model card.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta: ecosistema muy incipiente, con poca validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remek/basal-cortex-1.0-expert
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante max (12B): https://huggingface.co/Remek/basal-cortex-1.0-max
- Variante ultra (31B): https://huggingface.co/Remek/basal-cortex-1.0-ultra
- Variante edge (12B): https://huggingface.co/Remek/basal-cortex-1.0-edge
- Variante expert-edge (26B MoE): https://huggingface.co/Remek/basal-cortex-1.0-expert-edge
- Variante ultra-edge (31B): https://huggingface.co/Remek/basal-cortex-1.0-ultra-edge
- Variante ultra-compact (31B, 24 GB): https://huggingface.co/Remek/basal-cortex-1.0-ultra-compact
- Modelo previo de la familia: https://huggingface.co/Remek/basal-omni-2.0-max
