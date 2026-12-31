# neorichi/minigolfo-moe128g-ns5-s101

## Resumen

minigolfo-moe128g-ns5-s101 es un checkpoint experimental de parámetro-golfo, una familia de modelos de lenguaje en español desarrollada por neorichi sobre el proyecto cervanteslabs/parametro-golfo. Se trata de un modelo Mixture-of-Experts (MoE) de arquitectura Transformer derivado de alberti-v4 de Iznardo, con 128 expertos de 160 y enrutamiento top-6. La variante introduce un único cambio: la ortogonalización de los expertos MoE mediante 5 iteraciones de Newton-Schulz en lugar de 3, semilla 101.

El modelo cuenta con 714.224.790 parámetros totales, de los cuales 65.164.310 están activos por token, y se distribuye en cinco checkpoints por corte de cómputo (ck_010 a ck_100), siendo ck_100 el que incorpora EMA. Está entrenado exclusivamente sobre datos en las cuatro lenguas cooficiales de España (castellano, catalán, gallego y euskera) con el tokenizador oficial spanislm-16k-baseline.

Su relevancia radica en ser un punto de control de ablación dentro del proyecto parámetro-golfo, que permite evaluar el efecto del número de iteraciones de Newton-Schulz en el post-entrenamiento de matrices Expertas. Es un modelo pequeño y eficiente (65M parámetros activos) orientado a investigación en modelado de lenguaje para lenguas ibéricas, no a aplicaciones de producción generalistas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE, 128 expertos de 160, enrutamiento top-6 |
| Parámetros totales | 714.224.790 |
| Parámetros activos | 65.164.310 |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en FP32 en safetensors) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura parámetro-golfo de cervanteslabs, derivada de alberti-v4 de Iznardo, con una capa MoE de 128 expertos de dimensión 160 y enrutamiento top-6. La innovación respecto a moe128g-sobre-alberti-v4 (PR #212) consiste en aplicar 5 iteraciones de Newton-Schulz en lugar de 3 para ortogonalizar las matrices expertas, imitando el esquema seguido en las matrices densas (4 iteraciones de Muon más una de pulido). Esta orto­gonalización actúa como regularizador durante el post-entrenamiento.

El entrenamiento utilizó las primeras 500.000 filas del dataset rubenfb23/parametro-golfo-train (revisión afaac33), en orden y con 264.992 filas repetidas, totalizando 764.992.000 tokens en 11.953 pasos. El coste computacional estimado es de 6·N_act·D = 2,99101e17 FLOPs según la fórmula nominal y 2,89058e17 FLOPs en auditoría extendida (por debajo del presupuesto). Se ejecutó en una GPU H200 NVL durante 1,59 horas. El checkpoint final (ck_100) aplica EMA durante el entrenamiento. No se documenta el uso de RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Generación de texto y modelado de lenguaje en castellano, catalán, gallego y euskera.
- Predicción de siguiente token optimizada para las cuatro lenguas ibéricas del proyecto parámetro-golfo.
- Checkpoints intermedios con distintos niveles de cómputo (ck_010, ck_025, ck_050, ck_075, ck_100) para estudiar curvas de aprendizaje.
- Soporte de `trust_remote_code=True` mediante el módulo propio `modeling_w7.py`.
- Compatible con el tokenizador oficial `spanislm-16k-baseline`.
- Evaluación estandarizada mediante la tarea `spanislm_bpb_heldout` en lm-eval 0.4.13.
- No consta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Investigación en ablación de ortogonalización: comparar el rendimiento (BPB) de esta variante con 5 iteraciones de Newton-Schulz frente a moe128g-sobre-alberti-v4 con 3 iteraciones para cuantificar el efecto de la configuración. Los cortes ck_010…ck_100 permiten trazar la curva completa.
- Evaluación controlada de modelos MoE pequeños: usar el checkpoint ck_100 (con EMA) como referencia en el benchmark `spanislm_bpb_heldout` sobre es, ca, gl y eu con lm-eval 0.4.13 en FP32, siguiendo el comando publicado.
- Baseline de modelado de lenguaje para lenguas ibéricas de bajos recursos: aplicar el modelo a tareas de estimación de perplejidad o scoring de frases en castellano, catalán, gallego y euskera.
- Experimentación con tokenizadores: al emplear el tokenizador oficial `spanislm-16k-baseline`, sirve para validar pipelines de preprocesado en proyectos del ecosistema spanislm.
- Estudio de eficiencia de MoE top-6 con 128 expertos: útil para comparar el coste por token (65M parámetros activos sobre 714M totales) frente a alternativas densas de tamaño similar.
- Fine-tuning experimental: la licencia Apache-2.0 permite adaptar el checkpoint a dominios específicos en lenguas ibéricas para prototipos de investigación.
- Reproducción del protocolo de entrenamiento: los scripts del repositorio (rama Neorichi/parametro-golfo@b81f4c3) documentan el pipeline completo, incluido el coste computacional y la configuración de semilla.

## Benchmarks y rendimiento

Resultados de BPB en el examen v1.2 (lm-eval 0.4.13, FP32, `prefix_token_id=1`):

| Corte | ES | CA | GL | EU | Ponderado |
|---|---:|---:|---:|---:|---:|
| ck_010 | 1,0606 | 1,1857 | 1,2392 | 1,3526 | 1,1797 |
| ck_025 | 0,9503 | 1,0495 | 1,1065 | 1,2040 | 1,0521 |
| ck_050 | 0,9019 | 0,9883 | 1,0468 | 1,1331 | 0,9944 |
| ck_075 | 0,8783 | 0,9559 | 1,0140 | 1,0942 | 0,9641 |
| ck_100 | 0,8644 | 0,9363 | 0,9948 | 1,0709 | 0,9462 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. No se dispone de comparativa numérica frente a moe128g-sobre-alberti-v4 en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 2,86 GB para pesos (714M × 4 bytes) más overhead de activaciones y KV cache; en la práctica, 4–6 GB.
- GPU recomendadas para entrenamiento: H200 NVL (utilizada por el autor, 1,59 horas para el run completo).
- Inferencia: cabe en GPUs consumer, por ejemplo RTX 3060 6 GB, RTX 4070, RTX 4090, gracias a su tamaño compacto.
- Opciones de despliegue: carga directa con `transformers` y `trust_remote_code=True` (archivo `modeling_w7.py`); compatible con `lm_eval --model hf`. No consta integración verificada con vLLM, llama.cpp, Ollama ni TGI.
- `trust_remote_code` es obligatorio para cargar el modelo, ya que la arquitectura no es estándar de transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros activos | Parámetros totales | Contexto | Licencia | Notas |
|---|---:|---:|---|---|---|
| minigolfo-moe128g-ns5-s101 | 65.164.310 | 714.224.790 | no disponible | Apache-2.0 | MoE 128 expertos top-6, NS con 5 iteraciones |
| moe128g-sobre-alberti-v4 (PR #212) | no disponible | no disponible | no disponible | Apache-2.0 | Variante base con 3 iteraciones NS |
| alberti-v4 (Iznardo, PR #193) | no disponible | no disponible | no disponible | Apache-2.0 | Modelo base del que deriva esta rama |

No se dispone de datos adicionales de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se limita a las primeras 500.000 filas de un único dataset (`rubenfb23/parametro-golfo-train`) con 264.992 filas repetidas, lo que puede introducir sesgos de composición y épocas redundantes.
- Riesgo de alucinación: no se reportan evaluaciones de alucinación ni de razonamiento factual; el tamaño (65M activos) es pequeño y su uso debe limitarse a investigación o tareas de scoring.
- Contexto: la longitud máxima de contexto no está documentada.
- Idiomas: solo se declaran es, ca, gl, eu; no hay soporte verificado de inglés.
- Licencia: Apache-2.0 permite uso comercial con atribución y sin garantías, pero el modelo no ha sido alineado ni evaluado para producción.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio durante la carga; conviene auditar `modeling_w7.py` antes de usarlo en entornos restringidos.
- Checkpoints intermedios: ck_010 a ck_075 no incorporan EMA y presentan peor BPB; no son aptos como modelos finales.
- No consta pipeline declarado en la model card, por lo que las herramientas de Hugging Face que dependen de la pipeline asignada pueden no comportarse como se espera.
- Este checkpoint es un experimento de ablación; no hay evidencia de rendimiento en tareas generativas de propósito general ni en herramientas de agentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/neorichi/minigolfo-moe128g-ns5-s101
- Código del experimento: https://github.com/Neorichi/parametro-golfo/tree/b81f4c3622fce8369250b5c5cfd1c639499dea41/experimentos/moe128g-ns5
- Variante base alberti-v4: https://github.com/Iznardo/parametro-golfo/tree/f2c477a5346bbe77d010d7d870e1c80c0052278c/experimentos/alberti-v4
- Proyecto parámetro-golfo (cervanteslabs): https://github.com/cervanteslabs/parametro-golfo
