# oteam/protenix-tiny

## Resumen

Protenix-tiny es la variante podada y mas pequena de la familia Protenix, un predictor de estructura biomolecular atomica completa para proteinas, acidos nucleicos (ADN y ARN), moleculas pequenas y sus complejos. El modelo original fue desarrollado por el equipo ByteDance AML AI4Science Team como reproduccion de AlphaFold3, y esta version concreta ha sido publicada por el equipo OFoldX dentro de su libreria `ofoldx`, que redistribuye los checkpoints en formato safetensors.

Con 109.565 millones de parametros segun la model card (109.586.547 segun los metadatos del Hub), Protenix-tiny reduce la profundidad del trunk Pairformer a 8 bloques frente a los 48 de la variante Base v0.5, manteniendo un unico stage de MSA y 4 pasadas de trunk. El resultado es un modelo aproximadamente 3,4 veces mas pequeno que la version Base, pensado para entornos con recursos limitados o para prototipado rapido de pipelines de prediccion estructural.

Es relevante ahora porque la prediccion de estructura biomolecular con cobertura atomica completa se ha convertido en una herramienta central en biologia computacional y diseno de farmacos, y las variantes compactas permiten ejecutar inferencia en GPU de consumo o en nodos con VRAM reducida sin renunciar al esquema de difusion de coordenadas EDM y a las cabezas de distograma y confianza del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor de estructura biomolecular todo-atomo basado en Pairformer con trunk MSA-condicionado y difusion de coordenadas EDM |
| Parametros totales | 109.565 millones (model card); 109.586.547 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de prediccion estructural, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Otros datos de la model card: 8 bloques Pairformer, 1 stage de MSA, single size 384, pair size 128 y 4 pasadas de trunk (Trunk Passes). Tamano del repositorio en el Hub: 0,4 GB.

## Arquitectura y entrenamiento

Protenix combina embeddings de atomos y de tokens con un trunk Pairformer condicionado por MSA y reciclado, un modulo de difusion de coordenadas EDM (EDM coordinate diffusion) y cabezas de distograma y de confianza. La variante tiny es un modelo podado de la version v0.5: conserva la misma anchura de representaciones (single size 384 y pair size 128) pero reduce el numero de bloques Pairformer de 48 a 8 y mantiene un unico stage de MSA, con 4 pasadas de trunk en lugar de 10. No incorpora plantillas estructurales alineadas (aligned structural templates), que si estan soportadas en los checkpoints v1.0 y en Protenix-v2, ni condicionamiento por restricciones, disponible en la variante `protenix-constraint`.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles en la informacion proporcionada. El documento de referencia para esta variante compacta es el articulo Protenix-Mini (arXiv:2507.11839), que describe la reduccion de arquitectura, la difusion en pocos pasos y el uso conmutable de modelos de lenguaje de proteinas (pLM) en las variantes mini. Protenix-tiny no incluye el encoder ESM2 congelado que si aparece en `protenix-mini-esm` y `protenix-mini-ism`, donde los recuentos de parametros ascienden a 2968.029 millones.

## Capacidades

- Prediccion de estructura atomica completa de proteinas.
- Prediccion de estructura de acidos nucleicos: ADN y ARN.
- Prediccion de estructura de moleculas pequenas (ligandos).
- Prediccion de complejos biomoleculares formados por combinaciones de proteinas, acidos nucleicos y moleculas pequenas.
- Salida con cabezas de distograma y de confianza, utiles para evaluar la calidad de la prediccion.
- Difusion de coordenadas EDM para generar las coordenadas atomicas finales.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No es un modelo multilingue ni de generacion de texto: su dominio es exclusivamente estructural y biologico.

## Casos de uso

- Prediccion de estructuras de proteinas individuales en entornos con VRAM limitada: al tener 8 bloques Pairformer en lugar de 48, Protenix-tiny permite obtener un modelo estructural preliminar en GPU de consumo, adecuado para cribados iniciales antes de pasar a variantes mayores como Base v0.5 o v1.0.
- Modelado de complejos proteina-ligando para priorizacion en descubrimiento de farmacos: el modelo genera coordenadas atomicas del complejo y cabezas de confianza que ayudan a descartar poses poco plausibles en fases tempranas de un pipeline de docking.
- Prediccion de estructuras de ARN y ADN en estudios de biologia estructural: cubre acidos nucleicos ademas de proteinas, lo que permite analizar interacciones nucleico-proteicas en un unico modelo.
- Prototipado y validacion de pipelines bioinformaticos: al ser una variante pequena y con pesos en safetensors, es util para probar integraciones con la libreria ofoldx, comparar salidas frente a variantes mayores y depurar flujos antes de escalar.
- Analisis de complejos multimoleculares en investigacion academica: la licencia AGPL-3.0 encaja con proyectos de investigacion que ya publican su codigo bajo licencias copyleft.
- Generacion de conjuntos de estructuras candidatas para cribado computacional: la velocidad relativa de la variante tiny permite generar muchas predicciones y filtrar por las cabezas de confianza antes de refinar con modelos de mayor capacidad.
- Docencia y formacion en biologia computacional: el menor coste computacional facilita demostraciones practicas de prediccion estructural en aulas o laboratorios con hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye estimaciones de coste computacional para la variante Base v0.5 (2.615 GFLOPs y 1.304 GMACs en una pasada sobre una entrada sintetica pequena), pero no proporciona cifras equivalentes para Protenix-tiny ni metricas de precision estructural como TM-score, lDDT o RMSD.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 109.565 millones de parametros en precision completa (fp32), los pesos ocuparian del orden de 0,44 GB, lo que sugiere que la inferencia cabe con holgura en GPU de consumo, aunque el consumo real depende de la longitud de la secuencia y del numero de tokens de la entrada.
- GPU recomendadas: no especificadas por el autor. Por tamano de pesos, el modelo es apto para GPU de consumo como RTX 3090 o RTX 4090, y tambien para A100 o H100 en entornos de servidor.
- Cabe en GPU de consumo: si, segun el tamano de pesos (0,4 GB de repositorio); la VRAM efectiva dependera de la longitud de las cadenas de entrada y de los buffers de difusion.
- Opciones de despliegue: la libreria indicada es `ofoldx` (pipeline `other`). No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Bloques Pairformer | Stages MSA | Trunk Passes | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Protenix-tiny v0.5 | 109,565 | 8 | 1 | 4 | AGPL-3.0 | Publico en Hugging Face (oteam/protenix-tiny) |
| Protenix-mini v0.5 | 134,132 | 16 | 1 | 4 | AGPL-3.0 | Publico en Hugging Face (oteam/protenix-mini) |
| Protenix Base v0.5 | 368,153 | 48 | 4 | 10 | AGPL-3.0 | Publico en Hugging Face (oteam/protenix-base) |
| Protenix-v2 | 464,564 | 48 | 4 | 10 | Propietaria (pesos no redistribuidos) | Requiere obtener pesos del titular de derechos |

La comparativa se limita a variantes de la propia familia Protenix porque la informacion proporcionada no incluye datos de modelos alternativos como AlphaFold3, Boltz o Chai-1. Protenix-tiny es la variante mas pequena de la familia, con menos de un tercio de los parametros de Base v0.5 y aproximadamente un 82 % de los de Mini v0.5.

## Limitaciones y advertencias

- La model card advierte explicitamente de que se trata de una implementacion no oficial de Protenix, escrita por el equipo OFoldX y no por el equipo que desarrollo el modelo original (ByteDance AML AI4Science Team).
- No se han publicado metricas de precision estructural para esta variante concreta; al ser un modelo podado, es razonable esperar una precision inferior a la de Base v0.5 o v1.0, pero no hay datos que lo cuantifiquen.
- No incorpora plantillas estructurales alineadas ni condicionamiento por restricciones, capacidades presentes en otras variantes de la familia.
- No incluye encoder ESM2 ni ISM congelado, a diferencia de `protenix-mini-esm` y `protenix-mini-ism`.
- La licencia AGPL-3.0 es copyleft: cualquier uso que implique distribuir el modelo o software derivado obliga a liberar el codigo bajo la misma licencia, lo que puede ser restrictivo para productos comerciales cerrados.
- El modelo no es un modelo de lenguaje: no soporta generacion de texto, tool calling ni agentes, y no debe evaluarse con benchmarks de NLP.
- No se dispone de informacion sobre sesgos, riesgos de alucinacion estructural ni limites de longitud de secuencia en la documentacion proporcionada.
- Los pesos de Protenix-v2 son propietarios y no se redistribuyen; esta advertencia no afecta a Protenix-tiny, pero conviene tenerla en cuenta si se planea migrar a la version v2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/protenix-tiny
- Codigo de la implementacion en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/protenix
- Repositorio oficial de Protenix: https://github.com/bytedance/Protenix
- Paper Protenix (AlphaFold3 reproduction): https://doi.org/10.1101/2025.01.08.631967
- Paper Protenix-Mini: https://arxiv.org/abs/2507.11839
- Paper Protenix-v1: https://doi.org/10.64898/2026.02.05.703733
- Paper Protenix-v2: https://doi.org/10.64898/2026.04.10.717613
- Variante Base: https://huggingface.co/oteam/protenix-base
- Variante Mini: https://huggingface.co/oteam/protenix-mini
- Variante Mini con ESM2: https://huggingface.co/oteam/protenix-mini-esm
- Variante Mini con ISM: https://huggingface.co/oteam/protenix-mini-ism
- Variante con condicionamiento estructural: https://huggingface.co/oteam/protenix-mini-tmpl
- Variante con restricciones: https://huggingface.co/oteam/protenix-constraint
- Variante v1.0: https://huggingface.co/oteam/protenix
- Variante v1.0 con corte de datos posterior: https://huggingface.co/oteam/protenix-20250630
- Variante v0.5: https://huggingface.co/oteam/protenix-v0.5
