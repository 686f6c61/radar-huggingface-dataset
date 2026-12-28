# oteam/nanobodybuilder2

## Resumen

NanoBodyBuilder2 es una implementación no oficial, publicada por el equipo OFoldX, de la familia de modelos ImmuneBuilder para la predicción de estructuras al-átomo de proteínas inmunitarias. En esta variante concreta, el modelo está especializado en nanobodies: receptores de una sola cadena pesada (`H`), a diferencia de ABodyBuilder2 (anticuerpos H+L) o TCRBuilder2 (receptores de células T B+A).

El modelo predice la estructura tridimensional completa de un nanobody a partir únicamente de su secuencia de aminoácidos, sin necesidad de plantillas estructurales ni de alineamientos múltiples de secuencias. Para ello combina un ensamblado de cuatro módulos independientes de atención por puntos invariantes (invariant-point-attention), de inspiración AlphaFold-Multimer, cada uno con 8 bloques de actualización IPA y 12 cabezas de atención, que predicen 14 posiciones atómicas por residuo. Los miembros del ensamblado se alinean por sus trazas Cα para estimar la discrepancia por residuo y ordenar las predicciones por error de ensamblado.

Es relevante para grupos de descubrimiento de fármacos y biología estructural que trabajan con nanobodies (anticuerpos de camelloide) y necesitan modelos rápidos, ligeros (unos 88 millones de parámetros) y ejecutables en GPU de consumo, con inferencia de 0,315 GFLOPs por forward pass. La model card advierte explícitamente de que se trata de una implementación no oficial: el repositorio oficial de ImmuneBuilder es `oxpig/ImmuneBuilder` y esta versión ha sido empaquetada por OFoldX para su librería `ofoldx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado de 4 modulos independientes de invariant-point-attention (estilo AlphaFold-Multimer), 8 bloques de actualizacion IPA, 12 cabezas de atencion, 14 slots atomicos por residuo |
| Parametros totales | 87.973.624 (87,974 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de prediccion estructural, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (entrada: secuencias de aminoacidos en formato FASTA) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria `ofoldx`) |

Datos adicionales de la especificacion del autor: tamanos de embedding de los miembros del ensamblado 128, 256, 256 y 256; FLOPs por forward pass estimados en 0,315 G; MACs estimados en 0,157 G (medidos con `count_parameters`, `calculate_flops` y `calculate_macs` de `multimolecule.utils` sobre una entrada sintetica pequena). Tamano del repositorio en el Hub: 0,7 GB.

## Arquitectura y entrenamiento

NanoBodyBuilder2 sigue la arquitectura de ImmuneBuilder: un ensamblado de cuatro modulos de prediccion estructural entrenados de forma independiente, cada uno basado en bloques de actualizacion de invariant-point-attention (IPA) al estilo de AlphaFold-Multimer, con 8 bloques y 12 cabezas de atencion. Cada modulo predice 14 posiciones atomicas por residuo, lo que permite generar estructuras al-atomo completas. Las trazas Cα de los cuatro miembros se alinean para calcular un error de ensamblado por residuo, y las predicciones se ordenan por ese error creciente, de modo que la primera prediccion es la de menor discrepancia entre miembros. El refinamiento opcional con OpenMM y PDBFixer está desactivado por defecto (`refinement.enabled=False`).

El entrenamiento de NanoBodyBuilder2 utilizó 1.935 estructuras de nanobodies procedentes de SAbDab (fecha de corte 10 de julio de 2022). Cada variante entrena sus cuatro modulos independientes con pérdidas de FAPE con clamping, violaciones estructurales y torsiones, optimizadas con RAdam y tamaño de lote 64; la model card se interrumpe en ese punto y no detalla el número total de pasos ni si hubo etapas de ajuste fino adicionales. No se documenta el uso de RLHF ni de DPO (no aplica a este tipo de modelo). La innovación técnica principal es la predicción end-to-end sin plantillas ni MSA combinada con un ensamblado que proporciona una estimación de incertidumbre por residuo.

## Capacidades

- Predicción de estructura al-átomo de nanobodies a partir de una única secuencia de cadena pesada (`H`) en formato FASTA.
- Predicción sin plantillas estructurales ni alineamientos múltiples de secuencias.
- Generación de un ensamblado de cuatro modelos con estimación de error por residuo (`error_estimate`) y puntuación global de error de ensamblado (`ensemble_error`).
- Ordenación automática de las predicciones por error de ensamblado creciente.
- Refinamiento energético opcional con OpenMM y PDBFixer (desactivado por defecto).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es un modelo exclusivamente de biología estructural.
- Capacidades multilingües: no aplica.

## Casos de uso

- Diseño y cribado de nanobodies terapéuticos: a partir de las secuencias candidatas generadas por campañas de diseño o inmunización, el modelo produce estructuras al-átomo en una sola pasada para priorizar candidatos antes de caracterización experimental, con la ventaja de no requerir plantillas ni MSA.
- Ingeniería de anticuerpos de dominio único: modelar variantes puntuales o humanizadas de un nanobody para evaluar cambios conformacionales en las regiones CDR y comprobar que la estructura global se mantiene.
- Análisis de paratopo y epítopo computacional: usar la estructura predicha del nanobody como entrada para herramientas de docking molecular y estudiar la superficie de contacto con el antígeno.
- Pipeline de descubrimiento de fármacos inmunológicos: integrar el modelo vía la librería `ofoldx` en un flujo automatizado que procese lotes de FASTA de nanobodies y produzca la primera predicción ordenada por error de ensamblado.
- Priorización con estimación de incertidumbre: utilizar el `ensemble_error` y el `error_estimate` por residuo como criterio para descartar secuencias con predicciones poco fiables antes de realizar cristalografía o criomicroscopía.
- Comparación de variantes del ensamblado ImmuneBuilder: emplear NanoBodyBuilder2 junto a `oteam/abodybuilder2` y `oteam/tcrbuilder2` para analizar de forma homogénea estructuras de distintos receptores inmunitarios.
- Investigación en biología estructural: reproducir y comparar resultados del artículo original de ImmuneBuilder sobre nanobodies con una implementación empaquetada y ligera ejecutable en GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta estimaciones de coste computacional: 0,315 GFLOPs y 0,157 GMACs por forward pass sobre una entrada sintética pequeña, sin métricas de precisión estructural (RMSD, TM-score, etc.) para esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 87,97 millones de parámetros en precisión completa (FP32, ~350 MB solo de pesos) y el repositorio de 0,7 GB, la huella es muy reducida y cabe con holgura en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con al menos unos pocos GB de VRAM; no se especifican modelos concretos en la documentación.
- Cabe en GPU de consumo: sí, por tamaño de pesos; no hay requisitos de VRAM publicados.
- Opciones de despliegue: la única ruta documentada es la librería `ofoldx` (`pip install ofoldx`) con el pipeline `ofoldx.pipeline("fold", model="oteam/nanobodybuilder2")`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles. El coste por forward pass es de 0,315 GFLOPs, lo que sugiere inferencia rápida, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Cadenas | Parametros (M) | FLOPs (G) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoBodyBuilder2 (this) | H | 87,974 | 0,315 | AGPL-3.0 | Hub: `oteam/nanobodybuilder2` |
| ABodyBuilder2 | H, L | 87,974 | 0,315 | AGPL-3.0 | Hub: `oteam/abodybuilder2` |
| TCRBuilder2 | B, A | 68,815 | 0,249 | AGPL-3.0 | Hub: `oteam/tcrbuilder2` |
| TCRBuilder2+ | B, A | 68,815 | 0,249 | AGPL-3.0 | Hub: `oteam/tcrbuilder2-plus` |

Los cuatro modelos comparten arquitectura, ensamblado de cuatro miembros y licencia, y se diferencian por el tipo de receptor inmunitario que modelan y, en el caso de TCRBuilder2+, por los pesos actualizados entrenados con datos adicionales de Immunocore (881 dominios alfa/beta frente a 704 de TCRBuilder2). No se dispone de comparación con otras familias de predictores estructurales (por ejemplo, modelos de plegado de proteínas generalistas) en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo de ImmuneBuilder no redactó esta ficha y que el repositorio oficial es `oxpig/ImmuneBuilder`. Los resultados pueden diferir de los de la implementación original.
- Dominio restringido: el modelo solo predice nanobodies de una cadena pesada (`H`); no es válido para anticuerpos completos, TCR ni proteínas generales.
- Entrenamiento con 1.935 estructuras de SAbDab (corte de julio de 2022): la generalización a nanobodies atípicos, con CDR muy largas o con modificaciones no canónicas, no está documentada.
- Riesgo de alucinación estructural: como todo predictor sin plantilla ni MSA, puede generar conformaciones plausibles pero incorrectas en regiones flexibles o sin cobertura en los datos de entrenamiento; se recomienda usar la estimación de error por residuo del ensamblado.
- Refinamiento desactivado por defecto: las estructuras generadas no están relajadas energéticamente salvo que se active OpenMM/PDBFixer.
- Licencia AGPL-3.0: impone obligaciones de copyleft. El uso comercial en servicios en red puede requerir liberar el código derivado; conviene revisar la compatibilidad con el producto antes de integrarlo.
- Sin métricas de precisión publicadas para esta variante: no hay datos de benchmarks que permitan verificar la calidad de las predicciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no ha sido validado por la comunidad, por lo que la fiabilidad en producción no está contrastada.
- Idiomas y contexto: no aplica; la entrada es una secuencia de aminoácidos y no hay límite de contexto lingüístico documentado.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/nanobodybuilder2
- Repositorio oficial de ImmuneBuilder: https://github.com/oxpig/ImmuneBuilder
- Código de la implementación OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/immunebuilder
- Librería ofoldx: https://ofoldx.valtech.ai/
- Artículo ImmuneBuilder (Abanades et al.): https://doi.org/10.1038/s42003-023-04927-7
- Artículo TCRBuilder2 (Quast et al.): https://doi.org/10.1038/s42003-025-07708-6
- Variantes relacionadas: https://huggingface.co/oteam/abodybuilder2, https://huggingface.co/oteam/tcrbuilder2, https://huggingface.co/oteam/tcrbuilder2-plus
