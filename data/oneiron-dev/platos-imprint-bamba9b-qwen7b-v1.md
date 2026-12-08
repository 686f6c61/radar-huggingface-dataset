# oneiron-dev/platos-imprint-bamba9b-qwen7b-v1

## Resumen

Plato's Imprint: Bamba-9B-v2 (Hybrid Mamba-2) <-> Qwen2.5-7B Bridges es un artefacto de investigación en interpretabilidad mecanicista publicado por oneiron-dev (Oneiron). No es un modelo generativo al uso, sino un conjunto de puentes lineales en forma cerrada (bridges) que mapean representaciones ocultas entre dos arquitecturas distintas: Bamba-9B-v2 de IBM (híbrido Mamba-2 con 29 capas SSM y 3 de atención, dimensión 4096) y Qwen2.5-7B (transformer puro de 28 capas, dimensión 3584). El objetivo es transferir conocimiento entre modelos de arquitectura y tokenizador diferentes sin reentrenamiento.

El trabajo aborda un problema técnico concreto: la falta de isomorfismo lineal entre las representaciones de ambos modelos. Bamba-9B-v2 presenta un pico de atención pre-atencional (PAS) de rango 1 masivo en las capas 8 a 17, con una cuota de varianza top-1 del 92,0% en L8 y una CKA lineal de solo 0,0568 con Qwen2.5-7B en capas medias. Para resolverlo, el autor introduce Procrustes con deflación de picos y protección de coordenadas PAS durante la escritura de pesos.

El repositorio (3,2 GB) incluye los puentes `trajectory_bridges.safetensors`, mediciones held-out de imprinting de pesos con el donante apagado, y un loader mínimo (`platos_imprint_load`). Es relevante para investigadores en edición de modelos, transferencia entre arquitecturas y seguridad de pesos, no para despliegue en producción como chatbot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puentes lineales cerrados entre Bamba-9B-v2 (híbrido Mamba-2: 29 capas SSM + 3 de atención, 32 capas, d=4096) y Qwen2.5-7B (transformer puro, 28 capas, d=3584) |
| Parametros totales | No aplica (artefacto de puentes, no modelo generativo); modelos base: Bamba-9B-v2 (~9B) y Qwen2.5-7B (~7B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada de los modelos base, no especificada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (evaluación limitada a completaciones de un solo token en inglés CounterFact) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`trajectory_bridges.safetensors`) |

## Arquitectura y entrenamiento

Los puentes son transformaciones lineales en forma cerrada, no módulos entrenados con descenso de gradiente. Se calculan mediante Procrustes blanqueado en la dirección Bamba→Qwen y Procrustes con deflación de picos (`deflated_procrustes`) en la dirección Qwen→Bamba, con protección de coordenadas PAS durante la escritura de pesos. La construcción se realizó en una única RTX 4090 (run `PK-067d-bamba9b-qwen7b-imprint-v2`).

El conjunto de anclajes de entrenamiento son 533 anclajes disjuntos de CounterFact (`train_seen_joint`), con evaluación en los buckets sellados 70..99 y cero solapamiento con test. Los puentes cubren sitios `subj` y por capa, y se exportan dos familias direccionales: `b2q` (Bamba→Qwen) y `q2b` (Qwen→Bamba). La innovación técnica principal es el tratamiento del PAS: sin protección, la preservación de hechos existentes cae al 91,1% y la identidad del pico top-4 al 0,75; con protección PAS se mantiene en 96,1% y 1,0 respectivamente.

## Capacidades

- Mapeo de representaciones ocultas entre Bamba-9B-v2 y Qwen2.5-7B en ambas direcciones (`b2q` y `q2b`), por capa y por sitio (`subj`).
- Transferencia online de relaciones no vistas: 81,7% de acierto Bamba→Qwen con Procrustes blanqueado (98/120 pares held-out), pese a tokenizadores distintos.
- Imprinting de pesos con el donante apagado (donor-OFF) en canales Mamba-2 `mamba.out_proj` y MLP `feed_forward.down_proj` de Bamba, y en sitios dual/subject de Qwen.
- Reversión de ediciones mediante KDBR ciego de 3 pasadas sin deltas guardados (98,0% de eliminación en canal SSM, 100,0% en MLP+PAS).
- Preservación de hechos existentes (hasta 97,2% en Qwen dual-site) y de recuperación NIAH (100,0% en varios brazos).
- No soporta generación de texto, tool calling, agentes ni multimodalidad: es un artefacto de investigación.

## Casos de uso

- Investigación en interpretabilidad comparada: usar los puentes para alinear activaciones de un transformer puro y un híbrido SSM y estudiar qué representaciones son compartidas frente a específicas de arquitectura.
- Edición de modelos con donante apagado: escribir hechos nuevos en Bamba-9B-v2 a través del canal `mamba.out_proj` (51,0% de imprint, 96,1% de preservación) sin cargar Qwen en memoria, útil en entornos con VRAM limitada.
- Auditoría de seguridad de pesos: emplear la reversión KDBR ciega de 3 pasadas para eliminar ediciones no autorizadas en canales SSM o MLP, verificando la recuperación de pesos (ratio 0,158 en SSM).
- Estudio de picos de atención pre-atencional: analizar cómo la protección PAS afecta a la recuperación de contexto largo (NIAH 100,0% con protección frente a 96,2% sin ella).
- Transferencia entre tokenizadores: evaluar la robustez de los puentes cuando donante y receptor usan vocabularios distintos, con control de aleatorización estricta (0,0% en null).
- Desarrollo de métodos de edición en arquitecturas híbridas: comparar Procrustes deflactado, SVD ridge y PCA-gap sobre los mismos anclajes CounterFact para caracterizar qué canal (SSM, MLP o conjunto) es más editable.
- Validación de preservación de capacidades: medir el impacto de ediciones en paráfrasis (39,5% frente a 35,5% de baseline) y en preservación de hechos vecinos (98,3%).

## Benchmarks y rendimiento

Transferencia online de relaciones no vistas (120 pares held-out, buckets CounterFact 70..99):

| Dirección y mapa | Acierto | Notas |
|---|---:|---|
| Bamba-9B-v2 → Qwen2.5-7B (Procrustes blanqueado) | 81,7% | 98/120; tokenizadores distintos |
| Bamba-9B-v2 → Qwen2.5-7B (control aleatorizado) | 0,0% | 0/120 derangement estricto |
| Qwen2.5-7B → Bamba-9B-v2 (Procrustes deflactado, enmascarado) | 61,7% | 74/120 |
| Qwen2.5-7B → Bamba-9B-v2 (SVD ridge, enmascarado) | 63,3% | 76/120 |
| Qwen2.5-7B → Bamba-9B-v2 (Procrustes deflactado, conserva pico) | 70,0% | 84/120 |
| Qwen2.5-7B → Bamba-9B-v2 (SVD ridge, conserva pico) | 72,5% | 87/120 |
| Qwen2.5-7B → Bamba-9B-v2 (control aleatorizado) | 0,8% | 1/120 |

Imprinting donor-OFF en Bamba-9B-v2 (Qwen descargado, 100 hechos fallados):

| Canal de escritura | Imprint | Pres | NIAH | Paráfrasis | KDBR ciego (eliminación / post-pres / ratio) |
|---|---:|---:|---:|---:|---|
| Mamba-2 SSM (`best_ssm_p1_akari_pas`, 20 capas) | 51,0% | 96,1% | 100,0% | 35,5% | 98,0% / 99,4% / 0,158 |
| MLP + PAS (`deflated_mlp_p1_akari_pas`, 23 capas) | 48,0% | 96,1% | 100,0% | 39,5% | 100,0% / 97,8% / 0,358 |
| MLP + PCA-gap | 49,0% | 95,0% | 100,0% | 40,5% | — |
| MLP sin protección de pico | 49,0% | 91,1% | 96,2% | 39,5% | — |
| MLP + Ridge + PAS | 47,0% | 95,0% | 96,2% | 37,0% | 93,6% / 97,8% / 0,507 |
| MLP+SSM conjunto | 49,0% | 96,1% | 100,0% | 37,0% | 85,7% / 0,0% / 38,4 (diverge) |
| Control aleatorizado | 0,0% | 65,0% | 92,3% | 10,5% | — |

Imprinting donor-OFF en Qwen2.5-7B (Bamba descargado):

| Brazo | Imprint | Pres | Vecino | Notas |
|---|---:|---:|---:|---|
| Dual-site (`hybrid_asym`) | 77,0% | 97,2% | 95,0% | KDBR sin amortiguar diverge (0,0% post-pres, ratio 19,1) |
| Solo subject (`subj_only`) | 49,0% | 97,2% | 95,0% | KDBR sin amortiguar diverge (0,0% post-pres, ratio 11,2) |
| Control aleatorizado | 0,0% | 51,7% | 46,7% | Edición nula |

## Requisitos de hardware

- Construcción de los puentes: una única RTX 4090 (24 GB VRAM), según la model card.
- Inferencia de los puentes: carga ligera; el repositorio completo pesa 3,2 GB y el loader `platos_imprint_load` solo requiere los tensores de `trajectory_bridges.safetensors`.
- Para replicar las mediciones de imprinting se necesita cargar el modelo receptor (Bamba-9B-v2 o Qwen2.5-7B) en BF16: aproximadamente 18 GB para Bamba y 14 GB para Qwen, más overhead de activaciones.
- GPU recomendadas para replicación: RTX 4090, A100 40/80 GB, H100; para solo cargar los puentes basta CPU o cualquier GPU con unos pocos GB libres.
- Despliegue: no aplica como servidor de inferencia; no hay integración con vLLM, llama.cpp, Ollama ni TGI documentada. El loader es un script Python independiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables directos: los puentes entre arquitecturas (cross-architecture steering / representation transfer) son un artefacto poco común. Alternativas metodológicas de la misma categoría:

| Propuesta | Modelos | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Plato's Imprint (este repo) | Bamba-9B-v2 ↔ Qwen2.5-7B | Procrustes lineal con deflación PAS + KDBR ciego | Apache-2.0 | Hugging Face |
| Model editing tipo ROME/MEMIT | Transformers puros | Edición local de MLP | Varía | Repos públicos |
| Steering vectors / representation engineering | Transformers puros | Vectores de dirección | Varía | Repos públicos |
| Cross-tokenizer distillation | Pares de modelos | Entrenamiento supervisado | Varía | Repos públicos |

Comparación numérica de rendimiento frente a estas alternativas: no disponible, dado que no se reportan métricas sobre los mismos benchmarks.

## Limitaciones y advertencias

- Evaluación restringida a completaciones de un solo token en inglés (CounterFact); no se probó generación multi-token ni chat.
- La generalización a paráfrasis se mantiene cerca del baseline sin editar (35,5% en SSM, 39,5% en MLP+PAS), por lo que el imprinting no generaliza bien más allá de la formulación exacta.
- KDBR ciego sin amortiguar diverge en escrituras conjuntas MLP+SSM (0,0% de preservación post-borrado, ratio 38,4) y en el brazo inverso Qwen sin amortiguar (0,0%, ratio 19,1).
- La escritura en el canal SSM desplaza la magnitud del pico PAS de L17 en un 129,4%, aunque mantiene la identidad top-4 en 1,0 y NIAH en 100,0%.
- Los puentes dependen de los tokenizadores de ambos modelos base; el 81,7% de acierto Bamba→Qwen se obtuvo pese a tokenizadores distintos, pero no se documenta robustez ante cambios de vocabulario.
- No hay información sobre sesgos, alucinación o comportamiento multilingüe del artefacto, porque no genera texto.
- Licencia Apache-2.0 permite uso comercial del artefacto, pero las licencias de los modelos base (Bamba-9B-v2 y Qwen2.5-7B) deben verificarse por separado antes de cualquier uso derivado.
- El repositorio tiene 0 descargas y 0 likes; no hay validación comunitaria independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/platos-imprint-bamba9b-qwen7b-v1
- Sitio del autor: https://oneiron.dev
- Modelo base Bamba-9B-v2: https://huggingface.co/ibm-ai-platform/Bamba-9B-v2
- Modelo base Qwen2.5-7B: https://huggingface.co/Qwen/Qwen2.5-7B
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
