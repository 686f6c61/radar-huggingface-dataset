# oteam/boltzgen-inversefolding

## Resumen

BoltzGen inversefolding (BoltzIF) es el modelo de plegamiento inverso (*inverse folding*) asociado a BoltzGen, un sistema de diseño de binders biomoleculares (proteinas y peptidos) que genera de forma conjunta secuencia y estructura. Este repositorio concreto, publicado por el equipo OFoldX bajo el identificador `oteam/boltzgen-inversefolding`, contiene únicamente el módulo de inverse folding: un modelo estructura-condicionado que rediseña la secuencia sobre un esqueleto proteico ya generado.

El modelo procede de una implementación no oficial de BoltzGen, descrito en el preprint "BoltzGen: Toward Universal Binder Design" (bioRxiv, noviembre de 2025) por Hannes Stark y colaboradores (MIT, entre otras instituciones), y no ha sido publicado por los autores originales. Se integra en la librería `ofoldx` y se usa como paso opcional dentro del pipeline de diseño `design`, bien como rediseñador por defecto junto a SolubleMPNN, bien seleccionable mediante `inverse_fold_model="boltzif"`.

Es relevante ahora porque el diseño computacional de binders requiere trabajar a nivel de átomo completo y coordinar generación de esqueleto y secuencia; disponer de un módulo de inverse folding ligero (3,069 millones de parámetros) y ejecutable localmente permite iterar sobre candidatos sin depender de servicios externos, a costa de una licencia AGPL-3.0 con implicaciones para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo de residuos: 6 bloques de encoder de grafo, 30 vecinos, 3 bloques de decoder de grafo (representación 128/128) |
| Parametros totales | 3.069 millones (≈3,07 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo card no detalla cuantizaciones) |
| Idiomas soportados | no disponible (modelo biologico; no procesa lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: pipeline `other`, librería `ofoldx`, 33 descargas, 0 likes, tamaño del repo 0,0 GB en metadatos y actualización el 2026-12-28.

## Arquitectura y entrenamiento

El modelo de inverse folding de BoltzGen es un codificador-decodificador basado en grafo sobre la estructura proteica: 6 bloques de encoder de grafo con un vecindario de 30 vecinos por residuo y 3 bloques de decoder de grafo, con tamaño de representación 128/128. Es el componente más pequeño de la familia BoltzGen: frente a los 482,213 M del generador de estructura completo (64 bloques Pairformer, 4 bloques MSA y 24 bloques de token) y los 136,886 M del Miniformer, el inverse folder tiene 3,069 M de parámetros.

Forma parte de un sistema mayor: BoltzGen usa un Pairformer reciclado que combina características de átomo, token, MSA, plantilla, contacto, sitio de unión y estructura secundaria, y un denoiser EDM que genera secuencia y coordenadas atómicas simultáneamente. El modelo de inverse folding se entrena de forma independiente con un objetivo condicionado por estructura para rediseñar la secuencia sobre el backbone generado, opcionalmente antes de una evaluación por refolding. El modelo card menciona una mezcla de entrenamiento construida a partir de datos de Boltz, pero la descripción queda truncada en la información disponible, por lo que no se detallan el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF/DPO.

## Capacidades

- Rediseño de secuencia sobre esqueletos proteicos generados (inverse folding estructura-condicionado).
- Generación conjunta de secuencia y estructura cuando se combina con los modelos de estructura de la familia (BoltzGen diverse y adherence).
- Protocolos de diseño predefinidos: `protein-anything`, `peptide-anything`, `protein-small_molecule`, `nanobody-anything`, `antibody-anything` y `protein-redesign`.
- Evaluación de candidatos mediante refolding y ranking, disponible en la llamada completa `design()`.
- Selección de candidatos con diversidad y puntuaciones de interfaz.
- Control del rediseño: selección de BoltzIF (`inverse_fold_model="boltzif"`) o renuncia al inverse folding (`inverse_fold_model=None`) para conservar la secuencia generada originalmente.
- Ácidos nucleicos (ARN y ADN) como contexto fijo, aunque no como segmentos generables.
- Funciones de bajo nivel `design_backbones()` e `inverse_fold()` para flujos parciales sin evaluación.
- No dispone de capacidades de texto, visión, audio, tool calling ni razonamiento multi-paso: es un modelo específicamente biológico.

## Casos de uso

- **Diseño de binders proteicos contra una diana**: a partir de un archivo CIF de la proteína diana, el pipeline `design` con protocolo `protein-anything` genera candidatos (por ejemplo `total_len=120`, `num_candidates=20`) y devuelve vistas ordenadas y con diversidad seleccionada, lista para filtrar antes de pasar a validación experimental.
- **Rediseño de interfaz en candidatos existentes**: el protocolo `protein-redesign` permite fijar el esqueleto y rediseñar la secuencia con BoltzIF, útil para mejorar solubilidad o reducir inmunogenicidad sin alterar la geometría del binder.
- **Diseño de peptidos terapéuticos**: el protocolo `peptide-anything` orienta la generación hacia cadenas cortas, un caso frecuente en programas de discovery de peptidos contra receptores de superficie.
- **Diseño de nanobodies y anticuerpos**: los protocolos `nanobody-anything` y `antibody-anything` adaptan el generador a dominios VHH y a arquitecturas de anticuerpo, aprovechando la compatibilidad con la etapa de refolding.
- **Diseño de binders para moléculas pequeñas**: el protocolo `protein-small_molecule` usa BoltzIF como inverse folder por defecto (frente a SolubleMPNN en el resto), lo que permite generar candidatos capaces de reconocer ligandos no proteicos.
- **Iteración rápida en entornos sin servicio en la nube**: con solo 3,069 M de parámetros, el módulo de inverse folding se puede ejecutar localmente para probar decenas de secuencias sobre un backbone antes de decidir si merece la pena lanzar el generador de estructura completo o el refolding.
- **Análisis de flujos parciales en scripts de optimización**: `design_backbones()` e `inverse_fold()` devuelven candidatos en orden de generación sin evaluación, lo que encaja en bucles propios donde el ranking lo aplica el desarrollador con sus propios criterios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model card recoge únicamente métricas estructurales del modelo (482,213 M de parámetros para el generador completo y 3,069 M para el inverse folder, con 3,481 GFLOPs y 1,736 GMACs de un forward en la arquitectura por defecto sobre la entrada sintética del ejemplo de la API), pero no incluye resultados de evaluación biológica como tasas de éxito de diseño, RMSD o scores de interfaz.

## Requisitos de hardware

- **VRAM estimada**: no disponible en el model card. Con 3,069 M de parámetros en precisión FP16/BF16 el peso ocuparía aproximadamente 6 GB, aunque este cálculo es una estimación y no aparece en la información proporcionada; el tamaño real del repo se lista como 0,0 GB en los metadatos, dato que conviene verificar.
- **GPU recomendadas**: no disponibles. No se especifican modelos de GPU en la documentación.
- **Consumer GPU**: no disponible; no se indica compatibilidad con tarjetas de gama consumer.
- **Opciones de despliegue**: la única vía documentada es la librería Python `ofoldx` (`pip install ofoldx`), con las funciones `ofoldx.pipeline("design", model="oteam/boltzgen")`, `design_backbones()` e `inverse_fold()`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son aplicables a un modelo de proteínas.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| oteam/boltzgen-inversefolding (BoltzIF) | 3,069 M | Inverse folding sobre grafo de residuos (6+3 bloques, 30 vecinos) | AGPL-3.0 | Hugging Face, librería `ofoldx` |
| SolubleMPNN | no disponible | Inverse folding (rediseñador por defecto del pipeline) | no disponible | se cita como opción por defecto en `ofoldx` |
| oteam/boltzgen-diverse | 482,213 M (variante full) | Generador de estructura all-atom por difusión | AGPL-3.0 | Hugging Face |
| oteam/boltzgen-adherence | 482,213 M (variante full) | Generador de estructura all-atom por difusión | AGPL-3.0 | Hugging Face |

La familia BoltzGen incluye además la variante `oteam/boltzgen-structure-small` ("Structure-trained small") con 136,886 M de parámetros (12 Miniformer, 3 bloques MSA, 8 bloques de token). No se han encontrado en la información disponible datos de rendimiento comparado entre estas variantes ni con modelos de inverse folding ajenos a la familia.

## Limitaciones y advertencias

- **Implementación no oficial**: el repositorio lo mantiene el equipo OFoldX y no los autores originales de BoltzGen; el model card lo advierte explícitamente. El comportamiento puede diferir del repositorio oficial `HannesStark/boltzgen`.
- **Licencia AGPL-3.0**: es una licencia copyleft de red. Integrar el modelo en un servicio accesible por red puede obligar a liberar el código fuente derivado; conviene revisar el impacto antes de cualquier despliegue comercial.
- **Coordenadas de cadenas laterales**: cuando el inverse folding cambia la identidad de un residuo, las nuevas coordenadas de cadena lateral no están disponibles hasta una predicción de estructura posterior. Hay que encadenar un refolding o una predicción independiente antes de usar los candidatos estructuralmente.
- **Puntuaciones de interfaz engañosas en rediseño de una sola cadena**: el propio model card advierte de que, en rediseño de cadena única, los scores de interfaz no describen una interfaz real.
- **ARN y ADN limitados**: solo pueden fijarse como contexto; no se pueden generar segmentos de ácido nucleico.
- **Sin rankings en flujos parciales**: `design_backbones()` e `inverse_fold()` devuelven candidatos en orden de generación; solo la llamada completa `design()` aplica análisis y ranking.
- **Riesgo de alucinación y sesgos**: no hay datos publicados sobre sesgos ni sobre tasas de falsos positivos biológicos; los candidatos generados requieren validación experimental, como es habitual en diseño de proteínas.
- **Documentación incompleta**: los detalles de datos de entrenamiento aparecen truncados en la información disponible y no se especifican longitudes máximas de secuencia, cuantizaciones soportadas ni requisitos de infraestructura.
- **Metadatos de tamaño inconsistentes**: el repositorio figura con 0,0 GB pese a contener pesos safetensors de 3,069 M de parámetros; verificar el tamaño real al descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/boltzgen-inversefolding
- Variante generadora diversa: https://huggingface.co/oteam/boltzgen-diverse
- Variante generadora de adherencia: https://huggingface.co/oteam/boltzgen-adherence
- Variante de estructura pequeña (Miniformer): https://huggingface.co/oteam/boltzgen-structure-small
- Repositorio oficial de BoltzGen: https://github.com/HannesStark/boltzgen
- Código del modelo dentro de OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/boltzgen
- Librería / sitio de OFoldX: https://ofoldx.valtech.ai/
- Paper (bioRxiv): https://doi.org/10.1101/2025.11.20.689494
