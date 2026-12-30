# oteam/alphafold2-multimer-model-2

## Resumen

`oteam/alphafold2-multimer-model-2` es una implementación no oficial de AlphaFold-Multimer publicada por el equipo OFoldX (OTeam-AI4S) en Hugging Face. Su propósito es predecir la estructura tridimensional de complejos proteicos multi-cadena (hetero y homomultímeros) a partir de secuencias de aminoácidos, alineamientos múltiples (MSA) y plantillas estructurales opcionales. Corresponde a la variante `model_1_multimer_v3` de AlphaFold-Multimer, con unos 93,31 millones de parámetros (el Hub reporta 93.310.091 pesos totales) y un repositorio de 0,4 GB en formato safetensors.

El modelo se enmarca en la biblioteca `ofoldx` y expone su arquitectura y preprocesado mediante clases configurables (`AlphaFold2MultimerConfig`, `AlphaFold2MultimerProcessor`, `AlphaFold2MultimerPipeline`). Es relevante ahora porque permite ejecutar localmente una reproducción del esquema original de AlphaFold-Multimer en código open source con licencia AGPL-3.0, sin depender del binario oficial de DeepMind ni de su licencia de uso restringida.

Al tratarse de una implementación no oficial, la propia model card advierte de que el equipo de AlphaFold 2 no ha escrito esta ficha: cualquier evaluación en producción debería validarse frente a la implementación de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Evoformer (48 bloques Evoformer, 4 bloques extra-MSA, 8 bloques de módulo estructural con invariant point attention); predicción conjunta de MSA y pares de residuos |
| Parametros totales | 93,31 M (93.310.091 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica en el sentido de ventana de texto; la entrada es MSA + pares de residuos con MSA Size 256, Pair Size 128, Single Size 384) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Variante / checkpoint | `model_1_multimer_v3` (predicción de complejos) |
| Trunk passes | 21 (incluye el pase inicial; puede detenerse antes si la estructura converge) |
| FLOPs / MACs | No disponibles para la variante Multimer en la información proporcionada |
| Pipeline | `other` |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de AlphaFold-Multimer descrita en el artículo de Jumper et al. (2021) y en la prepublicación específica de evans et al. (2021). Un tronco Evoformer de 48 bloques actualiza conjuntamente las representaciones del alineamiento múltiple de secuencias y de las parejas de residuos, con 4 bloques extra-MSA adicionales. Sobre esa representación, un módulo estructural de 8 bloques con invariant point attention predice marcos de esqueleto (backbone), ángulos de cadenas laterales, coordenadas atómicas y puntuaciones de confianza. Para complejos, la variante Multimer añade MSAs apareados y características relativas entre cadenas que permiten modelar la interfaz entre proteínas. Las dimensiones internas por defecto son MSA Size 256, Pair Size 128 y Single Size 384, con 21 pases de tronco (frente a 4 en las variantes monómero) y parada temprana opcional cuando la estructura predicha converge.

La model card menciona una pérdida de entrenamiento específica, `AlphaFold2MaskedMsaLoss`, empleada en el entrenamiento con MSA enmascarado. No se detallan en la información disponible el número de tokens/estructuras del conjunto de entrenamiento, la composición del dataset (por ejemplo PDB, UniRef, BFD), ni si se aplicaron etapas de RLHF o DPO; estos datos no están disponibles. Tampoco se documentan parámetros de cuantización para este checkpoint. Existe también una variante de "initial guess" (`AlphaFold2InitialGuessModel`) orientada a evaluación con estructura inicial, asociada al artículo sobre diseño de binders proteicos.

## Capacidades

- Predicción de estructura de complejos proteicos multi-cadena (multímeros) a partir de secuencias, MSAs y plantillas opcionales.
- Predicción de marcos de esqueleto, ángulos de cadenas laterales y coordenadas atómicas.
- Estimación de confianza por residuo (pLDDT) en las variantes monómero; en Multimer la información detalla predicción de complejos pero no explicita las métricas de confianza disponibles (pTM/PAE aparecen asociadas a la variante `alphafold2-ptm` del monómero).
- Integración con el pipeline de OFoldX (`AlphaFold2MultimerPipeline`, `AlphaFold2MultimerProcessor`) y estructuras de entrada/salida tipadas (`AlphaFold2MultimerInput`, `AlphaFold2Output`).
- Soporte de MSAs apareados y características relativas entre cadenas para razonar sobre interfaces proteína-proteína.
- No dispone de capacidades de generación de texto, tool calling, agentes, visión ni audio; tampoco es un modelo multilingüe.

## Casos de uso

- Predicción de interacciones proteína-proteína en estudios de biología estructural: dado un par de secuencias, el modelo devuelve una hipótesis de complejo con coordenadas atómicas para orientar experimentos de cristalografía o crio-EM.
- Diseño y validación de interfaces en ingeniería de proteínas: permite comprobar si dos dominios o cadenas pueden formar un complejo estable antes de sintetizar la construcción.
- Modelado de complejos enzimáticos (proteína-sustrato o enzima-inhibidor) para priorizar candidatos en programas de descubrimiento de fármacos.
- Interpretación de variantes de secuencia en contexto de complejo: al modelar el complejo completo puede estimarse si una mutación puede perturbar la interfaz, útil en genómica clínica.
- Preparación de modelos estructurales para docking molecular o simulaciones de dinámica molecular, que requieren coordenadas iniciales del complejo.
- Investigación académica sobre arquitecturas Evoformer y modelos de plegamiento: al ser una implementación reutilizable con API de configuración y pérdidas propias, sirve como base para experimentos reproducibles.
- Evaluación de parada temprana y convergencia en inferencia de complejos: el código permite estudiar el ahorro de cómputo cuando la estructura predicha converge antes de completar los 21 pases de tronco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se detallan requisitos de VRAM en la información proporcionada. Como referencia orientativa basada en el tamaño del checkpoint (0,4 GB en safetensors y 93,31 M de parámetros), la inferencia requiere menos memoria de la que sugiere el número de parámetros del módulo, aunque los pases de tronco (hasta 21) y las entradas de MSA aumentan el consumo en tiempo de ejecución.
- GPU recomendadas: no disponible. No se especifican A100, H100, RTX 4090 ni otras.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: el modelo se distribuye para la librería `ofoldx` (pipeline `other`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| oteam/alphafold2-multimer-model-2 | 93,31 M | MSA + secuencia + plantilla (MSA Size 256) | AGPL-3.0 | Hugging Face (biblioteca `ofoldx`) |
| oteam/alphafold2-multimer | No disponible | Predicción de complejos (variante sin detalle) | AGPL-3.0 | Hugging Face |
| oteam/alphafold2 | 93,315 M (monómero) | Estructura de monómero con pLDDT | AGPL-3.0 | Hugging Face |
| oteam/alphafold2-ptm | 93,323 M (monómero) | Estructura de monómero con PAE y pTM | AGPL-3.0 | Hugging Face |
| AlphaFold 2 oficial (DeepMind) | No disponible | Monómero y complejos (multimer) | Licencia propia de DeepMind (no AGPL) | Repositorio google-deepmind/alphafold |

La comparación más directa es la variante `oteam/alphafold2-multimer` del mismo autor y la implementación oficial de DeepMind. Los detalles de contexto y licencia del oficial no están disponibles en la información proporcionada; solo se conoce su repositorio y que el equipo de AlphaFold 2 no escribió esta model card.

## Limitaciones y advertencias

- Implementación NO oficial: la model card indica explícitamente que el equipo de AlphaFold 2 no ha escrito la ficha del modelo, por lo que la correspondencia con los pesos y resultados oficiales debe verificarse de forma independiente.
- La licencia AGPL-3.0 impone obligaciones de copyleft: cualquier obra derivada distribuida o servicio en red que use el modelo puede quedar obligado a liberar el código fuente. Es un caveat relevante para uso comercial.
- Riesgo de alucinación estructural: como todo predictor de estructura, puede producir modelos confiables en apariencia pero erróneos en interfaces o cadenas laterales; no debe tomarse como verdad experimental sin validación.
- No se documentan datos de sesgos, límites de longitud de secuencia, número máximo de cadenas ni composición del entrenamiento en la información disponible.
- El modelo no procesa texto ni idioma natural; las filas de idiomas no aplican.
- La variante Multimer realiza hasta 21 pases de tronco (frente a 4 del monómero), lo que implica mayor coste computacional; la parada temprana puede mitigarlo pero no está caracterizada en cuanto a precisión.
- Las métricas FLOPs/MACs solo están disponibles para la variante Monomer pTM en la información proporcionada, no para Multimer.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/alphafold2-multimer-model-2
- Variante monómero: https://huggingface.co/oteam/alphafold2
- Variante monómero con pTM/PAE: https://huggingface.co/oteam/alphafold2-ptm
- Variante multimer: https://huggingface.co/oteam/alphafold2-multimer
- Código fuente: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Repositorio oficial AlphaFold 2: https://github.com/google-deepmind/alphafold
- Paper AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Paper AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper initial guess / diseño de binders: https://doi.org/10.1038/s41467-023-38328-5
