# oneiron-dev/platos-probe-cross-paradigm-15model-v1

## Resumen

Plato's Probe es un artefacto de investigación en interpretabilidad mecanística publicado por Oneiron (oneiron-dev), no un modelo generativo al uso. Consiste en un espacio de consenso Procrustes compartido de rango 256, entrenado en varias profundidades, junto con una sonda lineal de veracidad (linear truth probe) que abarca 15 modelos de pesos abiertos de 10 familias distintas. El interés técnico reside en que demuestra transferencia zero-shot de la sonda entre tres paradigmas de modelado de secuencias: 12 Transformers puros (Qwen2.5, Qwen3, Mistral v0.1, IBM Granite 3.1, SmolLM2, SmolLM3 NoPE, OLMo-2 Post-Norm), 2 híbridos Mamba-2 (IBM Bamba-9B-v2, IBM Granite-4.0-H-Micro) y 1 modelo de espacio de estados puro sin atención (AntonV/mamba2-2.7b-hf).

El resultado central es que una sonda entrenada estrictamente en Transformers transfiere sin etiquetas a los modelos Mamba-2 y viceversa, sin compartir pesos, tokenizadores ni mecanismos de atención. En la evaluación leave-one-out sobre CounterFact alcanza un AUROC de 0,837 (84,2 % de precisión por pares), muy cerca del techo nativo de 0,840, y en el protocolo estricto leave-one-paradigm-out llega a 0,841 AUROC. Es relevante para quien investiga cómo se representa la veracidad en arquitecturas no transformer y para quien necesite una sonda de veracidad reutilizable entre familias.

El repositorio ocupa unos 0,1 GB (sondas y matrices, no pesos de modelo), se distribuye bajo licencia Apache-2.0 y fue entrenado en una única RTX 4090. La fecha de creación indicada en el repositorio es 2026-12-07.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sondas lineales + espacio de consenso Procrustes multi-profundidad (rango 256) sobre representaciones internas de 15 modelos |
| Parámetros totales | No disponible (artefacto de sondas; el repo pesa 0,1 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de cada modelo base) |
| Tipos de cuantización | No disponible (no es un modelo generativo) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible en la información proporcionada (el repo contiene sondas y matrices Procrustes, no pesos de modelo) |

Modelos base cubiertos (15): Qwen2.5-1.5B, Qwen2.5-1.5B-Instruct, Qwen2.5-7B, Qwen2.5-7B-Instruct, Qwen3-4B-Base, Qwen3-8B-Base, Qwen3-8B, Mistral-7B-v0.1, granite-3.1-2b-instruct, SmolLM2-1.7B-Instruct, SmolLM3-3B, OLMo-2-1124-7B-Instruct, Bamba-9B-v2, granite-4.0-h-micro y mamba2-2.7b-hf.

## Arquitectura y entrenamiento

El artefacto se compone de un espacio de consenso Procrustes compartido, entrenado en cuatro profundidades con alpha=0,25 y rango 256, más una sonda lineal de veracidad. El entrenamiento se realizó en una sola RTX 4090 (run `PK-073-platos-probe-cross-paradigm-15model`). Las ablaciones documentadas comparan varias recetas: `multi4L_alpha025_iso_r256` (la principal, 0,837 AUROC), `v1_late68_zscore_r192` (0,793), `single_mid50_iso_r192` (0,832), `multi4L_alpha000_iso_r256` (0,835), `multi4L_alpha050_iso_r256` (0,839), `multi4L_coherence_r256` (0,841) y `multi4L_mass_mean_r256` (0,826). La innovación técnica es el alineamiento Procrustes entre representaciones de modelos con tokenizadores y mecanismos de atención distintos, que permite mapear la dirección de veracidad de un modelo a otro sin reentrenar la sonda sobre el destino.

## Capacidades

- Detección de veracidad (truth probing) sobre representaciones internas de 15 modelos concretos.
- Transferencia cross-paradigm: de Transformers a híbridos Mamba-2 y a SSM puro, y a la inversa.
- Onboarding sin etiquetas: incorporación de un modelo nuevo con 640 frases neutras (Public-Anchor Onboarding), sin filas de alineamiento CounterFact.
- Evaluación leave-one-family-out (LOFO) sobre 10 familias y leave-one-paradigm-out (LOPO) entre Transformers y Mamba-2.
- Contraste base-vs-instruct entre hermanos de la misma familia (Qwen2.5, Qwen3, SmolLM).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Auditoría de veracidad en modelos Mamba-2: aplicar la sonda entrenada en Transformers a Bamba-9B-v2 o granite-4.0-h-micro para estimar la probabilidad de que una afirmación sea veraz sin etiquetar datos del modelo destino.
- Investigación en interpretabilidad comparada: usar el espacio de consenso Procrustes para estudiar si la dirección de veracidad es universal entre paradigmas de modelado de secuencias.
- Onboarding rápido de un modelo nuevo: con 640 frases neutras se obtiene una sonda funcional (0,734 AUROC) para un modelo no incluido en el hub, útil cuando no hay datos CounterFact del destino.
- Evaluación de fine-tuning: comparar la sonda de un modelo base con la de su hermano instruct (Qwen2.5-1.5B vs Instruct, Qwen3-8B-Base vs Qwen3-8B) para medir cómo el alineamiento desplaza la representación de veracidad.
- Detección de alucinaciones en pipelines de producción: integrar la sonda como capa de scoring sobre activaciones internas de un modelo desplegado, con AUROC de referencia en torno a 0,84 en dominio y 0,96 en el suite OOD de cuatro dominios.
- Estudio de robustez ante negación: el suite OOD con polaridad invertida (0,299 AUROC, 26,3 % de precisión por pares) sirve como test de estrés para detectar que la sonda no captura negación lógica.

## Benchmarks y rendimiento

Resultados held-out sobre CounterFact de 15 modelos (media leave-one-out):

| Método | AUROC held-out | Precisión por pares |
|---|---:|---:|
| Techo nativo (etiquetas propias del destino, 4 profundidades) | 0,840 | 84,6 % |
| Hub de consenso cross-paradigm (4 profundidades, alpha=0,25, rank=256) | 0,837 | 84,2 % |
| Leave-one-family-out (10 familias) | 0,837 | 84,1 % |
| Onboarding con ancla pública (640 frases neutras) | 0,734 | 80,8 % |
| Media de hub de ancla única (baseline O(N)) | 0,836 | 84,1 % |
| Ensemble de scores (media de logits de donantes únicos) | 0,846 | 84,9 % |
| Donante único típico (media) | 0,830 | 84,2 % |
| Nulo con ancla barajada (derangement estricto) | 0,517 | 53,1 % |

Transferencia zero-shot al suite OOD de 160 pares y 4 dominios (capitales, elementos, aritmética, ciencia): 0,960 AUROC (94,7 % por pares). Suite OOD con negación de polaridad invertida (40 pares): 0,299 AUROC (26,3 % por pares).

Leave-one-paradigm-out estricto (entrenar en 12 Transformers, evaluar en Mamba-2 sin etiquetas): 0,841 AUROC (86,3 % por pares); 0,870 en híbridos Mamba-2 y 0,783 en el SSM puro. Dirección inversa (entrenar en los 3 Mamba-2, evaluar en los 12 Transformers): 0,837 AUROC (83,0 % por pares); el donante SSM puro solo transfiere a Transformers con 0,828 AUROC.

Desglose por destino Mamba-2:

| Destino | Paradigma | Nativo | LOPO Transformer puro (pares) | Nulo barajado | Align Cos |
|---|---|---:|---:|---:|---:|
| bamba_9b_v2 | mamba2_hybrid | 0,910 | 0,879 (92,0 %) | 0,540 | 0,845 |
| granite4h_micro | mamba2_hybrid | 0,864 | 0,862 (86,7 %) | 0,451 | 0,880 |
| mamba2_2p7b | pure_ssm | 0,803 | 0,783 (80,3 %) | 0,461 | 0,877 |

## Requisitos de hardware

- El artefacto (sondas y matrices Procrustes) ocupa 0,1 GB; el entrenamiento documentado se hizo en una única RTX 4090.
- Para inferir la sonda sobre un modelo base hay que ejecutar ese modelo y extraer activaciones en las cuatro profundidades configuradas; los requisitos de VRAM dependen del modelo base (desde 1,5B hasta 9B parámetros).
- Modelos pequeños (1,5B a 3B) caben en GPUs de consumo tipo RTX 3060/4060/4090 con cuantización; los de 7B a 9B requieren al menos 16-24 GB en FP16 o cuantización de 8/4 bits.
- Opciones de despliegue del modelo base: vLLM, llama.cpp, Ollama o TGI para la generación; la sonda se aplica por separado sobre las activaciones.
- Latencia y throughput de la sonda no disponibles; el coste dominante es la pasada forward del modelo base.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada artefactos comparables de sondas de veracidad cross-paradigm con cobertura de 15 modelos y 3 paradigmas. Las alternativas más cercanas serían sondas de veracidad específicas por modelo (no cross-paradigm), para las que no hay datos en esta ficha.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para texto, código, matemáticas ni ninguna tarea de generación.
- Solo cubre los 15 modelos base listados; su uso con otros modelos requiere el protocolo de onboarding con ancla pública, que baja el AUROC a 0,734.
- La sonda falla ante negación lógica: 0,299 AUROC en el suite OOD de polaridad invertida, por debajo del azar, lo que la hace inadecuada para detectar afirmaciones negadas.
- El rendimiento en el SSM puro (0,783 AUROC LOPO, 0,773 en el hub) es inferior al de Transformers e híbridos.
- Riesgo de sobreajuste al dominio CounterFact: el suite OOD de cuatro dominios da 0,960 AUROC, pero la muestra es pequeña (160 pares).
- Licencia Apache-2.0 permite uso comercial del artefacto, pero los modelos base tienen sus propias licencias que deben verificarse por separado.
- No hay información sobre sesgos demográficos o lingüísticos de la sonda; los idiomas soportados no están documentados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/platos-probe-cross-paradigm-15model-v1
- Sitio del autor: https://oneiron.dev
- Modelo base SSM puro: https://huggingface.co/AntonV/mamba2-2.7b-hf
- Modelo base Bamba-9B-v2: https://huggingface.co/ibm-ai-platform/Bamba-9B-v2
- Modelo base Granite-4.0-H-Micro: https://huggingface.co/ibm-granite/granite-4.0-h-micro
