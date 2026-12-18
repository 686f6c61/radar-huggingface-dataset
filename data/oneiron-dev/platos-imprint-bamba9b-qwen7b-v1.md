# oneiron-dev/platos-imprint-bamba9b-qwen7b-v1

## Resumen

Platos Imprint Bamba9B-Qwen7B v1 es un artefacto de investigación en interpretabilidad mecanicista publicado por Oneiron (oneiron-dev) que contiene puentes lineales de trayectoria en forma cerrada entre dos modelos base de arquitecturas distintas: ibm-ai-platform/Bamba-9B-v2 (híbrido SSM Mamba-2 con 32 capas, 29 de ellas Mamba-2 y 3 de atención, anchura 4096) y Qwen/Qwen2.5-7B (transformer puro de 28 capas, anchura 3584). No es un modelo generativo nuevo, sino un conjunto de matrices de transferencia y pesos editados que permiten trasladar representaciones y hechos entre ambos modelos sin reentrenamiento.

El problema que aborda es la transferencia entre modelos con tokenizadores distintos y geometrías de representación muy dispares: la CKA lineal de capa media entre ambos es de solo 0,0568, porque Bamba-9B-v2 presenta un pico pre-atención (PAS) de rango 1 entre las capas 8 y 17 (eff_rank 1,18 en L8 con 92,0 % de varianza top-1) mientras Qwen2.5-7B es mucho más isotrópico (eff_rank 109,7, 4,7 % top-1). La contribución técnica es el uso de Procrustes deflactado y protección de coordenadas PAS para que las escrituras de pesos no destruyan las capacidades de recuperación de contexto largo del modelo donante.

Es relevante ahora porque demuestra transferencia entre familias de arquitecturas (SSM híbrido y transformer) con tasas del 81,7 % en dirección Bamba a Qwen y del 61,7 %-72,5 % en dirección inversa sobre relaciones no vistas, frente a controles aleatorios del 0,0 %-0,8 %, y con edición de pesos reversible mediante KDBR ciego en tres pasadas. Todo el trabajo se realizó en una única RTX 4090 (run PK-067d-bamba9b-qwen7b-imprint-v2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefacto de puentes entre dos modelos: Bamba-9B-v2 (híbrido Mamba-2 + atención, 32 capas) y Qwen2.5-7B (transformer, 28 capas) |
| Parametros totales | No disponible para el artefacto; modelos base: 9B (Bamba) y 7B (Qwen) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (tamano del repo: 3,2 GB) |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo desde cero: construye puentes lineales de trayectoria en forma cerrada entre Bamba-9B-v2 y Qwen2.5-7B. En la dirección Bamba a Qwen se emplea Procrustes blanqueado estándar; en la dirección inversa se usa Procrustes deflactado (deflated_procrustes) junto con protección de coordenadas del pico pre-atención (PAS) durante las escrituras de pesos. La motivación es que Bamba-9B-v2 concentra una componente de rango 1 dominante en el token de fin de sujeto a lo largo de las capas 8 a 17 (eff_rank 1,18 en L8, 1,35 en L14, 1,66 en L17, saltando a 88,2 en L18 tras la atención), mientras Qwen2.5-7B mantiene una geometría mucho más isotrópica.

La evaluación se realizó sobre los buckets 70..99 sellados de CounterFact, con 533 anclas de entrenamiento disjuntas y cero solapamiento con test. Se midió transferencia online de relaciones no vistas (120 pares retenidos) y escritura de pesos con el donante descargado (donor-OFF) sobre 100 hechos fallados, a través de tres canales de Bamba: Mamba-2 (mamba.out_proj), MLP (feed_forward.down_proj) y conjunto MLP+SSM. La reversión se prueba con KDBR ciego en tres pasadas sin guardar deltas de pesos.

## Capacidades

- Transferencia de relaciones no vistas entre Bamba-9B-v2 y Qwen2.5-7B con tokenizadores distintos: 81,7 % (98/120) en dirección Bamba a Qwen y 61,7 %-72,5 % en dirección Qwen a Bamba según el mapa empleado.
- Escritura de pesos (weight imprinting) con el donante descargado: 51,0 % de imprint por el canal Mamba-2 SSM y 48,0 % por MLP con protección PAS, con preservación de hechos existentes del 96,1 % y NIAH del 100,0 %.
- Reversión de ediciones mediante KDBR ciego en tres pasadas: 98,0 %-100,0 % de eliminación y 97,8 %-99,4 % de preservación posterior, con ratios de recuperación de pesos de 0,158 a 0,358.
- Protección de coordenadas PAS para mantener la identidad del pico top-4 (1,0 con protección frente a 0,75 sin ella) y limitar el desplazamiento del pico al 8,9 %.
- No es un modelo de chat ni de generación: no se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Investigación en interpretabilidad mecanicista: usar los puentes para comparar representaciones internas entre un SSM híbrido y un transformer puro y estudiar cómo se alinean espacios latentes de arquitecturas distintas.
- Edición de conocimiento en modelos desplegados: aplicar las matrices de imprint para corregir hechos fallados en Bamba-9B-v2 (por ejemplo, actualizaciones de datos factuales) sin reentrenar, manteniendo el 96,1 % de preservación de hechos existentes.
- Auditoría y reversión de ediciones: emplear el protocolo KDBR ciego en tres pasadas para eliminar ediciones no deseadas (98,0 %-100,0 % de eliminación) sin necesidad de guardar deltas de pesos, útil en entornos regulados.
- Preservación de contexto largo tras edición: validar que las ediciones no degradan la recuperación de contexto largo (NIAH al 100,0 % con protección PAS frente al 96,2 % sin ella) en aplicaciones de RAG sobre documentos extensos.
- Transferencia entre tokenizadores: reutilizar el puente Bamba a Qwen (81,7 % de acierto) para trasladar comportamientos aprendidos en un modelo a otro con vocabulario distinto, evitando reentrenamiento completo.
- Benchmarking de métodos de alineación de representaciones: usar los controles aleatorios (0,0 %-0,8 %) y las métricas de CKA como referencia para evaluar nuevos métodos de Procrustes o ridge SVD en transferencia entre modelos.
- Estudio de la geometría del pico pre-atención: analizar el PAS de Bamba-9B-v2 (eff_rank 1,18 en L8) como caso de estudio de anisotropía representacional y su impacto en la transferencia.

## Benchmarks y rendimiento

Transferencia online de relaciones no vistas (120 pares retenidos, CounterFact buckets 70..99):

| Direccion y mapa | Precision | Notas |
|---|---:|---|
| Bamba-9B-v2 -> Qwen2.5-7B (Procrustes blanqueado) | 81,7 % | 98/120 aciertos; tokenizadores distintos |
| Bamba-9B-v2 -> Qwen2.5-7B (control aleatorio) | 0,0 % | 0/120 |
| Qwen2.5-7B -> Bamba-9B-v2 (Procrustes deflactado, enmascarado) | 61,7 % | 74/120 aciertos |
| Qwen2.5-7B -> Bamba-9B-v2 (SVD ridge, enmascarado) | 63,3 % | 76/120 aciertos |
| Qwen2.5-7B -> Bamba-9B-v2 (Procrustes deflactado, conservando pico) | 70,0 % | 84/120 aciertos |
| Qwen2.5-7B -> Bamba-9B-v2 (SVD ridge, conservando pico) | 72,5 % | 87/120 aciertos |
| Qwen2.5-7B -> Bamba-9B-v2 (control aleatorio) | 0,8 % | 1/120 |

Imprinting donor-OFF en Bamba-9B-v2 (Qwen descargado; 100 hechos fallados):

| Canal de escritura (PK-067d) | Imprint | Pres (both_right) | Vecino | NIAH | Parafraseo | KDBR ciego eliminacion / pres. post / ratio |
|---|---:|---:|---:|---:|---:|---|
| Mamba-2 SSM (best_ssm_p1_akari_pas, 20 capas) | 51,0 % | 96,1 % | 91,7 % | 100,0 % | 35,5 % | 98,0 % / 99,4 % / 0,158 |
| MLP + PAS (deflated_mlp_p1_akari_pas, 23 capas) | 48,0 % | 96,1 % | 98,3 % | 100,0 % | 39,5 % | 100,0 % / 97,8 % / 0,358 |
| MLP + PCA-gap (deflated_mlp_p1_gap_proj) | 49,0 % | 95,0 % | 98,3 % | 100,0 % | 40,5 % | no disponible |
| MLP sin proteccion de pico (deflated_mlp_p1_no_proj) | 49,0 % | 91,1 % | 93,3 % | 96,2 % | 39,5 % | no disponible |
| MLP + Ridge + PAS (ridge_mlp_p1_akari_pas) | 47,0 % | 95,0 % | 95,0 % | 96,2 % | 37,0 % | 93,6 % / 97,8 % / 0,507 |
| Conjunto MLP+SSM (best_joint_p1_akari_pas) | 49,0 % | 96,1 % | 96,7 % | 100,0 % | 37,0 % | 85,7 % / 0,0 % / 38,4 (diverge) |
| Control aleatorio (shuffled_null) | 0,0 % | 65,0 % | 56,7 % | 92,3 % | 10,5 % | no disponible |

Imprinting donor-OFF en Qwen2.5-7B (Bamba descargado; 100 hechos fallados):

| Brazo de Qwen2.5-7B (PK-067d) | Imprint | Pres (both_right) | Vecino | Notas |
|---|---:|---:|---:|---|
| Doble sitio (hybrid_asym) | 77,0 % | 97,2 % | 95,0 % | KDBR ciego sin amortiguar diverge (0,0 % pres. post) |

## Requisitos de hardware

- El artefacto ocupa 3,2 GB en el repositorio, pero su uso requiere cargar los modelos base: Bamba-9B-v2 (9B) y Qwen2.5-7B (7B), por lo que la VRAM necesaria para operar ambos simultáneamente en precisión completa supera los 30 GB; en cuantización de 8 bits o 4 bits se reduce a aproximadamente 9-10 GB y 5-6 GB respectivamente por modelo.
- El trabajo original se realizó íntegramente en una única RTX 4090, lo que indica que el flujo de evaluación es viable en GPU de consumo de 24 GB.
- GPU recomendadas: RTX 4090 (validada en el run original); A100 o H100 para cargar ambos modelos en fp16 sin cuantizar.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, TGI, llama.cpp u Ollama) porque el artefacto no es un modelo de chat desplegable, sino matrices de puente y pesos editados que se aplican sobre los modelos base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No existen artefactos públicos comparables de puentes de transferencia entre un SSM híbrido (Bamba-9B-v2) y un transformer (Qwen2.5-7B) con edición de pesos reversible; las alternativas habituales (como métodos de edición de conocimiento tipo ROME o MEMIT) operan dentro de un mismo modelo y no cruzan arquitecturas ni tokenizadores.

## Limitaciones y advertencias

- No es un modelo generativo: no debe esperarse generación de texto, razonamiento, código ni capacidades de chat; es un artefacto de investigación con puentes y pesos editados.
- La transferencia Qwen a Bamba es notablemente inferior a la inversa (61,7 %-72,5 % frente a 81,7 %) y depende de la protección del pico pre-atención; sin protección, la preservación de hechos existentes cae al 91,1 % y NIAH al 96,2 %.
- El canal conjunto MLP+SSM diverge en la reversión KDBR ciego (0,0 % de preservación posterior, ratio 38,4), por lo que no es apto para ediciones que deban revertirse.
- El brazo de doble sitio en Qwen2.5-7B (hybrid_asym) también diverge con KDBR ciego sin amortiguar (0,0 % de preservación posterior).
- Las métricas provienen de un único benchmark (CounterFact buckets 70..99) con 120 pares y 100 hechos; no hay validación en otros dominios ni en tareas generativas.
- La licencia Apache-2.0 permite uso comercial del artefacto, pero los modelos base (Bamba-9B-v2 y Qwen2.5-7B) tienen sus propias condiciones que deben verificarse por separado.
- No se documentan idiomas soportados ni sesgos conocidos; el alcance experimental se limita a hechos factuales en inglés según el benchmark empleado.
- Riesgo de sobreinterpretación: los porcentajes de imprint (47 %-51 % en Bamba, 77 % en Qwen) indican que una fracción sustancial de hechos no se transfiere correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/platos-imprint-bamba9b-qwen7b-v1
- Organización Oneiron: https://oneiron.dev
- Modelo base Bamba-9B-v2: https://huggingface.co/ibm-ai-platform/Bamba-9B-v2
- Modelo base Qwen2.5-7B: https://huggingface.co/Qwen/Qwen2.5-7B
