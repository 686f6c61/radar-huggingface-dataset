# oteam/rfdiffusion2-140

## Resumen

RFdiffusion2-140 es una implementación no oficial, publicada por el proyecto OFoldX bajo el identificador `oteam/rfdiffusion2-140`, del modelo RFdiffusion2 descrito en el artículo *Atom-level enzyme active site scaffolding using RFdiffusion2* (Nature Methods, 2026) por Ahern, Yim, Tischer y colaboradores del laboratorio de David Baker. Se trata de un modelo de flow matching a nivel de átomo para el diseño de biomoléculas de novo: proteínas, ácidos nucleicos y moléculas pequeñas, con condicionamiento por motivo estructural, estructura secundaria y ligando.

La arquitectura combina un tronco de tres pistas (MSA latente, MSA extra y representaciones de pares) con una pista por token de estructura SE(3) y torsiones, y un objetivo de flow matching sobre marcos rígidos de residuo. El checkpoint distribuido aquí tiene 82.960.261 parámetros y un tamaño de repositorio de 0,3 GB en formato safetensors, con pesos orientados a inferencia mediante la librería `ofoldx`.

Es relevante ahora porque reproduce, en una librería Python instalable por pip, la variante all-atom del modelo que permite andamiaje de sitios activos enzimáticos a nivel atómico, una tarea que hasta hace poco requería pipelines propietarios o repositorios de investigación con dependencias complejas. La variante 140 es la que cubre proteínas, ácidos nucleicos y ligandos; existe una variante hermana `oteam/rfdiffusion2-173` centrada en proteínas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tronco all-atom de tres pistas (MSA latente, MSA extra, pares) con pista SE(3) y torsiones por token; flow matching sobre marcos rígidos de residuo |
| Parametros totales | 82.960.261 (82,897 M según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre grafos moleculares y número de tokens de residuo) |
| Tipos de cuantizacion | No disponibles (el repositorio solo distribuye pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | AGPL-3.0-or-later |
| Formato de pesos | safetensors (librería `ofoldx`; el original del artículo se referencia como `RFD_140.pt`) |

Configuración interna declarada en la model card: 4 bloques extra, 32 bloques principales, 4 bloques de refinamiento, anchura de MSA 256, anchura de MSA extra 64, anchura de pares 192, anchura de plantilla 64 y 36 slots de átomo. FLOPs por forward: 1,144 G; MACs: 0,567 G, medidos en una entrada sintética pequeña.

## Arquitectura y entrenamiento

El modelo parte de un tronco de tres pistas que procesa MSA latente, MSA extra y representaciones de pares, al que se acopla una pista por token que predice la estructura SE(3) y los ángulos de torsión de cada residuo. Sobre esa representación se entrena un objetivo de flow matching condicional sobre marcos SE(3) indexados, residuos atomizados y átomos de ligando, en lugar de la difusión clásica sobre coordenadas. Las variantes de inferencia publicadas admiten condicionamiento por motivo, por estructura secundaria y por ligando.

El entrenamiento se realiza desde inicialización aleatoria, sin preentrenamiento de predicción de estructura, con el optimizador Adam a una tasa de aprendizaje de 0,001 durante 140 épocas repartidas en tres etapas que varían el tamaño de lote y el peso de la pérdida de átomos. Los conjuntos de datos cubren monómeros de proteína, heterómeros, complejos proteína–molécula pequeña, complejos proteína–metal, complejos con ligandos de múltiples residuos, ensamblajes proteína–molécula pequeña y modificaciones covalentes, con condicionamiento aleatorizado de átomos terminales, solo esqueleto, ligando, motivos no indexados y motivos atomizados. No se documenta uso de RLHF ni DPO, algo esperable en un modelo generativo estructural y no lingüístico.

## Capacidades

- Diseño de proteínas de novo a nivel de todos los átomos.
- Diseño y andamiaje de sitios activos enzimáticos con condicionamiento por motivo.
- Condicionamiento por estructura secundaria.
- Condicionamiento por ligando y por molécula pequeña.
- Diseño de ácidos nucleicos y de complejos que combinan proteína con ácido nucleico o ligando (variante 140).
- Diseño de complejos proteína–metal y modificaciones covalentes, según los datos de entrenamiento declarados.
- Fijado de tokens mediante `motif_mask` para preservar regiones del motivo.
- Relleno de secuencia conservando la estructura (`inpaint_sequence`).
- Regeneración de coordenadas conservando la identidad de residuos (`inpaint_structure`).
- Generación de múltiples candidatos con semilla configurable (`num_candidates`, `seed`) y puntuación automática, incluido `mean_plddt`.
- Tool calling, agentes y razonamiento multi-paso: no disponibles (fuera del ámbito del modelo).
- Capacidades multilingües y modos de pensamiento: no disponibles.

## Casos de uso

- Andamiaje de sitios activos enzimáticos: fijar las coordenadas de los residuos catalíticos con `motif_mask` y pedir al pipeline que genere el resto del esqueleto proteico alrededor del motivo, con `num_candidates` alto para filtrar por `mean_plddt`.
- Diseño de proteínas de unión a ligando: usar el condicionamiento por ligando de la variante 140 para generar bolsillos compatibles con una molécula pequeña concreta y refinar la secuencia con `inpaint_sequence`.
- Aumento de la solubilidad o la estabilidad de una proteína existente: conservar el motivo funcional y regenerar regiones superficiales con `inpaint_structure`, manteniendo las identidades de residuo donde interese.
- Diseño de complejos proteína–metal: explotar los datos de complejos con metal del entrenamiento para proponer entornos de coordinación alternativos en torno a un ion dado.
- Generación de librerías de candidatos para cribado experimental húmedo: lanzar el pipeline con varias semillas, ordenar por `mean_plddt` y exportar las estructuras que superen un umbral para su síntesis y validación.
- Prototipado en investigación académica de diseño de ácidos nucleicos: usar el soporte all-atom de la variante 140 para explorar arquitecturas con interacción proteína–ácido nucleico, integrando el pipeline `ofoldx.pipeline("design")` en cuadernos de análisis.
- Enseñanza y divulgación de diseño molecular generativo: el código de ejemplo mínimo (crear un polímero con `polymer_sequence`, invocar el pipeline y leer `design.scores["mean_plddt"]`) permite reproducir un flujo de diseño completo en pocas líneas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta métricas de coste computacional (82,897 M de parámetros, 1,144 GFLOPs y 0,567 GMACs por forward sobre una entrada sintética pequeña); no incluye comparativas de calidad de diseño como scaffold success rate, motif RMSD o dockq.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 82,96 M de parámetros en precisión completa, los pesos ocupan alrededor de 0,33 GB; la memoria total depende del tamaño del sistema molecular, del número de pasos de flow matching y del número de candidatos generados, parámetros que el autor no documenta.
- GPU recomendadas: no disponibles. Por la escala del modelo, es razonable esperar ejecución en GPUs de consumo de gama media o alta, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no confirmado por el autor; el tamaño de pesos (0,3 GB) sugiere que sí, pero la memoria de activaciones para sistemas grandes no está cuantificada.
- Opciones de despliegue: `ofoldx` (instalable con `pip install ofoldx`), con la API `ofoldx.pipeline("design", model="oteam/rfdiffusion2-140")`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/rfdiffusion2-140 | Flow matching all-atom (proteínas, ácidos nucleicos, ligandos) | 82,96 M | No aplica | AGPL-3.0 | Hugging Face, librería `ofoldx` |
| oteam/rfdiffusion2-173 | Flow matching orientado a proteínas | No disponible en la información | No aplica | No disponible en la información | Hugging Face, librería `ofoldx` |
| RFdiffusion2 oficial (RosettaCommons) | Implementación de referencia del artículo | No disponible en la información | No aplica | No disponible en la información | Repositorio GitHub RosettaCommons |

No se dispone de datos de benchmarks ni de licencia del repositorio oficial en la información proporcionada, por lo que la comparación de rendimiento no puede realizarse.

## Limitaciones y advertencias

- Implementación no oficial: el equipo de RosettaCommons no ha escrito esta model card ni ha validado el checkpoint; la reproducción de resultados puede diferir del repositorio oficial.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad de diseño en la información disponible, por lo que cualquier uso en producción requiere validación experimental propia.
- Licencia AGPL-3.0-or-later: es una licencia copyleft muy restrictiva; el uso del modelo como servicio en red puede activar obligaciones de apertura de código. Para explotación comercial procede revisar la FAQ de licencia del proyecto.
- Registro de motivos: la fidelidad del motivo depende de `motif_mask` correctamente configurado; no se documentan tasas de éxito ni sensibilidades a usarlo.
- Sesgos de datos: los datasets de estructuras tienen sesgo hacia proteínas bien representadas en bases de datos estructurales, lo que puede limitar la diversidad de plegamientos y composiciones generadas.
- Riesgo de alucinación estructural: como todo modelo generativo, puede producir plegamientos plausibles pero no físicamente realizables; no sustituye la validación con predictores de estructura o datos experimentales.
- Sin soporte documentado de cuantización ni de despliegue en runtimes de alto rendimiento, lo que limita el despliegue optimizado de baja latencia.
- Tamaño de sistema: la memoria y el tiempo de inferencia escalan con el número de tokens y candidatos; no se proporcionan límites máximos recomendados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/rfdiffusion2-140
- Variante orientada a proteínas: https://huggingface.co/oteam/rfdiffusion2-173
- Código del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rfdiffusion2
- Librería `ofoldx`: https://ofoldx.valtech.ai/
- Repositorio oficial de RFdiffusion2: https://github.com/RosettaCommons/RFdiffusion2
- Artículo: https://doi.org/10.1038/s41592-025-02975-x
- Licencia del proyecto: https://github.com/OTeam-AI4S/OFoldX/blob/main/license.md
- FAQ de licencia: https://github.com/OTeam-AI4S/OFoldX/blob/main/license-faq.md
- Incidencias del proyecto: https://github.com/OTeam-AI4S/OFoldX/issues
- Proyecto OFoldX: https://github.com/OTeam-AI4S/OFoldX
