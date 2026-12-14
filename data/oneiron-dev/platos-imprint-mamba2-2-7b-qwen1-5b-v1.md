# oneiron-dev/platos-imprint-mamba2-2.7b-qwen1.5b-v1

## Resumen

Platos Imprint es un artefacto de interpretabilidad mecanística desarrollado por Oneiron que contiene puentes lineales bidireccionales entre dos modelos de arquitecturas radicalmente distintas: el modelo de espacio de estados puro Mamba-2 de 2.7B parámetros (AntonV/mamba2-2.7b-hf, sin capas de atención) y el Transformer con atención de query agrupada Qwen2.5-1.5B. Los puentes se construyen mediante Procrustes blanqueado en forma cerrada, sin ningún paso de gradiente ni LoRA, y permiten transferir estados ocultos factuales entre ambos modelos pese a tener tokenizadores, anchuras y profundidades diferentes (CKA lineal de capa media de 0.372).

El paquete incluye además pesos de "impronta" (imprinting) que escriben directamente los estados mapeados en las proyecciones `mixer.out_proj` de Mamba-2 y `mlp.down_proj` de Qwen, de modo que el modelo donante puede descargarse tras la escritura. Se acompaña de un mecanismo de borrado ciego KDBR-3 que elimina esas escrituras sin necesidad de guardar copias de los pesos base ni deltas. Todo el proceso se ejecutó en una única RTX 4090 con un pico de 12.12 GiB de VRAM y produce 174 tensores en `trajectory_bridges.safetensors`.

Es relevante ahora porque demuestra que la transferencia de conocimiento entre modelos de atención pura y modelos SSM es viable con métodos lineales cerrados y sin reentrenamiento, lo que abre vías para edición de modelos, auditoría de representaciones y migración de hechos entre arquitecturas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puentes lineales Procrustes blanqueados entre Mamba-2 (SSM puro, sin atención) y Qwen2.5-1.5B (Transformer GQA) |
| Parametros totales | No aplica (artefacto de puentes); modelos base: 2.7B (Mamba-2) y 1.5B (Qwen2.5) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (evaluado en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`trajectory_bridges.safetensors`, 174 tensores) |

## Arquitectura y entrenamiento

El artefacto no es un modelo generativo sino un conjunto de matrices de proyección lineal ajustadas en forma cerrada mediante Procrustes blanqueado sobre 661 anclas de entrenamiento disjuntas (`train_seen_joint=661`), cubriendo 18 capas de Qwen y 21 capas de Mamba-2. El ajuste no emplea ningún paso de gradiente ni adaptadores LoRA; los puentes mapean estados ocultos de capa media entre ambos modelos pese a las diferencias de tokenizador, anchura y profundidad.

La innovación técnica principal es el "imprinting" de pesos con blanqueado suave de covarianza de fondo `S155` (con `n_bg_keys=2048`), que escribe los estados mapeados en `mixer.out_proj` de Mamba-2 o `mlp.down_proj` de Qwen y permite descargar el donante. El borrado ciego KDBR-3 elimina las escrituras sin copia previa de los pesos base. El run `PK-066i-mamba2-qwen-release-v2` se ejecutó en una sola RTX 4090 con pico de 12.12 GiB de VRAM.

## Capacidades

- Transferencia bidireccional de estados ocultos factuales entre Mamba-2 2.7B y Qwen2.5-1.5B mediante puentes lineales Procrustes blanqueados.
- Escritura de hechos mapeados directamente en pesos de proyección (`mixer.out_proj` en Mamba-2, `mlp.down_proj` en Qwen) con el modelo donante descargado.
- Borrado ciego de escrituras mediante KDBR-3 sin guardar copias de pesos base ni deltas.
- Transferencia de relaciones no vistas en entrenamiento (evaluada con `n=91` pares).
- Escritura y borrado continuos (25 ciclos secuenciales verificados).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un artefacto de interpretabilidad, no un modelo de chat.

## Casos de uso

- Auditoría de representaciones entre arquitecturas: usar los puentes para comparar cómo Mamba-2 y Qwen codifican las mismas entidades factuales, midiendo CKA y tasas de transferencia en relaciones no vistas.
- Edición de modelos sin reentrenamiento: escribir hechos mapeados en `mixer.out_proj` de Mamba-2 o `mlp.down_proj` de Qwen para corregir respuestas factuales en un único paso cerrado.
- Migración de conocimiento entre arquitecturas: transferir hechos de un Transformer a un SSM puro para evaluar si Mamba-2 puede retener información sin capas de atención.
- Borrado seguro de ediciones: aplicar KDBR-3 para eliminar escrituras de hechos sin conservar copias de los pesos base, útil en entornos con restricciones de almacenamiento o privacidad.
- Investigación en interpretabilidad mecanística: usar los 174 tensores de `trajectory_bridges.safetensors` como base para estudiar alineación de subespacios entre SSM y Transformer.
- Evaluación de ciclos write/erase en producción: validar la estabilidad de ediciones continuas (98.5% de preservación tras 25 ciclos) antes de desplegar técnicas de edición en modelos mayores.
- Estudio de localización por profundidad: emplear el imprinting solo en tokens de sujeto para analizar en qué bandas de capas (temprana, media, tardía) se concentra la recuperación factual en Mamba-2.

## Benchmarks y rendimiento

Transferencia de relaciones no vistas (`n=91` pares, sin solapamiento con entrenamiento):

| Direccion y metodo | Precision | Aciertos | Contraste vs shuffled (IC bootstrap) |
|---|---:|---:|---:|
| Mamba-2 2.7B -> Qwen2.5-1.5B (Procrustes blanqueado multicapa) | 72.5% | 66/91 | +71.4% [62.6%, 80.2%] |
| Mamba-2 -> Qwen (null derangement shuffled) | 1.1% | 1/91 | baseline |
| Qwen2.5-1.5B -> Mamba-2 2.7B (Procrustes blanqueado, subject-masked) | 51.6% | 47/91 | +51.6% [40.7%, 62.6%] |
| Qwen -> Mamba-2 (sin máscara) | 48.4% | 44/91 | — |
| Qwen -> Mamba-2 (null derangement shuffled) | 0.0% | 0/91 | baseline |

Imprinting Transformer -> Mamba-2 `mixer.out_proj` (Qwen descargado, `n=100` hechos fallidos):

| Brazo | Precision imprint | Pres. both-right | Pres. vecino | Deriva de pesos | Eliminacion KDBR-3 | Pres. post-borrado | Deriva post-borrado |
|---|---:|---:|---:|---:|---:|---:|---:|
| `s155_dual_p1_g25` (mejor) | 63.0% | 95.0% | 97.5% | 28.7% | 96.8% | 97.5% | 3.73% |
| `s155_dual_p1_g80` (menor deriva) | 62.0% | 95.5% | 97.5% | 22.7% | 95.2% | 99.0% | 2.16% |
| `dual_p1_mu15` (null-space duro) | 63.0% | 93.0% | 93.8% | 54.0% | 95.2% | 96.5% | 14.15% |
| `subj_only_p1_mu15` (solo sujeto) | 31.0% | 91.0% | 95.0% | 41.4% | 87.1% | 98.5% | 7.58% |
| `shuffled_dual_p2_mu05` (null) | 0.0% | 1.0% | 0.0% | 180.0% | — | — | — |

Imprinting Mamba-2 -> Transformer `mlp.down_proj` (Mamba-2 descargado, `n=87` hechos fallidos):

| Brazo | Precision imprint | Pres. both-right | Pres. vecino | Deriva de pesos | Eliminacion KDBR-3 | Pres. post-borrado | Deriva post-borrado |
|---|---:|---:|---:|---:|---:|---:|---:|
| `s155_dual_p1_g80` (mejor) | 55.2% | 97.0% | 95.0% | 8.96% | 97.9% | 98.5% | 2.46% |
| `s155_dual_p1_g25` | 54.0% | 97.0% | 93.8% | 10.98% | 95.7% | 99.0% | 3.39% |
| `hybrid_p1_mu25_50` (null-space duro) | 55.2% | 96.0% | 95.0% | 14.72% | 97.9% | 98.0% | 6.00% |
| `subj_only_p1_mu15` | 34.5% | 91.5% | 93.8% | 14.62% | 93.3% | 98.0% | 5.30% |
| `shuffled_dual_p2_mu05` (null) | 0.0% | 2.5% | 6.2% | 58.12% | — | — | — |

Otros datos: recall de paráfrasis en Mamba-2 (`n=200`) sube de 23.0% (46/200) a 32.0% (64/200) con `s155_dual_p1_g25` y a 35.0% con `hybrid_asym`. Localización por profundidad en Mamba-2 (solo sujeto): banda temprana L6–L26 28.0%, media L18–L42 33.0%, tardía L38–L58 14.0%. Ciclos write/erase en Mamba-2: 98.5% de preservación tras 25 ciclos (15.0% de deriva acumulada) frente a 99.5% con rollback exacto.

## Requisitos de hardware

- VRAM estimada: el run completo de construcción consumió 12.12 GiB de VRAM de pico en una RTX 4090; el artefacto en sí ocupa 0.9 GB en disco.
- GPU recomendadas: RTX 4090 (verificada); previsiblemente cualquier GPU con ≥16 GB para replicar el proceso, aunque no se han publicado pruebas en A100, H100 ni otras.
- Cabe en GPU consumer: sí, en RTX 4090 (12.12 GiB de pico).
- Opciones de despliegue: no disponible; no es un modelo de inferencia estándar, sino un paquete de tensores safetensors para cargar con PyTorch junto a los modelos base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado artefactos comparables de puentes lineales entre SSM puro y Transformer con las mismas características en la información proporcionada.

## Limitaciones y advertencias

- Evaluado únicamente en completaciones CounterFact de un solo token en inglés, en una sola ronda y sin repetición; no se han probado generación multi-token ni chat abierto.
- Transfiere representaciones paramétricas de entidades de capa media; los hechos en contexto que dependen de recuperación en capas tardías no se mueven mediante puentes lineales de fin de sujeto.
- El recall de paráfrasis tras el imprinting dual-site es bajo (32.0% en Mamba-2 frente a 23.0% base; 21.3% en Qwen sin mejora) porque los puentes mapean estados ocultos sin destilación completa de logits.
- El borrado ciego KDBR-3 no requiere copia previa de pesos base, pero la información detallada sobre su funcionamiento queda truncada en la model card.
- El modelo está orientado a investigación en interpretabilidad; no debe usarse como modelo conversacional ni de producción sin validación adicional.
- Licencia Apache-2.0: permite uso comercial del artefacto, pero los modelos base (Mamba-2 2.7B y Qwen2.5-1.5B) tienen sus propias licencias que deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/platos-imprint-mamba2-2.7b-qwen1.5b-v1
- Oneiron: https://oneiron.dev
- Modelo base Mamba-2: https://huggingface.co/AntonV/mamba2-2.7b-hf
- Modelo base Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
